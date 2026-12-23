# -*- coding: utf-8 -*-
"""特效：练气、拳风、打中、剑光、尘土、地上的圈。毛笔笔触，带颜色"""
import math,numpy as np,cv2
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
    def soft(s,x,y,q,c,a): # 一团软雾：边上化开，盖住后面
        x/=2;y/=2;q/=2; X0,X1=int(max(0,x-q)),int(min(HW,x+q)); Y0,Y1=int(max(0,y-q)),int(min(HH_,y+q))
        if X1<=X0 or Y1<=Y0 or a<=.01: return
        yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); m=np.clip(1-((xx-x)**2+(yy-y)**2)/q/q,0,1)**1.7*a; N=s.N[Y0:Y1,X0:X1];M=s.M[Y0:Y1,X0:X1]; N[:]=N*(1-m[...,None])+m[...,None]*np.array(c,np.float32); M[:]=M*(1-m)+m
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
def PAL2(c): return (AMB,CREAM) if c is GOLD else ((34,22,170),(130,120,250)) if c[2]>200 and c[0]<70 and c[1]<70 else (TEAL,PALE)
def burst(F,J,x,y,z,u,d=1,s=1.,seed=2,c=QI): # 打中：一下白光、放射的笔触、墨点、两道圈
    if not 0<=u<1: return
    o,k=J(x,y,z); rnd=np.random.RandomState(seed); e=out3(u)
    if u<.22: P=[]; m=9; [P.append(o+k*s*(.46 if j%2==0 else .15)*rnd.uniform(.8,1.25)*np.array([math.cos(j*math.pi/m),math.sin(j*math.pi/m)])) for j in range(2*m)]; n_,l_=PAL2(c); F.poly([o+(q-o)*1.28 for q in P],n_,.95*(1-u/.22)**.5,False); F.poly(P,l_,(1-u/.22)**.5,False)
    n_,l_=PAL2(c); F.glow(*o,k*.62*s,c,.55*(1-u)**2)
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
    n_,l_=PAL2(c); F.rib(P,k*w,n_,.62*a,False,ta=.95,tb=.05); F.rib(P,k*w*.42,l_,.92*a,False,ta=.95,tb=.05); F.rib(P,k*w*.6,c,.35*a,ta=.95,tb=.05)
def lines(F,a,seed,o): # 一两帧的速度线，从画面边上往中间收
    rnd=np.random.RandomState(seed)
    for i in range(46): t=rnd.uniform(0,6.28); v=np.array([math.cos(t),math.sin(t)]); r0=rnd.uniform(560,820); C=[o+v*np.array([1.35,.9])*(r0+j*90) for j in range(8)]; F.rib(C[::-1],rnd.uniform(5,16),CREAM,a*.8,False,ta=.1,tb=.9)
