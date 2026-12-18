# -*- coding: utf-8 -*-
"""动作和特效样片：练气 → 出拳 → 推剑。python3 demo.py at 文件 秒… | seg 起 止 文件"""
import sys,os
from scipy.interpolate import PchipInterpolator
from sets3 import *
from rig import person_rig,hand
import rig
SS=2.4; K=1.75/300*300/185 # 小人格子单位→米
CH=['hx','hy','lean','tilt','sR','eR','stR','sL','eL','stL','fax','fay','fbx','fby','x','y']; BASE=dict(hx=0,hy=0,lean=0,tilt=0,sR=-.12,eR=-.35,stR=1,sL=.12,eL=-.30,stL=1,fax=-13,fay=0,fbx=13,fby=0,x=0,y=0)
LAG=dict(eR=.035,eL=.035,tilt=.05,hy=0.) # 小臂、头比身子慢半拍
class Act: # 关键姿势表：(秒, 改哪些关节)；没写的沿用上一个
    def __init__(s,x0,keys,faces,items):
        cur=dict(BASE,x=x0); T_=[];V=[]
        for t,d in keys: cur=dict(cur,**d); T_.append(t); V.append([cur[c] for c in CH])
        s.f=PchipInterpolator(T_,np.array(V,float),axis=0); s.t0,s.t1=T_[0],T_[-1]; s.faces=faces; s.items=items; s.sim()
    def at(s,t):
        g=lambda u:s.f(min(s.t1,max(s.t0,u))); b=dict(zip(CH,g(t)))
        for k,l in LAG.items():
            if l: b[k]=float(g(t-l)[CH.index(k)])
        w=math.sin(t*2.1); b['hy']+=.8*w; b['sR']+=.02*w; b['sL']-=.02*w; return b # 呼吸
    def sim(s,n=6): # 飘带和衣摆：一串小弹簧，跟着身子走，动作停了它还在荡
        dt=1/100; s.tl=[]; N=[None,None]; hem=hv=0.; px=None
        for i in range(int(s.t1/dt)+2):
            t=i*dt; b=s.at(t); A=[np.array([b['x']/K*s.d+b['hx']-20,-66+b['hy']-b['y']/K]),np.array([b['x']/K*s.d+b['hx']-15,-66+b['hy']-b['y']/K])]
            vx=0 if px is None else (b['x']/K*s.d+b['hx']-px)/dt; px=b['x']/K*s.d+b['hx']; hv+=(-190*(hem+np.clip(vx*.05,-15,15))-13*hv)*dt; hem+=hv*dt
            for k in (0,1):
                L=8.5-k
                if N[k] is None: P=np.array([A[k]+[-j*1.2,j*L] for j in range(n)]); N[k]=[P,P.copy()]
                P,Q=N[k]; V=(P-Q)*.965; Q=P.copy(); P=P+V+np.array([(-60-40*math.sin(t*2.3+k))*dt*dt*4,900*dt*dt*1.0]); P[0]=A[k]
                for _ in range(8):
                    for j in range(1,n):
                        d=P[j]-P[j-1]; l=math.hypot(*d)+1e-6; c=d*(1-L/l)
                        if j==1: P[j]-=c
                        else: P[j]-=c*.5; P[j-1]+=c*.5
                    P[0]=A[k]
                N[k]=[P,Q]
            s.tl.append((hem,[N[0][0]-A[0]+[-20,-66],N[1][0]-A[1]+[-15,-66]]))
    d=1
    def rig(s,t): b=s.at(t); h,tl=s.tl[min(len(s.tl)-1,max(0,int(t*100)))]; b.update(hem=float(np.clip(h,-16,16)),tail=tl,fA=(b['fax'],b['fay']),fB=(b['fbx'],b['fby'])); return b
    def face(s,t): return [f for u,f in s.faces if u<=t][-1]
    def pt(s,t,w='R'): # 手在世界里的位置
        b=s.at(t); _,(x,y),q=hand(*((16,-89) if w=='R' else (-17,-89)),b['s'+w],b['e'+w],b['st'+w]); x-=8*math.sin(q); y+=8*math.cos(q); c,n=math.cos(b['lean']),math.sin(b['lean']); X,Y=x*c-(y+57)*n+b['hx'],x*n+(y+57)*c-57+b['hy']; return b['x']+s.d*X*K,b['y']-Y*K
