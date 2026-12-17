# -*- coding: utf-8 -*-
"""场景部件：贴图 t_*（尺寸都用米）+ 搭建函数。新建筑照 gatehouse 的写法，尺寸从 SIZE 取"""
from world import *
from world import _tx
import nature,build
from nature import *
from build import cloudscroll,chiwen,beast,lerp,WD,TL
r=np.random.RandomState(7)
def rect(w,h): return np.array([[0,0],[w,0],[w,h],[0,h]],float)
def paving(g,x0,x1,y0,y1,row,wmin,wmax,cols,mossy=.3,lw=1.35,fill='#74775f'): # 一行行石板
    g.fill(np.array([[x0,y0],[x1,y0],[x1,y1],[x0,y1]]),fill); y=y0; k=0
    while y<y1-4:
        h=min(row*r.uniform(.85,1.15),y1-y); h=y1-y if y1-y-h<row*.4 else h; x=x0; k+=1; first=k%2
        while x<x1-4:
            w=r.uniform(wmin,wmax)*(.55 if first else 1); first=0; w=x1-x if x1-x-w<wmin*.5 else min(w,x1-x); j=lambda:r.normal(0,1.6); slab(g,[[x+2+j(),y+2+j()],[x+w-2+j(),y+2+j()],[x+w-2+j(),y+h-2+j()],[x+2+j(),y+h-2+j()]],cols[r.randint(len(cols))],lw,mossy=mossy); x+=w
        y+=h
def t_slabs(n,w,h,row,c=STC,moss=.3,sc=1.4,wm=(.4,.85)): return bake(n,w*U,h*U,lambda g:paving(g,0,w*U,0,h*U,row*U,wm[0]*U,wm[1]*U,c,moss,1.3),sc,len(n))
def t_grass(n,w,h,sc=1.2,extra=None,cols=('#a9b583',['#8aa06c','#c6c590','#7f9868','#b9b27c'])): # 草地底色；extra(g) 再画路。四边自动淡出，外面垫一张 turf
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),cols[0])
        for _ in range(int(w*h*.6)): x,y=r.uniform(0,W_),r.uniform(0,H_); q=r.uniform(60,260); g.fill(np.array([[x+q*math.cos(t),y+q*.7*math.sin(t)] for t in np.linspace(0,6.28,16)]),cols[1][r.randint(4)],r.uniform(.15,.4),26)
        for _ in range(int(w*h*18)): x,y=r.uniform(0,W_),r.uniform(0,H_); s=r.uniform(5,13); a=r.uniform(-.6,.6); g.ln(np.array([[x,y],[x+s*a*.5,y-s*.6],[x+s*a,y-s]]),1.5,['#6f8a5c','#8aa066','#b9b878','#5f7f56'][r.randint(4)],r.uniform(.4,.9),.05,.7,0)
        if extra: extra(g)
    def fade(q): h_,w_=q.shape[:2]; y,x=np.mgrid[0:h_,0:w_].astype(np.float32); m=np.clip(np.minimum(np.minimum(x,w_-1-x),np.minimum(y,h_-1-y))/(w_*.08),0,1); return np.dstack([q[...,:3],(m*255).astype(np.uint8)])
    return bake(n,W_,H_,d,sc,3,fade)
def turf(w,c='#a3b07c',c2=('#8aa06c','#c6c590')): # 远处的大草地
    t=bake('turf',400,400,lambda g:(g.fill(rect(400,400),c),[g.fill(np.array([[x+60*math.cos(t),y+30*math.sin(t)] for t in np.linspace(0,6.28,14)]),k,.3,14) for x,y,k in zip(r.uniform(0,400,14),r.uniform(0,400,14),list(c2)*7)]),1); w.grid(lambda a,b:(-60+120*a,-.03,60-75*b),1,1,t,fl=2)
