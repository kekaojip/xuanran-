# -*- coding: utf-8 -*-
import numpy as np
exec(open('sfx_open.py').read().split('def drain(')[0]) if 0 else None
from realsfx import Track, SR
from kit import T as T0_, TOTAL
def T(b,f=0.): return T0_(b+3,f)
from scipy.signal import butter, sosfilt
rng=np.random.default_rng(3); tt=lambda d:np.arange(int(d*SR))/SR
def flt(x,k,f,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
def nrm(x,p=.9): return (x/(np.abs(x).max()+1e-9)*p).astype(np.float32)
def crack(d=1.8): # 炸雷：先脆后闷
    t=tt(d); n=rng.standard_normal(len(t)); a=flt(n,'highpass',1800)*np.exp(-t*38); b=flt(n,'bandpass',[180,1800])*np.exp(-t*9); c=flt(rng.standard_normal(len(t)),'lowpass',130)*np.exp(-t*2.4)*3.2
    for q in (.05,.09,.16): i=int(q*SR); b[i:]+=flt(rng.standard_normal(len(t)-i),'bandpass',[400,4000])*np.exp(-t[:len(t)-i]*30)*.5
    return nrm(a*.9+b+c)
def rumble(d=3.): t=tt(d); n=flt(rng.standard_normal(len(t)),'lowpass',110,4); e=np.interp(t,np.linspace(0,d,14),np.r_[0,rng.uniform(.35,1,12),0]); return nrm(n*e)
def buzz(d,f0=95): # 电流滋滋
    t=tt(d); s=np.sign(np.sin(2*np.pi*f0*t+2*np.sin(2*np.pi*3.1*t))); g=(rng.uniform(0,1,int(d*28)+2)>.35).astype(float); g=np.interp(t,np.arange(len(g))/28,g); n=flt(rng.standard_normal(len(t)),'bandpass',[1500,7500]); e=np.minimum(1,np.minimum(t/.05,(d-t)/.08)); return nrm((flt(s,'bandpass',[300,5000])*.35+n*.8)*g*e)
def zipn(d,a,b): t=tt(d); f=np.geomspace(a,b,len(t)); return nrm((np.sin(2*np.pi*np.cumsum(f)/SR)*.4+flt(rng.standard_normal(len(t)),'bandpass',[900,6000])*.7)*np.sin(np.pi*t/d)**.8)
def ding(f=1320,d=.9): t=tt(d); y=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(2*np.pi*3.01*f*t))*np.exp(-t/.28)*np.minimum(1,t/.002); return nrm(y)
def chord(d=3.): t=tt(d); return nrm(sum(np.sin(2*np.pi*f*t*(1+.0008*np.sin(5*t)))*g for f,g in ((220,.6),(330,.5),(440,.5),(554,.35),(660,.3),(880,.2)))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/1.2))
def rainn(d): t=tt(d); n=rng.standard_normal(len(t)); return nrm(flt(n,'bandpass',[700,9000])*.7+flt(rng.standard_normal(len(t)),'bandpass',[200,900])*.5)
S=Track(TOTAL); A=Track(TOTAL); p=S.put
# 0 开场
l=T(-3,.36); p(zipn(l,1500,250),0,.7); p('挥动',.05,.6,.7); p('身体倒地',l,1.); p('木板震',l,.5); p('软东西落地',l+.02,.7); p('布料',T(-3,.74),.5)
a_,b_=T(-2,.12),T(-1,.70)
for i in range(0,91,3): p(ding(700*1.0125**i,.25),a_+(b_-a_)*(i/91)**(1/1.35),.17)
p(chord(2.2),T(-1,0),.4); p(ding(1568,1.4),b_,.5); p(ding(2093,1.4),b_+.04,.3)
# 1
z0=T(0); h=T(1,.30); p(crack(1.2),z0,.6,1.3); p(buzz(h-z0),z0,.45); p(zipn(.5,400,1600),T(0,.75),.5); p(crack(),h,1.); p(buzz(.5,130),h,.6); p('身体倒地',h+.42,.9); p('木板震',h+.42,.4); p('布料',T(2,.8),.4)
for i in range(16): p('脚步_石板',T(4,.08)+i*.09+rng.uniform(0,.04),.22,rng.uniform(.9,1.2))
# 2
p(zipn(1.2,900,300),T(5,.1),.5,.8); p('衣服摩擦',T(5,.5),.4); p(ding(523,1.2),T(5,.8),.35); p('软东西落地',T(5,.8),.7); p('挥动',T(7,.55),.5); p('挥动',T(7,.72),.6,.8)
# 3
for k in range(4): p(ding(880*1.122**(k*2),.7),T(9,.25+.12*k),.32)
p(ding(990,.4),T(10,.55),.3); p(ding(1480,.5),T(11,.75),.45)
for i in range(3): p('木头_中',T(11,.75)+i*.3,.18,1.7)
# 4
j=T(14,.42); p('衣服摩擦',T(14,.24),.4); p('挥动',j,.7,.8); p(zipn(.5,2200,500),T(14,.30),.6); p(buzz(T(15,.62)-T(14,.3)),T(14,.30),.45); p('软东西落地',j+.95,.9); p('脚步_石板',j+.95,.6)
h=T(15,.62); p(zipn(.4,500,2400),h-.4,.5); p(crack(1.3),h,.75,1.15); p('火',h+.1,.5); p('纸',T(16,.25),.7,1.3); p('纸',T(16,.31),.5,1.5)
# 5
S.steps('脚步_石板',T(17),T(17,.45),.2,.55); p('布料',T(17,.5),.8); p('拳打中_轻',T(17,.52),.35)
a,b=T(17,.97),T(18,.80); p(zipn(.4,2400,600),a,.6); p(buzz(b-a),a,.5); p(zipn(b-T(18,.3),350,1500),T(18,.3),.5); p(crack(),b,1.,1.05); p('拳打中_重',b,.7); p(buzz(.5,150),b,.6); p('挥动',b+.05,.8,.6); p('身体倒地',b+.55,1.); p('木板震',b+.55,.5)
# 6
p('拔刀',T(20,.42),.9); p(ding(2400,.8),T(20,.52),.25); S.steps('脚步_石板',T(20,.75),T(21,.55),.42,.35)
p('布料',T(21,.66),.6); p('拳打中_轻',T(21,.67),.35); p('布料',T(21,.88),.6); p('拳打中_轻',T(21,.89),.35); p('衣服摩擦',T(23,.45),.5)
# 7
p(chord(3.6),T(24,.18),.55); p(ding(1318,1.6),T(24,.24),.4); p(ding(1760,1.6),T(24,.36),.3); p(ding(1046,1.),T(25,.02),.45)
# 8
p(rumble(3.),T(28,0),1.); p(crack(1.5),T(28,.02),.35,.7); p(zipn(.8,500,120),T(28,.34),.6)
p0,p1=T(29,.8),T(31,.45)
for i in range(0,91,2):
    ti=p0+(p1-p0)*((-.10+np.sqrt(.01+3.6*(i/91)))/1.8); p(ding(1900*.988**i,.22),ti,.16)