class Foe(Act): d=-1
def put_man(w,S,who,a,t,z,cam,out,**ex): # 每帧现画
    r_=a.rig(t); f=dict(people.LOOK.get(who,{}),**a.face(t)); it=a.items(t,r_); f.update(it); f.update(ex); f['rig']=r_; f['t']=t
    if f.get('eyes','open')=='open' and abs((t+.7)%3.3-1.6)<.06: f['eyes']='closed'
    f['contact']=0; q=svgimg(420,340,lambda g:person_rig(g,210,300,300,1,who,f),SS); k=1.75/300; tx=world_slot((who,round(t,3)),q); w.bill(tx,r_['x'],z,420*k,340*k,cam,y=r_['y']-40*k,ground=0,fl=1,L=(1.04,0),flip=a.d<0,piv=(0,40*k),out=out)
    sh=max(.35,1-r_['y']*.8); t_=bake('foot',120,30,lambda g:g.fill(np.array([[60+44*math.cos(a),15+6*math.sin(a)] for a in np.linspace(0,6.28,24)]),'#2b3a3c',.6,4),1.5); u=(r_['fax']+r_['fbx'])/2*K*a.d; w.quad([(r_['x']+u-.42*sh,.012,z+.12),(r_['x']+u+.42*sh,.012,z+.12),(r_['x']+u+.42*sh,.012,z-.12),(r_['x']+u-.42*sh,.012,z-.12)],t_,fl=4,L=(1,0),op=.8*sh,out=out)