def t_wood(n,w,h,c,vert=True,edge=True,planks=0):
    def d(g):
        W_,H_=w*U,h*U; g.fill(rect(W_,H_),g.lg([(0,mix(c,'#ffe2ac',.10)),(1,mix(c,'#2a1c24',.14))],0,0,0,H_))
        for _ in range(int(26+w*h*34)):
            if vert: x=r.uniform(0,W_); a=r.uniform(-.1,.8)*H_; L=r.uniform(.1,.5)*H_; P=[[x,a],[x+r.normal(0,1.5),a+L/2],[x,a+L]]
            else: y=r.uniform(0,H_); a=r.uniform(-.1,.8)*W_; L=r.uniform(.08,.4)*W_; P=[[a,y],[a+L/2,y+r.normal(0,1.2)],[a+L,y]]
            g.ln(cr(P,5),r.uniform(.6,1.2),WD['l'],r.uniform(.25,.6),.3,.5,.2)
        for i in range(1,planks): q=i/planks; g.ln(np.array([[q*W_,0],[q*W_,H_]] if vert else [[0,q*H_],[W_,q*H_]],float),1.8,WD['l'],.85,0,0)
        if edge: [g.ln(np.array(q,float),2.6,WD['l'],.95,0,0) for q in ([[1,0],[1,H_]],[[W_-1,0],[W_-1,H_]],[[0,1],[W_,1]],[[0,H_-1],[W_,H_-1]])]
    return bake(n,w*U,h*U,d,1.4,len(n)+3)
def t_tiles(w=4.,h=2.4,sp=.22): # 瓦坡，横向 w 米，一垄 sp 米
    w,h,sp=w*U,h*U,sp*U; n=round(w/sp); sp=w/n
    def d(g):
        g.fill(rect(w,h),g.lg([(0,mix(TL['a'],'#f6dfae',.10)),(1,TL['b'])],0,0,0,h))
        for _ in range(40): x,y=r.uniform(0,w),r.uniform(0,h); g.fill(np.array([[x+r.uniform(30,80)*math.cos(t),y+r.uniform(20,60)*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#7f9a5e','#a9b98a','#33505a','#c9bf94'][r.randint(4)],r.uniform(.12,.3),9)
        for i in range(n):
            x=(i+.5)*sp; a=sp*.27; v=r.uniform(-.1,.14); c=mix(TL['a'],'#f6dfae' if v>0 else '#20343c',abs(v))
            for y in np.arange(0,h,.14*U): g.ln(cr([[x+a,y],[x+sp*.5,y+6],[x+sp-a,y]],2),1,TL['l'],.55,0,0)
            g.fill(np.array([[x+a,0],[x+a+7,0],[x+a+7,h],[x+a,h]]),'#1d3036',.35,1.2); g.fill(np.array([[x-a,0],[x+a,0],[x+a,h],[x-a,h]]),g.lg([(0,mix(c,'#f4e6bf',.10)),(.3,mix(c,'#fff6d8',.42)),(.62,c),(1,mix(c,TL['l'],.45))],x-a,0,x+a,0)); [g.ln(np.array([[x+q,0.],[x+q,h]]),1.5,TL['l'],.9,0,0) for q in (-a,a)]
            for y in np.arange(r.uniform(0,20),h,.26*U): g.ln(cr([[x-a,y],[x,y+6.5],[x+a,y]],2),1.4,TL['l'],.85,0,0)
    return bake('tiles',w,h,d,1.4)
def t_eave(w=4.,sp=.22): # 瓦当、滴水
    w,sp=w*U,sp*U; h=.22*U; n=round(w/sp); sp=w/n
    def d(g):
        g.fill(rect(w,9),TL['b'])
        for i in range(n+1): x=i*sp; g.shp(cr([[x-sp*.28,4,1],[x-sp*.18,17],[x,30,1],[x+sp*.18,17],[x+sp*.28,4,1]],2,True),mix(TL['a'],'#e9dcb0',.3),1.3,TL['l'])
        for i in range(n):
            x=(i+.5)*sp; th=np.linspace(0,6.28,20)
            for q,c,l in ((12.5,mix(TL['a'],'#f3e3b6',.5),1.6),(6.5,mix(TL['b'],'#f3e3b6',.25),1)): E=np.stack([x+q*np.cos(th),14+q*np.sin(th)],1); g.fill(E,c); g.ln(E,l,TL['l'],.95,0,0)
    return bake('eave',w,h,d,2)
def t_dou(w,h=.5,n=8): # 斗拱一条
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),'#8b7560'); g.fill(rect(W_,H_*.35),'#3a2a2c',.6,6); k_=H_/65
        for i in range(n):
            x=W_*(i+.5)/n
            for k,(a,c) in enumerate(((17,'#5d8078'),(34,'#a8704f'),(54,'#5d8078'))): a*=k_; y=H_-(13+k*15)*k_; g.shp(np.array([[x-a,y-12*k_],[x+a,y-12*k_],[x+a*.82,y+1],[x-a*.82,y+1]]),mix(c,'#fff0c8',.12),1.6,'#2c3436'); g.ln(np.array([[x-a+3,y-9.5*k_],[x+a-3,y-9.5*k_]]),1.3,'#f0dcae',.8,0,0)
    return bake(f'dou{w:g}',W_,H_,d,1.6)
def t_raft(w,n): # 檐下椽子
    W_=w*U; return bake(f'raft{w:g}',W_,170,lambda g:(g.fill(rect(W_,170),'#4a322c'),[(g.fill(np.array([[x-5,0],[x+5,0],[x+5,170],[x-5,170]]),'#8d6247'),g.ln(np.array([[x+5,0.],[x+5,170]]),1.3,'#2a1c1c',.9,0,0),g.ln(np.array([[x-5,0.],[x-5,170]]),.9,'#2a1c1c',.6,0,0)) for x in [(i+.5)*W_/n for i in range(n)]]),1.2)
def t_beam(w,h=.34): # 彩画额枋
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),'#5d8078'); [g.ln(np.array([[0,y],[W_,y]]),2.2,c,.95,0,0) for y,c in ((1,'#2a3b3c'),(H_-1,'#2a3b3c'),(7,'#d9e3c4'),(H_-7,'#d9e3c4'))]
        for s in (-1,1):
            for q in (.40,.215): X=W_*(.5+s*q); a=W_*.047; g.shp(cr([[X-a,H_/2],[X,H_*.2],[X+a,H_/2],[X,H_*.8]],2,True),'#c9b27a',1.5,'#2a3b3c'); cloudscroll(g,X,H_/2,H_*.30,'#7a3b2e',1.5,s)
            for q in (.335,.322,.15,.137): X=W_*(.5+s*q); g.ln(np.array([[X,2.],[X,H_-2]]),2,'#e6d29c',.95,0,0)
    return bake(f'beam{w:g}',W_,H_,d,1.8)
