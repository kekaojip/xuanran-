# -*- coding: utf-8 -*-
"""第5集《第二刀》新场景：HX 传功阁旁的练功小院（槐树、矮瓦房）。新角色：xun 巡山师兄"""
from sets2 import *
import people
# ---------- 定妆 ----------
people.CAST['xun']=dict(cloth='#b8994c',light='#d2b56c',belt='#3d4f74',hair='#2b2f33',tie='#3d4f74') # 谷里黄衫，藏青腰带和发带
def douli(P,O,ink,G,E): # 背后挂着巡山的斗笠
    G('translate(-31 -74) rotate(-14)'); O(0,0,33,37,'#cfb376',ink,2.6); O(0,0,24,27,None,'#8f7440',1.3); O(0,0,13,15,None,'#8f7440',1.3); [P(f'M{4*math.cos(a):.1f} {4*math.sin(a):.1f}L{31*math.cos(a):.1f} {35*math.sin(a):.1f}',None,'#8f7440',1.1,.8) for a in np.linspace(0,6.28,15)[:-1]]; O(-1,-1,5,5.5,'#e2cb92',ink,1.6); E()
def xunface(P,O,ink,G,E): # 一对粗眉
    P('M-12 -13L4 -11',None,ink,5); P('M18 -11L34 -13',None,ink,5)
def xunstrap(P,O,ink,G,E): P('M-22 -92L16 -44',None,'#6b5636',3)
people.LOOK['xun']=dict(back=douli,front=xunstrap,faceExtra=xunface)
def zhudao(ang=-70): # 竹刀：青黄竹片，三道缠线
    def f(P,O,ink,G,E):
        G(f'translate(1 44) rotate({ang})'); P('M-4.5 -20h10v20h-10Z','#5b4632',ink,1.6); P('M-8 -2h17v5h-17Z','#8a7440',ink,1.4); P('M-5 3H6.5L7 92Q4 104 -3 108L-5 96Z','#c7b36c',ink,1.8); P('M1.5 6V98',None,'#8a7a3c',1.3,.9)
        for y in (28,54,80): P(f'M-5.5 {y}h12.5',None,'#6e7a3c',2.4)
        E()
    return people._n(f,f'zhu{ang}')
def jue(P,O,ink,G,E): P('M-2 44L4 66M3 43L9 64',None,ink,8); P('M-2 43L4 65M3 42L9 63',None,'#fffdf4',4.4); O(1,43,7,7,'#fffdf4') # 掐剑诀：并起两指
# ---------- 槐树 ----------
HW,HH=9.2,8.6; TX=.60 # 树干脚在图里的横向位置
GL=['#6f9a55','#86ad5e','#5b8650','#a3bd68','#c0c873','#4c7648']
def sprig(g,x,y,s,a,c): # 一枝羽状复叶
    n=6; d=np.array([math.cos(a),math.sin(a)]); q=np.array([-d[1],d[0]]); g.ln(np.array([[x,y],[x+d[0]*s*.5,y+d[1]*s*.5+s*.04],[x+d[0]*s,y+d[1]*s+s*.14]]),.9,'#3f5a36',.8,0,.4,0)
    for k in range(n):
        p=np.array([x,y])+d*s*(.15+.15*k)+[0,s*.14*(.15+.15*k)**2]; e=s*.20*(1-.06*k)
        for sg in (-1,1): v=d*.45+q*sg*.9; m=p+v*e*.62; w_=np.array([-v[1],v[0]])*e*.30; g.fill(cr([list(p)+[1],list(m+w_),list(p+v*e*1.25)+[1],list(m-w_)],2,True),c)
def leafy(g,x,y,w,h,n,s=34,base=1.):
    a=np.linspace(0,6.283,90); ph=x*.7; e=1+.07*np.sin(a*9+ph)+.06*np.sin(a*14+ph*2)+.05*np.sin(a*5); B=np.stack([x+w*.93*e*np.cos(a),y+h*.93*e*np.sin(a)],1); g.fill(B,g.lg([(0,'#6f9653'),(.5,'#4c7a4a'),(1,'#335a41')],0,y-h,0,y+h),base); L=[]
    g.clip(B)
    for _ in range(int(n*1.1)): # 团里的小叶簇暗部
        u,v=r.uniform(-1,1,2); q=r.uniform(.10,.2)*w; t_=np.linspace(0,6.28,12); g.fill(np.stack([x+u*w+q*np.cos(t_),y+v*h+q*.5*np.sin(t_)],1),['#2f5540','#3d6945','#7da35a'][r.randint(3)],.35,2)
    g.end()
    for _ in range(int(n*3.1)):
        u,v=r.uniform(-1.04,1.04,2)
        if u*u+v*v<1.08: L.append((v+r.normal(0,.3),u,v))
    L.sort(reverse=True)
    for _,u,v in L: t=np.clip(.46-v*.48-u*.16+r.normal(0,.12),0,1); c=mix('#3a6446',GL[r.randint(6)],min(1,t*1.8)); c=mix(c,'#f0e8a6',max(0,t-.70)*.9); sprig(g,x+u*w,y+v*h,s*r.uniform(.8,1.2),math.pi/2+u*.9+r.normal(0,.6),c)
