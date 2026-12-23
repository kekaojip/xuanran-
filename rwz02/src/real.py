# -*- coding: utf-8 -*-
"""把写实背景接进镜头引擎：关键帧背景用 real3d 追踪，中间帧按深度推算；小人按场景的灯打光"""
import math,cv2,numpy as np,ctypes
import world,real3d as R3,lib6,kit,setsyr,fx
from world import View,World,LIB,ptr,pack,ease
F=np.float32
NAME={id(v):k for k,v in dict(TJ=setsyr.TJL,PK=setsyr.PKN,QJ=setsyr.QJD,QJN=setsyr.QJN,SEA=setsyr.SEA,HSN=setsyr.HSN,CKD=setsyr.CKD,DAY=setsyr.DAY,CJL=setsyr.CJL,CJN=setsyr.CJN,KZL=setsyr.KZL,DGL=setsyr.DGL).items()}
#        环境光(B,G,R)       主光               边光              灯(x,y,z,颜色,够多远)
REL=dict(TJ=((.57,.60,.60),(.27,.36,.42),(.30,.32,.34),None),PK=((.59,.61,.60),(.30,.35,.38),(.32,.33,.33),None),QJ=((.62,.57,.55),(.20,.32,.44),(.24,.34,.42),None),
 QJN=((.44,.32,.32),(.10,.17,.32),(.16,.28,.46),(.5,.8,5.4,(.16,.40,.72),2.6)),TJN=((.56,.42,.32),(.36,.28,.20),(.30,.24,.18),None),SEA=((.42,.32,.22),(.16,.12,.08),(.34,.36,.12),(0,1.9,9.35,(.50,.62,.22),7.)),
 HSN=((.42,.38,.42),(.16,.30,.46),(.16,.32,.50),(-2.55,.7,6.4,(.10,.34,.62),3.2)),CKD=((.52,.53,.56),(.30,.39,.46),(.28,.34,.36),(0,1.9,9.2,(.44,.52,.26),1.2)),DAY=((.58,.61,.60),(.31,.36,.38),(.32,.34,.34),None),
 CJL=((.55,.60,.62),(.34,.40,.43),(.40,.44,.40),None),CJN=((.36,.40,.46),(.14,.24,.36),(.16,.30,.44),(2.35,.8,4.9,(.12,.32,.52),1.6)),KZL=((.40,.47,.54),(.16,.28,.42),(.14,.28,.42),None),DGL=((.4,.45,.5),(.2,.3,.4),(.1,.2,.3),None))
DIR=dict(CJL=(-.3,.6,-.2),CJN=(-.2,.8,.4),KZL=(-.5,.7,.35),QJN=(-.6,.4,.3),HSN=(-.8,.3,-.1))
GAIN=dict(TJ=1.08,QJN=1.42,PK=1.10,DAY=1.12,QJ=1.12,CKD=1.14,TJN=1.2,SEA=1.25,HSN=1.22,CJN=1.32,KZL=1.18,CJL=1.34)
cur=dict(lit='TJ')
def light(c,x,y,z,fb):
    amb,sun,rim,lp=REL[cur['lit']];g=GAIN.get(cur['lit'],1.22);amb,sun=[v*g for v in amb],[v*g*1.12 for v in sun];ya=c.cam[3];X=np.array([math.cos(ya),0,-math.sin(ya)]);Fw=np.array([math.sin(ya),0,math.cos(ya)]);proj=lambda v:np.array([v@X*fb,v[1],-(v@Fw)+.30])
    s=R3.LITS[cur['lit']][0][:3].astype(float);s=s/np.linalg.norm(s);d=np.array(DIR[cur['lit']],float)*[fb,1,1] if cur['lit'] in DIR else proj(s);d=d/np.linalg.norm(d);sun=np.array(sun);amb=np.array(amb)
    if lp:
        v=np.array(lp[:3])-[x,y+1.,z];q=float(v@v);k=lampk();w=min(1.,lp[4]/(q+.8))*(k[0] if k else 1.)
        if w>.02:e=proj(v/math.sqrt(q+1e-6));d=d*(1-w)+e/np.linalg.norm(e)*w;sun=sun*(1-.6*w)+np.array(lp[3])*w;rim=np.array(rim)*(1+.5*w)
    d=tuple(np.round(d*10)/10);return (d,tuple(amb),tuple(np.round(sun*25)/25),tuple(np.round(np.array(rim)*20)/20)),(cur['lit'],d,tuple(np.round(sun*25)))
