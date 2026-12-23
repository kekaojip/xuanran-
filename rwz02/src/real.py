# -*- coding: utf-8 -*-
"""把写实背景接进镜头引擎：关键帧背景用 real3d 追踪，中间帧按深度推算；小人按场景的灯打光"""
import math,cv2,numpy as np,ctypes
import world,real3d as R3,lib6,kit,setsyr,fx
from world import View,World,LIB,ptr,pack,ease
F=np.float32
NAME={id(v):k for k,v in dict(TJ=setsyr.TJL,PK=setsyr.PKN,QJ=setsyr.QJD,QJN=setsyr.QJN,SEA=setsyr.SEA,HSN=setsyr.HSN,CKD=setsyr.CKD,DAY=setsyr.DAY,CJL=setsyr.CJL,CJN=setsyr.CJN,KZL=setsyr.KZL,DGL=setsyr.DGL).items()}
#        环境光(B,G,R)       主光               边光              灯(x,y,z,颜色,够多远)
DAYL=((.66,.655,.655),(.26,.37,.43),(.10,.16,.20),None)
REL=dict(TJ=DAYL,PK=DAYL,DAY=DAYL,CKD=((.58,.62,.66),(.28,.40,.48),(.12,.20,.26),(0,1.9,9.2,(.40,.48,.24),1.0)),QJ=((.62,.62,.64),(.20,.34,.46),(.14,.24,.32),None),
 QJN=((.60,.46,.46),(.10,.20,.40),(.12,.26,.44),(.5,.8,5.4,(.16,.42,.74),2.6)),TJN=((.68,.52,.40),(.36,.28,.20),(.24,.18,.12),None),SEA=((.50,.40,.28),(.18,.14,.10),(.28,.30,.10),(0,1.9,9.35,(.50,.62,.24),7.)),
 HSN=((.50,.50,.56),(.16,.34,.54),(.12,.30,.48),(-2.55,.7,6.4,(.08,.34,.62),4.2)),
 CJL=((.62,.66,.68),(.33,.38,.40),(.24,.28,.26),None),CJN=((.46,.52,.58),(.14,.28,.42),(.12,.26,.40),(2.35,.8,4.9,(.10,.30,.50),1.6)),KZL=((.46,.55,.62),(.18,.33,.46),(.10,.22,.34),None),DGL=((.4,.45,.5),(.2,.3,.4),(.1,.2,.3),None))
DIR=dict(CJL=(-.3,.6,-.2),CJN=(-.2,.8,.4),KZL=(-.5,.7,.35),QJN=(-.6,.4,.3),HSN=(-.8,.3,-.1))
GAIN={}
cur=dict(lit='TJ')
def light(c,x,y,z,fb):
    amb,sun,rim,lp=REL[cur['lit']];g=GAIN.get(cur['lit'],1.);amb,sun=[v*g for v in amb],[v*g for v in sun];ya=c.cam[3];X=np.array([math.cos(ya),0,-math.sin(ya)]);Fw=np.array([math.sin(ya),0,math.cos(ya)]);proj=lambda v:np.array([v@X*fb,v[1],-(v@Fw)+.30])
    s=R3.LITS[cur['lit']][0][:3].astype(float);s=s/np.linalg.norm(s);d=np.array(DIR[cur['lit']],float)*[fb,1,1] if cur['lit'] in DIR else proj(s);d=d/np.linalg.norm(d);sun=np.array(sun);amb=np.array(amb)
    if lp:
        v=np.array(lp[:3])-[x,y+1.,z];q=float(v@v);k=lampk();w=min(1.,lp[4]/(q+.8))*(k[0] if k else 1.)
        if w>.02:e=proj(v/math.sqrt(q+1e-6));d=d*(1-w)+e/np.linalg.norm(e)*w;sun=sun*(1-.6*w)+np.array(lp[3])*w;rim=np.array(rim)*(1+.5*w)
    d=tuple(np.round(d*10)/10);return (d,tuple(amb),tuple(np.round(sun*25)/25),tuple(np.round(np.array(rim)*20)/20)),(cur['lit'],d,tuple(np.round(sun*25)))