def huai(g):
    W_,H_=HW*U,HH*U; X=TX*W_; Y=lambda m:H_-m*U; P=lambda dx,m:[X+dx*U,Y(m)]; lc='#2b241f'; c=g.lg([(0,'#9a8468'),(.5,'#7d6852'),(1,'#554538')],X-70,0,X+70,0)
    for a in ((-2.2,6.0,1.45,.8,110),(1.8,5.95,1.4,.8,110),(-.2,7.1,1.6,.9,130),(-3.5,5.0,1.05,.62,70),(2.75,5.1,.85,.6,60)): leafy(g,*P(a[0],a[1]),a[2]*U,a[3]*U,a[4])
    for Q,w0 in (([(0,3.0),(-.8,4.2),(-1.7,5.3),(-2.5,6.2)],58),([(0,3.1),(.7,4.3),(1.5,5.3),(2.1,6.3)],56),([(0,3.2),(.05,4.6),(-.25,6.),(0,7.4)],56),([(-.9,4.3),(-1.9,4.6),(-3.0,5.2)],30),([(.8,4.4),(1.7,4.5),(2.6,5.1)],30)): limb(g,cr([P(*q) for q in Q],5),w0,8,c,lc,'m')
    limb(g,cr([P(-.02,2.35),P(-.9,2.72),P(-1.9,2.80),P(-2.9,2.92),P(-3.75,3.2)],6),38,9,c,lc,'m',2.2) # 挂饼的低枝
    limb(g,cr([[X+6,H_+6],P(-.05,1.0),P(.10,2.0),P(-.02,3.0),P(.02,3.6)],6),104,60,c,lc,'m',2.8)
    for s,d in ((-1,.42),(1,.46),(-1,.2)): limb(g,cr([P(s*.12,.42),P(s*d*.7,.12),P(s*d*1.5,-.02)],4),34,8,c,lc,'m',2)
    for dx,m,a,b in ((.10,1.75,15,24),): E_=lambda p,q:np.array([[X+dx*U+p*math.cos(t),Y(m)+q*math.sin(t)] for t in np.linspace(0,6.28,24)]); g.shp(E_(a,b),'#3a2c24',2.2,lc); g.fill(E_(a*.5,b*.55),'#1f1714')
    for a in ((-.9,7.75,1.25,.6,90),(1.0,7.65,1.15,.6,90),(-2.6,6.6,1.15,.62,90),(2.3,6.55,1.05,.6,85),(.1,6.55,1.1,.55,80),(-1.35,5.75,1.0,.46,65),(1.35,5.6,.95,.46,65),(-3.95,5.6,.85,.5,55),(-3.0,5.15,.85,.42,50),(2.9,5.55,.75,.5,50),(.05,5.35,.7,.34,38),(-3.95,3.42,.62,.30,30),(-3.15,3.20,.45,.2,18),(-2.05,3.02,.3,.13,9)): leafy(g,*P(a[0],a[1]),a[2]*U,a[3]*U,a[4])
# ---------- 小件 ----------
def hxthings():
    S=things()
    def bing(g): E=lambda a,b,y=0:np.array([[40+a*math.cos(t),42+y+b*math.sin(t)] for t in np.linspace(0,6.28,36)]); g.shp(E(32,31,1.5),'#b9843f',2.2,'#4a2f1a'); g.shp(E(30,29),g.rg([(0,'#f6dc9c'),(.7,'#ecc374'),(1,'#d19a4c')],32,34,36),1.2,'#8a5a28'); [g.fill(np.array([[40+x+a*math.cos(t),42+y+a*.7*math.sin(t)] for t in np.linspace(0,6.28,12)]),'#a8682e',.55,.8) for x,y,a in ((-12,-8,6),(8,-12,4.5),(13,7,6),(-6,12,5),(0,0,3.5))]; [g.fill(np.array([[40+x+1.7*math.cos(t),42+y+1.1*math.sin(t)] for t in np.linspace(0,6.28,8)]),'#fffbe6') for x,y in ((-18,2),(-3,-18),(17,-5),(4,16),(-10,20),(20,14),(6,-4),(-8,-1))]; g.ln(np.array([[40.,0],[40,17]]),2.6,'#7a5f3a',1,0,0); g.ln(cr([[34,15],[40,20],[46,15]],2),2.6,'#7a5f3a',1,0,0)
    S['bing']=(bake('bing',80,78,bing,3),.40,.39); S['rope']=(bake('rope',12,300,lambda g:(g.ln(np.array([[6.,0],[6,300]]),4.2,'#5a452b',1,0,0),g.ln(np.array([[6.,0],[6,300]]),2.6,'#b3935c',1,0,0)),1.5),.045,1.)
    def sw(g): # 巴掌长的练习木剑，圆头
        g.fill(np.array([[70+62*math.cos(t),24+17*math.sin(t)] for t in np.linspace(0,6.28,30)]),'#c9fff4',.75,7); g.shp(cr('30,17! 108,17! 120,18 126,24 120,30 108,31! 30,31!',3,True),g.lg([(0,'#dcb27a'),(1,'#a8753f')],0,16,0,32),2,'#4a2f1c'); g.ln(np.array([[36.,24],[112,24]]),1.3,'#7a4f2a',.9,.1,.2); g.shp(np.array([[25,10],[31,10],[31,38],[25,38]]),'#8a5a34',1.8,'#4a2f1c'); g.shp(np.array([[6,19.5],[25,19.5],[25,28.5],[6,28.5]]),'#6f4a30',1.8,'#4a2f1c'); [g.ln(np.array([[x,17.],[x+4,23]]),1,'#7a4f2a',.8,0,0) for x in (48,60,72)]
    S['sword']=(bake('musword',140,48,sw,8),.56,.192)
    def rack(g): # 练功架：木剑、竹刀
        for x in (14,236): g.shp(np.array([[x-6,8],[x+6,8],[x+6,268],[x-6,268]]),'#8a5a3c',2,'#33211a'); g.shp(np.array([[x-20,260],[x+20,260],[x+20,270],[x-20,270]]),'#7a4d34',1.8,'#33211a')
        for i,x in enumerate((48,84,120,156,194)): L=[208,190,226,200,214][i]; b=i%2; g.shp(cr([[x-5,256-L,0],[x+1,246-L],[x+6,256-L,0],[x+6,214,1],[x-5,214,1]],2,True),'#d3c883' if b else '#c8975c',1.7,'#4a2f1c'); g.shp(np.array([[x-12,212],[x+13,212],[x+13,219],[x-12,219]]),'#7a5434',1.5,'#4a2f1c'); g.shp(np.array([[x-4,219],[x+5,219],[x+5,252],[x-4,252]]),'#5b4632',1.5,'#33211a')
        for y in (74,198): g.shp(np.array([[8,y],[242,y],[242,y+11],[8,y+11]]),'#9a6846',2,'#33211a')
    S['rack']=(bake('rack',250,274,rack,1.8),1.55,1.70)
    def stele(g): g.shp(cr('22,300! 22,50 34,16 80,4 126,16 138,50 138,300!',4,True),g.lg([(0,'#c9c6b2'),(.5,'#a9ab9a'),(1,'#7f877c')],20,0,140,0),2.6,'#3b4442',lambda:[g.ln(cr([[r.uniform(24,130),y],[r.uniform(40,130),y+10],[r.uniform(40,130),y+26]],3),1.1,SL,.5,.3,.5) for y in r.uniform(20,280,16)]); g.shp(np.array([[4,296],[156,296],[160,330],[0,330]]),'#9a9f90',2.4,'#3b4442'); [g.add(f'<text x="80" y="{92+k*78}" font-family="Noto Serif CJK SC" font-weight="900" font-size="66" text-anchor="middle" fill="#f0c552" stroke="#5a4420" stroke-width="2.4" paint-order="stroke">{c}</text>') for k,c in enumerate('传功阁')]
    S['stele']=(bake('stele',160,332,stele,1.6),1.35,2.8); S['hleaf']=(bake('hleaf',30,18,lambda g:g.shp(cr('2,9! 10,2 20,2 28,9! 20,16 10,16',2,True),'#c8c45e',1.2,'#6b7a35'),2),.10,.06); return S
