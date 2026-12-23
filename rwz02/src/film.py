# -*- coding: utf-8 -*-
"""人物志·向之礼 整集镜头表。python3 film.py n | at 文件 秒… | grid 文件 起 止 隔 | one 文件 秒 | seg 起帧 止帧 前缀"""
from setsyr import *
import lib6,kit,world,xzl,soft,real
from scipy.interpolate import PchipInterpolator
_p6=lib6.prep
def prepx(S): _p6(S); tian7(S); S['cush']=(bake('cush',120,52,cushion,2),.95,.41)
lib6.prep=prepx; lib6.SETS6=SETSX
def figim(who,h,**o): # 小人单独一张图
    q=dict(armR=-.25,armL=.12);q.update(o);a,b=q.pop('armR'),q.pop('armL');p=dict(people.LOOK.get(who,{}),**q);p['rig']=dict(fA=(-13,0),fB=(13,0),hx=0,hy=0,lean=0,tilt=0,hem=2,sR=a+.15,eR=-.3,sL=b+.1,eL=-.3,iR=a,iL=b,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in(-20,-15)),eo=1,brow=0)
    t=soft.image(who,p,12.,0,1.,0,((.5,.6,.6),(.66,.66,.64),(.28,.30,.32),(.2,.2,.2)),2.4);k=h/300/2.4*1.0;return cv2.resize(t,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def dark(c,a,x=0.,z=5.6): a>.01 and c.post(lambda V:_dk(V,a))
_DV=[None]
def _dk(V,a):
    if _DV[0] is None: yy,xx=np.mgrid[0:270,0:480].astype(np.float32); _DV[0]=cv2.resize(np.clip(((xx-240)/290)**2+((yy-150)/170)**2,0,1),(1920,1080))
    V.out[:]=(V.out*(1-a*(.35+.65*_DV[0]))[...,None]).astype(np.uint8)
def flash(c,a,col=(225,245,255)): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0)))
def jolt(c,t0,amp,k=8.):
    s=c.T-t0; 0<=s<.6 and c.post(lambda V:shake(V,amp*math.exp(-s*k),c.T))