import world
def world_slot(k,q): return world.live(k,lambda:q,30)
# ================= 特效 =================
HW,HH_=960,540
class Fx: # 亮的往上加，墨和尘土照常盖
    def __init__(s): s.A=np.zeros((HH_,HW,3),np.float32); s.N=np.zeros((HH_,HW,3),np.float32); s.M=np.zeros((HH_,HW),np.float32)
    def poly(s,P,c,a,add=True):
        P=np.round(np.array(P)*16/2).astype(np.int32)
        x0,y0=np.maximum(P.min(0)//16-2,0); x1,y1=np.minimum(P.max(0)//16+3,(HW,HH_))
        if x1<=x0 or y1<=y0 or a<=.01: return
        m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[P-np.array([x0,y0])*16],255,cv2.LINE_AA,4); m=m.astype(np.float32)/255*a
        if add: s.A[y0:y1,x0:x1]+=m[...,None]*np.array(c,np.float32)
        else: s.N[y0:y1,x0:x1]=s.N[y0:y1,x0:x1]*(1-m[...,None])+m[...,None]*np.array(c,np.float32); s.M[y0:y1,x0:x1]=s.M[y0:y1,x0:x1]*(1-m)+m
    def rib(s,C,w,c,a,add=True,ta=.5,tb=.15): # 一笔：两头尖
        C=np.array(C,float); 
        if len(C)<3: return
        D=np.gradient(C,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-6; u=np.linspace(0,1,len(C)); W=w*np.minimum(1,u/max(ta,1e-3))**.8*np.minimum(1,(1-u)/max(tb,1e-3))**.7; N=np.stack([-D[:,1],D[:,0]],1)*W[:,None]/2; s.poly(np.vstack([C+N,(C-N)[::-1]]),c,a,add)
    def dot(s,x,y,q,c,a,add=True): s.poly([(x+q*math.cos(t),y+q*math.sin(t)) for t in np.linspace(0,6.28,14)],c,a,add)
    def glow(s,x,y,q,c,a): # 软光
        x/=2;y/=2;q/=2; X0,X1=int(max(0,x-q)),int(min(HW,x+q)); Y0,Y1=int(max(0,y-q)),int(min(HH_,y+q))
        if X1<=X0 or Y1<=Y0 or a<=.01: return
        yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); d=np.clip(1-((xx-x)**2+(yy-y)**2)/q/q,0,1)**2.2; s.A[Y0:Y1,X0:X1]+=(d*a)[...,None]*np.array(c,np.float32)
    def done(s,im):
        if s.M.max()>0: m=cv2.resize(s.M,(1920,1080)); n=cv2.resize(s.N,(1920,1080)); im=im.astype(np.float32)*(1-m[...,None])+n
        else: im=im.astype(np.float32)
        if s.A.max()>0:
            q=cv2.resize(s.A,(480,270),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(q,(0,0),4)*.5+cv2.GaussianBlur(q,(0,0),14)*.5; A=cv2.resize(s.A,(1920,1080))+cv2.resize(g,(1920,1080)); A=255*(1-np.exp(-A/210)); im=im+A*(1-im/330) # 白天也看得见、不糊成一片
        return np.clip(im,0,255).astype(np.uint8)
QI=(205,205,70); QW=(255,255,235); GOLD=(40,150,245); TEAL=(190,176,48); PALE=(250,252,222); AMB=(60,160,240); CREAM=(205,240,255); INKC=(62,52,44); DUST=(150,186,204)
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def out3(x): x=min(1,max(0,x)); return 1-(1-x)**3
def proj(cam,x,y,z):
    X,Y,Z,yw,pt,f=cam; dx,dy,dz=x-X,y-Y,z-Z; a=dx*math.cos(yw)-dz*math.sin(yw); q=dx*math.sin(yw)+dz*math.cos(yw); u=dy*math.cos(pt)-q*math.sin(pt); d=max(.2,q*math.cos(pt)+dy*math.sin(pt)); return np.array([960+f*a/d,540-f*u/d]),f/d
def gather(F,J,x,z,t,a,r=1.5): # 练气：一缕缕气绕着身子转，收进丹田；a 强弱
    if a<=0: return
    o,k=J(x,.62,z); rnd=np.random.RandomState(5)
    for i in range(13):
        per=rnd.uniform(1.1,1.7); ph=rnd.uniform(0,1); u=(t/per+ph)%1; a0=rnd.uniform(0,6.28); h0=rnd.uniform(-.50,.22); R0=r*rnd.uniform(.75,1.15); C=[]
        for j in range(22):
            v=u-j*.017; v=max(0,v); R=R0*(1-v)**.85; th=a0+5.2*v+1.6*v*v; C.append(J(x+R*math.cos(th),.62+h0*(1-v)**1.2-.30*R*math.sin(th)*(1 if i%2 else -.6),z+.42*R*math.sin(th))[0])
        front=math.sin(a0+5.2*u)<.35; e=a*min(1,u/.15)*(1-ez((u-.86)/.14))*(1. if front else .35); C=C[::-1]; F.rib(C,k*.060,TEAL,e*.80,False,ta=.8); F.rib(C,k*.024,PALE,e*.95,False,ta=.8); F.rib(C,k*.05,QI,e*.35,ta=.8)
    F.glow(*o,k*(.36+.04*math.sin(t*7)),QI,a*.42); F.glow(*o,k*.12,QW,a*.55)
def ring(F,J,x,z,u,r,c=QI,a=1.,w=.07): # 贴地荡开的一圈
    if not 0<u<1: return
    R=r*out3(u); rnd=np.random.RandomState(8)
    for i in range(9): b=rnd.uniform(0,6.28); C=[J(x+R*math.cos(b+v),.03,z+.8*R*math.sin(b+v))[0] for v in np.linspace(0,rnd.uniform(.6,1.2),16)]; F.rib(C,J(x,0,z)[1]*w*(1-u)*rnd.uniform(.6,1.2),TEAL if c is QI else CREAM,a*(1-u)**.7,False,ta=.4,tb=.4)
def puff(F,J,x,z,u,d,n=9,s=1.,seed=1): # 脚下扬起的尘土，毛笔圈出来的小团
    if not 0<u<1: return
    rnd=np.random.RandomState(seed)
    for i in range(n): e=out3(u); X=x+d*rnd.uniform(.1,1.)*e*s; Y=.05+rnd.uniform(.02,.32)*e*s; p,k=J(X,Y,z-.1+rnd.uniform(-.1,.1)); q=k*rnd.uniform(.05,.12)*(.5+.8*e)*s; F.dot(*p,q,DUST,.55*(1-u),False); F.dot(p[0]-q*.2,p[1]-q*.25,q*.7,(196,222,234),.6*(1-u),False)
def burst(F,J,x,y,z,u,d=1,s=1.,seed=2,c=QI): # 打中：一下白光、放射的笔触、墨点、两道圈
    if not 0<=u<1: return
    o,k=J(x,y,z); rnd=np.random.RandomState(seed); e=out3(u)
    if u<.22: P=[]; m=9; [P.append(o+k*s*(.46 if j%2==0 else .15)*rnd.uniform(.8,1.25)*np.array([math.cos(j*math.pi/m),math.sin(j*math.pi/m)])) for j in range(2*m)]; n_,l_=(AMB,CREAM) if c is GOLD else (TEAL,PALE); F.poly([o+(q-o)*1.28 for q in P],n_,.95*(1-u/.22)**.5,False); F.poly(P,l_,(1-u/.22)**.5,False)
    n_,l_=(AMB,CREAM) if c is GOLD else (TEAL,PALE); F.glow(*o,k*.62*s,c,.55*(1-u)**2)
    for i in range(20):
        a=rnd.normal(0,1.0) if i%3 else rnd.uniform(0,6.28); v=np.array([math.cos(a)*d,math.sin(a)]); r0=k*s*(.12+.62*e)*rnd.uniform(.5,1.2); l=k*s*.42*(1-u)*rnd.uniform(.4,1.2); C=[o+v*(r0+l*j/7) for j in range(8)]; F.rib(C,k*.050*s*(1-u*.6),n_,(1-u)**.7,False,ta=.5,tb=.5); F.rib(C,k*.022*s*(1-u*.6),l_,(1-u)**.7,False,ta=.5,tb=.5)
    for i in range(16): a=rnd.normal(0,.9); v=np.array([math.cos(a)*d,math.sin(a)-.35])*rnd.uniform(.5,1.5); p=o+k*s*(v*e*.9+np.array([0,.9*u*u])); F.dot(*p,k*rnd.uniform(.008,.026)*(1-u*.7),INKC,.85*(1-u)**.5,False)
    for r_,w_ in ((.95,.05),(.6,.03)): C=[o+k*s*r_*e*np.array([.42*math.cos(v),math.sin(v)]) for v in np.linspace(-1.35+math.pi*(d<0),1.35+math.pi*(d<0),26)]; F.rib(C,k*w_*1.3*s*(1-u),n_,1-u,False,ta=.4,tb=.4); F.rib(C,k*w_*.6*s*(1-u),l_,1-u,False,ta=.4,tb=.4)
def wave(F,J,x,y,z,u,d=1,s=1.,cs=None): # 拳风：一弯月牙往前推
    if not 0<u<1: return
    o,k=J(x+d*.75*out3(u),y,z); R=k*s*(.22+.42*out3(u))
    for q,(r_,w_,c) in enumerate(((1.,.17,(cs or (TEAL,PALE))[0]),(1.,.07,(cs or (TEAL,PALE))[1]),(.76,.05,(cs or (TEAL,PALE))[0]))): C=[o+R*r_*np.array([d*(math.cos(v)-.55),math.sin(v)]) for v in np.linspace(-1.2,1.2,26)]; F.rib(C,k*w_*s*(1-u*.5),c,.85*(1-u)**1.1,False,ta=.5,tb=.5)
def trail(F,P,k,c=QI,a=1.,w=.16): # 一道光尾；P 旧→新 的屏幕点
    if len(P)<3: return
    n_,l_=(AMB,CREAM) if c is GOLD else (TEAL,PALE); F.rib(P,k*w,n_,.62*a,False,ta=.95,tb=.05); F.rib(P,k*w*.42,l_,.92*a,False,ta=.95,tb=.05); F.rib(P,k*w*.6,c,.35*a,ta=.95,tb=.05)
def lines(F,a,seed,o): # 一两帧的速度线，从画面边上往中间收
    rnd=np.random.RandomState(seed)
    for i in range(46): t=rnd.uniform(0,6.28); v=np.array([math.cos(t),math.sin(t)]); r0=rnd.uniform(560,820); C=[o+v*np.array([1.35,.9])*(r0+j*90) for j in range(8)]; F.rib(C[::-1],rnd.uniform(5,16),CREAM,a*.8,False,ta=.1,tb=.9)
# ================= 动作 =================
Z=7.5; PN,CL=3.46,6.55 # 打中、剑撞上刀
def S_(**k): return k
you=Act(-1.15,[(0,S_()),(.25,S_()),
 (.85,S_(hy=7,sR=-1.45,eR=-.25,sL=1.45,eL=.25,fax=-21,fbx=21,tilt=-.05)), # 两手往外撑开
 (1.45,S_(hy=1,sR=-2.35,eR=-.45,sL=2.35,eL=.45,tilt=-.12)), # 托过头顶
 (2.25,S_(hy=11,sR=-.75,eR=1.95,sL=.75,eL=-1.95,tilt=.08)),(2.62,S_(hy=12,sR=-.70,eR=1.95,sL=.70,eL=-1.95)), # 压到丹田
 (2.92,S_(hy=9,sR=.75,eR=-1.9,sL=-.85,eL=-1.0,fax=-24,fbx=22,tilt=0)), # 提拳到腰
 (3.24,S_(hy=17,hx=-11,lean=-.20,sR=1.15,eR=-2.15,sL=-1.25,eL=-.55,x=-1.25,fax=-26,fbx=18,tilt=.05)), # 往后蓄
 (PN-.03,S_(hy=13,hx=10,lean=.30,sR=-1.80,eR=-.02,stR=1.42,sL=.95,eL=-1.8,x=-.14,fax=-46,fay=-2,fbx=38,tilt=-.22)), # 送出去
 (PN+.05,S_(hx=12,lean=.33,sR=-1.86,stR=1.46)),(PN+.42,S_(hx=8,hy=12,lean=.26,sR=-1.72,stR=1.22,eR=-.12,fay=0)),
 (4.22,S_(hx=-2,hy=12,lean=.05,sR=-.75,eR=-1.0,stR=1,sL=.2,eL=-1.1,fax=-24,fbx=20,tilt=0)), # 收拳，屈膝
 (4.46,S_(x=-.85,y=.34,hy=-2,hx=-4,lean=-.10,sR=-1.1,eR=-.5,sL=.9,eL=-.4,fax=-20,fay=-8,fbx=12,fby=-12)), # 往后跳
 (4.70,S_(x=-1.55,y=0,hy=17,hx=0,lean=.12,sR=-.5,eR=-.8,sL=.6,eL=-.8,fax=-24,fay=0,fbx=22,fby=0,tilt=.08)),(4.95,S_(hy=5,lean=0,sR=-.35,eR=-1.0,sL=.5,eL=-1.5,tilt=0)),
 (5.45,S_(hy=3,lean=-.05,sR=-2.15,eR=-.35,sL=.55,eL=-1.7,tilt=-.10)), # 剑指挑起来
 (5.95,S_(hy=13,hx=-8,lean=-.14,sR=.35,eR=-2.2,sL=-.4,eL=-1.6,tilt=.04)), # 收到耳边
 (6.22,S_(hy=12,hx=8,lean=.22,sR=-1.66,eR=-.04,stR=1.25,sL=.9,eL=-1.4,fax=-34,fbx=30,tilt=-.14)),(6.60,S_(stR=1.12,lean=.18)), # 推出去
 (7.02,S_(lean=-.04,hx=-2,hy=9,sR=-2.1,eR=-.5,stR=1.,tilt=-.08)),(7.42,S_(lean=.16,hx=6,hy=12,sR=-1.35,eR=-.15,stR=1.12,tilt=-.02)), # 引着剑绕一圈
 (8.15,S_(lean=.12,sR=-1.4)),(8.75,S_(lean=0,hx=0,hy=1,sR=-.3,eR=-.6,stR=1,sL=.12,eL=-.3,fax=-13,fbx=13,tilt=0)),(9.8,S_())],
 [(0,S_(eyes='open',mouth='flat')),(.5,S_(eyes='closed',mouth='flat')),(2.85,S_(eyes='open',brow=-.8)),(3.2,S_(eyes='angry',mouth='flat')),(3.36,S_(eyes='angry',mouth='teeth')),(4.2,S_(eyes='open',brow=-.6)),(5.2,S_(eyes='open',brow=-.8)),(6.1,S_(eyes='angry',mouth='teeth')),(6.7,S_(eyes='open',brow=-.8,mouth='flat')),(8.3,S_(eyes='happy',mouth='smile'))],
 lambda t,r:dict(fR='palm' if t<2.78 else 'fist' if t<4.75 else 'jue' if t<8.5 else 'open',fL='palm' if t<2.78 else 'fist' if t<4.75 else 'open'))
def blade_(t): # 竹刀在空间里的方向：0 朝下 -90 朝前 -180 朝上
    k=[(0,-25),(2.9,-25),(3.25,-176),(PN,-178),(PN+.07,-205),(4.1,-170),(4.8,-30),(5.7,-35),(6.15,-205),(CL-.05,-100),(CL+.08,-112),(6.8,-40),(7.2,-60),(7.5,30),(8.2,35),(8.8,-25),(9.8,-25)]; return float(PchipInterpolator(*zip(*k))(t))
foe=Foe(1.18,[(0,S_()),(2.85,S_()),(3.25,S_(hy=11,lean=.06,sR=-1.05,eR=-.75,sL=-1.0,eL=-1.0,fax=-25,fbx=22)), # 横刀架住
 (PN,S_()),(PN+.07,S_(hy=13,hx=-9,lean=-.26,sR=-.75,eR=-1.25,sL=-.65,eL=-1.4,x=1.30,tilt=.14)),(PN+.62,S_(x=2.0,hy=15,lean=-.10,fax=-34,fbx=30,tilt=.05)), # 被顶着往后滑
 (4.3,S_(hy=6,hx=0,lean=0,sR=-.6,eR=-.6,sL=.1,eL=-.4,fax=-18,fbx=18,tilt=0)),(4.9,S_(hy=1,sR=-.2,eR=-.45)),(5.7,S_(hy=3)),
 (6.15,S_(hy=9,hx=-6,lean=-.12,sR=-2.35,eR=-.5,sL=.5,eL=-.8,fax=-24,fbx=20)),(CL-.04,S_(hx=7,lean=.16,sR=-1.35,eR=-.15,stR=1.12,sL=.8,x=1.82,tilt=-.08)),(CL+.10,S_(hx=3,lean=.04,sR=-1.45,eR=-.5,stR=1,x=1.90)), # 劈开飞剑
 (6.85,S_(sR=-.8,eR=-.6,lean=.08,hy=7,tilt=0)),(7.30,S_(hx=-8,hy=10,lean=-.24,sR=-1.15,eR=-1.3,sL=-1.3,eL=-1.0,x=2.0,tilt=.14,fax=-30)),(8.2,S_(lean=-.20)),(8.8,S_(hx=0,hy=1,lean=0,sR=-.25,eR=-.5,sL=.12,eL=-.3,fax=-13,fbx=13,tilt=0)),(9.8,S_())],
 [(0,S_(eyes='open',mouth='smile')),(2.95,S_(eyes='open',mouth='flat')),(PN,S_(eyes='strain',mouth='teeth')),(4.2,S_(eyes='wide',mouth='o')),(4.8,S_(eyes='happy',mouth='grin')),(5.6,S_(eyes='open',mouth='flat')),(6.2,S_(eyes='angry',mouth='teeth')),(6.75,S_(eyes='open',mouth='smile')),(7.15,S_(eyes='wide',mouth='o',sweat=1)),(8.55,S_(eyes='happy',mouth='grin'))],
 lambda t,r:dict(handR=zhudao(round(blade_(t)))))
foe.d=-1
SWK=[(4.95,-1.15,.10,0),(5.45,-.95,1.75,.2),(5.95,-1.05,1.45,0),(6.22,-.45,1.10,0),(CL,1.00,1.08,0),(6.78,.55,2.25,0),(7.02,-.35,2.35,0),(7.25,-.10,1.30,0),(7.42,1.30,1.12,0),(8.15,1.33,1.12,0),(8.75,-.85,1.15,0),(9.8,-.85,1.15,0)]
_s=np.array(SWK); SWX,SWY=PchipInterpolator(_s[:,0],_s[:,1]),PchipInterpolator(_s[:,0],_s[:,2])
from scipy.ndimage import gaussian_filter1d
_tt=np.arange(4.95,9.805,.005); _c=int(round((CL-4.95)/.005)); _xy=np.stack([SWX(_tt),SWY(_tt)],1); _xy=np.vstack([gaussian_filter1d(_xy[:_c+1],7,axis=0,mode='nearest'),gaussian_filter1d(_xy[_c+1:],13,axis=0,mode='nearest')]); _xy[_c-10:_c+1]+=(np.array([1.,1.08])-_xy[_c])*np.linspace(0,1,11)[:,None]; _d=np.array([1.,1.08])-_xy[_c+1]; _xy[_c+1:_c+25]+=_d*np.linspace(1,0,24)[:,None]
def spos(t): u=min(len(_xy)-1.001,max(0,(t-4.95)/.005)); i=int(u); p=_xy[i]+(_xy[i+1]-_xy[i])*(u-i); return float(p[0]),float(p[1])
def sang(t): # 升起时朝上，放平，飞的时候顺着路线，停下来指着对方
    if t<6.0: return 1.571*(1-ez((t-5.35)/.5))
    if t<CL: return 0.
    x0,y0=spos(t-.02); x1,y1=spos(t+.02); a=math.atan2(y1-y0,x1-x0); a=a if a>-.6 else a+2*math.pi; k=1-ez((t-7.30)/.14); return (a if t<7.2 or a>.1 else a+0)*k+(2*math.pi)*(1-k) if t<7.45 else 2*math.pi
# 真实时间 → 动作时间：打中那一下停顿几帧，剑停在鼻尖前放慢
HOLD=[(PN+.01,.13),(CL+.01,.11)]
def act(t):
    for a,h in HOLD:
        if t>a: t=max(a,t-h)
    return t
TOT=9.8+sum(h for _,h in HOLD)-.35
def real(a): return a+sum(h for b,h in HOLD if a>b)
CAMS=[(0,R0:=look_at(-.9,1.45,3.2,-.85,1.12,Z,1380)),(2.5,look_at(-.75,1.38,3.7,-.75,1.02,Z,1400)),(3.15,look_at(-.1,1.45,2.9,.05,1.15,Z,1380)),(4.1,look_at(.25,1.45,2.6,.35,1.15,Z,1380)),(5.4,look_at(.0,1.5,2.5,.1,1.3,Z,1380)),(7.0,look_at(.25,1.5,2.5,.3,1.3,Z,1380)),(7.9,look_at(.75,1.45,3.2,.85,1.22,Z,1400)),(9.6,look_at(.3,1.48,2.7,.3,1.2,Z,1380))]
def camf(t):
    k=CAMS
    for a,b in zip(k,k[1:]):
        if t<b[0]: return lerp_(a[1],b[1],ease((t-a[0])/(b[0]-a[0])))
    return k[-1][1]
W_=[None]; VG=[None]
def frame(rt):
    if W_[0] is None: w,S=hx_build(); w.flat=True; V=View(); V.clean=True; m=camf(4.5); W_[0]=(w,S,V,pack(w.T+hx_props(w,S,m)))
    w,S,V,st=W_[0]; t=act(rt); cam=camf(rt); out=[]; b=S['bing']
    put(w,S,'rope',PX+9,PZ,cam,out) if 0 else None
    put_man(w,S,'xun',foe,t,Z,cam,out); put_man(w,S,'you',you,t,Z-.05,cam,out)
    if t>4.95: x,y=spos(t); tx,aa,bb=S['sword']; w.bill(tx,x,Z-.12,aa*1.25,bb*1.25,cam,y=y-bb*.625,fl=32,key=-.14,rot=sang(t),piv=(0,bb*.625),out=out,L=(1.1,0))
    huaye(w,S,rt,cam,out,14); V.shot(w,st,camf,rt,TOT,out,DAY,every=.3,foc=4.6,dof=.8); J=lambda x,y,z:proj(cam,x,y,z); F=Fx(); yb=you.at(t); fb=foe.at(t); kz=J(0,1,Z)[1]
    # 练气
    q=ez((t-.45)/.6)*(1-ez((t-2.7)/.35)); gather(F,J,yb['x'],Z-.08,t,q); [ring(F,J,yb['x'],Z,(t-a)/.75,1.5) for a in (2.25,)]
    if .5<t<2.75: # 两只手带着一缕
        for h in 'RL': trail(F,[J(*you.pt(t-j*.022,h),Z-.1)[0] for j in range(16,-1,-1)],kz,a=.75*q,w=.11)
    # 气从丹田走到拳头上
    k=ez((t-2.75)/.35)*(1-ez((t-PN)/.25)); h,_=J(*you.pt(t),Z-.1); F.glow(*h,kz*.28,GOLD,.8*k); F.glow(*h,kz*.10,QW,.6*k)
    if 2.85<t<PN: [F.rib([h+kz*(.62*(1-u)+.10*j/9)*np.array([math.cos(a),math.sin(a)]) for j in range(10)],kz*.026,AMB,k*u,False,ta=.3,tb=.6) for i in range(9) for u in [((t*2.6+i*.37)%1)] for a in [i*2.4]]
    if PN-.14<t<PN+.12: trail(F,[J(*you.pt(t-j*.007),Z-.1)[0] for j in range(16,-1,-1)],kz,GOLD,1-max(0,t-PN)/.12,.24)
    hx_,hy_=you.pt(PN); since=rt-(PN+.01)
    if since>=-.02: burst(F,J,hx_+.12,hy_,Z-.2,(since+.02)/.42,1,1.15,c=GOLD); wave(F,J,hx_+.05,hy_,Z-.15,(t-PN)/.45,1,1.25,(AMB,CREAM)); ring(F,J,hx_,Z,(t-PN)/.6,1.7,QW,.8)
    for i in range(7): a=PN+.06+i*.075; puff(F,J,float(foe.at(a)['x'])-.25,Z-.1,(t-a)/.55,-.5,5,1.,i); puff(F,J,float(foe.at(a)['x'])+.28,Z-.1,(t-a)/.5,-.3,4,.8,i+20)
    puff(F,J,-.55,Z-.1,(t-PN+.12)/.5,-.8,9,1.1,3); puff(F,J,-1.55,Z-.1,(t-4.68)/.5,-.7,8,.9,5); puff(F,J,-1.55,Z-.1,(t-4.68)/.5,.7,8,.9,6)
    # 推剑
    if t>5.0: 
        n=int(min(22,(t-4.98)/.012)); x,y=spos(t); sp=math.hypot(x-spos(t-.04)[0],y-spos(t-.04)[1])/.04; trail(F,[J(*spos(t-j*.012),Z-.12)[0] for j in range(n,-1,-1)],kz,a=min(1,.25+sp/5),w=.10+.10*min(1,sp/7)); p,_=J(x,y,Z-.12); F.glow(*p,kz*.30,QI,.40)
        h,_=J(*you.pt(t),Z-.1); jj=ez((t-5.05)/.2)*(1-ez((t-8.5)/.3)); F.glow(*h,kz*.16,QI,.8*jj); trail(F,[J(*you.pt(t-j*.014),Z-.1)[0] for j in range(14,-1,-1)],kz,a=.55*jj,w=.07)
    wave(F,J,-.85,1.1,Z-.15,(t-6.20)/.38,1,1.1); ring(F,J,-1.3,Z,(t-6.18)/.5,1.2,QI,.8)
    if 6.15<t<CL+.1: trail(F,[J(*tipd(t-j*.010),Z-.1)[0] for j in range(18,-1,-1)],kz,(170,225,235),.8,.13)
    since=rt-(real(CL)-.0); since>=0 and burst(F,J,spos(CL)[0]+.1,spos(CL)[1],Z-.2,since/.36,-1,.85,9)
    if 7.42<t<8.5: e=(t-7.42); p,_=J(*spos(t),Z-.12); ring_v(F,p+np.array([kz*.22,0]),kz,e/.45); F.glow(*p,kz*.26,QI,.4+.2*math.sin(t*9))
    s1=rt-real(PN); s2=rt-real(CL); amp=15*math.exp(-s1*7)*(0<=s1<.8)+9*math.exp(-s2*8)*(0<=s2<.7); 
    if 0<=s1<.09: lines(F,1.,int(rt*25),J(hx_,hy_,Z)[0])
    dk=.26*q+.34*ez((t-2.9)/.3)*(1-ez((t-PN-.25)/.4))+.24*ez((t-5.1)/.3)*(1-ez((t-8.2)/.5)); src=V.out
    if dk>.01:
        if VG[0] is None: yy,xx=np.mgrid[0:270,0:480].astype(np.float32); VG[0]=np.clip(((xx-240)/300)**2+((yy-165)/190)**2,0,1)
        m=np.zeros((1080,1920),np.float32)
        for p_ in (yb,fb): (px,py),k=J(p_['x'],.85,Z); cv2.ellipse(m,(int(px),int(py-p_['y']*k)),(int(k*.50),int(k*1.02)),0,0,360,1,-1)
        m=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(480,270)),(0,0),9),(1920,1080)); D=dk*(.55+.45*cv2.resize(VG[0],(1920,1080)))*(1-.75*m); src=(src*(1-D)[...,None]*np.array([1.03,1.,.97],np.float32)).clip(0,255).astype(np.uint8)
    im=F.done(src)
    if amp>.3: n=rt*25; im=cv2.warpAffine(im,np.float32([[1,0,amp*math.sin(n*2.4)],[0,1,amp*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)
    return im
def ring_v(F,o,k,u):
    if 0<u<1: [F.rib([o+k*r_*out3(u)*np.array([.35*math.cos(v),math.sin(v)]) for v in np.linspace(a,a+2.4,24)],k*.04*(1-u),QW,1-u,ta=.4,tb=.4) for r_,a in ((.5,0),(.5,3.14),(.32,1.5))]
def tipd(t): x,y=foe.pt(t); a=math.radians(blade_(t)); return x+math.sin(a)*.85,y-math.cos(a)*.85
if __name__=='__main__':
    a=sys.argv[1]
    if a=='at':
        I=[cv2.putText(cv2.resize(frame(float(t)),(640,360),interpolation=cv2.INTER_AREA),t,(560,30),0,.7,(0,0,255),2) for t in sys.argv[3:]]
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,88])
    if a=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,92])
    if a=='seg':
        n0,n1=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p {sys.argv[4]}'.split(),stdin=subprocess.PIPE)
        for i in range(n0,min(n1,int(TOT*25))): p.stdin.write(frame(i/25).tobytes())
        p.stdin.close(); p.wait()