# ---------- 搭院子 ----------
PX,PZ=0.,7.6 # 饼挂的位置
TREEX=PX+2.45
def moon(): # 月洞门：一块 3×2.9 米的墙挖个圆
    def cut(q): h,w=q.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); k=w/3.; d=np.hypot(x/k-1.5,(h-y)/k-1.12); a=np.clip((d-1.08)*k,0,1); a[(abs(x/k-1.5)<.72)&((h-y)/k<.4)]=0; return np.dstack([q[...,:3],(a*255).astype(np.uint8)])
    def d(g): W_,H_=3*U,2.9*U; paving(g,0,W_,0,H_,.36*U,.4*U,.85*U,['#b4b3a0','#8fa08e','#cdbf98','#9a9f9a','#d8d2b8'],.35,1.3); th=np.linspace(0,6.28,80); [g.ln(np.stack([1.5*U+q*U*np.cos(th),H_-1.12*U+q*U*np.sin(th)],1),l,c,1,0,0) for q,l,c in ((1.16,30,'#d8d2b8'),(1.245,3,'#3f4a48'),(1.085,4,'#3f4a48'))]; [g.ln(np.array([[1.5*U+q*U*math.cos(t),H_-1.12*U+q*U*math.sin(t)] for q in (1.09,1.24)]),1.6,'#3f4a48',.9,0,0) for t in np.linspace(0,6.28,27)]
    return bake('moon',3*U,2.9*U,d,1.4,9,cut)
