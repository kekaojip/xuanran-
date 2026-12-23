# -*- coding: utf-8 -*-
"""第5集的场景：BJ 百机堂院子，CT 镇口茶摊和对面符铺"""
import sys
from parts import *
from items import *
def things(): # 小道具贴图
    D=small()
    D['stone']=(bake('stone',60,50,lambda g:stone(g,30,24,15,3),3),.12,.10); D['ash']=(bake('ash',60,50,lambda g:stone(g,30,24,15,3,True),3),.12,.10); D['peach']=(bake('peach',60,60,lambda g:peach(g,28,38,17),3),.15,.15); D['half']=(bake('half',60,60,lambda g:peach(g,28,34,17,True),3),.15,.15)
    D['basket']=(bake('basket',150,130,lambda g:basket(g,72,118,104,7,16),2.4),.66,.57)
    def pot(g): g.fill(np.array([[60+44*math.cos(t),92+7*math.sin(t)] for t in np.linspace(0,6.28,20)]),'#1f2a2a',.4,3); g.ln(cr([[96,58],[118,52],[126,36]],2),9,'#3a2a26',1,0,.2); g.ln(cr([[96,58],[118,52],[126,36]],2),6,'#8a5a44',1,0,.2); g.shp(cr('30,40! 90,40! 104,62 92,90! 28,90! 16,62',2,True),g.lg([(0,'#b07a5c'),(1,'#6d4231')],20,0,100,0),2,'#3a221a'); g.shp(cr('34,40! 60,28 86,40!',2,True),'#a06a4e',1.8,'#3a221a'); g.shp(np.array([[60+5*math.cos(t),27+5*math.sin(t)] for t in np.linspace(0,6.1,12)]),'#6d4231',1.4,'#3a221a'); g.ln(cr([[26,48],[2,54],[10,78],[26,78]],2),5,'#3a221a',1,0,0)
    D['pot']=(bake('pot',134,102,pot,2.6),.30,.23)
    def bowl(g): g.fill(np.array([[30+22*math.cos(t),40+4*math.sin(t)] for t in np.linspace(0,6.28,20)]),'#1f2a2a',.4,2); g.shp(cr('6,14! 54,14! 46,34 38,40! 22,40! 14,34',2,True),g.lg([(0,'#f6f0e0'),(1,'#c9c0a8')],8,0,52,0),1.6,'#4a4438'); E=np.array([[30+24*math.cos(t),14+5*math.sin(t)] for t in np.linspace(0,6.28,24)]); g.shp(E,'#e9e2ce',1.5,'#4a4438'); g.fill(np.array([[30+20*math.cos(t),14.6+3.6*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#a8753e'); g.ln(np.array([[10.,25],[50,25]]),1.4,'#5f8a96',.9,.1,.1)
    D['bowl']=(bake('bowl',60,46,bowl,3.2),.15,.115)
    def vat(g): # 大水缸
        g.shp(cr('26,24! 224,24! 246,90 214,206! 36,206! 4,90',3,True),g.lg([(0,'#a98a6c'),(.35,'#8a6a52'),(1,'#4f3a32')],0,0,250,0),2.6,'#33231e',lambda:([g.ln(cr([[4,y],[125,y+14],[246,y]],4),1.8,'#4a342a',.8,0,0) for y in (64,74,150)],[cloudscroll(g,40+i*44,112,22,'#d9b98a',2,1 if i%2 else -1) for i in range(5)],g.fill(np.array([[40,30],[70,30],[62,200],[46,200]]),'#ffe8c0',.25,8)))
        E=lambda a,b:np.array([[125+a*math.cos(t),24+b*math.sin(t)] for t in np.linspace(0,6.28,40)]); g.shp(E(104,17),'#c4a684',2.4,'#33231e'); g.shp(E(92,12.5),'#5f8f98',1.8,'#33231e'); g.ln(np.array([[90.,26],[150,24]]),2,'#cfe9ee',.8,.2,.4)
    D['vat']=(bake('vat',250,210,vat,1.8),1.32,1.11)
    def flag(g): g.ln(np.array([[14.,2],[14,420]]),8,'#6b4a2e',1,0,0); g.ln(np.array([[14.,20],[110,20]]),5,'#6b4a2e',1,0,0); g.shp(cr('26,24! 106,24! 103,90 108,160 104,206! 66,190! 28,206! 31,120',3,True),g.lg([(0,'#c4503a'),(1,'#9c3b2c')],26,0,108,0),2,'#4a1f18',lambda:g.ln(cr([[34,30],[36,110],[33,196]],3),1.6,'#e9b48a',.8)); g.add('<text x="67" y="128" font-family="Noto Serif CJK SC" font-weight="900" font-size="62" text-anchor="middle" fill="#fbeecb">茶</text>')
    D['flag']=(bake('flag',120,424,flag,1.6),.98,3.45)
    def ding(g): # 香炉
        for x in (60,150,105): g.shp(cr(f'{x-9},120! {x+9},120! {x+13},196! {x-13},196!',2,True),'#5f6a5c',2,'#26302c')
        g.shp(cr('18,70! 192,70! 186,112 150,136 60,136 24,112',3,True),g.lg([(0,'#9aa58c'),(.4,'#73806e'),(1,'#414c46')],18,0,192,0),2.4,'#26302c',lambda:[cloudscroll(g,50+i*37,102,18,'#c9d0a8',1.8,1 if i%2 else -1) for i in range(4)]); g.shp(cr('10,56! 200,56! 194,74! 16,74!',2,True),'#87947e',2.2,'#26302c')
        for s in (-1,1): g.shp(cr(f'{105+s*84},56! {105+s*96},56! {105+s*98},14! {105+s*74},14! {105+s*74},30! {105+s*84},30!',2,True),'#73806e',2,'#26302c')
        for x in (90,105,120): g.ln(np.array([[x,58.],[x+(x-105)*.2,22]]),3,'#a8473a',1,0,.1); g.ln(cr([[x,20],[x+8,0],[x-6,-24]],3),3,'#e9e6da',.5,.2,.6)
    D['ding']=(bake('ding',210,200,ding,1.8),1.55,1.48); return D
def wallz(w,x,z0,z1,S,h=2.4): # 顺着 z 方向的院墙
    t=t_slabs('wall',4.,2.4,.36); n=max(1,round((z1-z0)/4.)); L=(z1-z0)/n
    for i in range(n):
        a,b=z0+i*L,z0+(i+1)*L; w.quad([(x+.22,h,a),(x+.22,h,b),(x+.22,0,b),(x+.22,0,a)],t); w.quad([(x-.22,h,b),(x-.22,h,a),(x-.22,0,a),(x-.22,0,b)],t)
        for s in (-1,1): w.quad([(x,h+.34,a),(x,h+.34,b),(x+s*.46,h-.02,b),(x+s*.46,h-.02,a)] if s<0 else [(x,h+.34,b),(x,h+.34,a),(x+s*.46,h-.02,a),(x+s*.46,h-.02,b)],t_tiles(),(0,0,1,.24)); w.quad([(x+s*.465,h+.04,a),(x+s*.465,h+.04,b),(x+s*.465,h-.18,b),(x+s*.465,h-.18,a)],t_eave())
        for s in (-1,1): w.quad([(x+s*.24,h-.05,a+.3),(x+s*.24,h-.05,b-.6),(x+s*.24,h-1.,b-.6),(x+s*.24,h-1.,a+.3)],S['vine'][0],key=-.02)
def t_lattice(n='lattice',w=2.2,h=3.2): # 隔扇门：上半窗棂糊纸，下半裙板，两扇
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),'#8a4a38')
        for k in range(2):
            x0,x1=W_*k/2+8,W_*(k+1)/2-8; yb=H_*.62; g.shp(np.array([[x0+10,14],[x1-10,14],[x1-10,yb],[x0+10,yb]],float),g.lg([(0,'#f1e3bd'),(1,'#d9c698')],0,0,0,yb),2,WD['l'])
            for i in range(1,6): x=x0+10+(x1-x0-20)*i/6; g.ln(np.array([[x,14.],[x,yb]]),4.5,'#7a4030',1,0,0); g.ln(np.array([[x+2,14.],[x+2,yb]]),1.1,WD['l'],.8,0,0)
            for i in range(1,10): y=14+(yb-14)*i/10; g.ln(np.array([[x0+10,y],[x1-10,y]]),4.5,'#7a4030',1,0,0); g.ln(np.array([[x0+10,y+2],[x1-10,y+2]]),1.1,WD['l'],.8,0,0)
            g.shp(np.array([[x0+14,yb+16],[x1-14,yb+16],[x1-14,H_-16],[x0+14,H_-16]],float),'#9a5540',2,WD['l']); cloudscroll(g,(x0+x1)/2,(yb+H_)/2,38,'#e0b585',2.6); g.ln(np.array([[W_*k/2+(4 if k else W_/2-4),0.],[W_*k/2+(4 if k else W_/2-4),H_]]),3,WD['l'],1,0,0)
        for y in (2,H_-2): g.ln(np.array([[0.,y],[W_,y]]),4,WD['l'],1,0,0)
    return bake(n,W_,H_,d,1.4)
def t_dark(n='dark',w=3.,h=3.2): # 殿里：暗处的格架
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),g.lg([(0,'#2c2022'),(1,'#4a352c')],0,0,0,H_))
        for j in range(4):
            y=H_*(.22+.19*j); g.fill(np.array([[W_*.08,y],[W_*.92,y],[W_*.92,y+9],[W_*.08,y+9]]),'#7a5540')
            for i in range(11): x=W_*(.11+.078*i); c=['#8fb0a4','#c9a661','#a8604c','#d9cba0','#6f8fa0'][r.randint(5)]; hh=r.uniform(24,52); g.shp(cr([[x-13,y,1],[x-15,y-hh*.6],[x-7,y-hh,1],[x+7,y-hh,1],[x+15,y-hh*.6],[x+13,y,1]],2,True),mix(c,'#3a2a2c',.35),1.6,'#1c1416')
    return bake(n,W_,H_,d,1.3)
