# -*- coding: utf-8 -*-
"""镜头工具箱：时间轴、走位、数字特写"""
import sys,json,gc,os
from sets3 import *
from world import _tx
from people import blade,hold,fing,hilt,broom,vase
BT=json.load(open(os.environ.get('BEATS','beats.json')))['shots']; E_=[b['end'] for b in BT]; CUES=json.load(open(os.environ.get('STORY','story.json')))['cues']; TOTAL=E_[-1]
_MP=[tuple(zip(*b.get('map',[[0,0],[1,1]]))) for b in BT] # 镜头里写的比例按旧稿算，配音回来后逐小句对到新时间
def T(b,f=0.):
    b=min(b,len(E_)-1); a=E_[b-1] if b else 0.
    if 0<f<1: f=float(np.interp(f,*_MP[b]))
    return a+(E_[b]-a)*f
SH=[]
class C:
    def M(s,who,x,z,**o): ph=sum(map(ord,who))%7+x; o.setdefault('rot',.010*math.sin(s.t*1.7+ph)); o.setdefault('blink',(x*1.37+z)%3); s.w.man(who,x,z,s.cam,s.out,t=s.t,**o)
    def B(s,p,x,z,y=2.15,a=1.): s.w.bar(p,x,z,s.cam,s.out,y=y,a=a)
    def P(s,k,x,z,sz=1.,y=0.,**o):
        if k=='stone': o['fl']=32; o.setdefault('L',(1.06,0))
        put(s.w,s.S,k,x,z,s.cam,s.out,sz,y=y,**o)
    def at(s,b,f=0.): return s.T-T(b,f) # 离第 b 句 f 处过了几秒
    def on(s,b,f=0.,d=.3): return ease(s.at(b,f)/d)
    def post(s,f,*a): s.fx.append((f,a))
def flat(w,t,x0,x1,z0,z1,y,out,fl=36,L=(1,0),key=-.1,op=1.): w.quad([(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)],t,fl=fl,L=L,key=key,out=out,op=op)
# ---------- 画面上的数字和特写 ----------
def ov(V,im,x,y,a=1.):
    h,w=im.shape[:2]; x,y=int(x),int(y); X0,Y0=max(0,x),max(0,y); X1,Y1=min(1920,x+w),min(1080,y+h)
    if X1<=X0 or Y1<=Y0 or a<=0: return
    im=im[Y0-y:Y1-y,X0-x:X1-x]; d=V.out[Y0:Y1,X0:X1]; al=im[...,3:].astype(np.float32)/255*a; d[:]=np.clip(d*(1-al)+im[...,:3]*a+.5,0,255).astype(np.uint8)
_ic={}
def pic(key,w,h,draw,sc):
    if key not in _ic: _ic[key]=svgimg(w,h,draw,sc)
    return _ic[key]
def soften(V,a=1.,k=.62): # 背景虚化压暗，给特写做底
    q=cv2.resize(V.out,(480,270),interpolation=cv2.INTER_AREA); q=cv2.resize(cv2.GaussianBlur(q,(0,0),5),(1920,1080),interpolation=cv2.INTER_LINEAR); q=cv2.convertScaleAbs(q,alpha=k); cv2.addWeighted(q,a,V.out,1-a,0,V.out)
SF='font-family="Noto Serif CJK SC" font-weight="900"'
def counter(V,n,tot,lab,a=1.,bump=0.): # 右上角的秒数
    n=int(n)
    def d(g):
        g.add('<circle cx="110" cy="104" r="84" fill="#22302f" opacity=".86"/><circle cx="110" cy="104" r="76" fill="none" stroke="#e2c994" stroke-width="3"/>'); q=max(0.,min(.9999,n/tot)); X,Y=110+66*math.sin(q*6.28319),104-66*math.cos(q*6.28319)
        if q>0: g.add(f'<path d="M110 38A66 66 0 {1 if q>.5 else 0} 1 {X:.2f} {Y:.2f}" fill="none" stroke="#d9784f" stroke-width="9" stroke-linecap="round"/>')
        g.add(f'<text x="110" y="131" {SF} font-size="76" text-anchor="middle" fill="#fff6de">{n}</text><rect x="22" y="196" width="176" height="40" rx="8" fill="#22302f" opacity=".86"/><text x="110" y="225" {SF} font-size="27" text-anchor="middle" fill="#f0dcae">{lab}</text>')
    im=pic(('cnt',n,tot,lab),220,244,d,1.15); ov(V,im,1920-im.shape[1]-34,34,a)
def bignum(V,n,a): im=pic(('big',n),360,360,lambda g:g.add(f'<text x="180" y="286" {SF} font-size="320" text-anchor="middle" fill="#fff6de" stroke="#7a2c20" stroke-width="14" paint-order="stroke">{n}</text>'),1.); ov(V,im,1330,250,a)
def cells(V,n,tot,fall=0.): # 35 格的长条，花掉的往下掉
    im=pic('cells',1500,140,lambda g:g.add('<rect x="6" y="20" width="1488" height="100" rx="26" fill="#efe6cf" stroke="#33282b" stroke-width="6"/>'),1.); ov(V,im,210,360); cw=1440/tot; c1=pic(('c1',tot),cw,76,lambda g:g.add(f'<rect x="3" y="3" width="{cw-6}" height="70" rx="8" fill="#d9784f" stroke="#8a3d24" stroke-width="2.5"/>'),1.)
    left=tot
    for i in range(tot):
        if i<n: ov(V,c1,240+i*cw,392)
        else:
            k=(tot-1-i)/(tot-n); p=fall*1.9-k*.9
            left-=p>.22
            if p<=0: ov(V,c1,240+i*cw,392)
            elif p<1: ov(V,c1,240+i*cw+14*math.sin(i*2.1)*p,392+520*p*p,1-p**2)
    im=pic(('cl',left),700,130,lambda g:g.add(f'<text x="350" y="92" {SF} font-size="84" text-anchor="middle" fill="#fff6de" stroke="#33282b" stroke-width="10" paint-order="stroke">还剩 {left} 格</text>'),1.); ov(V,im,610,215)
