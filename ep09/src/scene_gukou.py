# -*- coding: utf-8 -*-
"""样板场景：黄枫谷谷口。python3 scene_gukou.py 尺 | 全 | 近 | film"""
import sys,time
from parts import *
GZ=13.; EL=.48 # 山门离路口 13 米
def ground(g): # 石板路：宽 3.2 米，一直通到台阶。格子 20×20 米，x -10..10，z -4..16
    X=lambda x:(x+10)*U; Z=lambda z:(16-z)*U; z1=GZ-2.2-.6
    g.fill(np.array([[X(-1.75)+r.normal(0,7),Z(z)] for z in np.linspace(z1,-4,50)]+[[X(1.75)+r.normal(0,7),Z(z)] for z in np.linspace(-4,z1,50)]),'#7f8462',1,8); paving(g,X(-1.6),X(1.6),Z(z1),Z(-4),.7*U,.6*U,1.1*U,STC,.28)
    for s in (-1,1):
        z=-4
        while z<z1: l=r.uniform(.8,1.4); e=min(z1,z+l); slab(g,[[X(s*1.72)-.11*U,Z(e)+3],[X(s*1.72)+.11*U,Z(e)+3],[X(s*1.72)+.11*U,Z(z)-3],[X(s*1.72)-.11*U,Z(z)-3]],'#c9c2a4',1.3,mossy=.5); z+=l
    for _ in range(420): mleaf(g,X(r.normal(1.6,3.2)),Z(r.uniform(-3,11)),r.uniform(7,12),r.uniform(0,6.28),YL[r.randint(6)],'#7a4420',.8)
def build():
    w=World(); S=small(); turf(w); w.quad([(-10,0,16),(10,0,16),(10,0,-4),(-10,0,-4)],t_grass('ground',20,20,1.05,ground),fl=2)
    w.quad([(-1.6,.004,32),(1.6,.004,32),(1.6,.004,GZ+2.2),(-1.6,.004,GZ+2.2)],t_slabs('inner',3.2,16.8,.7,sc=.8),fl=2); st=t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1))
    for k in range(22): w.box(-3,3,.16*k,.16*k+.16,32+k*.36,32.5+k*.36,st)
    gatehouse(w,0,GZ,S); wall(w,-11.6,-3.7,GZ,S); wall(w,3.7,11.6,GZ,S); return w,S
def props(w,S,cam): # 立牌：一个镜头摆一次
    out=[]; q=np.random.RandomState(12)
    for k,x,z,s in (('pine',-8.2,17.5,1.),('maple',8.0,16.8,1.),('maple',-13.5,20,1.1),('maple',13.6,14.5,.9),('pine',-5.4,27,1.),('pine',6.2,27,1.05),('pine',17,24,1.1),('pine',-18,15,1.1),('maple',-8,36,1.1),('maple',10.5,38,1.1),('pine',3,47,1.1),('pine',-16,42,1.2),('maple',22,40,1.2)): tree(w,k,x,z,cam,out,s)
    for k,x,z,s in (('rock',-4.7,10.4,.8),('rock2',4.9,10.2,.85),('rock',-8.6,9.4,1.1),('rock2',8.4,8.2,1.2),('rock2',3.2,2.6,.6),('rock',-4.4,2.2,.7)): put(w,S,k,x,z,cam,out,s,y=-.05)
    for _ in range(760):
        x,z=q.uniform(-11,11),q.uniform(-2,16)
        if abs(x)<1.95 or (abs(x)<4 and z>GZ-2.4): continue
        put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,out,q.uniform(.6,1.15),y=-.01,fl=0)
    for x in np.linspace(-3.6,3.6,24):
        if abs(x)>1.85: put(w,S,'tuft',x,GZ-2.26,cam,out,.8,fl=0)
    for x in (-1.75,1.75): put(w,S,'lantern',x,GZ-1.62,cam,out,y=2.60,fl=0,L=(1.05,0),key=-.1)
    mountains(w,out); return out
def leaves(w,S,t,cam,out,n=34):
    q=np.random.RandomState(3)
    for k in range(n): T=q.uniform(6,11); u=((t+q.uniform(0,T))%T)/T; put(w,S,'leaf',q.uniform(-5,9)-1.8*u,q.uniform(.5,13),cam,out,y=6*(1-u),fl=0,rot=u*9*q.choice([-1,1]),piv=(0,.065))
# 镜头：眼高 1.5～1.8 米；想让人大就走近，不放大人
WIDE=(look_at(3.5,1.85,-1.9,-.15,2.15,11,1400),look_at(2.9,1.75,-.9,-.15,2.10,11,1400)); NEAR=(look_at(.75,1.45,1.35,-.35,1.50,9,1450),look_at(.65,1.44,1.65,-.35,1.50,9,1450))
if __name__=='__main__':
    w,S=build(); w.flat=True; V=View(); st0={} # flat=True 配 V.shot 快渲
    def static(k,cam): 
        if k not in st0: st0[k]=pack(w.T+props(w,S,cam))
        return st0[k]
    def shot(t):
        wide=t<4; camf=(lambda u:lerp_(*WIDE,ease(u/4))) if wide else (lambda u:lerp_(*NEAR,u/2.4)); u=t if wide else t-4; cam=camf(u); out=[]; nod=ease((t-2.2)/.35)-ease((t-2.9)/.35); stun=t>3.6
        w.man('qing',-1.0,4.4,cam,out,t=t,eyes='open' if stun else 'happy',mouth='flat' if stun else 'smile',brow=.8*stun,sweat=stun,look=(0,0),armL=-.75,armR=.1,handL=people.hilt,tilt=.22*nod)
        w.man('you',.25,GZ-1.5,cam,out,y=EL,flip=True,L=(.90,0),t=t,blink=1,brow=1,mouth='o',sweat=1,armR=-.55,armL=-.6,handR=people.broom,look=(2,0))
        leaves(w,S,t,cam,out); return V.shot(w,static(wide,camf(0)),camf,u,4 if wide else 2.4,out,foc=7. if wide else 3.6,hud='第35天 · 好感35%',cue='谷外那个想杀你的人' if t<2 else '今天早上冲你点了点头' if wide else '点完他自己先愣住了')
    for a in sys.argv[1:]:
        t0=time.time()
        if a=='尺': # 标尺图：同一个人站在各处，检查门、墙、树、台阶的大小
            V.clean=True; cam=look_at(5.2,2.0,-3.4,-.3,2.3,11,1250); out=[]
            for x,z,y in ((-1.,2,0),(-1.,5,0),(-1.,8,0),(0.9,GZ-1.5,EL),(-6,GZ-1.,0),(-2.6,GZ-2.0,EL),(0,28,0),(7.2,15.6,0),(5.4,GZ-1,0)): w.man('dizi',x,z,cam,out,y=y)
            cv2.imwrite('标尺图.jpg',V.draw(w,static('r',cam),out,cam,foc=10,dof=0)); V.clean=False
        elif a=='全': cv2.imwrite('check_全.jpg',shot(2.7))
        elif a=='近': cv2.imwrite('check_近.jpg',shot(5.2))
        elif a=='film': film('gukou.mp4',lambda i:shot(i/25),160)
        print(a,round(time.time()-t0,2),'秒')