def table(w,x,z,L,D,h,c='#8d5a3c',n='tabtop',cloth=None): # 桌：桌面厚 6 厘米，四条腿
    top=t_wood(n,L,D,mix(c,'#ffe2ac',.22),False,planks=4); sd=t_wood(n+'s',L,.10,c,False); lg=t_wood('leg',.1,.8,mix(c,'#2a1c24',.1)); w.box(x-L/2,x+L/2,h-.07,h,z-D/2,z+D/2,sd,sd,top)
    for a in (-1,1):
        for b in (-1,1): X,Z=x+a*(L/2-.09),z+b*(D/2-.09); w.box(X-.04,X+.04,0,h-.07,Z-.04,Z+.04,lg)
    if cloth: w.quad([(x-L/2-.01,h+.005,z-D/2-.012),(x+L/2+.01,h+.005,z-D/2-.012),(x+L/2+.01,.12,z-D/2-.012),(x-L/2-.01,.12,z-D/2-.012)],cloth,key=-.03)
# ================= 百机堂 =================
BZ_=19.; BEL=.64
def bj_build():
    w=World(); S=things(); turf(w); w.quad([(-10.5,0,24),(10.5,0,24),(10.5,0,-4),(-10.5,0,-4)],t_slabs('yard',21,28,.95,['#bdb9a4','#aeb0a0','#c9c1a3','#a8ada2','#b8b099'],.16,.72,(.8,1.5)),fl=2)
    pl=t_slabs('bplat_s',8,BEL,.32,['#a9ab98','#b7b39c','#9ba092'],.5,wm=(.6,1.1)); w.box(-8.2,8.2,0,BEL,BZ_-3.8,BZ_+3.8,pl,top=t_slabs('bplat_t',8,4,.8,wm=(.7,1.2))); st=t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1)); steps(w,-2.6,2.6,BZ_-3.8,3,st)
    red=t_wood('bpillar',1.4,3.8,'#9a4f3c',edge=False); ba=t_slabs('base',1.6,.2,.2,['#c4c0a8'],0); P=(-6.6,-4.2,-1.8,1.8,4.2,6.6); zf,zb=BZ_-2.8,BZ_-1.1
    for x in P: w.cyl(x,zf,.38,BEL,BEL+.18,ba,r1=.33); w.cyl(x,zf,.22,BEL+.16,4.85,red)
    la=t_lattice()
    for a,b in zip(P[:-1],P[1:]):
        if a==-1.8: w.quad([(a-.9,5.3,zb+1.5),(b+.9,5.3,zb+1.5),(b+.9,BEL,zb+1.5),(a-.9,BEL,zb+1.5)],t_dark('dark2',5.4,4.6),L=(.62,0)); continue
        w.quad([(a,4.2,zb),(b,4.2,zb),(b,BEL,zb),(a,BEL,zb)],la)
    dl=t_lattice()
    for s in (-1,1): w.quad([(s*1.8 if s<0 else 1.25,4.2,zb if s<0 else zb+1.2),(-1.25 if s<0 else 1.8,4.2,zb+1.2 if s<0 else zb),(-1.25 if s<0 else 1.8,BEL,zb+1.2 if s<0 else zb),(s*1.8 if s<0 else 1.25,BEL,zb if s<0 else zb+1.2)],dl,(0,0,.5,1))
    for s in (-1,1): w.quad([(s*6.9,4.5,zb+(3 if s<0 else 0)),(s*6.9,4.5,zb+(0 if s<0 else 3)),(s*6.9,BEL,zb+(0 if s<0 else 3)),(s*6.9,BEL,zb+(3 if s<0 else 0))],t_slabs('wall',4.,2.4,.36))
    br=t_wood('beam2',4.6,.3,'#8d5a40',False)
    for a in (-6.9,-2.3,2.3): w.box(a,a+4.6,4.28,4.66,zf-.13,zf+.13,t_beam(4.6,.38),br)
    w.box(-7.1,7.1,4.66,4.80,zf-.17,zf+.17,br); w.quad([(-7.1,4.8,zb),(7.1,4.8,zb),(7.1,4.2,zb),(-7.1,4.2,zb)],br)
    for a in (-7.2,-2.4,2.4): w.box(a,a+4.8,4.80,5.34,zf-.25,BZ_+2.6,t_dou(4.8,.54,6))
    w.box(-1.35,1.35,4.30,5.32,zf-.50,zf-.38,t_sign('百机堂',2.7,1.02),br); hiproof(w,0,BZ_,9.0,5.2,5.2,5.36,9.0,.7,ux=7.2,uz=3.05,S=S)
    wallz(w,-9.6,2,BZ_+2,S); wallz(w,9.6,2,BZ_+2,S); wall(w,-21,-9.6,BZ_+2,S); wall(w,9.6,21,BZ_+2,S)
    cl=bake('runner',2.6*U,.66*U,lambda g:(g.fill(rect(2.6*U,.66*U),g.lg([(0,'#a8473a'),(1,'#7d3026')],0,0,0,120)),[g.ln(np.array([[0.,y],[2.6*U,y]]),2.4,'#e6c27a',1,0,0) for y in (12,106)],[cloudscroll(g,2.6*U*(i+.5)/5,60,30,'#e6c27a',2.2,1 if i%2 else -1) for i in range(5)]),1.4)
    table(w,4.5,12.2,2.6,.9,.68,n='btab',cloth=cl); return w,S
