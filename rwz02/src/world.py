# -*- coding: utf-8 -*-
"""立体场景引擎：线画贴图包在真实的面上，人物是立牌。x 右，y 上，z 往里，单位米。人高 1.75 米是全片唯一的尺"""
import ctypes,cv2,os,subprocess,collections,numpy as np,math
from ink import *
import ink,people
from PIL import Image,ImageDraw,ImageFont
# ---------- 比例尺（米）。搭东西从这里取数，不要凭感觉 ----------
SIZE=dict(人=1.75,坐凳子的人=1.55,盘腿的人=1.25,桌面=.60,凳面=.42,柜台=.82,床铺面=.45,门高=2.5,门扇宽=1.1,山门梁底=3.6,大殿梁底=4.2,民居檐口=2.9,民居脊=4.8,山门脊=6.6,大殿脊=8.5,院墙=2.4,矮墙=1.2,石栏杆=1.0,台阶每级=.16,路宽=3.2,街宽=6.0,柱径=.44,水缸高=1.0,水缸径=1.1,灯笼=.5,茶碗=.12,桃=.09,灵石=.05,篮子=.45,扫帚=1.5,松树=9.,枫树=8.,灌木=.9,草=.22,石头=.8)
U=190. # 贴图里 1 米 = 190 单位，线宽按这个定
FN='/usr/share/fonts/opentype/noto/'; VP=ctypes.c_void_p; HERE=os.path.dirname(os.path.abspath(__file__))
if not os.path.exists('r3.so'): subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o','r3.so',HERE+'/r3.c','-lm','-lpthread'],check=True)
LIB=ctypes.CDLL(os.path.abspath('r3.so')); ptr=lambda a:a.ctypes.data_as(VP)
DT=np.dtype([('v',[('p','f4',3),('u','f4'),('vv','f4'),('a','f4'),('d','f4')],3),('tex','i4'),('fl','i4'),('op','f4'),('key','f4')])
_tx={}
def bake(name,w,h,draw,sc=1.,sd=1,fun=None): # 画一张 w×h 单位的贴图，存成 T_名字.png，改了画法要删掉旧图
    fn='T_'+name
    if not os.path.exists(fn+'.png'):
        import nature,build; nature.r.seed(sd+3); build.r.seed(sd+5); g=Ink(sd); draw(g); a,b=ink.W,ink.H; ink.W,ink.H=w,h; g.render(fn,sc); ink.W,ink.H=a,b; os.remove(fn+'.svg')
    return tex(fn+'.png',fun)
def _pm(q):
    if q.shape[2]==3: q=np.dstack([q,np.full(q.shape[:2],255,np.uint8)])
    a=q[...,3:].astype(np.float32)/255; return np.ascontiguousarray(np.dstack([(q[...,:3]*a).round().astype(np.uint8),q[...,3]]))
def tex(fn,fun=None):
    if fn not in _tx: q=cv2.imread(fn,-1); reg(fn,_pm(fun(q) if fun else q))
    return _tx[fn]
def reg(name,q): q=np.ascontiguousarray(q); _tx[name]=LIB.r3_tex(ptr(q),q.shape[1],q.shape[0]); return _tx[name]
# 会变的贴图（人物姿势）：固定一批槽位轮流用
_lru=collections.OrderedDict()
def live(key,make,cap=150):
    if key in _lru: _lru.move_to_end(key); return _lru[key]
    q=make()
    if len(_lru)>=cap: _,i=_lru.popitem(last=False); LIB.r3_set(i,ptr(q),q.shape[1],q.shape[0])
    else: i=LIB.r3_tex(ptr(q),q.shape[1],q.shape[0])
    _lru[key]=i; return i
def svgimg(w,h,draw,sc):
    g=Ink(1); draw(g); s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(w*sc)}" height="{round(h*sc)}" viewBox="0 0 {w} {h}"><defs>{"".join(g.d)}</defs>{"".join(g.o)}</svg>'; p=subprocess.run(['rsvg-convert','--unlimited'],input=s.encode(),capture_output=True,check=True).stdout; return _pm(cv2.imdecode(np.frombuffer(p,np.uint8),-1))