def scale(c,x,z,size): D=max(.8,math.hypot(x-c.cam[0],z-c.cam[2]));px=c.cam[5]*1.75*size/D/300;return 1.6 if px<1.05 else 2.2 if px<1.6 else 3.0
_b=[None]
def blob(c,x,y,z,s):
    if _b[0] is None: yy,xx=np.mgrid[-1:1:96j,-1:1:96j];a=(np.clip(1-xx*xx-yy*yy,0,1)**1.4*255).astype(np.uint8);_b[0]=world.reg('blob',np.dstack([a*0]*3+[a]))
    a,b=.40*s,.20*s;c.w.quad([(x-a,y+.018,z+b),(x+a,y+.018,z+b),(x+a,y+.018,z-b),(x-a,y+.018,z-b)],_b[0],fl=36,L=(1,0),key=.02,op=.72,out=c.out)
LK=[None] # film.py 填：灯随剧情明暗 (场景,秒)→倍率
def lampk(T=None): return LK[0](cur['lit'],cur.get('T',0.) if T is None else T) if LK[0] else None
class RView(View):
    def __init__(s): super().__init__(ss=1.); s.spp=int(__import__('os').environ.get('SPP','22')); s.sm=float(__import__('os').environ.get('BGS','1'))
    def bgk(s,cam,T):
        W,H=round(1920*s.sm),round(1080*s.sm);im,z=R3.render(cur['set'],cur['lit'],cam,W,H,T,s.spp,5,lampk(T))
        if s.sm!=1: im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,(1920,1080),interpolation=cv2.INTER_NEAREST)
        z=z.astype(F)
        for _ in range(2): # 物体边上的像素，深度是前后平均出来的，归到前或者后，不然推中间帧时会散成碎点
            K=np.ones((3,3),np.uint8);hi=cv2.dilate(z,K);lo=cv2.erode(z,K);e=hi>lo*1.18+.004;z=np.where(e,np.where(z>lo+.12*(hi-lo),hi,lo),z)
        hi=cv2.dilate(z,K);z=np.where(hi>cv2.erode(z,K)*1.18+.004,hi,z) # 边上混了色的一圈跟着前景走，不留在背景里
        return np.ascontiguousarray(im),np.ascontiguousarray(z.astype(F)),s._c(cam,1.,1920,1080)
    def shot(s,w,static,camf,t,sec,dyn,li,every=.64,foc=6.,dof=.8,mem=0.,hud='',cue='',tag=None):
        if getattr(s,'tag',None)!=tag:
            s.tag=tag;s.ks={};n=40;C=[camf(sec*i/n) for i in range(n+1)];p=sum(math.dist(a[:3],b[:3])+2.2*math.dist(a[3:5],b[3:5])+abs(a[5]-b[5])/900 for a,b in zip(C,C[1:]));s.kn=max(1,math.ceil(p/.42));lk=[lampk(s.t0+sec*i/n) for i in range(n+1)]
            if p<1e-4: s.kn=0
            if lk[0] and any(max(abs(a-b) for a,b in zip(lk[0],q))>.01 for q in lk): s.kn=max(s.kn,math.ceil(sec/.60));s.kt=[sec*i/s.kn for i in range(s.kn+1)]
            elif s.kn: # 底图按镜头走过的路均分，走得快的地方多放几张
                st=np.array([1e-4+math.dist(a[:3],b[:3])+2.2*math.dist(a[3:5],b[3:5])+abs(a[5]-b[5])/900 for a,b in zip(C,C[1:])]);cs=np.concatenate([[0],np.cumsum(st)]);s.kt=[float(v) for v in np.interp(np.linspace(0,cs[-1],s.kn+1),cs,np.linspace(0,sec,n+1))]
            else: s.kt=[0.,sec]
        n=s.kn;kt=s.kt;q=max(0,min(n-1,int(np.searchsorted(kt,t,side='right'))-1)) if n else 0
        for i in ((q,q+1) if n else (0,)):
            if i not in s.ks:
                cc=camf(kt[i] if n else 0);pr=s.ks.get(i-1);T=s.t0+(kt[i] if n else 0);k=lampk(T);s.ks[i]=pr if pr is not None and max(abs(a-b) for a,b in zip(cc,pr[3]))<1e-5 and pr[4]==k else (*s.bgk(cc,T),cc,k)
        for i in [i for i in s.ks if i<q]: del s.ks[i]
        A,B=s.ks[q],s.ks[q+1 if n else 0];cam=camf(t);c=s._c(cam,1.,1920,1080)
        if not hasattr(s,'c1'): s.c1=np.zeros((1080,1920,3),F);s.z1=np.zeros((1080,1920),F)
        a=min(1.,max(0.,(t-kt[q])/max(1e-6,kt[q+1]-kt[q]))) if n else 0.;LIB.r3_warp(ptr(A[0]),ptr(A[1]),ptr(A[2]),ptr(B[0]),ptr(B[1]),ptr(B[2]),1920,1080,ptr(c),ctypes.c_float(a),ptr(s.c1),ptr(s.z1),1920,1080,2)
        if dyn: D=pack(dyn);fog=s._li(li);LIB.r3_draw(ptr(D),len(D),ptr(c),ptr(np.array(w.sun,F)),ptr(s.so),ctypes.c_float(s.span),ptr(fog),ptr(s.c1),ptr(s.z1),1920,1080,2,2,0)
        c=cv2.convertScaleAbs(s.c1);q=cv2.resize(c,(240,135),interpolation=cv2.INTER_AREA);hi=cv2.subtract(q,(168,168,168,0));gl=cv2.resize(cv2.GaussianBlur(hi,(0,0),7),(1920,1080),interpolation=cv2.INTER_CUBIC);c=cv2.addWeighted(c,1.,gl,.16,0) # 只留一点柔光，不虚化、不加纸纹
        if not hasattr(s,'vv'): yy,xx=np.mgrid[0:1080,0:1920].astype(F);s.vv=np.repeat((255*(1-.09*np.clip(((xx/1920-.5)/.62)**2+((yy/1080-.47)/.72)**2-.35,0,1))).astype(np.uint8)[...,None],3,2)
        s.out[:]=cv2.multiply(c,s.vv,scale=1/255.);return s.out