def palm(V,n,dead,a,dy=0.): # 摊开的手心
    soften(V,a,.55)
    def d(g):
        g.shp(cr('60,420! 250,300 360,318 330,440 170,560! 60,560!',3,True),g.lg([(0,'#a99d86'),(1,'#7a705e')],60,300,330,560),6,'#33282b',lambda:[g.ln(cr([[90+i*60,330+i*4],[120+i*60,430],[110+i*56,540]],4),3,'#4f463a',.7) for i in range(4)])
        g.shp(cr('270,296! 345,300 372,330 348,450! 300,462! 320,380',3,True),'#d8cdb4',5,'#33282b')
        P=cr('340,318 440,250 560,226 700,222 820,236 846,262 826,286 742,290 852,296 884,322 862,350 758,346 850,362 872,390 846,414 742,402 812,426 822,450 794,470 690,458 560,480 430,470 350,440',6,True); g.shp(P,g.lg([(0,'#fffdf4'),(.7,'#f4eedd'),(1,'#dccfb4')],560,220,600,480),6,'#33282b'); [g.ln(cr(q,5),3.4,'#b9a888',.9,.1,.5) for q in ([[742,290],[690,296],[650,300]],[[758,346],[700,348],[656,350]],[[742,402],[690,400],[650,396]],[[440,290],[520,330],[540,420]],[[470,270],[580,300],[640,360]])]
        g.shp(cr('430,262 452,196 500,168 538,186 532,230 506,262',5,True),'#fffdf4',6,'#33282b')
        for i in range(n): x=520+i*(260/max(1,n-1))-(0 if n>1 else 0); stone(g,x*.82+80,340+(i%2)*44,44,3+i,dead)
    im=pic(('palm',n,dead),960,600,d,1.35); ov(V,im,330,160+dy,a)
def tk(b0,f0,b1,f1,st,li,cams,hud=None,fade=.0,dof=.8,every=.32,jie=False): # jie：接着上一镜的动作切，姿势和速度都接上。cams: (句,比例,相机,对焦距离)
    def dec(fn): SH.append(dict(t0=T(b0,f0),t1=T(b1,f1),b=b0,set=st,li=li,cams=[(T(b,f),c,d) for b,f,c,d in cams],A=cams[0][2],fn=fn,hud=hud,fade=fade,dof=dof,every=every,jie=jie)); return fn
    return dec
def track(s,t):
    k=s['cams']
    if t<=k[0][0]: return k[0][1],k[0][2]
    for a,b in zip(k,k[1:]):
        if t<b[0]: u=ease((t-a[0])/(b[0]-a[0])); m=list(b[1]); m[3]=a[1][3]+(m[3]-a[1][3]+math.pi)%(2*math.pi)-math.pi; return lerp_(a[1],m,u),a[2]+(b[2]-a[2])*u
    return k[-1][1],k[-1][2]
def way(c,*p): # 走位：(句,比例,x,z[,y]) 一串点，返回 x,z,y,在不在走,往哪边
    q=[(T(a[0],a[1]),a[2],a[3],a[4] if len(a)>4 else 0.) for a in p]
    def at(t):
        if t<=q[0][0]: return q[0][1:]
        for a,b in zip(q,q[1:]):
            if t<b[0]: u=(t-a[0])/(b[0]-a[0]); u=u*u*(3-2*u)*.35+u*.65; return tuple(m+(n-m)*u for m,n in zip(a[1:],b[1:]))
        return q[-1][1:]
    x,z,y=at(c.T); X,Z,_=at(c.T+.06); return x,z,y,math.hypot(X-x,Z-z)>.012,(1 if X>x+.002 else -1 if X<x-.002 else 0)
def has(c,b,f0,f1): return T(b,f0)<=c.T<T(b,f1)
def say(c,*r,e='flat'): return 'talk' if any(has(c,*x) for x in r) else e # 说话的时候张嘴
def osc(c,w=2.,a=.1,p=0.): return a*math.sin(c.t*w+p)
BW,BH=664,374
def _mask():
    y,x=np.mgrid[0:BH,0:BW].astype(np.float32); cx,cy=BW/2-.5,BH/2-.5; th=np.arctan2((y-cy)/cy,(x-cx)/cx); r=(np.abs((x-cx)/cx)**4.2+np.abs((y-cy)/cy)**4.2)**(1/4.2); lim=.955+.018*np.sin(th*9)+.012*np.sin(th*14+1); d=(lim-r)*BH/2; return np.clip(d/2+.5,0,1),np.clip((7-d)/2+.5,0,1)*np.clip(d/2+.5,0,1)
MK,ED=_mask()
def proj(cam,x,y,z):
    X,Y,Z,yw,pt,f=cam; dx,dy,dz=x-X,y-Y,z-Z; a=dx*math.cos(yw)-dz*math.sin(yw); q=dx*math.sin(yw)+dz*math.cos(yw); u=dy*math.cos(pt)-q*math.sin(pt); d=q*math.cos(pt)+dy*math.sin(pt); d=max(.2,d); return 960+f*a/d,540-f*u/d