def hx_build():
    w=World(sun=(-.66,.64,-.40)); S=hxthings(); turf(w,'#9fae7c')
    def gr(g): # 夯土院子，中间一片旧石板
        X=lambda x:(x+11)*U*.75; Z=lambda z:(14-z)*U*.75; W_,H_=22*U*.75,18*U*.75
        g.fill(rect(W_,H_),'#c9ba92'); [g.fill(np.array([[x+q*math.cos(t),y+q*.5*math.sin(t)] for t in np.linspace(0,6.28,16)]),c,.3,20) for x,y,q,c in zip(r.uniform(0,W_,70),r.uniform(0,H_,70),r.uniform(60,230,70),['#ab9a6e','#ddd0a8','#b3ab7c','#a3a874','#d3c49c']*14)]
        for _ in range(420): x,y=r.uniform(0,W_),r.uniform(0,H_); g.ln(cr([[x,y],[x+r.uniform(15,50),y+r.normal(0,2)],[x+r.uniform(60,110),y+r.normal(0,4)]],4),1.2,'#8f7d5c',.4,.3,.5)
        for z in np.arange(-3.6,10.8,.78):
            x=-5.2+r.uniform(-.3,.3)
            while x<3.6:
                wd=r.uniform(.7,1.25); e=max(0,abs(x+.6)/4.4-.45)+max(0,(z-9)/4)
                if r.rand()>e*1.15: slab(g,[[X(x+.02),Z(z+.74)],[X(x+wd-.03),Z(z+.75)],[X(x+wd-.02),Z(z+.02)],[X(x+.03),Z(z+.03)]],STC[r.randint(len(STC))],1.3,mossy=.35)
                x+=wd
        for _ in range(260): x,y=r.uniform(0,W_),r.uniform(0,H_); g.fill(np.array([[x+r.uniform(2,6)*math.cos(t),y+r.uniform(2,4)*math.sin(t)] for t in np.linspace(0,6.28,8)]),['#c8c45e','#8d8468','#a9b45c'][r.randint(3)],.8)
    w.quad([(-11,0,14),(11,0,14),(11,0,-4),(-11,0,-4)],bake('hxyard',22*U*.75,18*U*.75,gr,1.35),fl=2)
    wz=12.6; mx=-5.4; wall(w,-17,mx-1.5,wz,S); wall(w,mx+1.5,3.2,wz,S); mo=moon()
    for z in (wz-.22,wz+.22): w.quad([(mx-1.5,2.9,z),(mx+1.5,2.9,z),(mx+1.5,0,z),(mx-1.5,0,z)],mo)
    for s in (-1,1): w.quad([(mx-1.6,3.24,wz),(mx+1.6,3.24,wz),(mx+1.6,2.86,wz+s*.5),(mx-1.6,2.86,wz+s*.5)],t_tiles(),(0,0,.8,.24))
    w.quad([(mx-1.6,2.94,wz-.505),(mx+1.6,2.94,wz-.505),(mx+1.6,2.72,wz-.505),(mx-1.6,2.72,wz-.505)],t_eave(),(0,0,.8,1)); wallz(w,-9.6,0,wz,S); wallz(w,10.6,0,wz+4,S)
    house(w,3.5,9.3,11.4,4.4,S,t_shop('home',6.,3.3,'home'),2.9,4.6)
    # 传功阁：两层石楼，后半截伸进山腹
    ts=t_slabs('cgstone',8,4,.5,['#b9b7a3','#a3a89a','#c5bd9f','#969e94'],.5,sc=1.,wm=(.6,1.2)); x0,x1,z0,z1=-11.,-1.4,20.,27.; 
    for a,b,q0,q1,y0,y1 in ((x0,x1,z0,z1,0,4.),(x0+.5,x1-.5,z0+.5,z1,4.,7.6)): w.box(a,b,y0,y1,q0,q1,ts,top=t_slabs('bplat_t',8,4,.8,wm=(.7,1.2)))
    w.box(x0-.25,x1+.25,3.9,4.15,z0-.25,z1,t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1)))
    for k in range(4): xx=x0+1.5+k*2.2; w.quad([(xx-.55,6.7,z0+.48),(xx+.55,6.7,z0+.48),(xx+.55,5.1,z0+.48),(xx-.55,5.1,z0+.48)],t_lattice(),(0,.02,.5,.6),key=-.05)
    hiproof(w,(x0+x1)/2,24.2,5.9,4.6,3.4,7.7,10.4,.7,S=S)
    return w,S
def hx_props(w,S,cam):
    o=[]; t=bake('huai',HW*U,HH*U,huai,1.25,11); w.bill(t,TREEX,PZ+.12,HW,HH,cam,ax=TX,out=o)
    for k,x,z,s in (('pine',-14,18,1.),('maple',1.2,19,1.),('pine',12.5,20,1.1),('maple',16,17,1.),('pine',-15,31,1.2),('pine',-3,38,1.2),('maple',6,30,1.1),('pine',20,30,1.2)): tree(w,k,x,z,cam,o,s)
    put(w,S,'stele',-7.2,17.,cam,o); put(w,S,'rack',5.15,10.75,cam,o); put(w,S,'vat',9.0,10.6,cam,o,.8); put(w,S,'rock2',-8.3,11.6,cam,o,.8,y=-.04); put(w,S,'rock',7.6,6.2,cam,o,.6,y=-.04); put(w,S,'lantern',4.0,10.95,cam,o,y=1.75,fl=0,L=(1.05,0),key=-.1)
    q=np.random.RandomState(5)
    for x in np.arange(-9.2,3.2,.42):
        if abs(x+5.4)>1.: put(w,S,['tuft','tuft2','flower'][q.randint(3)],x,12.25+q.uniform(-.2,.05),cam,o,q.uniform(.6,1.2),fl=0)
    for _ in range(170):
        x,z=q.uniform(-9.2,10),q.uniform(-1,12)
        if (x<-5.4 or x>3.9 or (abs(x-TREEX)<.7 and abs(z-PZ)<.5)) and not(3.4<x<9.4 and z>10.2): put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.5,1.),y=-.01,fl=0)
    def cliff(g):
        for a,sd in (((250,150,1010,190),3),((760,60,1010,260),8),((1250,210,1010,200),15),((1640,380,1010,170),22),((480,330,1010,170),31),((1010,300,1010,190),36)): mass(g,*a,'#5f9482','#2c5752','#c9d6b4',1.9,seed=sd,dens=1.1,tree=1.5,ochre='#c2b288')
    t=bake('hxcliff',1920,1020,cliff,1.2,6); w.quad([(-27,19.,31),(9,19.,31),(9,-.1,31),(-27,-.1,31)],t,fl=4,L=(1,0),out=o)
    for k,x,z,s in (('pine',-13.6,27.5,.9),('maple',.6,26,1.),('pine',2.6,28.5,1.)): tree(w,k,x,z,cam,o,s)
    mountains(w,o); return o