def t_sign(text,w,h,bg='#21454a',ink_='#f0cf82',vert=False): # 匾
    W_,H_=w*U,h*U
    def d(g):
        g.shp(np.array([[2,2],[W_-2,2],[W_-2,H_-2],[2,H_-2]]),'#a8794c',3,'#3a221a'); b=min(W_,H_)*.13; g.shp(np.array([[b,b],[W_-b,b],[W_-b,H_-b],[b,H_-b]]),bg,2.2,'#10242a'); n=len(text)
        for k,c in enumerate(text):
            x,y,z=(W_/2,H_*(.10+.80*(k+.5)/n),min(W_*.62,H_*.8/n)) if vert else (W_*(.08+.84*(k+.5)/n),H_*.5,min(H_*.60,W_*.84/n)); [g.add(f'<text x="{x+a:.1f}" y="{y+z*.36+a:.1f}" font-family="Noto Serif CJK SC" font-weight="900" font-size="{z:.1f}" text-anchor="middle" fill="{q}">{c}</text>') for a,q in ((2,'#0c1c20'),(0,ink_))]
    return bake('sign_'+text,W_,H_,d,2)
def t_door(w=1.1,h=3.0,c='#7d4636'): # 钉门扇
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),c); [g.ln(np.array([[x,0.],[x,H_]]),1.7,WD['l'],.8,0,0) for x in np.linspace(0,W_,6)]; [g.ln(np.array([[0.,y],[W_,y]]),2.6,WD['l'],.95,0,0) for y in (1,H_-1)]
        for _ in range(50): x=r.uniform(0,W_); a=r.uniform(0,.8*H_); g.ln(np.array([[x,a],[x,a+r.uniform(20,110)]]),1,WD['l'],.4,.3,.5)
        for i in range(4):
            for j in range(8): th=np.linspace(0,6.28,12); x,y=W_*(i+.5)/4,H_*(j+.5)/8; g.shp(np.stack([x+6*np.cos(th),y+6*np.sin(th)],1),'#d6b36a',1.6,WD['l'])
    return bake('door',W_,H_,d,1.4)