def puff(F_,J,x,z,u,d,n=9,s=1.,seed=1): # 扬起来的土：很多层淡的软圆
    if not 0<u<1: return
    r=np.random.RandomState(seed);e=1-(1-u)**2.6;col=dict(HSN=(92,120,170),CKD=(140,176,212),QJN=(120,130,160),TJN=(150,140,130)).get(cur['lit'],(188,202,212))
    for i in range(n+4):
        px=x+d*(.10+.62*e*r.uniform(.3,1.2))*s;py=(.05+.30*e*r.uniform(.1,1.))*s*.8;p,k=J(px,py,z-.1*r.rand());R=k*r.uniform(.10,.20)*s*(.35+.9*e)*.62
        F_.soft(*p,R*1.5,col,.42*(1-u)**1.2)
# ================= 仙气：流云、仙鹤、御剑的光、灵气点、悬着的玉简 =================
def _cloud(k):
    r=np.random.default_rng(40+k);h,w_=200,560;im=np.zeros((h,w_),F);yy,xx=np.mgrid[0:h,0:w_].astype(F)
    for i in range(46):
        u=r.normal(0,.40);cx=w_/2+u*w_*.40;cy=h*.60+r.normal(0,.10)*h;R=h*(.30*math.exp(-u*u*2.2)+.07)*r.uniform(.6,1.15);im=1-(1-im)*(1-.34*np.exp(-(((xx-cx)/(R*1.9))**2+((yy-cy)/R)**2)*1.4))
    n=cv2.GaussianBlur(sum(cv2.resize(r.normal(0,1,(h//s+2,w_//s+2)).astype(F),(w_,h),interpolation=cv2.INTER_CUBIC)*a for s,a in((60,.34),(30,.14))),(0,0),5);e=np.clip(np.minimum(xx,w_-xx)/60,0,1)*np.clip(np.minimum(yy,h-yy)/30,0,1);a=np.clip(im*(1+.45*n)*1.12-.13,0,1)*e;a=a*a*(3-2*a);lit=np.clip(1.02-.24*np.clip((yy/h-.35)/.5,0,1)+.10*n,.6,1);return np.dstack([a*np.clip(lit*k_,0,1)*255 for k_ in(1.02,.985,.955)]+[a*255]).astype(np.uint8)
def _crane(k): # 仙鹤，翅膀八拍
    f=math.sin(k/8*6.2832);y=-46*f;y2=-30*math.sin(k/8*6.2832-.7)
    P=lambda d,c:f'<path d="{d}" fill="{c}"/>';W=lambda s,c,o:P(f'M{118+o} 100Q{100+o} {88+y*.5:.0f} {78+o-10*abs(f):.0f} {96+y:.0f}Q{52+o} {100+y+y2:.0f} {30+o} {104+y+y2:.0f}Q{70+o} {112+y*.7:.0f} {140+o} 108Z',c)+P(f'M{62+o} {98+y+y2*.5:.0f}Q{46+o} {100+y+y2:.0f} {30+o} {104+y+y2:.0f}Q{52+o} {110+y+y2*.8:.0f} {72+o} {108+y*.8:.0f}Z','#2c3036')
    s='<svg xmlns="http://www.w3.org/2000/svg" width="520" height="400" viewBox="0 0 260 200">'+W(1,'#dfe3e4',16)+'<path d="M60 108L18 116M62 111L22 121" stroke="#3a3436" stroke-width="2.2"/>'+P('M60 108Q100 88 150 100Q172 96 186 84Q196 74 208 78Q198 82 190 92Q176 110 150 112Q100 122 60 108Z','#fbfaf4')+P('M186 84Q196 74 208 78Q200 84 192 88Q184 96 172 101Q182 94 186 84Z','#2c3036')+P('M206 77L228 82L207 83Z','#c9a45a')+'<ellipse cx="204" cy="75" rx="5" ry="3" fill="#c8372a"/>'+W(1,'#ffffff',0)+'</svg>'
    return _pm(cv2.imdecode(np.frombuffer(__import__('subprocess').run(['rsvg-convert'],input=s.encode(),capture_output=True,check=True).stdout,np.uint8),-1))
_pm=world._pm;_tt={}
def _tx(k,f):
    if k not in _tt:_tt[k]=world.reg(k,f())
    return _tt[k]
def _fall(k):
    h,w_=640,120;yy,xx=np.mgrid[0:h,0:w_].astype(F);r=np.random.default_rng(5);n=cv2.resize(r.random((32,40)).astype(F),(w_,h),interpolation=cv2.INTER_CUBIC);n=np.roll(n,int(k*h/24),0);n2=np.roll(cv2.resize(r.random((16,20)).astype(F),(w_,h),interpolation=cv2.INTER_CUBIC),int(k*h/24*1),0);v=yy/h;hw=.16+.26*v**.8;d=np.abs(xx/w_-.5)/hw;a=np.clip((1-d)*2.6+(n-.5)*1.5,0,1)*np.clip(v*14,0,1)*np.clip((1-v)/.42,0,1)*(.62+.38*n2);l=np.clip(.80+.30*n,0,1);return np.dstack([a*l*255,a*l*250,a*l*238,a*255]).astype(np.uint8)
def _mote(col):
    yy,xx=np.mgrid[-32:32,-32:32].astype(F)+.5;d=np.hypot(xx,yy)/32;g=np.clip(1-d,0,1)**2.6*.75;core=np.clip((.17-d)/.06,0,1);a=np.maximum(g,core);c=np.array(col,F)/255;return np.dstack([a*(c[i]*(1-core)+core)*255 for i in range(3)]+[a*255]).clip(0,255).astype(np.uint8)
def _slip(k): # 一枚发光的玉简
    im=np.zeros((160,120,4),F);yy,xx=np.mgrid[0:160,0:120].astype(F);g=np.clip(1-np.sqrt(((xx-60)/58)**2+((yy-80)/78)**2),0,1)**1.6*.55;im[...,0]=g*190;im[...,1]=g*240;im[...,2]=g*165;im[...,3]=g*255;hw=8+15*abs(math.cos(k/16*math.pi))
    m=np.zeros((160,120),np.uint8);cv2.rectangle(m,(int(60-hw),36),(int(60+hw),124),255,-1,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),.8).astype(F)[...,None]/255;im=im*(1-m)+m*np.array([176,226,158,255],F)
    m=np.zeros((160,120),np.uint8);cv2.rectangle(m,(int(60-hw*.72),42),(int(60+hw*.72),118),255,-1);[cv2.rectangle(m,(int(60-hw*.42),y),(int(60+hw*.42),y+3),0,-1) for y in(54,67,80,93,106)];m=cv2.GaussianBlur(m,(0,0),.7).astype(F)[...,None]/255;return (im*(1-m)+m*np.array([224,250,214,255],F)).astype(np.uint8)
FALLS=dict(TJ=[(3.5,33,92,11.),(-30,14,78,5.),(37,18,96,6.5),(-52,30,150,9.)],PK=[(-25,17,84,7.),(24,13,74,5.),(6,25,130,10.)],QJ=[(16,24,96,9.),(-26,15,80,5.5),(48,16,100,6.)],GK=[(-27,20,74,7.),(30,24,92,6.5),(2,14,120,6.)])
TINT=dict(TJ=(1,1,1),PK=(1,1,1),DAY=(1,1,1),QJ=(.90,.96,1.),CKD=(.80,.92,1.),QJN=(.62,.52,.60),TJN=(.62,.52,.44),SEA=(.42,.40,.24),HSN=(.42,.40,.62))
def _tc(k,lit): c=np.array(list(TINT[lit])+[1.]);return _tx(f'yun{k}{lit}',lambda:np.ascontiguousarray((_cloud(k)*c).astype(np.uint8)))
def cloud(c,x,y,z,w,k,op): c.w.bill(_tc(k%4,cur['lit']),x,z,w,w*200/560,c.cam,y=y-w*.09,fl=36,L=(1,0),out=c.out,op=min(.97,op),key=.3)
def mood(c):
    S,L_,t=cur['set'],cur['lit'],c.T;fx=[]
    wrap=lambda a,s,lo,hi:lo+((a+s*t)%(hi-lo))
    def yun(a,s,lo,hi,y,z,w,k,op): # 飘到头就淡掉，再从另一头淡出来
        x=wrap(a,s,lo,hi);cloud(c,x,y,z,w,k,op*min(1,(x-lo)/((hi-lo)*.09),(hi-x)/((hi-lo)*.09)))
    if S in('TJ','PK','QJ','HAI'):
        A=1. if S!='HAI' else .55
        for i in range(9): # 山崖边上翻过来的云
            z=12.6+1.3*(i%4)+.3*i;yun(i*4.3,.28+.05*(i%3),-17,19,-.62+.22*math.sin(t*.35+i*2),z,8.5+1.2*(i%3),i,.80*A)
        for i in range(5): # 贴着石坪淌的薄雾
            x=wrap(i*4.7+2,.42,-11,12);cloud(c,x,.02+.10*math.sin(t*.4+i),9.2+.65*i,5.4,i+1,.42*A*min(1,(11-abs(x))/3))
        for i in range(4): yun(i*17,.55,-42,42,8+5*i+1.*math.sin(i),52+9*i,17+3*i  ,i,.86*A) # 半空的云带
    if S=='GK':
        for i in range(5): yun(i*7+1,.35,-16,17,.25,16.2+1.1*i,8.,i,.62)
        for i in range(3): yun(i*23+4,.5,-38,38,10+5*i,50+9*i,17,i,.8)
    if S in('CKD','HSH'):
        for i in range(5): yun(i*5.1,.40,-13,13,.05+.05*math.sin(t*.4+i),10.4+.8*i if S=='CKD' else 9.8+1.1*i,6.6,i,.50 if S=='CKD' else .38)
    if S in('TJ','PK','QJ','GK') and L_ not in('QJN','TJN'): # 仙鹤一队
        for i in range(4):
            u=((t*.034+dict(TJ=.10,PK=.35,QJ=.05,GK=.25)[S])%1);x=-34+72*u-2.6*i;y=9.5+3.*u+.9*(i%2)+.5*math.sin(t*.6+i);z=36+1.6*i;k=int(t*7.5+i*2.3)%8;c.w.bill(_tx(f'he{k}',lambda:_crane(k)),x,z,3.4,2.62,c.cam,y=y,fl=36,L=(1,0),out=c.out,op=.96*min(1,u*14,(1-u)*14),key=.1)
    for x,y,z,s_ in FALLS.get(S,[]):
        k=int(t*14)%24;h_=s_*2.5;tc=np.array(list(TINT[L_])+[1.]);c.w.bill(_tx(f'pubu{k}{L_}',lambda:np.ascontiguousarray((_fall(k)*tc).astype(np.uint8))),x-.42*s_,z-1.05*s_,s_*.46,h_,c.cam,y=y+.05*s_-h_,fl=36,L=(1,0),out=c.out,op=.95,key=-.1)
    n,col=dict(TJ=(26,(170,232,255)),PK=(26,(200,240,190)),QJ=(24,(150,214,255)),GK=(22,(150,220,255)),HAI=(34,(230,250,170)),CKD=(26,(226,246,170)),HSH=(26,(110,190,255)),CJG=(20,(190,240,255)),CJY=(30,(150,220,255)),KZ=(18,(150,215,255)),DG=(12,(120,190,255))).get(S,(0,None));r=np.random.RandomState(77)
    for i in range(n): # 灵气：慢慢往上飘的光点，一明一灭，人能挡住
        a,b,d_,s,ph=r.uniform(-4.6,4.6),r.uniform(0,3.4),r.uniform(5.4,9.5),r.uniform(.10,.26),r.uniform(0,6.28);y=(b+s*t)%3.6;v=(.35+.65*max(0,math.sin(t*1.3+ph)))*min(1,y*2,(3.6-y)*1.5);v>.03 and c.w.bill(_tx(f'ling{col}',lambda:_mote(col)),a+.35*math.sin(t*.5+ph),d_,.17,.17,c.cam,y=y,fl=36,L=(1,0),out=c.out,op=v,key=-.05)
    if S in('CJG','CJY'): # 悬着的玉简，慢慢转、上下浮
        for i in range(6):
            x=[-3.4,-2.7,-1.95,1.95,2.7,3.4][i];y=2.05+.30*math.sin(i*2.1)+.09*math.sin(t*1.1+i*1.7);k=int(t*3.2+i*5)%16;c.w.bill(_tx(f'yujian{k}',lambda:_slip(k)),x,[5.6,6.3,6.6,6.6,6.2,5.5][i],.44,.59,c.cam,y=y-.3,fl=36,L=(1,0),out=c.out,op=.95,key=-.1)
    def g(F_,J):
        if S in('TJ','PK','QJ','GK','HAI'): # 天边御剑飞过去的光
            for i,(p,per,y,z,sp) in enumerate(((1.0,9.,17,70,34),(5.2,13.,24,90,-40))):
                u=((t+p)%per)/2.2
                if u<1:
                    X=(-1 if sp>0 else 1)*40+sp*2.4*u;C=[J(X-sp*.018*j,y+5*u-.09*j+1.2*math.sin(u*3),z)[0] for j in range(16,-1,-1)];k=J(0,y,z)[1];col=((255,226,150),(150,215,255))[i];F_.rib(C,k*.42,col,.85*math.sin(math.pi*u),False,ta=.95,tb=.05);F_.rib(C,k*.16,(255,252,244),.95*math.sin(math.pi*u),False,ta=.95,tb=.05);F_.glow(*C[-1],k*1.3,col,.7*math.sin(math.pi*u))
        if S=='CKD' and (lampk() or [1])[0]>.05: # 通道：一圈转着的符文光环，碎石浮着
            q=(lampk() or [1.])[0]
            for rr,sp,m,w in((2.35,.35,24,.035),(2.62,-.22,36,.022)):
                for j in range(m):
                    a=j*6.2832/m+t*sp;l=.55 if j%3 else .9;C=[J(rr*math.cos(a+u),1.9+rr*math.sin(a+u),9.25)[0] for u in np.linspace(0,6.2832/m*l*.8,5)];F_.rib(C,J(0,0,9.25)[1]*w,(226,250,180),.85*q,False,ta=.2,tb=.2)
            for j in range(8):
                a=j*.7854-t*.35;p0,k=J(2.48*math.cos(a),1.9+2.48*math.sin(a),9.2);b=a+t*.2;F_.glow(*p0,k*.18,(210,245,150),.5*q);[F_.rib([p0+k*.085*np.array([math.cos(b+u),math.sin(b+u)]),p0+k*.085*np.array([math.cos(b+u+2.4)*.3,math.sin(b+u+2.4)*.3]),p0+k*.085*np.array([math.cos(b+u+3.1),math.sin(b+u+3.1)])],k*.022,(245,255,230),.95*q,False,ta=.2,tb=.2) for u in(0,1.57)]
    c.F(g)
def install(film):
    S0={}
    def bld(k):
        def f():
            s=R3.LITS[{'TJ':'TJ','PK':'PK','QJ':'QJ','HAI':'SEA','HSH':'HSN','CKD':'CKD','GK':'DAY','CJG':'CJL','CJY':'CJN','DG':'DGL','KZ':'KZL'}[k]][0][:3];w=World(sun=tuple(s) if s[1]<.95 else (-.25,.9,-.35));w.flat=True
            return w,film.things_()
        return f
    lib6.SETS6={k:(bld(k),lambda w,S,c:[]) for k in R3.SC};r0=lib6.raw
    def raw(i,t):
        if not isinstance(getattr(kit,'V',None),RView): kit.V=RView()
        s=film.SH[i];li=s['li'];world.SHOP[0]=dict(TJ=.66,PK=.66,DAY=.66,QJ=.64,CKD=.66,HSN=.55,QJN=.22,TJN=.28,SEA=.24).get('TJN' if li is film.TJN else NAME[id(li)],.16);cur.update(set=s['set'],lit='TJN' if li is film.TJN else NAME[id(li)],T=t);kit.V.t0=s['t0'];return r0(i,t)
    lib6.raw=raw;lib6.huaye=lambda *a:None