def hang(w,S,cam,out,x=PX,y=.95,sway=0.,a=2.80): # 饼：y 是饼心高度，跟万小山脖子一样
    put(w,S,'bing',x,PZ,cam,out,y=y-.18,key=-.02,fl=1); t,b,c=S['rope']; w.bill(t,x,PZ,b,a-y-.16,cam,y=y+.16,out=out,fl=0)
def huaye(w,S,t,cam,out,n=22):
    q=np.random.RandomState(3)
    for k in range(n): T=q.uniform(5,10); u=((t+q.uniform(0,T))%T)/T; put(w,S,'hleaf',TREEX+q.uniform(-5,3)-1.2*u,PZ+q.uniform(.35,4.2),cam,out,y=5.5*(1-u),fl=0,rot=u*8*q.choice([-1,1]),piv=(0,.03))

# ---------- 其他定妆 ----------
people.CAST['wuf']=dict(cloth='#b8994c',light='#d2b56c',belt='#4f6b4a',hair='#4b4c4a',tie='#4f6b4a') # 吴风：传功师兄，小胡子，墨绿腰带
people.LOOK['wuf']=dict(faceExtra=people.moust)
people.CAST['wu9']=dict(cloth='#3c3f44',light='#575b61',belt='#9c3b2c',hair='#22272b',tie='#9c3b2c') # 吴九指，第1集定妆
def scar(P,O,ink,G,E): P('M-26 -6l10 12',None,'#855348',2.6)
people.LOOK['wu9']=dict(faceExtra=scar)
people.CAST['thug']=dict(cloth='#46423e',light='#5e5954',belt='#2e2a28',hair='#22272b',tie='#2e2a28')
IN=dict(NIGHT,sun=(0,0,0),fog=('#33455f',60,90,0.),bright=1.02)
def frame_wall(w,x,z0,z1,h,t,fl=2): # 顺 z 的内墙
    w.quad([(x,h,z0),(x,h,z1),(x,0,z1),(x,0,z0)] if x<0 else [(x,h,z1),(x,h,z0),(x,0,z0),(x,0,z1)],t,fl=fl)
# ================= 传功阁里面：石殿，尽头一排石门 =================
def t_sdoor():
    W_,H_=1.7*U,2.7*U
    def d(g):
        g.fill(rect(W_,H_),'#7f8578'); slab(g,[[6,6],[W_-6,6],[W_-6,H_-4],[6,H_-4]],'#a7a996',2.4); 
        for s in (0,1): x0=16+s*(W_/2-10); g.shp(np.array([[x0,18],[x0+W_/2-24,18],[x0+W_/2-24,H_-8],[x0,H_-8]],float),'#b7b7a2',2.2,SL); cloudscroll(g,x0+(W_/2-24)/2,H_*.24,44,'#7f8873',3.,1 if s else -1); cloudscroll(g,x0+(W_/2-24)/2,H_*.78,36,'#7f8873',2.6,-1 if s else 1)
        for s in (-1,1): E=lambda q:np.array([[W_/2+s*34+q*math.cos(t),H_*.52+q*math.sin(t)] for t in np.linspace(0,6.28,26)]); g.shp(E(17),'#8f7a4a',2,'#3f3824'); g.shp(E(10),'#b7b7a2',1.8,'#3f3824')
    return bake('sdoor',W_,H_,d,1.4)