def t_ridge():
    w,h=4*U,.36*U
    def d(g):
        g.fill(rect(w,h),mix(TL['a'],'#e9dcb0',.18)); g.fill(rect(w,h*.3),mix(TL['a'],'#fff2cc',.5)); [g.ln(np.array([[0.,y],[w,y]]),l,TL['l'],.9,0,0) for y,l in ((1.5,2.8),(h*.3,1.4),(h*.78,1.3),(h-1.5,2.6))]
        for i in range(14): cloudscroll(g,w*(i+.5)/14,h*.54,14,TL['l'],1.3,1 if i%2 else -1)
    return bake('ridge',w,h,d,1.6)
# ---------- 立牌贴图 ----------
TREE=dict(pine=(6.*1.36,9.),maple=(6.*1.21,8.)) # 宽、高（米）
def t_tree(kind):
    w,h=6*U,6.6*U; gx=w/2
    def pine(g):
        c=g.lg([(0,'#9a6b50'),(1,'#6a4638')],gx-60,0,gx+60,0); lc='#33211e'
        for P,w0 in (([[gx+4,600],[gx+130,520],[gx+260,500],[gx+400,440]],40),([[gx-10,760],[gx-140,690],[gx-270,690],[gx-400,640]],42),([[gx+14,430],[gx-120,350],[gx-250,330]],34),([[gx+10,330],[gx+120,270],[gx+220,262]],28)): limb(g,cr(P,4),w0,7,c,lc)
        limb(g,cr([[gx-14,h+4],[gx-6,1100],[gx+24,930],[gx-12,740],[gx+14,560],[gx+26,400],[gx-6,260],[gx+10,140]],5),92,26,c,lc,lw=2.6)
        for a in ((10,110,170,52),(230,236,120,42),(130,268,110,38),(-250,300,140,46),(-130,322,100,36),(300,462,130,44),(410,410,110,38),(170,500,110,36),(-290,650,140,46),(-420,600,100,36),(-160,672,100,34),(60,170,130,44)): pad(g,gx+a[0],a[1],a[2],a[3],s=30)
    def maple(g):
        c='#7b5a48'; lc='#33211e'
        for a in ((-200,300,170,110,260),(190,270,180,120,260),(0,170,200,110,260)): clump(g,gx+a[0],a[1],a[2],a[3],a[4],15)
        limb(g,cr([[gx,h+4],[gx-12,1090],[gx+10,900],[gx-6,760]],4),86,48,c,lc,'m',2.5)
        for P,w0 in (([[gx,800],[gx-90,640],[gx-200,500],[gx-260,380]],36),([[gx,800],[gx+80,620],[gx+190,480],[gx+240,350]],36),([[gx,790],[gx+6,600],[gx-30,420],[gx,260]],34),([[gx-120,600],[gx-240,560],[gx-330,520]],18),([[gx+110,590],[gx+230,560],[gx+340,500]],18)): limb(g,cr(P,4),w0,7,c,lc,'m')
        for a in ((-300,480,130,80,200),(310,470,130,80,200),(-220,360,150,92,260),(230,340,150,92,260),(-60,250,160,100,280),(90,220,150,90,260),(0,400,130,74,180),(-380,400,90,60,120),(390,390,90,60,120),(0,120,140,70,200)): clump(g,gx+a[0],a[1],a[2],a[3],a[4],15)
    return bake(kind,w,h,pine if kind=='pine' else maple,1.2,5)