def bj_props(w,S,cam):
    o=[]
    for k,x,z,s in (('pine',-12.8,22,1.1),('maple',12.6,22.5,1.1),('pine',-14,10,1.),('maple',14.5,9,1.),('pine',-7,32,1.2),('pine',8.5,33,1.2),('maple',0,36,1.1),('maple',-8.3,16.6,.62)): tree(w,k,x,z,cam,o,s)
    put(w,S,'ding',-1.9,11.5,cam,o,1.1); put(w,S,'vat',-8.1,7.4,cam,o); put(w,S,'vat',-8.3,9.0,cam,o,.8); put(w,S,'vat',8.2,12.6,cam,o)
    for x in (-3.0,3.0,-5.4,5.4): put(w,S,'lantern',x,BZ_-2.85,cam,o,y=3.18,fl=0,L=(1.05,0),key=-.1)
    q=np.random.RandomState(4)
    for s in (-1,1):
        for z in np.arange(2.5,20,.55): put(w,S,['tuft','tuft2','flower'][q.randint(3)],s*9.25,z+q.uniform(-.2,.2),cam,o,q.uniform(.6,1.1),fl=0)
    for i in range(6): put(w,S,'stone',3.7+i*.24,12.0+.12*(i%2),cam,o,1.3,y=.68,fl=0,key=-.1)
    mountains(w,o); return o