def cg_build():
    w=World(sun=(-.6,.7,-.3)); S=hxthings(); H=4.3; ws=t_slabs('cgin',8,4.3,.5,['#a9a996','#969b8e','#b5ae93','#8d958a'],.12,sc=1.,wm=(.6,1.2))
    w.quad([(-5,0,9),(5,0,9),(5,0,-4),(-5,0,-4)],t_slabs('cgfl',10,13,.9,['#b9b39b','#a9a690','#c3b998','#a3a392'],.05,1.,(.85,1.4)),fl=2)
    w.quad([(-5,H,9),(5,H,9),(5,0,9),(-5,0,9)],ws,fl=2); frame_wall(w,5,-4,9,H,ws)
    for a,b in ((-4,4.1),(5.9,9)): w.quad([(-5,H,a),(-5,H,b),(-5,0,b),(-5,0,a)],ws,(0,0,(b-a)/13,1),fl=2)
    w.quad([(-5,H,4.1),(-5,H,5.9),(-5,2.7,5.9),(-5,2.7,4.1)],ws,(0,0,.2,.4),fl=2)
    sk=bake('cgout',300,400,lambda g:(g.fill(rect(300,400),g.lg([(0,'#cfe3e0'),(.6,'#f6efd2'),(1,'#d8cfa6')],0,0,0,400)),g.fill(rect(300,60)+[0,340],'#b9b48c')),1); w.quad([(-5.6,3.2,1.5),(-5.6,3.2,12.),(-5.6,-.1,12.),(-5.6,-.1,1.5)],sk,fl=34,L=(1.05,0))
    fr=t_wood('cgdoorf',.2,2.8,'#6d4231'); [w.box(-5.05,-4.86,0,2.8,z-.09,z+.09,fr,fl=2) for z in (4.1,5.9)]; w.box(-5.05,-4.86,2.66,2.84,4.0,6.0,fr,fl=2); w.box(-5.06,-4.84,0,.17,4.1,5.9,t_wood('sill',4.,.16,'#7d4c38',False),fl=2)
    sd=t_sdoor(); [w.quad([(x-.85,2.7,8.96),(x+.85,2.7,8.96),(x+.85,0,8.96),(x-.85,0,8.96)],sd,fl=2,key=-.05) for x in (-2.75,0,2.75)]
    for i,x in enumerate((-2.75,0,2.75)): w.quad([(x-.42,3.3,8.94),(x+.42,3.3,8.94),(x+.42,2.88,8.94),(x-.42,2.88,8.94)],t_sign(['驱物','传功','符法'][i],.84,.42),fl=2,key=-.06)
    wz=[1.6,4.8]; [w.quad([(4.98,2.9,z+1.),(4.98,2.9,z-1.),(4.98,1.3,z-1.),(4.98,1.3,z+1.)],t_lattice(),(0,.02,1,.6),fl=38,L=(1.15,0),key=-.05) for z in wz]
    red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); ba=t_slabs('base',1.6,.2,.2,['#c4c0a8'],0)
    for x in (-3.9,3.9):
        for z in (2.2,7.6): w.cyl(x,z,.34,0,.2,ba,r1=.3,fl=2); w.cyl(x,z,.2,.18,H,red,fl=2)
    w.quad([(-5,H,-4),(5,H,-4),(5,H,9),(-5,H,9)],t_raft(8.,44),fl=2,L=(.5,0)); br=t_wood('beam2',4.6,.3,'#8d5a40',False); [w.box(a,a+5,H-.34,H,z-.15,z+.15,br,fl=2) for z in (2.2,7.6) for a in (-5,0)]
    lt=bake('cglight',300,200,lambda g:[g.fill(np.array([[20+i*56+j,20],[20+i*56+44+j,20],[70+i*56+44+j,180],[70+i*56+j,180]]),'#fff3c4',.5,3) for i in range(4) for j in (0,)],1.5); 
    for z in wz: w.quad([(1.5,.012,z+.9),(4.2,.012,z+.9),(4.2,.012,z-.9),(1.5,.012,z-.9)],lt,fl=36,L=(1.,0),key=-.05,op=.55)
    return w,S
def cushion(g): E=lambda a,b,y=0:np.array([[60+a*math.cos(t),26+y+b*math.sin(t)] for t in np.linspace(0,6.28,40)]); g.shp(E(56,17,6),'#8a6a3c',2.2,'#3a2c1c'); g.shp(E(56,16),'#cbb06c',2,'#3a2c1c'); [g.ln(E(q*56,q*16),1.2,'#8f7440',.8,0,0,0) for q in (.75,.5,.25)]
def cg_props(w,S,cam):
    o=[]; S['cush']=(bake('cush',120,52,cushion,2),.95,.41); put(w,S,'rack',2.2,8.5,cam,o,1.); put(w,S,'rack',-1.4,8.55,cam,o,.9)
    for x,z in ((-2.9,7.0),(-1.2,7.3),(2.9,6.6)): put(w,S,'cush',x,z,cam,o,y=-.1,fl=0)
    return o
CGL=dict(IN,amb=(.92,.95,.96),lamps=[(-4.6,1.6,5.,.22,.28,.32,4.6),(3.6,1.6,3.2,.16,.21,.25,5.)])
# ================= 百药园茅屋里：韩立的桌子 =================
HTZ=2.7
def hl_build():
    w=World(sun=(-.35,.85,-.4)); S=hxthings(); H=2.7; bw=t_bamboo('bamin',7.,2.7); bs=t_bamboo('bamin2',9.,2.7)
    w.quad([(-3.2,0,5),(3.2,0,5),(3.2,0,-4),(-3.2,0,-4)],t_wood('hlfl',6.4,9,'#a07a50',True,planks=15),fl=2); w.quad([(-3.2,H,5),(3.2,H,5),(3.2,0,5),(-3.2,0,5)],bw,fl=2); frame_wall(w,-3.2,-4,5,H,bs); frame_wall(w,3.2,-4,5,H,bs)
    w.quad([(-3.2,H,-4),(3.2,H,-4),(3.2,H,5),(-3.2,H,5)],t_thatch(),fl=2,L=(.55,0)); br=t_wood('tpbeam',3.5,.2,'#6d4632',False); pt=t_wood('tppost',.18,2.9,'#6d4632')
    for z in (.6,3.4): w.box(-3.2,0,H-.24,H-.02,z-.1,z+.1,br,fl=2); w.box(0,3.2,H-.24,H-.02,z-.1,z+.1,br,fl=2)
    for x in (-3.1,3.1): w.box(x-.09,x+.09,0,H,4.82,5.,pt,fl=2)
    w.quad([(-2.2,2.15,4.97),(-.5,2.15,4.97),(-.5,1.15,4.97),(-2.2,1.15,4.97)],t_lattice(),(0,.02,1,.62),fl=6,L=(HLW[0],0),key=-.05); w.box(-2.3,-.4,1.07,1.15,4.84,5,br,fl=2); w.box(-2.3,-.4,2.15,2.23,4.84,5,br,fl=2)
    def shelf(g): # 药架
        W_,H_=1.7*U,1.9*U; g.fill(rect(W_,H_),'#5a4030'); 
        for j in range(4):
            y=H_*(.23+.245*j); g.fill(np.array([[6,y],[W_-6,y],[W_-6,y+9],[6,y+9]]),'#a87a4e'); g.ln(np.array([[6.,y+9],[W_-6,y+9]]),1.8,'#2c1d16',1,0,0)
            for i in range(6):
                x=34+i*50+r.uniform(-4,4); k=r.randint(3); c=['#b9c8b4','#d8c7a0','#a8604c','#8fb0a4','#c9a661'][r.randint(5)]; hh=r.uniform(36,62)
                if k==2: [g.ln(cr([[x+q*7,y],[x+q*10,y-hh*.5],[x+q*14,y-hh]],3),2.4,['#6f9a55','#9a78b8','#86ad5e'][r.randint(3)],1,.1,.5) for q in (-1.4,-.7,0,.7,1.4)]; g.shp(np.array([[x-13,y-12],[x+13,y-12],[x+13,y],[x-13,y]]),'#8a6a44',1.4,'#2c1d16')
                else: g.shp(cr([[x-11,y,1],[x-16,y-hh*.55],[x-7,y-hh,1],[x+7,y-hh,1],[x+16,y-hh*.55],[x+11,y,1]],2,True),c,1.7,'#2c1d16'); g.shp(np.array([[x-8,y-hh-6],[x+8,y-hh-6],[x+8,y-hh+3],[x-8,y-hh+3]]),'#b8402e',1.3,'#2c1d16')
        g.ln(np.array([[3.,3],[W_-3,3],[W_-3,H_-3],[3,H_-3],[3,3]]),7,'#7d5038',1,0,0,0)
    sh_=bake('hlshelf',1.7*U,1.9*U,shelf,1.4); w.box(.75,2.45,.1,2.,4.55,4.95,sh_,t_wood('tppost',.18,2.9,'#6d4632'),fl=2)
    table(w,0,HTZ-.55,1.7,.7,.40,n='hltab'); return w,S