def small(): # 小件：名字→(贴图, 宽米, 高米)
    D={}; fl=lambda g:(grass(g,55,52,26,14),[[g.fill(np.array([[x+4*math.cos(k*1.257)+3.1*math.cos(t),y+3.4*math.sin(k*1.257)+2.6*math.sin(t)] for t in np.linspace(0,6.28,9)]),c) for k in range(5)]+[g.fill(np.array([[x+1.7*math.cos(t),y+1.5*math.sin(t)] for t in np.linspace(0,6.28,8)]),'#e0b040')] for x,y,c in ((24,26,'#fbf6e0'),(48,18,'#fbf6e0'),(70,30,'#f0d8dc'),(88,22,'#fbf6e0'),(38,36,'#f0d8dc'))])
    D['tuft']=(bake('tuft',90,70,lambda g:grass(g,45,66,52,16),2,3),.36,.28); D['tuft2']=(bake('tuft2',120,60,lambda g:(grass(g,40,56,38,12),grass(g,78,57,44,12,('#6f9460','#a9ab68','#d0c98c'))),2,4),.40,.20); D['flower']=(bake('flw',110,56,fl,2.2,8),.42,.21)
    D['rock']=(bake('rock',260,170,lambda g:rock(g,130,150,104,118,'#a3a692',3),2,5),1.35,.88); D['rock2']=(bake('rock2',260,130,lambda g:(rock(g,90,116,70,74,'#b3b19b',11),rock(g,180,120,56,50,'#9aa08f',14)),2,6),1.35,.68)
    def lan(g):
        T=lambda p,q:(60+p*1.15,14+q*1.15); g.ln(np.array([[60,0],[60,20.]]),2,WD['l'],1,0,0); g.fill(np.array([T(48*math.cos(t),32+48*math.sin(t)) for t in np.linspace(0,6.28,20)]),'#ffcf78',.3,9); g.shp(cr('-13,6! 13,6! 25,20 26,38 14,54! -14,54! -26,38 -25,20',2,True,T),g.rg([(0,'#fff1b8'),(.45,'#f2a557'),(1,'#b9482f')],60,52,36),2,'#5a2018'); [g.ln(cr(f'{k*13},6 {k*27},29 {k*14},54',3,T=T),1.1,'#8a3424',.8,0,0) for k in (-.66,-.33,0,.33,.66)]; [g.shp(np.array([T(-14,y),T(14,y),T(13,y+6),T(-13,y+6)]),'#c9a055',1.4,'#5a2018') for y in (2,53)]; [g.ln(cr(f'{k*1.6},60 {k*2.2},74 {k*2.2+1.5},88',3,T=T),1.5,'#b9482f',.95,.05,.5) for k in range(-3,4)]
    D['lantern']=(bake('lantern',120,125,lan,2.2),.98,1.02); D['chi']=(bake('chi',130,130,lambda g:chiwen(g,[48,118],104,1,mix(TL['a'],'#e9dcb0',.3),TL['l']),2),1.15,1.15)
    def vine(g):
        for x in range(8,380,14):
            if r.rand()<.3: continue
            L=r.uniform(14,90)*(.45+.55*math.sin(x*.05)**2); C=cr([[x,0],[x+r.uniform(-4,4),L*.5],[x+r.uniform(-7,7),L]],3); g.ln(C,1.3,'#3f5f45',.9,0,.5)
            for q in C[::2]:
                for sg in (-1,1): a=sg*r.uniform(.5,1.3)+math.pi/2; s=r.uniform(4,7); e=q+[s*1.7*math.cos(a),s*1.5*math.sin(a)]; m=(q+e)/2; nn=np.array([-(e-q)[1],(e-q)[0]])*.36; Pp=cr([list(q)+[1],m+nn,list(e)+[1],m-nn],2,True); g.fill(Pp,['#5f8f5f','#7fa668','#4a7855','#b4b660'][r.randint(4)]); g.ln(np.vstack([Pp,Pp[:1]]),.8,'#2f4d3a',.8,0,0,0)
    D['vine']=(bake('vine',380,110,vine,1.6,9),2.,.58); D['leaf']=(bake('leaf',40,40,lambda g:mleaf(g,20,20,17,1,YL[1],'#7a4420',1),2),.13,.13); return D