# ================= 镇口茶摊 + 符铺 =================
def t_shop(n,w,h,kind): # 铺面：板门 boards / 民居 home
    W_,H_=w*U,h*U
    def d(g):
        g.fill(rect(W_,H_),'#d9cfb4' if kind=='home' else '#9a6b4a')
        if kind=='home':
            for _ in range(26): x,y=r.uniform(0,W_),r.uniform(0,H_); g.fill(np.array([[x+r.uniform(30,90)*math.cos(t),y+r.uniform(20,60)*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#b8ab8a','#efe6cc','#a3a58c'][r.randint(3)],.3,10)
            g.fill(np.array([[0,H_*.82],[W_,H_*.82],[W_,H_],[0,H_]]),'#8f9484',.9); g.ln(np.array([[0,H_*.82],[W_,H_*.82]]),2,'#4d5450',.9,0,0)
            for x in (.22,.78): a,b,c,e=W_*(x-.11),W_*(x+.11),H_*.28,H_*.62; g.shp(np.array([[a,c],[b,c],[b,e],[a,e]]),'#f0deae',3,WD['l']); [g.ln(np.array([[a+(b-a)*i/5,c],[a+(b-a)*i/5,e]]),4,'#6d4231',1,0,0) for i in range(1,5)]; [g.ln(np.array([[a,c+(e-c)*i/5],[b,c+(e-c)*i/5]]),4,'#6d4231',1,0,0) for i in range(1,5)]; g.ln(np.array([[a-8,e+5],[b+8,e+5]]),9,'#6d4231',1,0,0)
            a,b=W_*.40,W_*.60; g.shp(np.array([[a,H_*.20],[b,H_*.20],[b,H_],[a,H_]]),'#7d4c38',3,WD['l']); g.ln(np.array([[(a+b)/2,H_*.2],[(a+b)/2,H_]]),2.4,WD['l'],1,0,0); [g.ln(np.array([[a+(b-a)*i/8,H_*.22],[a+(b-a)*i/8,H_]]),1.2,WD['l'],.5,0,0) for i in range(1,8)]; [g.shp(np.array([[(a+b)/2+s*14+6*math.cos(t),H_*.62+6*math.sin(t)] for t in np.linspace(0,6.1,14)]),'#d6b36a',1.6,WD['l']) for s in (-1,1)]
        else:
            m=max(2,round(w/.36)); 
            for i in range(m): x0,x1=W_*i/m,W_*(i+1)/m; c=mix('#a5764f',['#c79a68','#8a5c3e','#b58458'][r.randint(3)],.5); g.fill(np.array([[x0,0],[x1,0],[x1,H_],[x0,H_]]),c); g.ln(np.array([[x1,0.],[x1,H_]]),2.6,WD['l'],1,0,0); g.ln(np.array([[x0+3,0.],[x0+3,H_]]),1.3,'#e3b98a',.6,0,0); [g.ln(cr([[x0+r.uniform(8,(x1-x0)-8),a],[x0+r.uniform(8,(x1-x0)-8),a+60],[x0+r.uniform(8,(x1-x0)-8),a+150]],4),1,WD['l'],.45,.3,.5) for a in r.uniform(0,H_-150,6)]
            for y in (H_*.12,H_*.88): g.ln(np.array([[0.,y],[W_,y]]),10,'#6d4231',1,0,0); g.ln(np.array([[0.,y+5],[W_,y+5]]),1.6,WD['l'],.9,0,0)
    return bake(n,W_,H_,d,1.3)
def house(w,x0,x1,z,d,S,front=None,ye=3.3,yr=5.1): # 临街房：前脸朝 -z，双坡顶；front=None 时不画前脸（自己搭）
    side=t_shop('side_home',d,ye,'plain') if False else bake('gablew',d*U,yr*U,lambda g:(g.fill(rect(d*U,yr*U),'#d5cbb0'),[g.fill(np.array([[x+50*math.cos(t),y+40*math.sin(t)] for t in np.linspace(0,6.28,14)]),c,.3,10) for x,y,c in zip(r.uniform(0,d*U,14),r.uniform(0,yr*U,14),['#b8ab8a','#efe6cc']*7)]),1)
    zm=z+d/2
    if front is not None: w.quad([(x0,ye,z),(x1,ye,z),(x1,0,z),(x0,0,z)],front)
    for s,x in ((-1,x0),(1,x1)):
        a,b=(z+d,z) if s<0 else (z,z+d); w.quad([(x,ye,a),(x,ye,b),(x,0,b),(x,0,a)],side,(0,.38,1,1)); w.tri([np.array([x,yr,zm]),np.array([x,ye,b]),np.array([x,ye,a])],[(.5,0),(1,.38),(0,.38)],side,3,1.,0.,[w.lt((s,0,0))]*3)
    o=.7; e=.45; n=max(1,round((x1-x0+2*e)/4.)); L=(x1-x0+2*e)/n; k=(yr-ye)/(d/2); ye2=ye-k*o*.62; tl,ev=t_tiles(),t_eave()
    for i in range(n):
        a,b=x0-e+i*L,x0-e+(i+1)*L
        for s in (-1,1): zz=zm+s*(d/2+o); f=lambda u,v,a=a,b=b,s=s,zz=zz:(a+(b-a)*u,yr+.06+(ye2-yr)*(v**.86),zm+(zz-zm)*v); w.grid(f,1,6,tl); w.quad([(a,ye2+.10,zz+s*.01),(b,ye2+.10,zz+s*.01),(b,ye2-.12,zz+s*.01),(a,ye2-.12,zz+s*.01)],ev,key=-.04)
    rg=t_ridge(); [w.quad([(x0-e,yr+.30,zm+q),(x1+e,yr+.30,zm+q),(x1+e,yr-.04,zm+q),(x0-e,yr-.04,zm+q)],rg) for q in (-.09,.09)]
    br=t_wood('beam2',4.6,.3,'#8d5a40',False); w.box(x0-e+.1,x1+e-.1,ye-.16,ye+.02,z-.10,z+.04,br); rf=t_raft(8.,44); w.quad([(x0-e,ye2-.02,z-o),(x1+e,ye2-.02,z-o),(x1+e,ye,z),(x0-e,ye,z)],rf,L=(.6,0),fl=2)
    for x in (x0+.02,x1-.02): w.box(x-.10,x+.10,0,ye,z-.10,z+.10,t_wood('post',.2,3,'#8a5440'))
FX0,FX1,FZ=-1.7,3.3,13.2 # 符铺左右和铺面位置
OP=(.35,2.75) # 敞开的那一段
def ct_build():
    w=World(sun=(-.80,.50,-.34)); S=things(); turf(w)
    def lane(g): # 夯土街面 + 两道石板
        X=lambda x:(x+16)*U*.6; Z=lambda z:(16-z)*U*.6
        for _ in range(200): x,y=r.uniform(0,32*U*.6),r.uniform(0,20*U*.6); g.ln(cr([[x,y],[x+r.uniform(20,60),y+r.normal(0,3)],[x+r.uniform(70,130),y+r.normal(0,4)]],4),1.4,'#8f7d5c',.4,.3,.5)
        paving(g,X(-16),X(16),Z(13.1),Z(11.6),.5*U*.6,.7*U*.6,1.3*U*.6,['#b9b29a','#a8a692','#c6bb98'],.15,1.2); paving(g,X(-16),X(16),Z(8.6),Z(7.4),.6*U*.6,.8*U*.6,1.5*U*.6,['#b9b29a','#a8a692','#c6bb98'],.15,1.2)
        for _ in range(160): x,y=r.uniform(0,32*U*.6),r.uniform(0,20*U*.6); g.fill(np.array([[x+r.uniform(3,7)*math.cos(t),y+r.uniform(2,5)*math.sin(t)] for t in np.linspace(0,6.28,8)]),['#8d8468','#b7aa86','#776f58'][r.randint(3)],.8)
    def street(g): g.fill(rect(32*U*.6,20*U*.6),'#c3b187'); [g.fill(np.array([[x+q*math.cos(t),y+q*.5*math.sin(t)] for t in np.linspace(0,6.28,16)]),c,.3,20) for x,y,q,c in zip(r.uniform(0,3600,60),r.uniform(0,2300,60),r.uniform(60,220,60),['#a89568','#d9c9a0','#b4a074']*20)]; lane(g)
    w.quad([(-16,0,16),(16,0,16),(16,0,-4),(-16,0,-4)],bake('street',32*U*.6,20*U*.6,street,1.45),fl=2)
    home=t_shop('home',6.,3.3,'home'); bd=t_shop('boards',5.,3.3,'boards')
    house(w,-9.4,-3.2,13.0,5.,S,home); house(w,-15.8,-10.2,13.4,5.,S,bd); house(w,4.8,10.8,13.0,5.,S,home); house(w,11.8,17.,13.3,5.,S,bd); house(w,FX0,FX1,FZ,5.,S,None,3.5,5.5)
    # 符铺前脸：左边上着板，中间敞开，里头有柜台和符架
    b2=t_shop('fboards',2.,2.4,'boards'); w.quad([(FX0,2.4,FZ),(OP[0],2.4,FZ),(OP[0],0,FZ),(FX0,0,FZ)],b2); w.quad([(OP[0],2.4,FZ+.02),(OP[0],2.4,FZ+.12),(OP[0],0,FZ+.12),(OP[0],0,FZ+.02)],b2,(0,0,.1,1)); w.quad([(OP[1],2.4,FZ),(FX1,2.4,FZ),(FX1,0,FZ),(OP[1],0,FZ)],b2,(0,0,.3,1)); w.quad([(FX0,3.5,FZ),(FX1,3.5,FZ),(FX1,2.4,FZ),(FX0,2.4,FZ)],t_wood('lintel',5.,1.1,'#8d5a40',False,planks=2))
    def tal(g): # 符架
        W_,H_=5*U,2.6*U; g.fill(rect(W_,H_),g.lg([(0,'#4a352c'),(1,'#6b4c3a')],0,0,0,H_))
        for j in range(3):
            y=H_*(.10+.27*j); g.ln(np.array([[20.,y],[W_-20,y]]),6,'#8d6247',1,0,0)
            for i in range(17): x=42+i*(W_-84)/16; h=r.uniform(84,100); q=r.normal(0,2.5); g.shp(np.array([[x-17,y+6],[x+17,y+6],[x+17+q,y+h],[x-17+q,y+h]]),['#f0d98c','#e9cd78','#f4e3a4'][r.randint(3)],1.5,'#7a5a2c'); P=cr([[x+q*.3,y+16],[x-8+q*.5,y+30],[x+9+q*.6,y+42],[x-9+q*.7,y+56],[x+8+q*.8,y+68],[x+q,y+h-9]],2); g.ln(P,2.4,'#b8402e',.95,.1,.2); g.ln(np.array([[x-9,y+18.],[x+9,y+18]]),2,'#b8402e',.95,0,0)
    ts=bake('talis',5*U,2.6*U,tal,1.2); w.quad([(FX0,2.6,FZ+3),(FX1,2.6,FZ+3),(FX1,0,FZ+3),(FX0,0,FZ+3)],ts,L=(.86,0)); w.quad([(FX0,.01,FZ+3),(FX1,.01,FZ+3),(FX1,.01,FZ),(FX0,.01,FZ)],t_wood('floor',5,3,'#8a6148',False,planks=9),L=(.7,0),fl=0)
    for x,a,b in ((FX0+.05,FZ,FZ+3),(FX1-.05,FZ+3,FZ)): w.quad([(x,2.6,a),(x,2.6,b),(x,0,b),(x,0,a)],b2,L=(.6,0),fl=0)
    ct=t_wood('counter',2.0,1.0,'#8d5a3c',planks=5); w.box(.75,2.65,0,.82,FZ+1.3,FZ+1.85,ct,ct,t_wood('ctop',2,.6,'#b07a52',False))
    w.box(.72,2.38,2.50,3.12,FZ-.16,FZ-.06,t_sign('符铺',1.66,.62,'#5a2a24')); w.box(-1.15,-.70,.95,2.30,FZ-.14,FZ-.05,t_sign('护身灵符',.45,1.35,'#21454a','#f0cf82',True))
    # 茶棚
    bam=bake('bamboo',60,500,lambda g:(g.fill(rect(60,500),g.lg([(0,'#b9b06a'),(.5,'#d9cf8c'),(1,'#8a8448')],0,0,60,0)),[g.ln(np.array([[0.,y],[60,y]]),3.4,'#5f5a30',1,0,0) for y in range(30,500,84)]),1.4)
    X0,X1,Z0,Z1=-2.7,2.7,2.9,6.3
    for x in (X0+.1,X1-.1): w.cyl(x,Z0+.1,.045,0,2.5,bam,8); w.cyl(x,Z1-.1,.045,0,2.85,bam,8)
    def cloth(g):
        W_,H_=5.6*U,3.6*U; g.fill(rect(W_,H_),'#cdbb8e')
        for i in range(0,14,2): g.fill(np.array([[W_*i/14,0],[W_*(i+1)/14,0],[W_*(i+1)/14,H_],[W_*i/14,H_]]),'#a8895a',.75)
        for _ in range(50): x,y=r.uniform(0,W_),r.uniform(0,H_); g.ln(cr([[x,y],[x+r.normal(0,10),y+50],[x+r.normal(0,16),y+120]],4),1.3,'#6d5636',.5,.3,.5)
        for x,y in ((.3,.4),(.72,.68)): p=np.array([W_*x,H_*y]); g.shp(p+np.array([[-32,-28],[30,-32],[34,26],[-28,30]]),'#8f7f9a',2,'#4a3a2c'); [g.ln(np.array([p+[-32+i*9,-34],p+[-34+i*9,-24]]),1.7,'#f0e2b8',1,0,0) for i in range(8)]
    ctx_=bake('awning',5.6*U,3.6*U,cloth,1.1); sag=lambda a,b:(X0-.1+(X1-X0+.2)*a,2.42+.50*b-.16*math.sin(math.pi*a)*(1-.3*b)-.10*math.sin(math.pi*b),Z0-.2+(Z1-Z0+.4)*b); w.grid(lambda a,b:sag(a,1-b),14,8,ctx_)
    fl_=bake('flap',5.6*U,.30*U,lambda g:[g.shp(cr([[x0,0,1],[x0+76,0,1],[x0+76,30],[x0+38,52],[x0,30]],2,True),'#a8895a' if i%2==0 else '#cdbb8e',1.8,'#4a3a2c') for i,x0 in enumerate(np.arange(0,5.6*U-1,76))],1.6); w.grid(lambda a,b:(lambda p:(p[0],p[1]-.28*b,p[2]-.01))(sag(a,0)),14,1,fl_,fl=3)
    table(w,0,TZ,1.5,.85,TH,n='ttab'); table(w,-2.1,5.6,.9,.5,.64,n='stab')
    for x in (-1.22,1.22): table(w,x,TZ+.05,.40,.40,.42,'#7d5038','stool')
    cy=bake('clay',300,160,lambda g:(g.fill(rect(300,160),g.lg([(0,'#a5714f'),(1,'#6d4632')],0,0,0,160)),[g.ln(np.array([[0.,y],[300,y]]),1.8,'#4a2c20',.8,0,0) for y in (20,120)]),1.2); w.cyl(2.2,5.7,.26,0,.58,cy,16,.30); return w,S
TZ=4.4; TH=.60 # 桌面 0.6 米：小人头大身短，坐下肩膀只有 0.66 米，桌子按手够得着来定
def ct_props(w,S,cam):
    o=[]
    for k,x,z,s in (('pine',-12,21,1.),('maple',-2.2,21.5,1.05),('maple',12.6,21,1.),('pine',4.4,23,1.1),('pine',-19,16,1.1),('maple',20,17,1.1),('pine',-9,27,1.2),('pine',14,30,1.2)): tree(w,k,x,z,cam,o,s)
    put(w,S,'flag',-3.1,3.2,cam,o); put(w,S,'pot',2.2,5.7,cam,o,1.4,y=.57); put(w,S,'pot',-2.25,5.6,cam,o,.8,y=.64)
    for i in range(4): put(w,S,'bowl',-2.4+i*.17,5.45,cam,o,.9,y=.64,fl=0,key=-.1)
    for x in (.62,2.52): put(w,S,'lantern',x,FZ-.35,cam,o,y=1.66,fl=0,L=(1.05,0),key=-.1)
    put(w,S,'pot',.10,TZ+.14,cam,o,.95,y=TH,key=-.1); q=np.random.RandomState(8)
    for x in np.arange(-15,16,.7):
        if not FX0<x<FX1+.3: put(w,S,['tuft','tuft2','flower'][q.randint(3)],x+q.uniform(-.2,.2),12.85,cam,o,q.uniform(.6,1.),fl=0)
    put(w,S,'vat',-3.9,12.3,cam,o,.75); put(w,S,'rock2',4.4,9.6,cam,o,.5); mountains(w,o); return o
if __name__=='__main__':
    V=View()
    for a in sys.argv[1:]:
        if a=='b':
            w,S=bj_build(); cam=look_at(-3.4,1.9,-1.2,.9,2.5,12,1330); out=[]; st=pack(w.T+bj_props(w,S,cam)); M=lambda n,x,z,**o:w.man(n,x,z,cam,out,**o)
            M('zhishi',4.5,13.0,eyes='half',armL=-1.1)
            for i,(x,z) in enumerate(((4.2,11.2),(4.75,10.0),(5.2,8.6),(5.6,7.2),(5.9,5.9),(6.4,4.6),(6.9,3.4))): M('dizi',x,z,flip=True,eyes=['open','happy','happy','open','happy','happy','happy'][i],mouth=['flat','smile','grin','smile','smile','grin','smile'][i],blink=i*.5,t=i,armL=[-1.2,.1,-.2,.2,-.3,.1,-.1][i]); w.bar(35,x,z,cam,out)
            M('you',-.95,4.5,eyes='open',brow=.6,mouth='flat',armR=-.55,armL=-.6,handR=people.broom,look=(3,0)); M('wan',-2.75,6.4,eyes='wide',look=(5,0),mouth='o',armR=-.5,armL=-.55,handR=people.broom); M('meng',-6.2,9.2,sit=True,eyes='open',look=(3,5),brow=.5); M('jie',1.75,6.2,eyes='half',mouth='flat',armL=-1.0,handL=people.vase,walk=True,t=.5); w.bar(3,1.75,6.2,cam,out)
            cv2.imwrite('s_百机堂.jpg',V.draw(w,st,out,cam,foc=8,hud='第35天 · 好感35%'),[1,94])
        if a=='c':
            w,S=ct_build(); cam=look_at(-.35,1.46,-.05,.25,1.56,8,1330); out=[]; st=pack(w.T+ct_props(w,S,cam)); M=lambda n,x,z,**o:w.man(n,x,z,cam,out,**o)
            M('you',-1.12,TZ-.17,chair=True,L=(.98,0),brow=1,sweat=1,eyes='open',mouth='flat',armL=-.95,armR=-.6); M('qing',1.10,TZ-.17,chair=True,flip=True,L=(.98,0),eyes='happy',mouth='teeth',red=.45,armL=-.55,armR=-1.75,handL=people.hilt); w.bar(35,1.10,TZ-.17,cam,out,y=1.97)
            put(w,S,'basket',-.44,TZ-.05,cam,out,.8,y=TH,key=-.12); put(w,S,'bowl',.50,TZ+.12,cam,out,y=TH,key=-.12); put(w,S,'peach',-.02,TZ-.25,cam,out,y=TH,key=-.12)
            for i in range(5): put(w,S,'stone',.12+i*.13,TZ-.32,cam,out,y=TH,fl=0,key=-.14)
            M('meng',.36,FZ+.35,eyes='wide',mouth='o',L=(.85,0)); M('pu',1.9,FZ+2.3,flip=True,eyes='half',L=(.85,0))
            cv2.imwrite('s_茶摊.jpg',V.draw(w,st,out,cam,DUSK,foc=5,hud='第37天 · 好感37%'),[1,94])
