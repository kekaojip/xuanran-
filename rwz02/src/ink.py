# -*- coding: utf-8 -*-
"""毛笔线画工具。坐标 1920×1080，2 倍渲染。"""
import numpy as np, subprocess, math, re
W,H,SC=1920,1080,2
class Ink:
    def __init__(s,seed=1): s.o=[];s.d=[];s.k=0;s.r=np.random.RandomState(seed)
    def add(s,t): s.o.append(t)
    def mark(s,name): s.m=getattr(s,'m',[]); s.m.append((len(s.o),name))   # 从这里起归入另一个部件（头、胳膊……）
    def id(s): s.k+=1; return f'i{id(s)%99991}_{s.k}'
    def lg(s,stops,x0,y0,x1,y1):
        i=s.id(); s.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}">'+''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a,c,o in [(*t,1)[:3] for t in stops])+'</linearGradient>'); return f'url(#{i})'
    def rg(s,stops,x,y,r):
        i=s.id(); s.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}">'+''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a,c,o in [(*t,1)[:3] for t in stops])+'</radialGradient>'); return f'url(#{i})'
    def fill(s,P,c,op=1,blur=0):
        f=''
        if blur: 
            n=f'bl{str(blur).replace(".","_")}'; t=f'<filter id="{n}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{blur}"/></filter>'
            if t not in s.d: s.d.append(t)
            f=f' filter="url(#{n})"'
        s.o.append(f'<path d="{pth(P)}" fill="{c}" opacity="{op:.3f}"{f}/>')
    def ln(s,P,w=1.6,c='#333',op=1,ta=.25,tb=.35,var=.25,wob=0):
        P=np.asarray(P,float)
        if len(P)<2: return
        if wob: P=P+smoothnoise(s.r,len(P),wob)
        s.o.append(f'<path d="{brush(P,w,ta,tb,var,s.r)}" fill="{c}" opacity="{op:.3f}"/>')
    def clip(s,P): i=s.id(); s.d.append(f'<clipPath id="{i}"><path d="{pth(P)}"/></clipPath>'); s.o.append(f'<g clip-path="url(#{i})">')
    def end(s): s.o.append('</g>')
    def shp(s,P,c,w=2,lc='#333',inner=None,lop=1,var=.35):
        s.fill(P,c)
        if inner: s.clip(P); inner(); s.end()
        if w: Q=np.vstack([P,P[:3]]); s.o.append(f'<path d="{brush(Q,w,0,0,var,s.r)}" fill="{lc}" opacity="{lop}"/>')
    def parts(s,fn,sc=SC,view=None): # 按 mark 拆成几张透明图：fn_部件名.png
        m=[(0,'base')]+getattr(s,'m',[])+[(len(s.o),None)]; o=s.o
        for (a,n),(b,_) in zip(m[:-1],m[1:]): s.o=o[a:b]; s.render(f'{fn}_{n}',sc,view)
        s.o=o
    def render(s,fn,sc=SC,view=None): # view=(x,y,宽) 只画这一块并放大到整幅，切近景用
        vx,vy,vw=view or (0,0,W)
        open(fn+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{round(W*sc)}" height="{round(H*sc)}" viewBox="{vx} {vy} {vw} {vw*H/W}"><defs>{"".join(s.d)}</defs>{"".join(s.o)}</svg>')
        subprocess.run(['rsvg-convert','--unlimited',fn+'.svg','-o',fn+'.png'],check=True)
def pth(P,close=True): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+('Z' if close else '')
def smoothnoise(r,n,a,k=5):
    m=max(2,n//k+2); g=r.normal(0,a,(m,2)); t=np.linspace(0,m-1,n); return np.stack([np.interp(t,range(m),g[:,i]) for i in (0,1)],1)
def brush(P,w,ta,tb,var,r):
    d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; n=np.stack([-d[:,1],d[:,0]],1)
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); t=L/max(L[-1],1e-6); ph=r.uniform(0,6.28,2)
    ww=1+var*(.6*np.sin(L/38+ph[0])+.4*np.sin(L/15+ph[1]))
    if ta>0: ww*=np.clip(t/ta,.1,1)**.7
    if tb>0: ww*=np.clip((1-t)/tb,.05,1)**.75
    h=(w*ww/2)[:,None]; return pth(np.vstack([P+n*h,(P-n*h)[::-1]]))
def cr(txt,st=4,close=False,T=None):
    """'x,y x,y! …' Catmull-Rom；! 表示尖角"""
    if isinstance(txt,str):
        Q=[];C=[]
        for a in txt.split(): C.append(a.endswith('!')); Q.append([float(v) for v in a.rstrip('!').split(',')])
    else: Q=[list(q[:2]) for q in txt]; C=[len(q)>2 and bool(q[2]) for q in txt]
    Q=np.array(Q,float); n=len(Q); out=[]; m=n if close else n-1
    if T: Q=np.array([T(*q) for q in Q])
    for i in range(m):
        a,b=Q[i],Q[(i+1)%n]; p=Q[(i-1)%n] if (close or i>0) else a; q=Q[(i+2)%n] if (close or i+2<n) else b
        ma=(b-p)*.5; mb=(q-a)*.5; l=np.linalg.norm(b-a)
        for mm in (ma,mb):
            k=np.linalg.norm(mm)
            if k>l: mm*=l/k
        if C[i]: ma=(b-a)*.9
        if C[(i+1)%n]: mb=(b-a)*.9
        k=max(2,int(l/st)); t=np.linspace(0,1,k+1)[:-1,None]
        out.append((2*t**3-3*t**2+1)*a+(t**3-2*t**2+t)*ma+(-2*t**3+3*t**2)*b+(t**3-t**2)*mb)
    if not close: out.append(Q[-1:])
    return np.vstack(out)
def hx(c): return np.array([int(c[i:i+2],16) for i in (1,3,5)],float)
def mix(a,b,t): v=hx(a)*(1-t)+hx(b)*t; return '#%02x%02x%02x'%tuple(int(max(0,min(255,round(q)))) for q in v)