def soft(n,col='#f8f2dc',seed=0,w=512,h=160): # 雾片
    if n in _tx: return _tx[n]
    q=np.random.RandomState(seed); a=np.zeros((h,w),np.float32)
    for o in range(4): a+=cv2.resize(q.rand(5*2**o+1,4*2**o+1).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.5**o
    a=(a-a.min())/(a.max()-a.min()); y,x=np.mgrid[0:h,0:w]; m=np.clip(a*1.15-.1,0,1)*np.sin(np.pi*x/w)**.6*np.sin(np.pi*np.clip(y/h,0,1))**1.3; c=hx(col)[::-1]; return reg(n,np.dstack([m[...,None]*c,m*255]).round().astype(np.uint8))
def put(w,S,k,x,z,cam,out,s=1.,y=0.,**o): t,a,b=S[k]; w.bill(t,x,z,a*s,b*s,cam,y=y,out=out,**o)
def tree(w,kind,x,z,cam,out,s=1.): a,b=TREE[kind]; w.bill(t_tree(kind),x,z,a*s,b*s,cam,out=out)
# ---------- 远山 ----------
def _far(g):
    for a in [(120,250,640,90),(345,128,660,92),(455,235,640,70),(640,300,650,100),(765,226,650,70),(1010,180,650,96),(1190,262,660,120),(1480,230,660,130),(1720,200,660,96)]: mass(g,*a,'#a3c0bf','#7d9fa3','#e6ebdf',1.0,seed=int(a[0]),dens=.35,tree=.25)
def _mid(g):
    for a,s in [((255,330,790,84),5),((40,205,820,130),8),((560,222,800,96),12),((655,392,800,84),27),((850,372,800,104),21),((1010,470,820,110),33),((1300,300,810,96),41),((1540,400,810,100),44),((1800,260,810,110),47)]: mass(g,*a,'#6fa093','#3f6f70','#e9ecdc',1.35,seed=s,dens=.75,tree=.8,ochre='#b5b896')
def _near(g):
    for a,s in [((420,452,900,104),41),((150,520,930,150),52),((735,560,920,120),61),((1180,500,920,120),66),((1560,470,920,130),69)]: mass(g,*a,'#4f8a7a','#25524f','#e9ebda',1.7,seed=s,dens=1.,tree=1.1,ochre='#bfae84')
def mountains(w,out,x=0.,near=True): # 远中近三层石峰 + 雾；距离 150、95、58 米
    for nm,f,z,W_ in (('m_far',_far,150,236),('m_mid',_mid,95,150),('m_near',_near,58,92))[:3 if near else 2]:
        t=bake(nm,1920,1080,f,1.2,4); H_=W_*1080/1920
        for k in (-1,0,1): x0=x-W_/2+k*W_*.90; zz=z+k*k; w.quad([(x0,H_*.70,zz),(x0+W_,H_*.70,zz),(x0+W_,-H_*.30,zz),(x0,-H_*.30,zz)],t,(1,0,0,1) if k else (0,0,1,1),4,1,0,(.98,0),out)
    for nm,z,W_,h,y,sd in (('fA',120,340,34,-12,3),('fB',76,250,21,-8,5),('fC',44,170,9,-4.,8),('fD',32,90,3.4,-1.3,9)): w.quad([(x-W_/2,y+h,z),(x+W_/2,y+h,z),(x+W_/2,y,z),(x-W_/2,y,z)],soft(nm,seed=sd),fl=4,op=.95,L=(1,0),out=out)
# ---------- 建筑 ----------
def hiproof(w,cx,cz,ax,bz,rx,ye,yr,lift=.55,ux=None,uz=None,S=None): # 庑殿顶：半宽 半深 正脊半长 檐高 脊高；ux,uz 檐下墙体半宽半深
    def ry(x,z): dx,dz=abs(x),abs(z); a=dz/bz; b=max(0,(dx-rx)/(ax-rx)); s=max(a,b); q=min(a,b)/max(s,1e-6); return ye+(yr-ye)*max(0,1-s)**1.5+lift*s**4*q**4
    def R(x,z,u=0): b=max(0,(abs(x)-rx)/(ax-rx)); a=abs(z)/bz; q=min(a,b)/max(a,b,1e-6); k=1+.07*max(a,b)**4*q**4; return (cx+x*k,ry(x,z)+u,cz+z*k)
    tl,ev=t_tiles(),t_eave(); rp=2*ax/4.; ux=ux or ax-.9; uz=uz or bz-.9; rf=t_raft(8.,44); wrap=lambda v:v # 贴图 4 米宽，按格子拆开避免跨边
    nx=max(2,round(rp))*9; nz_=max(2,round(2*bz/4.))*9; U_=lambda i,n,per:((i*per/n)%1.)
    def strip(f,n,per,m,t,fl,key=0.,vv=lambda b:b): # 横向平铺
        for i in range(n):
            u0=(i*per/n)%1.; w.grid(lambda a,b,i=i:f((i+a)/n,b),1,m,t,fl,key,uv=lambda a,b,u0=u0:(min(1,u0+a*per/n),vv(b)))
    pa=max(1,round(2*ax/4.)); pb=max(1,round(2*bz/4.)); na,nb=pa*9,pb*9
    for s in (-1,1):
        strip(lambda a,b:(lambda X:R(X,s*bz*max(b,(abs(X)-rx)/(ax-rx) if abs(X)>rx else 0)))((a*2-1)*ax),na,pa,11,tl,3); strip(lambda a,b:(lambda Z:R(s*(rx+(ax-rx)*max(b,abs(Z)/bz)),Z))((a*2-1)*bz),nb,pb,11,tl,3)
        strip(lambda a,b:(lambda p:(p[0],p[1]+.05-.22*b,p[2]+s*.008))(R((a*2-1)*ax,s*bz)),na,pa,1,ev,2,-.05); strip(lambda a,b:(lambda p:(p[0]+s*.008,p[1]+.05-.22*b,p[2]))(R(s*ax,(a*2-1)*bz)),nb,pb,1,ev,2,-.05)
        w.grid(lambda a,b:(lambda p:((1-b)*p[0]+b*(cx+(a*2-1)*ux),(1-b)*(p[1]-.07)+b*ye,(1-b)*p[2]+b*(cz+s*uz)))(R((a*2-1)*ax,s*bz)),30,1,rf,fl=2); w.grid(lambda a,b:(lambda p:((1-b)*p[0]+b*(cx+s*ux),(1-b)*(p[1]-.07)+b*ye,(1-b)*p[2]+b*(cz+(a*2-1)*uz)))(R(s*ax,(a*2-1)*bz)),24,1,rf,fl=2)
    rg=t_ridge()
    for o in (-.10,.10): w.quad([(cx-rx-.15,yr+.34,cz+o),(cx+rx+.15,yr+.34,cz+o),(cx+rx+.15,yr-.10,cz+o),(cx-rx-.15,yr-.10,cz+o)],rg)
    w.quad([(cx-rx-.15,yr+.34,cz+.1),(cx+rx+.15,yr+.34,cz+.1),(cx+rx+.15,yr+.34,cz-.1),(cx-rx-.15,yr+.34,cz-.1)],rg,(0,0,1,.2))
    for sx in (-1,1):
        for sz in (-1,1):
            f=lambda a,b,o:(lambda p:(p[0]+o*sz*.7,p[1]+.26-.32*b+.16*a**12,p[2]-o*sx*.7))(R(sx*(rx+(ax-rx)*min(a*1.03,1.03)),sz*bz*min(a*1.03,1.03)))
            for o in (-.08,.08): w.grid(lambda a,b:f(a,b,o),18,1,rg)
            w.grid(lambda a,b:f(a,0,-.08+.16*b),18,1,rg,uv=lambda a,b:(a,b*.25))
    if S:
        for x,fl in ((cx-rx-.02,False),(cx+rx+.02,True)): t,a,b=S['chi']; w.quad([(x-a/2,yr+.16+b,cz-.12),(x+a/2,yr+.16+b,cz-.12),(x+a/2,yr+.16,cz-.12),(x-a/2,yr+.16,cz-.12)],t,(1,0,0,1) if fl else (0,0,1,1),key=-.1)
def steps(w,x0,x1,z,n,t,run=.34,rise=.16): # 从 z 往镜头方向下 n 级
    for k in range(n,0,-1): w.box(x0,x1,0,rise*k,z-run*(n-k+1),z-run*(n-k),t)
def wall(w,x0,x1,z,S,h=2.4,vine=True): # 石墙带瓦帽
    t=t_slabs('wall',4.,2.4,.36,['#b4b3a0','#8fa08e','#cdbf98','#9a9f9a','#d8d2b8'],.35); n=max(1,round((x1-x0)/4.)); L=(x1-x0)/n
    for i in range(n):
        a,b=x0+i*L,x0+(i+1)*L; w.box(a,b,0,h,z-.22,z+.22,t)
        for s in (-1,1): w.quad([(a-.02,h+.34,z),(b+.02,h+.34,z),(b+.02,h-.02,z+s*.46),(a-.02,h-.02,z+s*.46)],t_tiles(),(0,0,1,.24))
        w.quad([(a,h+.04,z-.465),(b,h+.04,z-.465),(b,h-.18,z-.465),(a,h-.18,z-.465)],t_eave())
        if vine: w.quad([(a+.2,h-.05,z-.24),(b-.5,h-.05,z-.24),(b-.5,h-1.0,z-.24),(a+.2,h-1.0,z-.24)],S['vine'][0],key=-.02)
def gatehouse(w,cx,cz,S,text='黄枫谷'): # 山门：柱距 5.8 米，梁底 3.6，脊 6.6；台基 3 级
    EL=.48; pw,pz=2.9,1.6; side=t_slabs('plat_s',6,EL,EL,['#a9ab98','#b7b39c','#9ba092'],.7,wm=(.6,1.1)); top=t_slabs('plat_t',6,4.4,.7,wm=(.6,1.1)); w.box(cx-3.7,cx+3.7,0,EL,cz-2.2,cz+2.2,side,top=top); st=t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1))
    steps(w,cx-1.8,cx+1.8,cz-2.2,2,st); red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); stone=t_slabs('base',1.6,.2,.2,['#c4c0a8'],0)
    for x in (-pw,pw):
        for z in (-pz,pz): w.cyl(cx+x,cz+z,.40,EL,EL+.16,stone,r1=.36); w.cyl(cx+x,cz+z,.32,EL+.16,EL+.28,stone); w.cyl(cx+x,cz+z,.22,EL+.26,3.95,red)
    br=t_wood('beam2',4.6,.3,'#8d5a40',False); bm=t_beam(6.4)
    for z,t in ((-pz,bm),(pz,br)): w.box(cx-pw-.3,cx+pw+.3,3.60,3.94,cz+z-.12,cz+z+.12,t,br)
    for x in (-pw,pw): w.box(cx+x-.1,cx+x+.1,3.64,3.90,cz-pz,cz+pz,br)
    w.box(cx-pw-.5,cx+pw+.5,3.97,4.50,cz-pz-.2,cz+pz+.2,t_dou(6.8,.53,9),t_dou(3.6,.53,5)); dr=t_door()
    for s in (-1,1): a,b=cx+s*2.66,cx+s*2.10; w.quad([(min(a,b),3.5,cz+(pz-.1 if s<0 else pz+.85)),(max(a,b),3.5,cz+(pz+.85 if s<0 else pz-.1)),(max(a,b),EL,cz+(pz+.85 if s<0 else pz-.1)),(min(a,b),EL,cz+(pz-.1 if s<0 else pz+.85))],dr)
    w.box(cx-1.05,cx+1.05,3.72,4.50,cz-pz-.42,cz-pz-.30,t_sign(text,2.1,.78),br); hiproof(w,cx,cz,4.1,2.8,2.3,4.52,6.5,S=S,ux=pw+.5,uz=pz+.2); return EL