def scale(c,x,z,size): D=max(.8,math.hypot(x-c.cam[0],z-c.cam[2]));px=c.cam[5]*1.75*size/D/300;return 1.2 if px<1.0 else 1.6 if px<1.5 else 2.2 if px<2.2 else 3.0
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
        return np.ascontiguousarray(im),np.ascontiguousarray(z.astype(F)),s._c(cam,1.,1920,1080)
    def shot(s,w,static,camf,t,sec,dyn,li,every=.64,foc=6.,dof=.8,mem=0.,hud='',cue='',tag=None):
        if getattr(s,'tag',None)!=tag:
            s.tag=tag;s.ks={};n=40;C=[camf(sec*i/n) for i in range(n+1)];p=sum(math.dist(a[:3],b[:3])+2.2*math.dist(a[3:5],b[3:5])+abs(a[5]-b[5])/900 for a,b in zip(C,C[1:]));s.kn=max(1,math.ceil(p/.42));lk=[lampk(s.t0+sec*i/n) for i in range(n+1)]
            if p<1e-4: s.kn=0
            if lk[0] and any(max(abs(a-b) for a,b in zip(lk[0],q))>.01 for q in lk): s.kn=max(s.kn,math.ceil(sec/.60))
        n=s.kn;q=min(n-1,int(t/sec*n)) if n else 0
        for i in ((q,q+1) if n else (0,)):
            if i not in s.ks:
                cc=camf(i*sec/n if n else 0);pr=s.ks.get(i-1);T=s.t0+(i*sec/n if n else 0);k=lampk(T);s.ks[i]=pr if pr is not None and max(abs(a-b) for a,b in zip(cc,pr[3]))<1e-5 and pr[4]==k else (*s.bgk(cc,T),cc,k)
        for i in [i for i in s.ks if i<q]: del s.ks[i]
        A,B=s.ks[q],s.ks[q+1 if n else 0];cam=camf(t);c=s._c(cam,1.,1920,1080)
        if not hasattr(s,'c1'): s.c1=np.zeros((1080,1920,3),F);s.z1=np.zeros((1080,1920),F)
        a=(t/sec*n-q) if n else 0.;LIB.r3_warp(ptr(A[0]),ptr(A[1]),ptr(A[2]),ptr(B[0]),ptr(B[1]),ptr(B[2]),1920,1080,ptr(c),ctypes.c_float(a),ptr(s.c1),ptr(s.z1),1920,1080,2)
        if dyn: D=pack(dyn);fog=s._li(li);LIB.r3_draw(ptr(D),len(D),ptr(c),ptr(np.array(w.sun,F)),ptr(s.so),ctypes.c_float(s.span),ptr(fog),ptr(s.c1),ptr(s.z1),1920,1080,2,2,0)
        return s.post(s.c1,s.z1,1920,1080,dict(li,sat=1.02,bright=1.),foc,dof,mem,hud,cue)
def puff(F_,J,x,z,u,d,n=9,s=1.,seed=1): # 扬起来的土：很多层淡的软圆
    if not 0<u<1: return
    r=np.random.RandomState(seed);e=1-(1-u)**2.6;col=dict(HSN=(92,120,170),CKD=(140,176,212),QJN=(120,130,160),TJN=(150,140,130)).get(cur['lit'],(188,202,212))
    for i in range(n+4):
        px=x+d*(.10+.62*e*r.uniform(.3,1.2))*s;py=(.05+.30*e*r.uniform(.1,1.))*s*.8;p,k=J(px,py,z-.1*r.rand());R=k*r.uniform(.10,.20)*s*(.35+.9*e)*.62
        for m in (1.,.8,.62,.45,.28): F_.dot(*p,R*m,col,.085*(1-u)**1.2,False)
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
        s=film.SH[i];li=s['li'];world.SHOP[0]=dict(TJ=.52,PK=.50,DAY=.50,QJ=.46,CKD=.52,HSN=.34,QJN=.22,TJN=.28,SEA=.24).get('TJN' if li is film.TJN else NAME[id(li)],.16);cur.update(set=s['set'],lit='TJN' if li is film.TJN else NAME[id(li)],T=t);kit.V.t0=s['t0'];return r0(i,t)
    lib6.raw=raw;lib6.huaye=lambda *a:None