p('挥动',T(31,.45),.6); p(ding(1568,1.4),T(31,.5),.45)
# 9
a=T(33,.12); hd=T(33,.97); go=T(34,1)-.42; p(rumble(2.),a,.6); p(crack(1.),a,.45,.85); p(zipn(hd-a,2600,400),a,.5); p(buzz(hd-a),a,.5); p(buzz(go-hd-.45,70),hd,.32); p(crack(3.),go+.05,1.25,.8); p(rumble(2.5),go+.1,.8)
# 10
p('火',T(35,.1),.35); S.steps('脚步_石板',T(35,.35),T(35,.72),.3,.5); p('衣服摩擦',T(35,.72),.5)
for i in range(2): p(nrm(flt(rng.standard_normal(int(.16*SR)),'bandpass',[1500,6000])*np.sin(np.pi*np.linspace(0,1,int(.16*SR)))),T(35,.80)+i*.24,.28)
# 11
p(rumble(3.),T(37,.05),.8)
for i in range(40): p('脚步_泥地',T(37,.3)+i*.1+rng.uniform(0,.05),.2*(1-i/48),rng.uniform(.9,1.2))
r0=T(37,.3); rr=rainn(TOTAL-r0); rr*=np.minimum(1,np.arange(len(rr))/SR/1.2).astype(np.float32); A.put(rr,r0,.55); p(ding(1318,1.8),T(39,.15),.22); p(ding(1976,1.8),T(39,.35),.12)
A.put('环境_户外',0,.35); wd=nrm(flt(rng.standard_normal(int(r0*SR)),'bandpass',[90,480])*(.6+.4*np.sin(np.arange(int(r0*SR))/SR*.7))); A.put(wd,0,.22)
S.save('sfx.wav'); A.save('amb.wav'); print('ok',TOTAL)