def shake(V,a,t): n=int(t*25); V.out[:]=cv2.warpAffine(V.out,np.float32([[1,0,a*math.sin(n*2.4)],[0,1,a*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)
class KP: # 飞行路线：绝对时间的关键点
    def __init__(s,*k): s.t=[a[0] for a in k]; s.f=PchipInterpolator(s.t,np.array([a[1:] for a in k],float),axis=0)
    def __call__(s,t): return s.f(min(s.t[-1],max(s.t[0],t)))
def gtrail(F,J,f,t,n=18,dt=.014,w=.15,a=.85): P=[J(*f(t-j*dt)[:3])[0] for j in range(n,-1,-1)]; k=J(*f(t)[:3])[1]; F.rib(P,k*w,(84,150,40),.72*a,False,ta=.95,tb=.05); F.rib(P,k*w*.42,(190,245,205),.95*a,False,ta=.95,tb=.05)
def ball(F,J,f,t,r=.16): # 火弹
    P=[J(*f(t-j*.016)[:3])[0] for j in range(18,-1,-1)]; p,k=J(*f(t)[:3]); F.rib(P,k*r*1.9,(40,110,235),.85,False,ta=.95,tb=.05); F.rib(P,k*r*1.1,(60,190,255),.95,False,ta=.95,tb=.05); F.rib(P,k*r*.45,(200,245,255),1.,False,ta=.95,tb=.05); F.dot(*p,k*r*(1+.1*math.sin(t*40)),(60,170,250),.95,False); F.dot(*p,k*r*.62,(190,240,255),.95,False); F.glow(*p,k*r*4.2,GOLD,.75)
def flames(F,J,x,y,z,t,s=1.,n=9,a=1.):
    for i in range(n): u=(t*1.5+i*.37)%1; b=(i*.73%1-.5)*.30*s; p,k=J(x+b*(1-u*.4),y+.55*s*u,z); F.rib([p+np.array([k*.03*s*math.sin(j*.9+t*9+i),k*.07*s*(4-j)]) for j in range(9)],k*.10*s*(1-u),(40,120,240) if i%2 else (80,200,255),a*(1-u)**.6,False,ta=.5,tb=.6)
NF=lambda P,O,ink,G,E:None
G_=GOLD; RED=(40,30,215); BLUE=(255,210,120); CY=(210,245,150)
def OLD(c,x,z,who='xzl',**o): # 老头：默认笑眯眯，说话时胡子跟着动
    o=dict(dict(eyes='happy',mouth='none',armL=.12),**o)
    if o.get('rear'): o['faceExtra']=NF
    c.M(who,x,z,**o)
def HANQ(c,x,z,**o): c.M('hanq',x,z,**dict(dict(eyes='open',mouth='flat',armR=-.2,armL=.12),**o))
_t={}
def tex(k,f):
    if k not in _t: _t[k]=world.reg(k,f())
    return _t[k]
def GHO(c,x,z,s=6.4,a=1.,y=-.95,hal=True): # 他真正的样子：金身和光轮
    if a<=.01: return
    hal and c.w.bill(tex('halo',xzl.halo),x,z+.1,s*.67,s*.67,c.cam,y=y+s*.165,fl=36,L=(1,0),out=c.out,op=a,key=-.1); c.w.bill(tex('ghost',xzl.ghost),x,z,s,s*340/420,c.cam,y=y,fl=36,L=(1.04,0),out=c.out,op=a,key=-.2)
def POR(c,z=9.35,y=-.35,s=4.5,a=1.,x=0.): # 旋着的青光通道
    if a>.01 and s>.05: c.w.bill(tex('portal',portal),x,z,s,s,c.cam,y=y+(4.5-s)/2,fl=36,L=(1,0),out=c.out,op=a,key=-.2,rot=-c.t*.9,piv=(0,s/2))
def _ftex(k,n=20): # 一簇会动的火，画成牌子，人能挡在它前面
    t=k/12.5;W_,H_=300,420;im=np.zeros((H_,W_,3),np.float32);a=np.zeros((H_,W_),np.float32)
    for lay,(col,sz) in enumerate((((30,95,235),1.),((60,165,255),.74),((150,232,255),.46))):
        m=np.zeros((H_,W_),np.uint8)
        for i in range(n):
            T_=n/12.5*1.6;u=((t/1.6+i*.6180339)%1);b=(i*.7548%1-.5)*2;x=W_/2+b*78*sz*(1-u*.75);y=H_-30-(40+250*sz*(1-abs(b)*.45))*u;r=(1-u)**.8*46*sz*(1-abs(b)*.35)+3;w=.30*math.sin(6.2832*(t/1.6*2+i*.37))
            P=[(x+r*math.sin(q)*(1-.0*math.cos(q))+w*r*max(0,-math.cos(q)+.2),y-r*(1.9*math.cos(q) if math.cos(q)>0 else math.cos(q))) for q in np.linspace(0,6.2832,26)];cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4)
        q=cv2.GaussianBlur(m,(0,0),(9,6,5)[lay]).astype(np.float32)/255;q=q[...,None];im=im*(1-q)+np.array(col,np.float32)*q;a=np.maximum(a,q[...,0]*(.88 if lay==0 else 1))
    return np.dstack([im,a*255]).clip(0,255).astype(np.uint8)
def fire(c,x,y,z,s=1.,a=1.,n=11):
    k=int((c.T+x)*25)//2%20
    if a>.02: c.w.bill(tex('fire%d'%k,lambda:_ftex(k)),x,z,.62*s,.87*s,c.cam,y=y-.06*s,fl=36,out=c.out,L=(1.,0),op=min(.97,a),key=-.05); c.F(lambda F,J:F.glow(*J(x,y+.3*s,z)[0],J(x,y,z)[1]*.7*s,G_,.28*a))
def BF(c,k=1.): fire(c,-2.55,.10,6.42,1.25); c.F(lambda F,J:[F.dot(*J(-2.55+.25*math.sin(i*2.3+c.t),.7+1.5*((c.t*.5+i*.19)%1),6.4)[0],J(0,1,6.4)[1]*.016,AMB,.9*(1-((c.t*.5+i*.19)%1)),False) for i in range(7)])
_cd={}
def card(c,fn,a,x,y,w=700,r=0.,gray=0.): # 回想：一张旧照片似的小画面
    if a<=.01 or not os.path.exists(fn): return
    k=(fn,w,r,gray)
    if k not in _cd:
        im=cv2.imread(fn); h=int(w*im.shape[0]/im.shape[1]); im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); g=im.mean(2,keepdims=True)*np.array([.86,.98,1.08],np.float32); m=.35+.4*gray; im=np.clip(im*(1-m)+g*m,0,255); b=16; q=np.zeros((h+2*b+60,w+2*b+60,4),np.float32); q[36:36+h+2*b,36:36+w+2*b]=(20,18,16,120); q[...,:]=cv2.GaussianBlur(q,(0,0),9); q[22:22+h+2*b,22:22+w+2*b]=(214,236,246,255); q[22+b:22+b+h,22+b:22+b+w,:3]=im; H_,W_=q.shape[:2]; M=cv2.getRotationMatrix2D((W_/2,H_/2),r,1.); q[...,:3]*=q[...,3:]/255; _cd[k]=cv2.warpAffine(q,M,(W_,H_),flags=cv2.INTER_LINEAR).astype(np.uint8)
    im=_cd[k]; c.post(lambda V:ov(V,im,x,y+30*(1-a),a))
def bolt(F,J,x,z,t,a=1.,n=5,h=1.6,col=BLUE): # 身上乱窜的电
    s=np.random.RandomState(int(t*14)); k=J(x,1,z)[1]
    for i in range(n): y0=s.uniform(.1,h); P=[J(x+s.uniform(-.42,.42),y0+s.uniform(-.3,.3),z-.1)[0] for _ in range(5)]; F.rib(P,k*.035,col,a,False,ta=.3,tb=.3); F.rib(P,k*.014,(255,255,250),a,False,ta=.3,tb=.3)
def fu(ch='#c4332a'): return hold_fu
def hold_fu(P,O,ink,G,E): P('M-9 38L13 36L16 70L-7 72Z','#d9e0b0',ink,1.6); P('M2 43q8 6 0 12q-7 6 4 11',None,'#5a2a8a',2.4)
def shake_(c,b,f0,f1,a=.10,w=11): return a*math.sin(c.t*w)*has(c,b,f0,f1)
for k_,b_ in (('han','#7a4a22'),('dizi','#7a4a22'),('meng','#a03c28'),('jie','#2f8a7c'),('shou','#2f5f8a')): people.CAST[k_].update(cloth='#d29a32',light='#e6b855',belt=b_,tie=b_)
# ================= 一 · 找一条路 =================
AW=T(0,.32)
@tk(0,0,0,.32,'TJ',TJL,[(0,0,R_(3.4,6.2,9.5,.1,8.3,21.8,1500),12),(0,.32,R_(3.0,6.8,10.6,.1,8.9,22.4,1500),11)],every=.16)
def _(c): # 开场：老头沿着断了的天阶往上冲，一脚踏空
    u=c.t; J1=.62
    if u<J1: k=15.2+5.0*u/J1; OLD(c,.0,9.7+.6*k,'xzlg',y=.36*k+.52,rear=True,walk=True,run=1,armR=-1.0,armL=.8)
    else:
        v=u-J1; x=.0+.5*v; y=7.9+4.2*v-6.2*v*v; z=21.9+2.6*min(v,.55); OLD(c,x,z,'xzlg',y=y,rear=v<.42,walk=v>.42,eyes='wide',armR=-2.4 if v>.3 else -1.6,armL=-2.2,rot=.0,snap=1)
@tk(0,.32,1,1,'TJ',TJL,[(0,.32,R_(1.9,1.35,-1.4,.5,3.0,10,1120),8),(0,.75,R_(1.8,1.35,-1.0,.5,2.7,10,1120),7.6),(1,.10,R_(1.5,1.35,1.0,.75,1.8,8,1420),5.6),(1,1,R_(1.4,1.3,1.4,.75,1.95,8,1420),5.2)])
def _(c):
    s=c.T-AW; L_=.36; f=c.T; up=T(0,.70); X,Z=1.15,6.6
    if s<L_: OLD(c,X,Z,'xzlg',y=9*(1-(s/L_)**2)+.02,eyes='wide',armR=-2.4,armL=-2.2,rot=.9,snap=1)
    elif f<T(0,.58): OLD(c,X,Z,'xzlg',rot=1.35,y=.10,eyes='closed',snap=1,contact=0)
    elif f<up: OLD(c,X,Z,'xzlg',sit=True,eyes='open',armR=-1.5+.2*math.sin(f*14),tilt=.1)
    elif f<T(1,.03): OLD(c,X,Z,'xzlg',rear=True,armR=.3,armL=.3,tilt=-.12)
    else: OLD(c,X,Z,'xzlg',eyes='closed' if f<T(1,.45) else 'open',armR=-.8 if f<T(1,.42) else .3,armL=.3,look=(0,0) if f<T(1,.6) else (-4,-6),tilt=-.1*(f>T(1,.6)))
    GHO(c,.7,9.0,6.6,.92*c.on(1,.04,.6)*(1-c.on(1,.50,.35)),y=.35)
    c.F(lambda F,J:(0<=s-L_<.8 and [puff(F,J,X,Z-.2,(s-L_)/.8,d,12,1.7,3+i) for i,d in enumerate((-1,1))],[F.dot(*J(-.6+.5*i,max(0.,10.5+.6*i-5*max(0,f-T(1,.74)-.12*i)**2),24)[0],J(0,1,24)[1]*(.22-.03*i),(120,150,165),1.,False) for i in range(4) if f>T(1,.74) and 10.5+.6*i-5*max(0,f-T(1,.74)-.12*i)**2>.1]))
    jolt(c,AW+L_,12)
@tk(2,0,2,1,'TJ',TJL,[(2,0,R_(.6,1.5,-.8,.1,1.6,8,1370),6.8),(2,1,R_(.5,1.5,-.4,.1,1.6,8,1370),6.4)])
def _(c): # 哪儿有动静往哪儿钻
    f=c.T; a,b,d=T(2,.36),T(2,.62),T(2,.90); x,z,_,w,dr=way(c,(2,.44,1.0,6.4),(2,.60,-2.9,7.0),(2,.70,-2.9,7.0),(2,.99,3.9,6.8)); OLD(c,x,z,'xzlg',walk=w,run=1,flip=T(2,.38)<f<T(2,.67),eyes='closed' if f<T(2,.18) else 'open' if f<a else 'wide',tilt=.12*math.sin(f*10)*has(c,2,.14,.33),armR=-.3 if not w else -.9,armL=.2)
    c.F(lambda F,J:[0<f-t0<.7 and (F.glow(*J(xx,yy,14)[0],J(0,1,14)[1]*2.4,col,1-(f-t0)/.7),burst(F,J,xx,yy,13.5,(f-t0)/.7,1,1.3,4,col)) for t0,xx,yy,col in ((a,-6.2,3.0,CY),(b,5.4,3.3,G_))])
@tk(3,0,3,1,'CKD',CKD,[(3,0,R_(.7,1.65,-1.6,.1,1.85,8,1450),7),(3,1,R_(.5,1.6,-.9,.1,1.8,8,1450),6.6)],fade=.4)
def _(c): # 他也想进，被弹出来
    f=c.T; h=T(3,.40); POR(c); [c.M(n,x*(1-.85*u),4.6+4.6*u,rear=True,walk=True,faceExtra=NF,armR=-.2,L=(1.05,0)) for i,(n,x) in enumerate((('dizi',-1.6),('jie',-2.4),('shou',-1.9))) for u in [(f-T(3,.02)-1.75*i)/3.2] if 0<u<.97]
    if f<h: x,z,_,w,d=way(c,(3,-.02,2.6,5.0),(3,.40,.75,8.75)); OLD(c,x,z,'xzlg',rear=True,walk=w,armR=-.3)
    else:
        u=min(1,(f-h)/.55); X=.75+1.35*u; Z=8.7-3.0*u; Y=1.5*math.sin(math.pi*u)
        if u<1: OLD(c,X,Z,'xzlg',y=Y,rot=5.2*u,eyes='wide',armR=-2.2,armL=-2.,snap=1,contact=0)
        else: OLD(c,X,Z,'xzlg',sit=True,flip=True,eyes='wide' if f<T(3,.62) else 'half',brow=.6,armR=-.4 if f<T(3,.66) else -1.5+.15*math.sin(f*5),eR=-1.2,look=(3,-1),L=(1.05,0))
    c.F(lambda F,J:0<=f-h<.7 and (ring(F,J,.6,8.6,(f-h)/.7,2.6,CY),burst(F,J,.6,1.1,8.6,(f-h)/.6,1,1.9,7,CY),0<f-h-.5<.2 and puff(F,J,2.1,5.6,.4,1,9,1.2))); flash(c,.35*math.exp(-(f-h)*9) if f>=h else 0,(200,245,215)); jolt(c,h,10)
@tk(4,0,4,1,'GK',DAY,[(4,0,R_(1.5,1.55,1.0,-.1,2.0,9,1360),5.4),(4,.6,R_(1.3,1.55,1.3,-.1,1.95,9,1360),5),(4,1,R_(1.2,1.6,1.3,-.1,2.05,9,1360),6)],fade=.4)
def _(c): # 把金身往身体里一收，换黄衣裳
    f=c.T; s=T(4,.50); k=c.on(4,.26,T(4,.48)-T(4,.26)); GHO(c,-.35,6.6-.8*k,5.6*(1-.86*k),1. if f<s else 0.,y=-.7+1.2*k)
    x,z,_,w,d=way(c,(4,.66,-.3,5.4),(4,1.02,.05,9.6))
    if f<s: OLD(c,-.3,5.4,'xzlg',eyes='happy' if f<T(4,.24) else 'strain',armR=-.3-1.*k,armL=-.2-1.*k,hy=10*k,snap=0)
    elif f<T(4,.66): OLD(c,-.3,5.4,eyes='open' if f<T(4,.56) else 'happy',armR=-1.0,armL=-.9,look=(0,6),tilt=.08)
    else: OLD(c,x,z,rear=True,walk=w,armR=.25,armL=.25)
    c.M('jie',-2.6,7.4,eyes='open',mouth='o' if f>s else 'flat',armR=-.3); c.F(lambda F,J:(0<=f-s<.8 and ([puff(F,J,-.3,5.2,(f-s)/.8,d_,14,2.1,9+i) for i,d_ in enumerate((-1,1,-.3,.4))],burst(F,J,-.3,1.,5.1,(f-s)/.6,1,1.4,5,G_)),.05<k<1 and f<s and [F.dot(*J(-.3+1.7*(1-u)*math.cos(i*2.4),1.0+1.5*(1-u)*math.sin(i*2.4),5.2)[0],J(0,1,5)[1]*.03,(150,225,255),u,False) for i in range(16) for u in [(f*1.4+i*.17)%1]]))
# ================= 二 · 禁地前夜 =================
def camp(c,look=0,sk=()): # 山上别的人，各忙各的
    N=(1.06,0); BF(c); t=c.t; c.M('dizi',-4.0,6.3,sit=True,eyes='closed' if math.sin(t*.9)<.3 else 'open',mouth='frown',armR=-1.2,eR=-1.5,armL=-.9,eL=-1.5,tilt=.07*math.sin(t*2),L=N); c.M('meng',-1.55,7.2,flip=True,sit=True,eyes='open',look=(0,4),mouth='flat',armR=-.9-.16*math.sin(t*4),handR=wipe,L=N); x=-4.6+.8*math.sin(t*.7); c.M('jie',x,9.3,walk=abs(math.cos(t*.7))>.25,flip=math.cos(t*.7)<0,eyes='open',mouth='frown',armR=-.2,L=N); c.M('shou',-3.1,9.7,flip=True,eyes='half',mouth='flat',armR=-1.2-.1*math.sin(t*3),eR=-1.6,L=N)
def HS_(c,**o): c.M('han',2.45,5.5,**dict(dict(flip=True,sit=True,eyes='half',mouth='flat',armR=-.5,armL=.3,L=(1.06,0)),**o))
def HUA(c,x=-.35,z=6.2,**o): c.M('huang',x,z,**dict(dict(eyes='open',mouth='smile',armR=-.2,L=(1.06,0)),**o))
@tk(5,0,6,1,'HSH',HSN,[(5,0,R_(-1.5,1.7,-.7,-2.0,1.65,6,1200),6),(5,.7,R_(-1.2,1.7,-.6,-1.4,1.65,6,1220),6),(6,.35,R_(.9,1.6,1.4,1.6,1.25,6,1300),4.4),(6,1,R_(1.2,1.5,2.0,1.9,1.15,6,1320),3.9)],fade=.4)
def _(c):
    f=c.T; camp(c); x,z,_,w,d=way(c,(5,-.02,-5.6,5.6),(5,.30,-3.6,5.3),(5,.44,-3.6,5.3),(5,.60,-1.75,5.6),(5,.80,-1.75,5.6),(6,.9,.75,5.4)); a=has(c,5,.30,.44) or has(c,5,.60,.80); OLD(c,x,z,walk=w,flip=has(c,5,.30,.44),armR=.35 if not a else -1.2,armL=.35,lean=.12*a,L=(1.06,0)); HS_(c,sit=True,eyes='closed' if f<T(6,.35) else 'half',look=(0,0)); xx,zz,_,ww,_=way(c,(5,.62,-6.2,6.0),(6,.9,-.45,6.2)); f>T(5,.62) and HUA(c,xx,zz,walk=ww)
@tk(7,0,7,1,'HSH',HSN,[(7,0,R_(1.0,1.55,.8,1.3,1.35,6,1330),4.8),(7,1,R_(1.1,1.5,1.4,1.4,1.3,6,1340),4.2)])
def _(c):
    f=c.T; camp(c); k=has(c,7,.66,.98); OLD(c,.95,5.3,mouth='talk' if has(c,7,.18,.97) else 'none',eyes='happy' if not has(c,7,.36,.60) else 'wide',armR=-1.25+.22*math.sin(c.t*4)-.5*has(c,7,.36,.60) if not k else 1.1,eR=-.4 if not k else -2.0,tilt=.08,lean=.12+.05*math.sin(c.t*2),L=(1.06,0)); HS_(c,eyes='half' if f>T(7,.10) else 'closed',brow=.6,look=(4,-1)); HUA(c,mouth='grin' if k else 'smile',tilt=.10*math.sin(c.t*6)*has(c,7,.2,.6))
@tk(8,0,8,1,'HSH',HSN,[(8,0,R_(.9,1.15,-1.2,.3,2.4,8,1050),6.5),(8,1,R_(.7,1.05,-1.9,.3,2.6,8,1050),7)])
def _(c): # 他身后坐着的那个，比山还大
    f=c.T; camp(c); GHO(c,1.0,12.5,14.,c.on(8,.02,.9),y=-1.6); OLD(c,.95,5.3,eyes='happy',armR=1.0,eR=-2.0,L=(1.06,0)); HS_(c,look=(4,-1)); HUA(c)
    c.F(lambda F,J:[F.dot(*J(1+5*math.cos(i*2.4+f*.15),.5+5*((f*.12+i*.13)%1),11)[0],J(0,1,11)[1]*.035,(150,225,255),.8*c.on(8,.1,.6)*(1-((f*.12+i*.13)%1)),False) for i in range(24)])
@tk(9,0,9,1,'HSH',HSN,[(9,0,R_(.6,1.45,1.6,1.7,1.25,6,1350),4),(9,.6,R_(.7,1.4,2.2,2.0,1.12,6,1360),3.6),(9,1,R_(.4,1.5,1.5,1.5,1.25,6,1340),4.2)])
def _(c):
    f=c.T; camp(c); HS_(c,eyes='open' if f<T(9,.18) else 'half' if f<T(9,.62) else 'closed',look=(5,-2) if f<T(9,.62) else (0,0),brow=.7 if f<T(9,.6) else 0,mouth='talk' if has(c,9,.72,.98) else 'flat',tilt=shake_(c,9,.62,.98,.08,8)); OLD(c,.95,5.3,eyes='happy' if f<T(9,.80) else 'wide',armR=-1.3+.2*math.sin(c.t*5) if f<T(9,.80) else -.3,lean=.14,L=(1.06,0)); HUA(c,mouth='smile' if f<T(9,.8) else 'o')
@tk(10,0,10,1,'HSH',HSN,[(10,0,R_(1.3,1.6,.2,.8,1.6,7,1200),5.4),(10,1,R_(1.6,1.6,-.6,.4,1.75,7,1180),6)])
def _(c): # 走远了，那个影子也跟着走
    f=c.T; camp(c); x,z,_,w,d=way(c,(10,.05,.95,5.3),(10,.85,-3.4,5.4)); GHO(c,x*1.3,10.5,6.5,.85*c.on(10,.15,.5),y=.2); OLD(c,x,z,walk=w,flip=f>T(10,.05),armR=.35,armL=.35,L=(1.06,0)); X,Z,_,W_,_=way(c,(10,.22,-.35,6.2),(10,.98,-2.6,6.1)); HUA(c,X,Z,walk=W_,flip=f>T(10,.2)); HS_(c,eyes='closed',look=(0,0))
# ================= 三 · 出来了 =================
@tk(11,0,12,1,'CKD',CKD,[(11,0,R_(.6,1.55,-.9,.0,1.75,8,1330),7),(11,.5,R_(.6,1.5,-.2,.0,1.6,8,1360),6),(12,0,R_(.5,1.45,1.1,.1,1.3,7,1390),4.8),(12,1,R_(.5,1.5,.5,.1,1.5,7,1370),5.4)],fade=.4)
def _(c):
    f=c.T; r0=T(11,.30); br_=T(11,.62); q=max(0,f-br_); POR(c,s=4.5*(1-.35*c.on(11,.0,2.))*max(0,1-q*2.6)+.14*math.sin(f*30)*(q<=0)); L=(1.06,0)
    c.M('han',-2.35,6.4,eyes='wide' if T(11,.3)<f<T(12) or f>T(12,.72) else 'open',mouth='flat' if f<T(12,.72) else 'o',look=(4,2),armR=-.25,L=L); c.M('dizi',-3.75,7.0,eyes='wide' if f>r0 else 'open',mouth='o' if f>r0 else 'flat',armR=-.7,L=L); c.M('jie',2.75,6.6,flip=True,eyes='wide' if f>r0 else 'open',mouth='o' if f>r0 else 'flat',armR=-1.4 if f>r0 else -.3,L=L); c.M('shou',4.25,7.2,flip=True,eyes='open',L=L)
    u=(f-r0)/.75; X,Z=.15,6.0; gone=T(12,.76)
    if 0<=u<1: OLD(c,X*u,9.2-3.2*u,rot=-9.8*u,y=.25+.9*abs(math.sin(math.pi*(u*1.5+.15)))*(1-u),eyes='strain',armR=-2.2,armL=-1.8,snap=1,contact=0,L=L)
    elif u>=1 and f<T(11,.60): OLD(c,X,Z,rot=-1.35,y=.10,eyes='closed',snap=1,contact=0,L=L)
    elif u>=1 and f<T(12,.10): OLD(c,X,Z,sit=True,rear=T(11,.66)<f<T(11,.88),eyes='wide' if f<T(11,.9) else 'half',brow=.8,armR=-.3,look=(0,5) if f>T(11,.9) else (0,0),L=L)
    elif u>=1 and f<gone: OLD(c,X,Z,eyes='half' if f<T(12,.5) else 'open',brow=.5,armR=-.9+.5*math.sin(f*16)*has(c,12,.28,.58),armL=-.6-.4*math.sin(f*16)*has(c,12,.28,.58),lean=.14*has(c,12,.28,.58),flip=f>T(12,.62),L=L)
    c.F(lambda F,J:(0<f-r0-.7<.9 and [puff(F,J,X,Z-.2,(f-r0-.7)/.9,d,12,1.8,5+i) for i,d in enumerate((-1,1))],0<=f-br_<.8 and burst(F,J,0,1.9,9.2,(f-br_)/.8,1,3.2,8,CY),T(12,.28)<f<T(12,.62) and [puff(F,J,X,Z-.2,((f*1.7+i*.5)%1),d,5,.7,int(f*3)+i) for i,d in enumerate((-1,1))],0<=f-gone<.9 and [puff(F,J,X,Z-.1,(f-gone)/.9,d,14,2.,15+i) for i,d in enumerate((-1,1,-.4,.4))])); flash(c,.4*math.exp(-(f-br_)*8) if f>=br_ else 0,(200,245,215)); jolt(c,r0+.75,9); jolt(c,br_,7)
TJN=dict(NIGHT,amb=(.92,.80,.70),sun=(.52,.44,.34),sky=sky('#22365c','#7f93b4','#cfdcea',.3,.7),fog=('#7088a6',16,130,.66))
@tk(13,0,13,1,'TJ',TJN,[(13,0,R_(-.6,1.5,-2.0,.1,3.1,11,1080),9),(13,1,R_(-.8,1.55,-2.6,.1,3.3,11,1080),9.6)],fade=.35)
def _(c): x,z,_,w,d=way(c,(13,-.1,-2.6,6.4),(13,1.1,1.2,7.0)); OLD(c,x,z,'xzl3',walk=w,eyes='open',look=(3,-3),armR=.3); c.F(lambda F,J:[F.dot(*J(-6+12*((i*.618+c.t*.05)%1),6*(1-((c.t*.16+i*.37)%1)),8)[0],J(0,1,8)[1]*.045,(70,130,205),.9,False) for i in range(22)])
# ================= 四 · 藏经阁 =================
def CUSH(c,x=.55,z=5.0): pass
def LAO(c,**o): OLD(c,.55,4.95,'xzl2',**dict(dict(sit=True,flip=True,dy=.10,L=(1.06,0),armR=-.95,armL=.3,handR=yujian),**o))
@tk(14,0,16,1,'CJG',CJL,[(14,0,R_(-.9,1.75,-1.6,-.1,1.6,6,1180),6),(14,.75,R_(-.6,1.55,-.5,-.15,1.42,5.6,1330),5.2),(15,.3,R_(-.5,1.45,.7,-.3,1.25,5,1370),4.1),(16,.45,R_(-.55,1.45,.7,-.3,1.25,5,1370),4.1),(16,1,R_(-.3,1.45,1.0,-.1,1.2,5,1370),3.8)],fade=.4)
def _(c):
    f=c.T; CUSH(c); x,z,_,w,d=way(c,(14,.05,-3.3,3.2),(14,.78,-1.35,4.7)); up=f>T(15,.10); LAO(c,eyes='half' if not up else 'wide' if f<T(16,.42) else 'happy' if f>T(16,.62) else 'closed',brow=.6 if up else 0,look=(0,4) if not up else (0,0),mouth='talk' if has(c,16,.50,.97) else 'none',tilt=shake_(c,16,.50,.9,.09,9),armR=-.95 if f<T(16,.48) else -1.4,handR=yujian)
    HANQ(c,x,z,walk=w,eyes='open' if f<T(15,.45) else 'wide',mouth='flat' if f<T(15,.45) else 'talk' if has(c,16,.12,.42) else 'o' if f<T(16,.6) else 'flat',brow=.5*(f>T(15,.4)),armR=-.2 if f<T(16,.1) else -1.35,look=(2,0),lean=.10*has(c,16,.08,.45),L=(1.06,0))
@tk(17,0,17,1,'CJY',CJN,[(17,0,R_(-.5,1.45,.6,-.3,1.3,5,1380),4.2),(17,.45,R_(-.4,1.4,.4,-.25,1.35,5,1380),4.3),(17,1,R_(-.3,1.35,-.35,-.2,1.6,5,1360),5)])
def _(c): # 神识一探：往下没底
    f=c.T; a=c.on(17,.46,.7); GHO(c,-.05,7.1,6.4*(.7+.3*a),a,y=-.95+.8*(1-a)); CUSH(c,1.0,4.55); OLD(c,1.0,4.5,'xzl2',sit=True,flip=True,dy=.10,armR=-.6,armL=.4,handR=yujian,L=(1.1,0)); HANQ(c,-1.55,4.45,eyes='closed' if f<T(17,.24) else 'open' if a<.1 else 'wide',brow=1 if a>.1 else 0,sweat=a>.3,armR=-1.4 if f<T(17,.48) else -.3,armL=.5*a,lean=-.09*a,look=(1,-3) if a>.2 else (0,0),L=(1.1,0))
    c.F(lambda F,J:[f<T(17,.5) and F.rib([J(-1.2+2.0*v*min(1,max(0,(f-T(17,.05))/.5)),1.25+.05*math.sin(v*9+f*9+i),4.4)[0] for v in np.linspace(0,1,14)],J(0,1,4.4)[1]*.03,CY,.8,False,ta=.4,tb=.4) for i in range(3)]); jolt(c,T(17,.47),7)
@tk(18,0,18,1,'CJG',CJL,[(18,0,R_(-1.0,1.5,1.4,-1.0,1.35,5,1390),3.4),(18,1,R_(-1.0,1.48,1.9,-1.0,1.34,5,1400),2.9)])
def _(c):
    f=c.T; CUSH(c); LAO(c,eyes='half',look=(0,4)); HANQ(c,-1.55,4.7,eyes='wide' if f<T(18,.3) else 'half' if f<T(18,.55) else 'wide',sweat=1,mouth='flat' if f<T(18,.7) else 'o',armR=-1.45,eR=-1.7,look=(2,-6) if f<T(18,.7) else (3,0),L=(1.06,0)); card(c,'m_hs.jpg',c.on(18,.28,.35)*(1-c.on(18,.94,.2)),1120,60,680,-3)
# ================= 五 · 还剩几条缝 =================
@tk(19,0,20,1,'TJ',TJL,[(19,0,R_(-1.4,1.4,-.4,-.1,2.55,10,1300),7),(19,1,R_(-1.2,1.4,.3,-.1,2.5,10,1300),6.4),(20,1,R_(-1.1,1.4,.6,-.1,2.45,10,1300),6.1)],fade=.4)
def _(c):
    f=c.T; g=c.on(19,.42,.8); OLD(c,-.75,6.5,'xzlg',eyes='closed' if f<T(19,.14) else 'wide' if f<T(19,.7) else 'open' if f<T(20) else 'happy',armR=-2.1 if T(19,.4)<f<T(20) else -.4 if f<T(20,.4) else -1.5,eR=-.1,look=(3,-7) if f<T(20) else (4,-2),flip=False,hy=-6*abs(math.sin(f*7))*has(c,19,.18,.36))
    def S_(F,J):
        for i,(x,y,z,h,r) in enumerate(((-4.6,7.0,20,4.4,.22),(2.6,10.4,24,5.6,-.16),(8.2,7.6,22,4.2,.30))):
            u=ease(g*2-.4*i); fl=.75+.25*math.sin(f*6+i*2)
            if u>0: P=[J(x+r*v*h+.10*math.sin(v*9+i),y+h*v*u,z)[0] for v in np.linspace(-.5,.5,18)]; k=J(x,y,z)[1]; F.glow(*J(x,y,z)[0],k*1.9,CY,.55*u*fl); F.rib(P,k*.42,(190,225,110),.95*u,False,ta=.5,tb=.5); F.rib(P,k*.17,(250,255,235),u,False,ta=.5,tb=.5)
    c.F(S_); a=c.on(20,.05,.3); a>0 and c.post(lambda V:(sheet(V,a,430,400,1390,90),ov(V,figim('hanq',330,eyes='open',mouth='flat',armR=-1.3,handR=yujian),1390+215-253,50+24*(1-a),a)))
def FENG(c,x,z,**o): c.M('feng',x,z,**dict(dict(eyes='angry',mouth='frown',armR=-.4,armL=.2,flip=True),**({**o,'faceExtra':NF} if o.get('rear') else o)))
@tk(21,0,22,1,'PK',PKN,[(21,0,R_(.6,1.7,-2.0,-.2,1.7,7,1280),7.5),(21,.95,R_(.3,1.6,-1.2,-.4,1.65,7,1320),6.8),(22,.3,R_(.1,1.55,-.2,-.1,1.55,7,1400),6),(22,1,R_(.0,1.5,.5,-.1,1.45,7,1420),5.4)],fade=.4)
def _(c): # 追、打、落在中间
    f=c.T; h=T(22,.17); x,z,_,w,d=way(c,(21,-.05,5.6,8.8),(21,.45,-1.2,7.2),(21,1.,-2.25,6.0)); X,Z,_,W_,_=way(c,(21,.10,6.6,8.6),(21,.95,1.9,6.2),(22,.12,1.75,6.0)); st=f<T(21,.98); HANQ(c,x,z,walk=w and st,run=1,flip=f<T(21,.90),eyes='strain' if st else 'angry' if f<h else 'wide',mouth='teeth' if f<h else 'o' if f<T(22,.5) else 'flat',armR=-.8 if st else -1.4 if f<T(22,.6) else -.3,sweat=1,lean=.12*st)
    FENG(c,X+.25*c.on(22,.18,.2),Z,walk=W_,run=1,eyes='angry' if f<h or f>T(22,.7) else 'wide',mouth='teeth' if f<h else 'o' if f<T(22,.5) else 'frown',armR=-1.5-.8*(math.sin(f*8)>0)*(f<h) if f<T(22,.5) else -.3)
    if f>h-.22: y=max(0,8*(h-f)/.22) if f<h else 0; OLD(c,0,6.05,'xzlg',y=y,snap=f<h+.05,armR=-1.35-.12*math.sin(f*5),armL=-1.35 if f>h+.2 else .2,eR=-.1,eL=-.1,eyes='happy',hy=10*(1-ease((f-h)/.4)) if f>h else 0,mouth='talk' if has(c,22,.60,.98) else 'none',tilt=.06*math.sin(f*3))
    def g(F,J):
        for i in range(5):
            t0=T(21,.22)+i*.52; u=(f-t0)/.42
            if 0<u<1.3 and t0+.42<h: a0,b0=way_pt(21,t0); P=lambda v:J(a0[0]+(b0[0]-a0[0])*v,1.0+.5*math.sin(math.pi*v)*.4,a0[1]+(b0[1]-a0[1])*v); u<1 and F.rib([P(max(0,u-.05*j))[0] for j in range(8,-1,-1)],P(u)[1]*.20,(110,215,120),.95,False,ta=.95,tb=.05); u>=1 and burst(F,J,b0[0]+.5,.4,b0[1]-.1,(u-1)/.3*.8,1,.8,i,CY)
        s=f-h; 0<=s<.8 and (ring(F,J,0,6,s/.8,3.4,G_,1.),ring(F,J,0,6,min(1,s/.6),2.,CREAM,.8),[puff(F,J,0,5.8,s/.8,d_,12,2.,20+i) for i,d_ in enumerate((-1,1))])
    c.F(g); jolt(c,h,12)
def way_pt(b,t): # 飞过去的风刃从哪到哪
    e=lambda q,p0,p1,a,b_:np.array(p0)+(np.array(p1)-np.array(p0))*min(1,max(0,(q-T(21,a))/(T(21,b_)-T(21,a)))); return e(t,(6.6,8.6),(1.9,6.2),.10,.95),e(t+.42,(5.6,8.8),(-1.7,6.6),-.05,.75)
@tk(23,0,25,1,'PK',PKN,[(23,0,R_(-.3,1.5,.6,-.6,1.42,7,1340),5.2),(23,1,R_(-.6,1.45,1.6,-.8,1.32,7,1370),4.4),(24,.5,R_(-.9,1.45,1.8,-1.0,1.3,7,1370),4.2),(25,.1,R_(-.6,1.5,1.2,-.6,1.4,7,1350),4.8),(25,1,R_(-.7,1.6,.0,-.1,1.6,7,1280),6)])
def _(c):
    f=c.T; hv=T(24,.24); no=has(c,24,.40,.98); x,z,_,w,d=way(c,(22,1.,0,6.05),(23,.25,-.55,5.9),(25,.42,-.55,5.9),(25,1.05,3.6,8.6)); bk=c.on(24,.5,.5); HANQ(c,-2.05-.30*bk,5.8,eyes='open' if f<T(23,.6) else 'half' if f<T(24) else 'open' if f<T(24,.4) else 'half',look=(3,0) if f<T(24,.4) else (0,5) if f<T(25) else (3,0),brow=.6*no,mouth='flat' if f<T(24,.42) else 'frown' if f<T(25,.2) else 'flat',armR=-.3 if f<T(24,.05) else -1.35 if f<T(24,.36) else -.25,eR=-.2,handR=yujian if T(24,.03)<f<hv else None,tilt=shake_(c,24,.55,.95,.09,8))
    away=f>T(25,.42); OLD(c,x,z,'xzlg',walk=w,flip=not away,rear=away and f>T(25,.55),eyes='happy' if not has(c,24,.5,.8) else 'half',mouth='talk' if has(c,23,.36,.98) or has(c,25,.20,.40) or False else 'none',armR=-1.3+.2*math.sin(c.t*4) if f<T(24) else -1.35 if f<T(24,.36) else -.7 if f<T(25) else -1.7+.3*math.sin(f*9)*has(c,25,.05,.42) if not away else .2,eR=-.3,handR=yujian if hv<=f<T(25) else None,lean=.10*(f<T(24)))
    X,Z,_,W_,_=way(c,(23,.0,1.95,6.1),(23,.5,2.5,7.0),(25,.5,2.5,7.0),(25,1.05,4.6,9.6)); FENG(c,X,Z,walk=W_,flip=f<T(25,.5),rear=f>T(25,.6),eyes='half',armR=-1.1,eR=-1.8,armL=-1.0,eL=-1.8)
    c.F(lambda F,J:abs(f-hv)<.35 and F.glow(*J(-1.35,1.0,5.7)[0],J(0,1,5.7)[1]*.5,CY,.7*(1-abs(f-hv)/.35)))
@tk(26,0,26,1,'HAI',SEA,[(26,0,R_(.8,1.6,-.4,.2,2.0,9,1220),6.6),(26,1,R_(.5,1.7,-1.2,.1,2.25,9,1200),7.6)],fade=.4)
def _(c): # 先报信，再进去
    f=c.T; th=T(26,.24); s=min(1,max(0,(f-T(26,.55))/.9)); POR(c,15,-1.,7,1.,0) if 0 else POR(c,11.6,.15,5.6); gx,gz=0.,9.6
    a=[way(c,(26,.50+.06*i,x,z),(26,.93+.02*i,x*.3,10.9)) for i,(x,z) in enumerate(((.35,6.3),(-1.7,6.9),(2.0,7.0)))]
    for i,(who,q) in enumerate(zip(('xzlg','feng','hu'),a)):
        x,z,_,w,d=q; rr=i>0 or f>T(26,.48)
        if z<10.7: c.M(who,x,z,walk=w,rear=rr,**(dict(faceExtra=NF) if rr else {}),flip=not rr,eyes='happy',mouth='none',armR=(-.4 if f<T(26,.10) else -2.2) if i==0 and not rr else .1,eR=-.1,handR=(hold_fu if i==0 and f<th else None))
    P=lambda t:(-.35-2.2*t-3.*t*t,1.75+1.5*t+2.6*t*t,6.2+4*t,0)
    f>=th and f<th+1.6 and c.F(lambda F,J:(gtrail(F,J,P,f-th,18,.022,.12),F.glow(*J(*P(f-th)[:3])[0],J(*P(f-th)[:3])[1]*.6,G_,.9),F.dot(*J(*P(f-th)[:3])[0],J(*P(f-th)[:3])[1]*.07,CREAM,1,False)))
    c.F(lambda F,J:[0<f-T(26,.93+.02*i)<.5 and burst(F,J,x,1.2,11.2,(f-T(26,.93+.02*i))/.5,1,1.3,i,CY) for i,x in enumerate((.1,-.5,.6))])
OUT=(T(28,.24),T(28,.50),T(28,.93))
@tk(27,0,28,1,'DG',DGL,[(27,0,R_(.5,1.55,-.2,0,1.5,5,1230),5.4),(27,1,R_(.3,1.5,.6,0,1.45,5,1290),4.7),(28,.20,R_(-1.0,1.5,2.2,-1.2,1.40,5,1330),3.2),(28,.42,R_(-.3,1.5,1.9,-.2,1.42,5,1330),3.4),(28,.62,R_(.3,1.5,1.4,.4,1.42,5,1320),3.8),(28,1,R_(.9,1.5,2.0,1.1,1.42,5,1330),3.3)],fade=.4)
def _(c):
    f=c.T
    for i,(x,t0) in enumerate(zip(LX3,OUT)):
        a=1-ease((f-t0+.35)/.35); fl=1-.45*max(0,math.sin(f*31))*(t0-1.1<f<t0)
        if a>0: fire(c,x,1.09,LZ3+.08,.80*fl*(.4+.6*a),a)
        s=f-t0
        if 0<s<2.6: c.F(lambda F,J,x=x,s=s:[F.rib([J(x+.09*math.sin(v*6+f*2+j)*v,1.16+1.0*v*min(1,s*1.3),LZ3)[0] for v in np.linspace(0,1,16)],J(x,1,LZ3)[1]*.075,(190,195,200),.62*(1-s/2.6),False,ta=.4,tb=.7) for j in (0,2)])
    dark(c,.10*sum(ease((f-t)/.4) for t in OUT))
# ================= 六 · 一张柜台 =================
def KEEP(c,**o): OLD(c,1.2,5.0,'xzl3',**dict(dict(flip=True,L=(1.05,0)),**o))
@tk(29,0,31,1,'KZ',KZL,[(29,0,R_(-1.5,1.7,-1.4,.0,1.55,5,1150),6.2),(29,.6,R_(-.9,1.55,-.2,.2,1.35,5,1290),5),(29,1,R_(-.3,1.5,.8,.6,1.25,5,1350),4.2),(30,.3,R_(-.2,1.48,1.1,.55,1.22,5,1360),3.9),(31,1,R_(-.5,1.48,.9,.2,1.25,5,1360),4)],fade=.5)
def _(c):
    f=c.T; x,z,_,w,d=way(c,(29,.10,-3.4,2.0),(29,.72,-.75,3.75)); up=f>T(30,.16); KEEP(c,eyes='closed' if not up else 'wide' if f<T(30,.42) else 'happy',lean=.32 if not up else .06,y=-.10+.015*math.sin(f*2.2) if not up else 0,tilt=.22 if not up else -.03,armR=-1.3 if not up else -1.45+.25*math.sin(f*6)*has(c,30,.4,1),eR=-1.3 if not up else -.3,armL=-1.1 if not up else -.7,mouth='talk' if has(c,30,.40,.98) else 'none')
    HANQ(c,x,z,walk=w,eyes='open' if f<T(30,.3) else 'wide',mouth='flat' if f<T(30,.3) else 'o' if f<T(31,.30) else 'talk' if has(c,31,.30,.97) else 'o',brow=.6*(f>T(30,.3)),armR=-.2 if f<T(31,.25) else -1.6,lean=-.06*(f>T(30,.3)),L=(1.05,0))
    not up and c.F(lambda F,J:[F.dot(*J(.85-.35*u,1.75+.6*u,4.9)[0],J(0,1,4.9)[1]*(.03+.05*u),(235,240,240),.75*(1-u),False) for i in range(3) for u in [(f*.45+i/3)%1]])
@tk(32,0,33,1,'KZ',KZL,[(32,0,R_(-.2,1.48,1.2,.5,1.25,5,1370),3.9),(32,.6,R_(-.1,1.45,1.6,.8,1.2,5,1380),3.5),(33,.1,R_(.0,1.5,1.0,.9,1.2,5,1360),4),(33,1,R_(.2,1.8,-1.2,.6,1.35,5,1200),6)])
def _(c):
    f=c.T; wp=f>T(32,.86); KEEP(c,eyes='half' if f<T(32,.42) else 'happy' if f<T(32,.86) else 'half',look=(0,4) if wp else (3,2) if f<T(32,.3) else (0,0),brow=.6,mouth='talk' if has(c,32,.05,.97) else 'none',armR=-1.0-.3*math.sin(f*3.4) if not wp else -1.25+.25*math.sin(f*4.5),eR=-.5 if not wp else -.2,armL=-.5,tilt=shake_(c,32,.05,.3,.07,5)+.05*wp,lean=.05+.10*wp,handR=(lambda P,O,ink,G,E:P('M-12 46Q2 38 16 46L19 60Q2 66 -14 60Z','#d9d2bd',ink,1.7)) if wp else None); c.M('hanq',-.50,3.75,L=(1.05,0),eyes='open' if f<T(32,.5) else 'half',mouth='flat',armR=-.3,armL=.15,look=(2,0),brow=.5)
def bag(P,O,ink,G,E): P('M-10 44Q1 38 13 44Q21 60 14 70Q2 76 -11 70Q-18 58 -10 44Z','#c9ad6e',ink,1.9); P('M-9 46Q2 51 12 46',None,'#8a3a2c',2.8)
@tk(34,0,35,1,'KZ',KZL,[(34,0,R_(-.6,1.55,-.3,.1,1.4,5,1290),5),(34,1,R_(-.6,1.5,.3,.0,1.35,5,1330),4.6),(35,.36,R_(.1,1.45,1.0,.8,1.22,5,1370),3.9),(35,1,R_(.2,1.45,1.3,.85,1.2,5,1380),3.6)],fade=.45)
def _(c):
    f=c.T; gv=T(34,.80); x,z,_,w,d=way(c,(34,.25,-3.6,2.9),(34,.64,-.95,3.7),(35,.02,-.95,3.7),(35,.14,.25,3.65)); zx,zz,_,zw,_=way(c,(34,.90,.40,3.55),(35,.20,-4.2,2.6)); c.M('zhai',zx,zz,walk=zw,flip=f>T(34,.62),eyes='angry' if f<gv else 'happy',mouth='teeth' if f<T(34,.6) else 'flat' if f<gv else 'grin',armR=-1.5-.5*(math.sin(f*9)>0) if f<T(34,.6) else -1.3 if f<T(34,.92) else -.6,eR=-.2,handR=bag if f>gv else None,L=(1.05,0)) if zx>-4.1 else None
    OLD(c,1.95,4.98,'xzl3',flip=True,L=(1.05,0),eyes='closed' if f<T(34,.55) else 'open' if f<T(35) else 'happy' if f<T(35,.5) else 'open',brow=.8,armR=-1.6-.1*math.sin(f*8) if f<T(34,.6) else -.5 if f<T(35,.12) else -1.5+.08*math.sin(f*6),armL=-1.5+.1*math.sin(f*8) if f<T(34,.6) else -.3 if f<T(35,.12) else -1.35,eR=-.2,lean=-.10 if f<T(34,.6) else .16 if f>T(35,.12) else 0,mouth='talk' if has(c,35,.20,.98) else 'none')
    HANQ(c,x,z,walk=w,eyes='half' if f<T(35,.1) else 'open',mouth='flat',armR=-1.4 if T(34,.62)<f<T(34,.92) else -1.1 if f>T(35,.2) else -.2,handR=bag if f<gv and f>T(34,.5) else None,L=(1.05,0)); c.F(lambda F,J:0<f-gv<.4 and burst(F,J,-.2,1.05,3.5,(f-gv)/.4,1,.5,3,G_))
# ================= 七 · 青蛟峰 =================
@tk(36,0,38,1,'QJ',QJD,[(36,0,R_(-1.6,1.9,-2.0,.3,1.9,8,1100),8),(36,.8,R_(-.7,1.65,-.6,.2,1.6,7,1230),6.4),(37,.2,R_(-.2,1.5,.9,.1,1.36,6.4,1360),5),(38,0,R_(-.4,1.48,1.5,-.2,1.3,6.4,1380),4.4),(38,1,R_(-.7,1.45,2.2,-.7,1.2,6.4,1390),3.6)],fade=.5)
def _(c):
    f=c.T; x,z,_,w,d=way(c,(36,.02,-4.4,3.6),(36,.88,-.95,5.7)); z0=T(38,.24); hit=f>z0; HANQ(c,x,z,walk=w,eyes='open' if f<T(37,.5) else 'half' if not hit else 'wide',look=(3,2) if T(37,.4)<f<z0 else (0,0),mouth='flat' if not hit else 'teeth',brow=1 if hit else 0,sweat=hit,armR=-.2 if f<T(37,.75) else -1.4,eR=-.1,armL=.12 if not hit else -.9,tilt=.05*math.sin(f*60)*hit,snap=0)
    OLD(c,.95,5.75,'xzl3',flip=True,eyes='happy',armR=-.3 if f<T(37,.10) else -1.4,eR=-.2,handR=hold_fu if f>T(37,.12) else None,mouth='talk' if has(c,37,.45,.98) else 'none',tilt=.03,armL=-1.3+.3*math.sin(f*6) if f<T(36,.8) and f>T(36,.3) else .15)
    c.F(lambda F,J:(f>T(38,.02) and F.glow(*J(.12,.72,5.4)[0],J(0,1,5.4)[1]*(.22+.20*hit),BLUE if hit else (200,120,220),.55),hit and bolt(F,J,x,z,f,1.,7),0<f-z0<.6 and ring(F,J,x,z,(f-z0)/.6,2.,BLUE))); jolt(c,z0,9)
def XIE(c,x,z,who,k=1.,**o): c.M(who,x,z,**dict(dict(flip=True,eyes='angry',mouth='teeth',red=1,armR=-1.9,armL=-1.6,eR=-.2,eL=-.2,L=(1.08,0),lean=.14,contact=0),**o))
BO=T(39,.50)
def smoke_r(F,J,x,z,t,n=36,s=1.,a=1.,seed=0): # 红雾裹着
    for i in range(n): r=np.random.RandomState(seed+i); u=(t*r.uniform(.5,1.1)+r.rand())%1; h=r.uniform(0,1.8)*s; p,k=J(x+r.normal(0,.33)*s+.1*math.sin(t*3+i),h*.8+.5*u,z+.05); q=k*r.uniform(.12,.28)*s*math.sin(math.pi*u); F.soft(*p,q*1.75,(34,18,128) if i%3 else (60,34,176),.50*a)
@tk(39,0,41,1,'QJ',QJD,[(39,0,R_(-.1,1.45,1.9,.5,1.28,6.4,1390),4),(39,.36,R_(.1,1.42,2.4,.75,1.25,6.4,1390),3.5),(39,.50,R_(-.1,1.5,1.0,.1,1.5,6.4,1330),5),(40,.3,R_(-.1,1.5,1.5,.2,1.45,6.4,1350),4.5),(41,.1,R_(-.3,1.5,.9,.1,1.45,6.4,1320),5),(41,1,R_(-.4,1.55,.2,.2,1.5,6.4,1280),5.8)],every=.2)
def _(c): # 笑着的脸，身子炸开
    f=c.T; X,Z=.95,5.75; paral=f<T(41,.05); s=f-BO; bk=c.on(39,.55,.5); hx=-.95-.55*bk; HANQ(c,hx,5.7,eyes='wide' if paral else 'angry',mouth='teeth',brow=1,sweat=1,armR=-1.4 if f<T(39,.6) else -.4 if paral else -1.75,eR=-.1,armL=-.9 if paral else .2,tilt=.05*math.sin(f*60)*paral,lean=-.08*bk if paral else .12)
    sw=.10*max(0,min(1,(f-T(39,.30))/(BO-T(39,.30))))
    if s<0: OLD(c,X+.02*math.sin(f*70)*(sw>.03),Z,'xzl3',flip=True,eyes='happy',armR=-1.3,armL=.15,size=1+sw*.8*abs(math.sin(f*16)),tilt=.05*math.sin(f*40)*(sw>.02),snap=1)
    fb=T(41,.30); burn=max(0,(f-fb)/(T(41,.92)-fb)); xx=X-.55*ease((f-T(39,.62))/.6)*(1-ease((f-fb)/.35))+.12*math.sin(f*2.2); yy=.35+.18*math.sin(f*3)+.25*(s<.4); who='xie1' if f<T(40,.42) else 'xie2' if f<T(40,.94) else 'xie1'
    if s>=0 and burn<.82: XIE(c,xx,Z-.05,who,y=yy,armR=-1.9+.3*math.sin(f*9),armL=-1.6-.3*math.sin(f*8),eyes='angry' if burn<=0 else 'strain',size=(1.25*(1-.75*burn))*min(1,.4+s*2.4),snap=1)
    K1=KP((T(41,.10),-1.0,1.1,5.6),(fb,.35,1.15,5.6))
    def g(F,J):
        if s<0 and sw>.02: [F.rib([J(X+(.12+.10*i)*math.cos(v),.75+.4*math.sin(v),5.6)[0] for v in np.linspace(i,i+1.6,9)],J(0,1,5.6)[1]*.03,RED,.9*sw*10,False,ta=.3,tb=.3) for i in range(4)]
        if s>=0:
            burn<.9 and smoke_r(F,J,xx,Z,f,44,1.25*(1-.6*burn),1-burn); 0<=s<.9 and (burst(F,J,X,1.0,5.5,s/.9,1,3.,11,(60,50,235)),ring(F,J,X,Z,s/.9,4.,RED),[puff(F,J,X,5.6,s/.9,d_,12,2.4,40+i) for i,d_ in enumerate((-1,1))])
            for i in range(14): # 炸飞的碎布
                a=i*.449; q=s*1.0; y=1.+(2.6+.8*math.sin(i*3))*q-4.6*q*q; 0<q<1.2 and y>.02 and F.poly([J(X+(1.6+.7*math.cos(i*5))*math.cos(a*7)*q+.09*math.cos(v+f*9+i),y+.07*math.sin(v+f*9+i),5.5)[0] for v in (0,1.7,3.1,4.8)],(66,92,120),1.,False)
        for t_,fc in ((T(40,.42),1),(T(40,.94),1)): 0<=f-t_<.35 and burst(F,J,xx,1.75,5.4,(f-t_)/.35,1,.9,6,RED)
        if T(41,.10)<=f<fb: ball(F,J,K1,f,.22)
        if paral: bolt(F,J,hx,5.7,f,.8,4)
        if f>=fb: flames(F,J,xx,.05,5.6,f,2.9*min(1,(f-fb)*4)*(1-.35*burn),22,1.); flames(F,J,xx+.05,.05,5.5,f+.4,1.9*min(1,(f-fb)*4),16,1.); F.glow(*J(xx,1.1,5.6)[0],J(0,1,5.6)[1]*2.2,G_,.45); f-fb<.7 and burst(F,J,xx,1.1,5.4,(f-fb)/.7,1,2.2,14,G_)
    c.F(g); jolt(c,BO,14,5.); jolt(c,fb,10); flash(c,.55*math.exp(-s*9) if s>=0 else 0,(60,50,220)); dark(c,.28*c.on(39,.40,.3)*(1-c.on(41,.3,.3)))
def ROBE(c,a=1.): # 地上剩的一件衣裳
    c.w.bill(bake('yifu',240,90,lambda g:(g.shp(cr([[14,74,1],[40,44],[84,30],[130,36],[176,26],[214,52],[230,76,1],[120,84]],5,True),'#7a5f48',3,'#33282b'),g.fill(cr([[60,50],[110,46],[170,48],[190,66],[100,72]],4,True),'#9c7f63',.8,2),[g.ln(cr([[50+i*36,46],[62+i*36,60],[56+i*36,78]],4),2.2,'#4a3a2c',.8,.1,.3) for i in range(5)],g.ln(cr([[84,34],[120,58],[160,30]],4),5,'#4a3a2c',1,.1,.2)),2.4),.45,5.5,1.35,.50,c.cam,y=-.03,fl=0,out=c.out,key=-.05)
@tk(42,0,44,1,'QJ',QJD,[(42,0,R_(-.3,1.55,.4,-.1,1.35,6.4,1300),5.4),(42,1,R_(-.5,1.5,1.2,-.5,1.25,6.2,1350),4.5),(43,1,R_(-.6,1.5,1.5,-.6,1.24,6.2,1360),4.2),(44,1,R_(-.8,1.45,2.2,-.85,1.22,6.2,1380),3.4)],fade=.3)
def _(c):
    f=c.T; ROBE(c); HANQ(c,-1.05,5.6,eyes='wide' if f<T(42,.35) else 'open' if f<T(43) else 'half' if f<T(44,.35) else 'closed',look=(4,6),brow=.9,mouth='flat' if f<T(44) else 'frown',armR=-.3,armL=.15,tilt=.10*c.on(42,.4,.6),lean=.08*c.on(42,.4,.6))
    c.F(lambda F,J:[F.dot(*J(.45+.35*math.sin(i*2.1+f),.1+1.4*((f*.25+i*.17)%1),5.4)[0],J(0,1,5.4)[1]*.014,AMB,.8*(1-((f*.25+i*.17)%1)),False) for i in range(10)])
    card(c,'m_dg.jpg',c.on(42,.30,.35)*(1-c.on(42,.96,.25)),1130,50,700,3,.3); card(c,'m_xie.jpg',c.on(43,.08,.35)*(1-c.on(43,.96,.25)),1130,50,700,-3,.2); card(c,'m_kz.jpg',c.on(44,.05,.35)*(1-c.on(44,.93,.25)),1130,50,700,3,1.)
def GOING(c,u,a): # 火光里，老头接着往上走
    if a<=.01: return
    t=tex('oldgo%d'%(int(c.T*5)%2),lambda:_goimg(int(c.T*5)%2)); x,y,z=.6+2.3*u,2.0+5.2*u,8.5+9*u; c.w.bill(t,x,z,3.3,3.3*340/420,c.cam,y=y+.04*abs(math.sin(c.T*7)),fl=36,L=(1.05,0),out=c.out,op=.96*a,key=-.2)
def _goimg(k):
    im=svgimg(420,340,lambda g:people.person(g,210,328,300,1,'xzlz',dict(rear=True,walk=1,t=.12+.32*k,armR=.35,armL=.35,contact=0)),4).copy(); q=im[...,3:].astype(np.float32)/255; l=(im[...,:3].astype(np.float32)@np.array([.114,.587,.299],np.float32))[...,None]/255; c=np.array([24,84,160],np.float32)*(1-l)+np.array([165,228,255],np.float32)*l; return np.dstack([(c*q).clip(0,255).astype(np.uint8),im[...,3]])
@tk(45,0,47,1,'QJ',QJN,[(45,0,R_(-.4,1.55,.8,-.1,1.3,6.4,1330),5),(45,1,R_(-.4,1.55,.4,-.1,1.4,6.4,1310),5.4),(46,1,R_(-.4,1.55,.2,-.1,1.5,6.4,1300),5.6),(47,.3,R_(-.3,1.5,-.6,.4,2.3,8,1180),6.4),(47,1,R_(-.3,1.5,-1.6,.6,2.9,9,1080),7.4)],fade=.6)
def _(c):
    f=c.T; lit=T(45,.66); k=min(1,max(0,(f-lit)/.7)); hold_=f<lit; f<lit+.8 and ROBE(c); a=c.on(45,.30,.3); HANQ(c,-.95,5.7,L=(1.06,0),eyes='half' if f<T(46) else 'closed' if f<T(47) else 'half',look=(4,4) if f<T(47,.25) else (4,-6),brow=.8,mouth='flat',hy=14*has(c,45,0,.35),lean=.28*has(c,45,.02,.35)+.04,armR=-.9 if f<T(45,.35) else -1.5 if f<T(45,.85) else -.25,eR=-.2,tilt=-.10*c.on(47,.25,.6))
    for i in range(5): c.F(lambda F,J,i=i:F.rib([J(.55+(-.5+.25*i)*(1-v)+(.45-.22*i)*v,.05+.05*(i%2)+.15*v,5.55-.1*v)[0] for v in np.linspace(0,1,7)],J(0,1,5.5)[1]*.085,(38,56,82),1.,False,ta=.1,tb=.1))
    def g(F,J):
        if a>0 and k<=0: p=J(-.38,1.05,5.5)[0]; F.glow(*p,60,G_,.6*a); flames(F,J,-.38,1.0,5.5,f,.35*a,7)
        if k>0: flames(F,J,.5,.12,5.5,f,1.7*k,18,1.); flames(F,J,.5,.12,5.45,f+.37,1.0*k,12,1.); F.glow(*J(.5,.7,5.5)[0],J(0,1,5.5)[1]*1.5*k,G_,.42)
        for i in range(34): u=(f*.17+i*.061)%1; k>0 and F.dot(*J(.5+.35*math.sin(i*2.1+f*.8)+1.2*u*u,.6+5.*u,5.6+2*u)[0],J(0,1,6)[1]*.016*(1-.5*u),AMB if i%3 else CREAM,k*(1-u),False)
        w=c.on(47,.10,.8)*(1-.6*c.on(47,.90,.5))
        if w>0: # 一级一级亮起来的石阶
            for j in range(16):
                v=j/15; e=ease((c.at(47,.08)-.10*j)/.4)*w; x,y,z=.6+2.3*v,1.45+5.2*v,8.5+9*v; e>0 and (F.rib([J(x+q,y,z)[0] for q in np.linspace(-.95,.95,9)],J(x,y,z)[1]*.17,(120,205,255),.85*e,False,ta=.25,tb=.25),F.rib([J(x+q,y+.03,z)[0] for q in np.linspace(-.8,.8,9)],J(x,y,z)[1]*.06,(225,248,255),e,False,ta=.25,tb=.25))
    c.F(g); GOING(c,min(1,max(0,(f-T(47,.14))/(T(47,.95)-T(47,.14)))),c.on(47,.12,.6)*(1-.5*c.on(47,.88,.6))); z_=1-c.on(46,.94,.35); card(c,'m_hs.jpg',c.on(46,.04,.35)*z_,360,30,600,3,.5); card(c,'m_pk.jpg',c.on(46,.52,.35)*z_,1040,30,600,-3,.5)
# ---------- 左上角的牌 ----------
HUD=((0,'化神','人界'),(3,'化神','血色禁地'),(4,'化神','黄枫谷'),(4.5,'炼气（装的）','黄枫谷'),(5,'炼气（装的）','禁地前夜'),(11,'炼气（装的）','禁地关门'),(13,'两百多年后','还在找路'),(14,'两百多年后','天符门'),(19,'化神','人界'),(26,'化神','空间裂缝'),(27,'元神灯','人在灯亮'),(29,'很多年以后','灵界客栈'),(36,'很多年以后','青蛟峰'))
def hudof(t): b,x,y=[h for h in HUD if t>=T(int(h[0]),h[0]%1)-1e-6][-1]; return f'人物志 · 向之礼|{x}|{y}'
lib6.hudof=hudof; lib6.POPS=[]
kit.SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,(bad,SH[-1]['t1'],TOTAL)
frame=lib6.frame
import os,kit3 # 新动作层；OLD=1 退回老动作，用来做对比
if not os.environ.get('OLD'): kit3.install(lib6,sys.modules[__name__])
things_=lambda:tian(hlthings(hxthings()))
for m_ in (sys.modules[__name__],): m_.puff=real.puff
def _lk(lit,T_): # 灯跟着戏走
    if lit=='DGL': return [float(1-ease((T_-t+.35)/.35)) for t in OUT]+[1.]
    if lit=='QJN': return [float(ease((T_-T(45,.66))/.7))]
    if lit=='CKD': return [float(1-ease((T_-T(11,.62))/.4))]
real.LK[0]=_lk; real.install(sys.modules[__name__])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='mem': pass
    if a=='n': print(len(SH),TOTAL/len(SH),[(s['b'],round(s['t1']-s['t0'],1)) for s in SH])
    if a in('grid','at'):
        I=[]; ts=[float(x) for x in sys.argv[3:]] if a=='at' else list(np.arange(*map(float,sys.argv[3:6])))
        for t in ts: q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{t:.1f}",(560,30),0,.7,(0,0,255),2); I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,93])
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; lib6.TWIN[0]=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); lib6.TWIN[0].stdin.close(); lib6.TWIN[0].wait()