def key_(o): return tuple(sorted((k,round(v,2) if isinstance(v,float) else tuple(v) if isinstance(v,(list,tuple)) else getattr(v,'__name__',id(v)) if callable(v) else v) for k,v in o.items()))
def pose(who,o,sc=2.4): # 人物贴图；手臂、歪头按 0.06 弧度一档，走路一步 8 档，省得每帧都画
    o=dict(people.LOOK.get(who,{}),**o); t=o.pop('t',0); q=lambda v:round(v/.06)*.06
    for k in ('armL','armR','tilt'): 
        if k in o: o[k]=q(o[k])
    if o.get('walk'): o['t']=round((t*10%6.28319)/.7854)*.07854
    if o.get('mouth')=='talk' and 'open' not in o: o['open']=round(abs(math.sin(t*15))*2)/2
    if o.get('eyes','open')=='open' and abs((t+o.get('blink',0))%3.3-1.6)<.07: o['eyes']='closed'
    o.pop('blink',0); return live((who,key_(o)),lambda:svgimg(420,340,lambda g:people.person(g,210,328,300,1,who,o),sc))
SHOP=[.5]
class World:
    def __init__(s,sun=(-.74,.62,-.16),amb=.74,dif=.40): s.T=[]; s.sun=np.array(sun,float)/np.linalg.norm(sun); s.amb,s.dif=amb,dif; s.flat=False
    def lt(s,n): n=np.array(n,float); n/=np.linalg.norm(n)+1e-9; d=max(0,float(n@s.sun)); return s.amb*(.92+.10*n[1]+.06*max(0,-n[2])),s.dif*d**.8*1.25
    def tri(s,P,UV,t,fl,op,key,L,out=None): (s.T if out is None else out).append([c for i in range(3) for c in (P[i][0],P[i][1],P[i][2],UV[i][0],UV[i][1],L[i][0],L[i][1])]+[t,fl,op,key])
    def quad(s,Q,t,uv=(0,0,1,1),fl=3,op=1.,key=0.,L=None,out=None): # Q 左上 右上 右下 左下
        Q=[np.array(q,float) for q in Q]; u0,v0,u1,v1=uv; L=[L or s.lt(np.cross(Q[1]-Q[0],Q[3]-Q[0]))]*3
        s.tri([Q[0],Q[1],Q[2]],[(u0,v0),(u1,v0),(u1,v1)],t,fl,op,key,L,out); s.tri([Q[0],Q[2],Q[3]],[(u0,v0),(u1,v1),(u0,v1)],t,fl,op,key,L,out)
    def grid(s,f,nu,nv,t,fl=3,key=0.,uv=lambda a,b:(a,b),nz='up'): # 曲面：f(a,b)→点，a 横 b 竖；nz 法线朝上或 ±1
        P=[[np.array(f(i/nu,j/nv),float) for i in range(nu+1)] for j in range(nv+1)]
        def N(j,i): n=np.cross(P[j][min(nu,i+1)]-P[j][max(0,i-1)],P[min(nv,j+1)][i]-P[max(0,j-1)][i]); return n*(np.sign(n[1]+1e-9) if nz=='up' else nz)
        for j in range(nv):
            for i in range(nu):
                q=[(j,i),(j,i+1),(j+1,i+1),(j+1,i)]; L=[s.lt(N(*k)) for k in q]; W_=[uv(k[1]/nu,k[0]/nv) for k in q]
                for a in ((0,1,2),(0,2,3)): s.tri([P[q[k][0]][q[k][1]] for k in a],[W_[k] for k in a],t,fl,1.,key,[L[k] for k in a])
    def box(s,x0,x1,y0,y1,z0,z1,f,side=None,top=None,fl=3,key=0.):
        side=f if side is None else side; top=side if top is None else top
        for Q,t in (([(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)],f),([(x1,y1,z1),(x0,y1,z1),(x0,y0,z1),(x1,y0,z1)],f),([(x0,y1,z1),(x0,y1,z0),(x0,y0,z0),(x0,y0,z1)],side),([(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),(x1,y0,z0)],side),([(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)],top),([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],side)): s.quad(Q,t,fl=fl,key=key)
    def cyl(s,x,z,r,y0,y1,t,n=20,r1=None,fl=3): r1=r if r1 is None else r1; s.grid(lambda a,b:(x-(r+(r1-r)*(1-b))*math.sin(a*6.28319),y1+(y0-y1)*b,z-(r+(r1-r)*(1-b))*math.cos(a*6.28319)),n,1,t,fl,nz=1)
    def bill(s,t,x,z,w,h,cam,y=0.,ax=.5,fl=1,op=1.,key=0.,L=None,flip=False,rot=0.,piv=(0,0),out=None,ground=None): # 立牌：正对镜头；ax 脚在图里的横向位置
        X=np.array([math.cos(cam[3]),0,-math.sin(cam[3])]); Q=[]
        for a,b in ((0,h),(w,h),(w,0),(0,0)):
            p=np.array([a-ax*w,b])-piv; p=np.array([p[0]*math.cos(rot)-p[1]*math.sin(rot),p[0]*math.sin(rot)+p[1]*math.cos(rot)])+piv; Q.append(np.array([x,y+p[1],z])+X*p[0])
        uv=(1,0,0,1) if flip else (0,0,1,1); L=L or (s.amb*1.06,s.dif*.52)
        if fl&1 and s.flat: # 快渲：剪影沿日光压到脚下的地面
            h_=np.array([s.sun[2],0,-s.sun[0]])/math.hypot(s.sun[0],s.sun[2]); h_*=np.sign(h_@X+1e-9); g=np.array([-s.sun[0],0,-s.sun[2]])/max(.25,s.sun[1]); gy=y if ground is None else ground; s.quad([np.array([x,gy+.02,z])+h_*((q-np.array([x,q[1],z]))@X)*.9+g*(q[1]-gy) for q in Q],t,uv,64,SHOP[0] if (L or (1,0))[0]>=1 or L is None else .10,-.3,(0,0),out)
        elif fl&1: # 影子单独用一张正对太阳的牌子投，不然会缩成一条线
            h_=np.array([s.sun[2],0,-s.sun[0]])/math.hypot(s.sun[0],s.sun[2]); h_*=np.sign(h_@X+1e-9); s.quad([np.array([x,q[1],z])+h_*((q-np.array([x,q[1],z]))@X)*.9 for q in Q],t,uv,17,op,key,(1,0),out)
        s.quad(Q,t,uv,fl&~1,op,key,L,out)
    def man(s,who,x,z,cam,out,y=0.,flip=False,size=1.,L=(1.04,0),rot=0.,dy=0.,**o): # 放一个人。x,z 脚的位置，y 脚踩的高度；不许改 size 来凑构图，要大就把镜头靠近
        k=1.75/300*size; s.bill(pose(who,o),x,z,420*k,340*k,cam,y=y-12*k+dy,ground=y,fl=1,L=L,flip=flip,rot=rot,piv=(0,12*k),out=out)
    def bar(s,pct,x,z,cam,out,y=2.15,a=1.): # 头顶好感条
        if a<=.02: return
        def d(g): w,h=110,22; g.add(f'<rect x="4" y="5" width="{w}" height="{h}" rx="11" fill="#efe6cf" stroke="{people.INK}" stroke-width="3"/><rect x="8" y="9" width="{0 if pct<.5 else max(6,(w-8)*pct/100):.1f}" height="{h-8}" rx="7" fill="{'#e8b23a' if pct>=100 else '#d9784f'}"/>'+''.join(f'<path d="M{8+i*10.2:.1f} 9v{h-8}" stroke="#b9a888" stroke-width=".8" opacity=".7"/>' for i in range(1,10))+f'<text x="{w+12}" y="24.5" font-family="Noto Sans CJK SC" font-weight="900" font-size="23" fill="#c4502e" stroke="#fff8e6" stroke-width="4" paint-order="stroke">{pct:g}%</text>')
        a*=max(1.,math.hypot(x-cam[0],z-cam[2])/10) # 远处的条不至于小到看不清
        s.bill(live(('bar',round(pct,1)),lambda:svgimg(200,34,d,2.6)),x,z,.95*a,.16*a,cam,y=y,ax=.36,fl=36,key=-.4,L=(1.04,0),out=out)
def pack(L):
    a=np.array(L,np.float64).reshape(-1,25); o=np.zeros(len(a),DT); f=a[:,:21].reshape(-1,3,7); o['v']['p']=f[...,:3]; o['v']['u']=f[...,3]; o['v']['vv']=f[...,4]; o['v']['a']=f[...,5]; o['v']['d']=f[...,6]; o['tex']=a[:,21]; o['fl']=a[:,22]; o['op']=a[:,23]; o['key']=a[:,24]; return o
def look_at(x,y,z,tx,ty,tz,f=1450): d=math.hypot(tx-x,tz-z); return (x,y,z,math.atan2(tx-x,tz-z),math.atan2(ty-y,d),f) # 从哪看向哪
def lerp_(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def sky(top='#9cc3cc',low='#f3f0dc',glow='#fff0c8',gx=-.55,ga=.8): # 天空跟着镜头左右移
    B=lambda h:hx(h)[::-1].astype(np.float32); y,x=np.mgrid[0:90,0:160].astype(np.float32)
    def f(cam,W_,H_): hor=.5+math.tan(cam[4])*cam[5]/1080; t=np.clip(y/90/max(.05,hor),0,1)[...,None]; s=B(top)*(1-t)+B(low)*t; X=math.tan(max(-1.2,min(1.2,gx-cam[3])))*cam[5]/1920+.5; g=np.exp(-(((x/160-X)/.36)**2+((y/90-hor*.62)/.36)**2))[...,None]*ga; return cv2.resize(s*(1-g)+B(glow)*g,(W_,H_),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    return f
# 光：amb/sun 是环境光和日光的颜色倍率(B,G,R)；lamps 是 (x,y,z, B,G,R强度, 半径米)
DAY=dict(amb=(1.03,1,.97),sun=(.80,.95,1.10),lamps=(),fog=('#f1ecd6',14,120,.75),sky=sky(),sat=.98,bright=1.)
DUSK=dict(amb=(.80,.85,.95),sun=(.38,.72,1.25),lamps=(),fog=('#f0c79a',12,110,.72),sky=sky('#7c93b4','#f3c490','#ffd08a',-.5,.9),sat=1.,bright=1.)
NIGHT=dict(amb=(.62,.46,.36),sun=(.42,.34,.26),lamps=(),fog=('#33455f',9,80,.8),sky=sky('#14233c','#46607e','#9fb6cf',.5,.5),sat=.95,bright=1.02)
class View:
    def __init__(s,ss=1.3,span=44.,so=(0,2,9)):
        s.W,s.H=round(1920*ss),round(1080*ss); s.ss=ss; s.span=span; s.so=np.array(so,np.float32); s.col=np.zeros((s.H,s.W,3),np.float32); s.z=np.zeros((s.H,s.W),np.float32); s.out=np.zeros((1080,1920,3),np.uint8); s.last=None; s.tx={}; s.clean=False
        yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32); s.vg=np.ascontiguousarray(((1-np.clip((((xx-960)/1150)**2+((yy-500)/760)**2)-.35,0,1))*255).astype(np.uint8)); r=np.random.RandomState(5); s.gr=np.ascontiguousarray(np.clip(128+cv2.GaussianBlur(r.normal(0,1,(1080,1920)).astype(np.float32),(0,0),.8)*3+cv2.GaussianBlur(r.normal(0,1,(1080,1920)).astype(np.float32),(0,0),3)*5,0,255).astype(np.uint8))
    def draw(s,w,static,dyn,cam,li=DAY,foc=6.,dof=.8,mem=0.,hud='',cue=''): # static 不动的面(已 pack)；dyn 每帧的面；foc 对焦距离(米)；mem 回忆褪色 0-1
        x,y,z,ya,pi,f=cam; c=np.array([x,y,z,math.cos(ya),math.sin(ya),math.cos(pi),math.sin(pi),f*s.ss,s.W/2,s.H/2],np.float32); s.col[:]=li['sky'](cam,s.W,s.H); s.z[:]=0; A=np.concatenate([static,pack(dyn)]) if dyn else static
        F=li['fog']; fog=np.array([*hx(F[0])[::-1],*F[1:]],np.float32); env=np.array([*li['amb'],*li['sun']],np.float32); lp=np.array(li['lamps'],np.float32).reshape(-1,7); LIB.r3_env(ptr(env),ptr(np.ascontiguousarray(lp)) if len(lp) else ptr(env),len(lp)); k=(id(static),len(static)); redo=k!=s.last; s.last=k
        LIB.r3_draw(ptr(A),len(A),ptr(c),ptr(np.array(w.sun,np.float32)),ptr(s.so),ctypes.c_float(s.span),ptr(fog),ptr(s.col),ptr(s.z),s.W,s.H,2,int(redo),len(static))
        G=np.array([li['sat'],1.02,.99,.97,.20+.35*mem,mem*.62,li['bright'],.30,118,142,160],np.float32); LIB.r3_post(ptr(s.col),ptr(s.z),s.W,s.H,1920,1080,ctypes.c_float(foc),ctypes.c_float(dof),ptr(s.gr),ptr(s.vg),ptr(G),ptr(s.out),2)
        if not s.clean:
            for kd,T in (('cue',cue),('hud',hud)):
                if T: s.put(*s.text(kd,T))
        return s.out
    def _c(s,cam,ss,W_,H_): x,y,z,ya,pi,f=cam; return np.array([x,y,z,math.cos(ya),math.sin(ya),math.cos(pi),math.sin(pi),f*ss,W_/2,H_/2],np.float32)
    def _li(s,li): F=li['fog']; env=np.array([*li['amb'],*li['sun']],np.float32); lp=np.ascontiguousarray(np.array(li['lamps'],np.float32).reshape(-1,7)); LIB.r3_env(ptr(env),ptr(lp) if len(lp) else ptr(env),len(lp)); return np.array([*hx(F[0])[::-1],*F[1:]],np.float32)
    def key(s,w,static,cam,li): # 完整画一张背景
        fog=s._li(li); c=s._c(cam,s.ss,s.W,s.H); s.col[:]=li['sky'](cam,s.W,s.H); s.z[:]=0; k=(id(static),len(static)); redo=k!=s.last; s.last=k
        LIB.r3_draw(ptr(static),len(static),ptr(c),ptr(np.array(w.sun,np.float32)),ptr(s.so),ctypes.c_float(s.span),ptr(fog),ptr(s.col),ptr(s.z),s.W,s.H,2,int(redo),len(static)); u=np.empty((s.H,s.W,3),np.uint8); LIB.r3_u8(ptr(s.col),ptr(u),ctypes.c_long(u.size)); return u,s.z.copy(),c
    def shot(s,w,static,camf,t,sec,dyn,li=DAY,every=.64,foc=6.,dof=.8,mem=0.,hud='',cue='',tag=None): # 快渲一帧。camf(t) 镜头内第 t 秒的相机；sec 镜头总长；every 隔几秒完整画一张背景
        tag=tag or (id(static),li['fog'][0]); 
        if getattr(s,'tag',None)!=tag: s.tag=tag; s.ks={}
        n=max(1,math.ceil(sec/every-1e-6)) if camf(0)!=camf(sec) or any(camf(0)!=camf(sec*k/7) for k in range(1,7)) else 0; q=min(n-1,int(t/sec*n)) if n else 0
        for i in ((q,q+1) if n else (0,)):
            if i not in s.ks: cc=camf(i*sec/n if n else 0); pr=s.ks.get(i-1); s.ks[i]=pr if pr is not None and not getattr(s,'lilive',0) and max(abs(p-q_) for p,q_ in zip(cc,pr[3]))<1e-5 else (*s.key(w,static,cc,li)[:3],cc) # 镜头没动就不重画
        for i in [i for i in s.ks if i<q]: del s.ks[i]
        A,B=s.ks[q],s.ks[q+1 if n else 0]; cam=camf(t); c=s._c(cam,1.,1920,1080)
        if not hasattr(s,'c1'): s.c1=np.zeros((1080,1920,3),np.float32); s.z1=np.zeros((1080,1920),np.float32)
        a=(t/sec*n-q) if n else 0.; LIB.r3_warp(ptr(A[0]),ptr(A[1]),ptr(A[2]),ptr(B[0]),ptr(B[1]),ptr(B[2]),s.W,s.H,ptr(c),ctypes.c_float(a),ptr(s.c1),ptr(s.z1),1920,1080,2)
        if dyn: D=pack(dyn); fog=s._li(li); LIB.r3_draw(ptr(D),len(D),ptr(c),ptr(np.array(w.sun,np.float32)),ptr(s.so),ctypes.c_float(s.span),ptr(fog),ptr(s.c1),ptr(s.z1),1920,1080,2,2,0)
        return s.post(s.c1,s.z1,1920,1080,li,foc,dof,mem,hud,cue)
    def post(s,col,z,W_,H_,li,foc,dof,mem,hud,cue):
        G=np.array([li['sat'],1.02,.99,.97,.20+.35*mem,mem*.62,li['bright'],.30,118,142,160],np.float32); LIB.r3_post(ptr(col),ptr(z),W_,H_,1920,1080,ctypes.c_float(foc),ctypes.c_float(dof),ptr(s.gr),ptr(s.vg),ptr(G),ptr(s.out),2)
        if not s.clean:
            for kd,T in (('cue',cue),('hud',hud)):
                if T: s.put(*s.text(kd,T))
        return s.out
    def put(s,im,x,y,a=1.):
        h,w=im.shape[:2]; d=s.out[y:y+h,x:x+w]; al=im[...,3:].astype(np.float32)/255*a; d[:]=(d*(1-al)+im[...,:3]*a+.5).astype(np.uint8)
    def text(s,k,T): # cue 底部字幕；hud 左上天数牌
        if (k,T) not in s.tx:
            o=Image.new('RGBA',(3840,2160),(0,0,0,0)); p=ImageDraw.Draw(o)
            if k=='cue': F=ImageFont.truetype(FN+'NotoSansCJK-Black.ttc',120,index=2); T2=T.rstrip('。'); w=p.textlength(T2,font=F); assert w<2760,'字幕太长：'+T; X=1920-w/2; Y=1922; p.rounded_rectangle([X-36,Y-12,X+w+36,Y+152],26,fill=(24,28,28,150)); p.text((X,Y-22),T2,font=F,fill='white',stroke_width=7,stroke_fill=(20,20,20,255))
            elif '|' in T: # 两行牌：上行天数好感，下行 修为|本事（本事可不写）
                A,B,*C=T.split('|'); F=ImageFont.truetype(FN+'NotoSerifCJK-Black.ttc',72,index=2); F2=ImageFont.truetype(FN+'NotoSerifCJK-Black.ttc',60,index=2); X,Y=76,64; w1=p.textlength(A,font=F); wb=p.textlength(B,font=F2); C=C[0] if C else ''; w2=wb+(76+p.textlength(C,font=F2) if C else 0); w=max(w1,w2)
                p.rounded_rectangle([X,Y,X+w+104,Y+222],12,fill=(34,44,44,185)); p.rectangle([X+10,Y+10,X+w+94,Y+212],outline=(226,201,148,190),width=3); p.rectangle([X+28,Y+32,X+40,Y+92],fill=(190,66,46,255)); p.text((X+62,Y+6),A,font=F,fill=(250,242,222,255)); p.line([X+28,Y+116,X+w+76,Y+116],fill=(226,201,148,110),width=2)
                p.rectangle([X+28,Y+136,X+40,Y+192],fill=(86,164,150,255)); p.text((X+62,Y+114),B,font=F2,fill=(184,230,214,255))
                if C: p.ellipse([X+62+wb+32,Y+158,X+62+wb+44,Y+170],fill=(226,201,148,220)); p.text((X+62+wb+76,Y+114),C,font=F2,fill=(250,242,222,255))
            else: F=ImageFont.truetype(FN+'NotoSerifCJK-Black.ttc',72,index=2); w=p.textlength(T,font=F); X,Y=76,64; p.rounded_rectangle([X,Y,X+w+104,Y+124],12,fill=(34,44,44,185)); p.rectangle([X+10,Y+10,X+w+94,Y+114],outline=(226,201,148,190),width=3); p.rectangle([X+28,Y+32,X+40,Y+92],fill=(190,66,46,255)); p.text((X+62,Y+6),T,font=F,fill=(250,242,222,255))
            a=np.array(o.resize((1920,1080),Image.LANCZOS)).astype(np.float32); al=a[...,3:]; im=np.dstack([a[...,2::-1]*al/255,al]).round().astype(np.uint8); ys=np.where(al[...,0].any(1))[0]; xs=np.where(al[...,0].any(0))[0]; s.tx[k,T]=(im[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],int(xs[0]),int(ys[0]))
        return s.tx[k,T]
def film(fn,frames,n,fps=25,step=1): # frames(i)→画面；step=5 先出每秒 5 帧的草片看节奏
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {fps/step:g} -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -movflags +faststart {fn}'.split(),stdin=subprocess.PIPE)
    for i in range(0,n,step): p.stdin.write(frames(i).tobytes())
    p.stdin.close(); assert p.wait()==0