HLW=[.95]
def hlthings(S):
    S['lamp']=(bake('oillamp',80,96,lampdraw,3),.30,.36)
    def vz(g): g.shp(cr('30,22! 50,22! 50,40 70,58 72,92 58,108! 22,108! 8,92 10,58 30,40',3,True),g.lg([(0,'#fbf7ea'),(.6,'#e2e4d8'),(1,'#a9b5ac')],8,0,72,0),2,'#33403e',lambda:(cloudscroll(g,40,78,26,'#6f9aa4',2.4),)); g.shp(cr('28,8! 52,8! 54,24! 26,24!',2,True),'#c4503a',1.8,'#4a1f18')
    S['ping']=(bake('ping',80,112,vz,3),.17,.24); S['pingo']=(bake('pingo',80,112,lambda g:(vz(g),),3),.17,.24)
    def bk(g): g.shp(np.array([[4,16],[78,8],[150,18],[150,44],[78,36],[4,42]],float),'#efe4c6',2,'#3a2c1c'); g.ln(np.array([[78.,9],[78,36]]),2,'#8a7448',1,0,0); [g.ln(np.array([[12.+k*10,20-k*.9],[12+k*10,36-k*.7]]),1.4,'#5a4a3a',.8,0,0) for k in range(6)]
    S['ce']=(bake('ce',154,50,bk,3),.42,.136)
    def di(g): g.shp(np.array([[20+15*math.cos(t),20+15*math.sin(t)] for t in np.linspace(0,6.28,30)]),g.rg([(0,'#fff4b8'),(.5,'#eeb93e'),(1,'#a8701c')],15,14,22),1.8,'#5a3a10')
    S['dan']=(bake('dan',40,40,di,4),.07,.07); return S
def hl_props(w,S,cam):
    hlthings(S); return []
HLD=dict(IN,amb=(.96,.97,.96),lamps=[(-1.3,1.6,4.2,.30,.36,.40,4.)]); HLN=dict(IN,amb=(.56,.48,.46),lamps=[(.62,.80,HTZ-.55,.22,.50,.82,5.)])
# ================= 夜林（第1集回忆） =================
def ln_build():
    w=World(sun=(.45,.62,-.5)); S=hxthings(); turf(w,'#7f9468'); w.quad([(-11,0,16),(11,0,16),(11,0,-4),(-11,0,-4)],t_grass('lngr',22,20,.7,None,('#8d9c70',['#6f8a5c','#a3a878','#62805a','#97915f'])),fl=2); return w,S
def ln_props(w,S,cam):
    o=[]; q=np.random.RandomState(9)
    for k,x,z,s in (('pine',-5.2,9,1.),('maple',4.8,9.5,1.),('pine',-2.2,13,1.1),('pine',2.6,13.5,1.),('maple',-7.8,12.5,1.1),('pine',7.6,13,1.1),('pine',0,18,1.2),('maple',-4.8,19,1.1),('pine',5,19,1.2),('pine',-10,17,1.2),('pine',10.5,18,1.2),('pine',-13,12,1.1),('pine',13,13,1.1)): tree(w,k,x,z,cam,o,s)
    for _ in range(300):
        x,z=q.uniform(-9,9),q.uniform(-1,14); put(w,S,['tuft','tuft','tuft2'][q.randint(3)],x,z,cam,o,q.uniform(.6,1.3),y=-.01,fl=0)
    for k,x,z,s in (('rock',-3.6,7.4,.9),('rock2',3.4,8.0,.9)): put(w,S,k,x,z,cam,o,s,y=-.05)
    mountains(w,o); return o
# ================= 黄昏山道 =================
def sd_x(z): return .9*math.sin(z*.30)
def sd_build():
    w=World(sun=(-.70,.50,-.42)); S=hxthings(); turf(w,'#9aa572')
    def path(g):
        X=lambda x:(x+12)*U*.8; Z=lambda z:(16-z)*U*.8
        for z in np.arange(-3.6,15.5,.66):
            x=sd_x(z)-1.1
            while x<sd_x(z)+1.0: wd=r.uniform(.55,.95); slab(g,[[X(x),Z(z+.62)],[X(x+wd-.05),Z(z+.63)],[X(x+wd-.04),Z(z+.02)],[X(x+.01),Z(z+.02)]],STC[r.randint(len(STC))],1.3,mossy=.5); x+=wd
    w.quad([(-12,0,16),(12,0,16),(12,0,-4),(-12,0,-4)],t_grass('sdgr',24*.8,20*.8,1.15,path,('#a2ab78',['#87996a','#c0b98c','#7c9264','#b5a876'])),fl=2); p=t_wood('sdpost',.12,1.,'#8a6444'); b=t_wood('sdrail',3.,.1,'#9a7350',False)
    for i in range(8): x=2.3+i*.12; z=1.+i*1.9; w.box(x-.06,x+.06,0,.95,z-.06,z+.06,p); i<7 and w.quad([(x,.86,z),(x+.12,.86,z+1.9),(x+.12,.76,z+1.9),(x,.76,z)],b); i<7 and w.quad([(x,.52,z),(x+.12,.52,z+1.9),(x+.12,.43,z+1.9),(x,.43,z)],b)
    return w,S
def sd_props(w,S,cam):
    o=[]; q=np.random.RandomState(4); hlthings(S)
    for k,x,z,s in (('maple',-5.6,8.4,1.),('pine',-8.2,12,1.),('maple',6.4,12,1.05),('pine',8.4,8,1.),('pine',-3.6,18,1.1),('maple',2.6,20,1.1),('pine',-12,19,1.1),('pine',11.5,18,1.1),('maple',-9,25,1.1),('pine',6,27,1.2)): tree(w,k,x,z,cam,o,s)
    for k,x,z,s in (('rock',-3.2,5.6,1.),('rock2',-2.6,10.4,1.),('rock',3.9,8.6,1.1)): put(w,S,k,x,z,cam,o,s,y=-.05)
    for _ in range(420):
        x,z=q.uniform(-10,10),q.uniform(-2,15)
        if abs(x-sd_x(z))>1.45: put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.6,1.2),y=-.01,fl=0)
    mountains(w,o); return o
def tp5_props(w,S,cam): # 通铺：扫帚可以不在
    hlthings(S); o=[]; put(w,S,'bowl',LX-.28,LZ-.1,cam,o,y=.58,fl=0,key=-.1); return o
TPM=dict(NT_TP,amb=(.92,.92,.90),lamps=[(0,1.7,4.2,.22,.27,.31,5.)])
SETS3=dict(HX=(hx_build,hx_props),CG=(cg_build,cg_props),HL=(hl_build,hl_props),LN=(ln_build,ln_props),SD=(sd_build,sd_props),TP=(tp_build,tp5_props),CT=(ct_build,ct_props),BJ=(bj_build,bj_props))
if __name__=='__main__':
    V=View(); w,S=hx_build(); Z=PZ-.1
    def go(fn,cam,f,foc,**k): out=[]; st=pack(w.T+hx_props(w,S,cam)); f(lambda n,x,z,**o:w.man(n,x,z,cam,out,**o),cam,out); huaye(w,S,2.,cam,out); cv2.imwrite(fn,V.draw(w,st,out,cam,foc=foc,**k),[1,93])
    def ruler(M,cam,out):
        for x,z in ((0.95,Z),(-2.5,Z),(-5.4,11.6),(5.6,10.6),(-.5,3.5),(-6,16.5),(8.3,8)): M('dizi',x,z)
        hang(w,S,cam,out)
    def wide(M,cam,out):
        hang(w,S,cam,out); M('wan',-3.55,Z+.5,eyes='wide',mouth='o',brow=.5,armL=-.5,armR=-.5); M('you',-2.4,Z-.25,eyes='open',brow=-.5,mouth='flat',armR=-1.45,handR=jue,armL=-.25); M('xun',1.05,Z,flip=True,eyes='open',mouth='smile',armR=-2.35,handR=zhudao(-40),armL=-.3,lean=-.05); put(w,S,'sword',PX,PZ-.05,cam,out,y=1.22,fl=32,key=-.1); w.bar(47,1.05,Z,cam,out)
    a=sys.argv[1:]; HUD='第50天 · 好感50%'+('|炼气一层' if '甲' in a else '|炼气一层|御剑 绕树一圈' if '乙' in a else '')
    if '尺' in a: V.clean=True; go('hx_尺.jpg',look_at(-.6,2.0,-2.6,-.6,2.2,9,1250),ruler,9); V.clean=False
    if '全' in a: go('hx_全.jpg',look_at(-1.5,1.75,-.9,-.75,2.25,9,1400),wide,8.5,hud=HUD,cue='师兄砍饼，你在三步外用剑拦。')
    if '近' in a: go('hx_近.jpg',look_at(-1.2,1.35,2.65,-.62,1.42,8,1400),wide,5,hud=HUD,cue='一连十刀，饼连个口子都没有。')
