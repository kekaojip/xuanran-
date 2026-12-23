# -*- coding: utf-8 -*-
"""人物志·向之礼 后半场景：天阶断路、荒坪、海上节点、青蛟峰、元神灯、客栈"""
from sets7 import *
from setsxz import *
import setsxz,xzl,world,people,nature
C['xzlg']=dict(cloth='#3a4668',light='#66769e',belt='#c9a052',hair='#b9b2a2',tie='#c9a052')   # 化神本相，墨蓝袍金腰带
C['xzl3']=dict(cloth='#7a5f48',light='#9c7f63',belt='#4a3a2c',hair='#a69e8c',tie='#5a4636')   # 客栈掌柜
C['feng']=dict(cloth='#5c6a52',light='#83917a',belt='#2f3428',hair='#77746c',tie='#2f3428')
C['hu']=dict(cloth='#3a2d38',light='#5d4a58',belt='#8e2f2a',hair='#241f22',tie='#8e2f2a')
C['zhai']=dict(cloth='#6b4a86',light='#9473ae',belt='#33233f',hair='#2b2433',tie='#33233f')
C['xie1']=dict(cloth='#8e1c1c',light='#c23a30',belt='#4a0c10',hair='#6a1014',tie='#4a0c10'); C['xie2']=dict(cloth='#8e1c1c',light='#c23a30',belt='#4a0c10',hair='#3a0a0e',tie='#4a0c10')
def fengf(P,O,ink,G,E): P('M-14 -15L5 -11',None,'#55524a',4.6); P('M17 -11L35 -15',None,'#55524a',4.6); P('M12 14Q2 16 -6 40M18 14Q27 16 35 40',None,'#77746c',3.6); P('M8 32Q15 36 22 32Q21 52 15 66Q9 52 8 32Z','#77746c',ink,1.4)
def huf(P,O,ink,G,E): P('M-16 -18L6 -10',None,'#241f22',6); P('M16 -10L37 -18',None,'#241f22',6); P('M-14 14Q0 24 12 14Q28 24 42 12Q44 40 14 56Q-14 42 -14 14Z','#241f22',ink,1.8); P('M6 25q8 5 16 0',None,'#c9857a',2.6)
def sick(P,O,ink,G,E): xzl.beardw(P,O,ink,G,E); P('M-9 13q6 4 12 0M20 13q6 4 12 0',None,'#8a7a5c',1.6,.8)
K['xzlg']=dict(faceExtra=xzl.beardw); K['xzl3']=dict(faceExtra=sick); K['feng']=dict(faceExtra=fengf); K['hu']=dict(faceExtra=huf); K['zhai']=dict(faceExtra=lambda P,O,ink,G,E:(P('M-14 -13L5 -16M17 -16L35 -13',None,ink,4.6),P('M10 14Q3 13 -3 20M18 14Q25 13 31 20',None,'#2b2433',3)))
K['xie1']=dict(faceExtra=lambda P,O,ink,G,E:P('M-4 27Q12 34 32 26Q36 46 26 60Q20 72 13 80Q8 68 1 58Q-6 44 -4 27Z','#d8604f','#4a0c10',1.8)); K['xie2']=dict(faceExtra=lambda P,O,ink,G,E:(P('M-14 14Q0 24 12 14Q28 24 42 12Q44 40 14 56Q-14 42 -14 14Z','#4a0c10','#2a0508',1.8),P('M-16 -18L6 -10M16 -10L37 -18',None,'#2a0508',6)))
GR=['#b5b6a4','#a3a998','#c2bea6','#98a094','#aeb09c']
def t_pk(n,rad): # 山顶：旧石坪，边上是土和草
    s=rad*2.4
    def d(g):
        W_=s*U*.6; g.fill(rect(W_,W_),'#a9ab92'); paving(g,0,W_,0,W_,.8*U*.6,.7*U*.6,1.3*U*.6,GR,.5,1.4)
        q=R8(4); [g.fill(np.array([[x+a*math.cos(t),y+a*.6*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#8aa06c','#7f9868','#a9b583'][q.randint(3)],.55,12) for x,y,a in zip(q.uniform(0,W_,40),q.uniform(0,W_,40),q.uniform(30,90,40))]
    return bake(n,int(s*U*.6),int(s*U*.6),d,1.)
def t_wave():
    def d(g):
        q=R8(9); g.fill(rect(1000,1000),'#3f6f80')
        for _ in range(70): x,y=q.uniform(0,1000),q.uniform(0,1000); g.fill(El(x,y,q.uniform(60,160),q.uniform(14,34)),['#4f8494','#35606f','#5b93a0'][q.randint(3)],.5,8)
        for _ in range(420): x,y=q.uniform(0,1000),q.uniform(0,1000); L=q.uniform(20,80); g.ln(cr([[x,y],[x+L*.3,y-6],[x+L*.6,y+2],[x+L,y-3]],4),q.uniform(1.4,3),['#a9d0d2','#d9ece6','#6fa5ae'][q.randint(3)],.7,.3,.4)
    return bake('wave',1000,1000,d,1.4)
def t_rockf(): 
    def d(g):
        q=R8(6); g.fill(rect(1200,500),'#8f9686'); 
        for i in range(60): x=q.uniform(0,1200); y=q.uniform(-40,300); P=cr([[x,y],[x+q.normal(0,16),y+90],[x+q.normal(0,26),y+q.uniform(150,260)]],5); g.ln(P,q.uniform(2,4.4),'#3d4a48',.8,.1,.4); g.fill(np.vstack([P,P[::-1]+[q.uniform(14,34),0]]),['#b9bca8','#6f7a70','#a3a998'][q.randint(3)],.5,3)
    return bake('rockf',1200,500,d,1.)
def t_cloudy(): return bake('yunx',900,260,lambda g:[nature.cloud(g,x,y,ww,n) for x,y,ww,n in ((250,200,420,6),(620,170,460,7))],1.)
PR=7.4; PZC=6.4
def pk_build(kind):
    w=World(sun=(-.62,.60,-.42)); S=tian7(tian(hxthings())); q=R8(17); ph=q.uniform(0,6.28,4); wob=lambda a:1+.06*math.sin(2*a+ph[0])+.05*math.sin(3*a+ph[1])+.03*math.sin(7*a+ph[2]); tp=t_pk('pktop',PR); rf=t_rockf(); rx=PR*1.15
    w.grid(lambda a,b:(rx*(1-b)*wob(a*6.283)*math.sin(a*6.283),0,PZC+PR*(1-b)*wob(a*6.283)*math.cos(a*6.283)),36,3,tp,2,uv=lambda a,b:(.5+.46*(1-b)*math.sin(a*6.283),.5-.46*(1-b)*math.cos(a*6.283)))
    for m in range(4): w.grid(lambda a,b,m=m:(lambda th,k:(-rx*k*wob(th)*math.sin(th),-9*b,PZC-PR*k*wob(th)*math.cos(th)))((m+a)/4*6.28319,1+.10*b+.06*math.sin(b*9+m)),12,4,rf,2,nz=1)
    if kind=='sea': w.quad([(-180,-1.6,190),(180,-1.6,190),(180,-1.6,-40),(-180,-1.6,-40)],t_wave(),(0,0,9,6),fl=2) if 0 else [w.quad([(x,-1.6,z+20),(x+20,-1.6,z+20),(x+20,-1.6,z),(x,-1.6,z)],t_wave(),fl=2) for x in range(-100,100,20) for z in range(-20,120,20)]
    else: w.quad([(-170,-8,170),(170,-8,170),(170,-8,-40),(-170,-8,-40)],soft('yunhai2','#fbf8ec',3,1024,512),fl=36,L=(.97,0)); w.quad([(-170,-13,170),(170,-13,170),(170,-13,-40),(-170,-13,-40)],bake('seab2',60,60,lambda g:g.fill(rect(60,60),'#dfe8e2'),1),fl=36,L=(.96,0))
    if kind=='stairs':
        st=t_slabs('tjst',3.4,.36,.36,['#d2cdb4','#c4c0a8','#dcd7be'],.12,wm=(.6,1.1)); tt=t_slabs('tjtp',3.4,.62,.6,['#ddd8c0','#cfcab2'],.05)
        for k in range(24):
            if k in (21,): continue
            j=q.normal(0,.05)*(k>16); x0,x1=-1.7+(.5*q.rand() if k>18 else 0),1.7-(.9*q.rand() if k>18 else 0); w.box(x0+j,x1+j,.36*k,.36*k+.36,9.4+.60*k,10.04+.60*k,st,st,tt)
        for x,y,z,s in ((-1.0,9.4,24.6,.7),(.9,10.1,25.6,.55),(-.3,11.3,27.2,.6),(1.6,12.2,29,.4),(-1.5,13.4,31,.45),(.4,15.,34,.4)): w.box(x-s,x+s,y,y+.3,z,z+.6,st,st,tt) # 断了，剩几块浮着
        po=t_slabs('tjpo',.5,1.6,.4,['#cfcab2','#b9b59e'],.2)
        for x in (-2.15,2.15): w.box(x-.25,x+.25,0,1.7,9.0,9.5,po); w.box(x-.34,x+.34,1.7,1.88,8.9,9.6,st)
    if kind=='table':
        w.cyl(2.7,8.4,.62,.50,.60,t_slabs('base',1.6,.2,.2,['#c4c0a8'],0),r1=.62); w.cyl(2.7,8.4,.24,0,.52,t_slabs('base',1.6,.2,.2,['#c4c0a8'],0),r1=.3)
        w.quad([(2.08,.61,9.02),(3.32,.61,9.02),(3.32,.61,7.78),(2.08,.61,7.78)],bake('stt',240,240,lambda g:(g.shp(El(120,120,116,116),'#cfcab2',3,SL),g.ln(El(120,120,96,96),2,SL,.5)),1.5),fl=2)
    return w,S
def pk_props(kind):
    def f(w,S,cam):
        o=[]; q=R8(8); cl=t_cloudy()
        if kind in ('stairs','table'):
            for k,x,z,s in (('pine',-6.6,8.8,.85),('pine',6.9,9.4,.9),('pine',-4.7,12.4,.7) if kind=='table' else ('maple',7.6,5.0,.7),('maple',-7.6,5.2,.7)): tree(w,k,x,z,cam,o,s)
        for k,x,z,s in (('rock',-5.4,6.8,.8),('rock2',5.6,7.4,.8),('rock',4.2,11.2,.6)): put(w,S,k,x,z,cam,o,s,y=-.05)
        for _ in range(120):
            x,z=q.uniform(-7,7),q.uniform(1,12.5)
            if (x/8)**2+((z-PZC)/7)**2<.85 and abs(x)>1.9: put(w,S,['tuft','tuft2','flower'][q.randint(3)],x,z,cam,o,q.uniform(.5,1.),y=-.01,fl=0)
        if kind=='sea':
            for nm,z,W_,h,y,sd in (('sA',150,420,20,-5,3),('sB',80,260,8,-2.6,5)): w.quad([(-W_/2,y+h,z),(W_/2,y+h,z),(W_/2,y,z),(-W_/2,y,z)],soft(nm,'#c9d6dc',sd),fl=4,op=.8,L=(1,0),out=o)
            return o
        for x,y,z,s in ((-20,-5,24,1.),(18,-5.5,28,1.1),(-9,-6,34,1.2),(9,-5,46,1.4),(-34,-3,50,1.8),(34,-4,54,1.8),(0,-6,60,1.6),(-22,6,70,1.5),(26,13,80,1.6)): w.bill(cl,x,z,14*s,4*s,cam,y=y,fl=36,L=(1,0),out=o)
        mountains(w,o,near=False); return o
    return f
# ---------- 元神灯 ----------
LX3=(-1.55,0.,1.55); LZ3=5.2
def dg_build():
    w=World(sun=(-.35,.85,-.4)); S=hlthings(hxthings()); st=t_slabs('dgwall',9.,3.8,.5,['#7f7f78','#8c8a80','#75777a'],.02,1.,(.6,1.1)); shell(w,4.4,-4,7.0,3.8,t_slabs('dgfl',9,11,.8,['#8f8a7c','#7f7b70','#9a9484'],0,1.,(.7,1.2)),st,st)
    red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); [w.cyl(x,6.4,.2,0,3.8,red,fl=2) for x in (-3.1,3.1)]; br=t_wood('beam2',4.6,.3,'#8d5a40',False); [w.box(a,a+4.4,3.44,3.8,z-.14,z+.14,br,fl=2) for z in (2.,6.4) for a in (-4.4,0)]
    cl=bake('dgcl',800,150,lambda g:(g.fill(rect(800,150),'#6a2a26'),[g.shp(cr([[x,8],[x+34,60],[x,112],[x-34,60]],3,True),'#8a3a30',2,'#c9a052') for x in range(50,800,100)],g.fill(R4(0,132,800,150),'#c9a052')),1.5); w.box(-2.6,2.6,0,.78,LZ3-.1,LZ3+.7,cl,cl,t_wood('dgtop',5.2,.8,'#7a4a34',False),fl=2)
    for x,n in zip(LX3,'向风呼'): # 灯后面立着名牌
        tb=bake('pai'+n,120,240,lambda g,n=n:(g.shp(cr([[10,232,1],[10,40],[60,8],[110,40],[110,232,1]],4,True),'#7a4a30',4,BR),g.shp(R4(24,54,96,222),'#e9dcb8',2.4,BR),g.add(f'<text x="60" y="160" font-family="Noto Serif CJK SC" font-weight="900" font-size="60" text-anchor="middle" fill="#3a2420">{n}</text>')),2); w.quad([(x-.36,2.62,LZ3+.62),(x+.36,2.62,LZ3+.62),(x+.36,1.18,LZ3+.62),(x-.36,1.18,LZ3+.62)],tb,fl=2,key=-.05)
    return w,S
def t_bronze(): return bake('dengz',200,170,lambda g:(g.shp(cr([[70,166,1],[130,166,1],[112,146],[108,90],[92,90],[88,146]],4,True),g.lg([(0,'#d9aa58'),(1,'#7d5326')],70,0,130,0),3,BR),g.shp(cr([[10,36,1],[190,36,1],[160,82],[100,96],[40,82]],5,True),g.lg([(0,'#e6bd6c'),(1,'#8a5c2a')],0,36,0,96),3.4,BR),g.shp(El(100,36,90,15),'#5a3a1c',3,BR)),2.4)
def dg_props(w,S,cam):
    o=[]; [w.bill(t_bronze(),x,LZ3+.15,.56,.476,cam,y=.77,fl=0,key=-.1,out=o) for x in LX3]; return o
# ---------- 客栈 ----------
KTZ=4.3
def kz_build():
    w=World(sun=(-.35,.85,-.4)); S=tian(hlthings(hxthings())); X,H,Z=4.4,3.3,6.8; pl=plaster('kzpl',9.,3.3,'#c4a982'); shell(w,X,-4,Z,H,t_wood('kzfl',8.8,10.8,'#8f6440',True,planks=17),pl,pl); sd=t_wood('tppost',.18,2.9,'#6d4632')
    def gui(g): # 酒坛、钥匙牌
        W_,H_=3.2*U,1.7*U; q=R8(12); g.fill(rect(W_,H_),'#3f2c22')
        for j in range(3):
            y=H_*(.30+.33*j); x=30
            while x<W_-40:
                if j==0: g.ln(np.array([[x,y-62],[x,y-42]]),2.4,'#c9a052',1,0,0); g.shp(cr([[x-14,y-42,1],[x+14,y-42,1],[x+12,y-6],[x,y-1],[x-12,y-6]],3,True),['#d9b777','#b9d3c4','#c98a6a'][q.randint(3)],1.8,BR); x+=38
                else: a=q.uniform(20,27); c=['#8a5a3c','#5f6f6a','#a3764e','#6a4a5a'][q.randint(4)]; g.shp(cr([[x-a*.5,y,1],[x-a,y-a*1.1],[x-a*.5,y-a*2,1],[x+a*.5,y-a*2,1],[x+a,y-a*1.1],[x+a*.5,y,1]],3,True),g.lg([(0,mix(c,'#fff0c8',.3)),(1,c)],x-a,0,x+a,0),2,BR); g.shp(cr([[x-a*.6,y-a*2+3],[x-a*.4,y-a*2.4],[x+a*.4,y-a*2.4],[x+a*.6,y-a*2+3]],2,True),'#c4503a',1.6,BR); x+=a*2+12
            g.fill(R4(5,y,W_-5,y+10),'#a8764a'); g.ln(np.array([[5.,y+10],[W_-5,y+10]]),2,BR,1,0,0)
        g.ln(np.array([[3.,3],[W_-3,3],[W_-3,H_-3],[3,H_-3],[3,3]]),10,'#8a5a3c',1,0,0,0)
    w.box(-.6,2.6,.9,2.6,Z-.42,Z-.04,bake('kzgui',3.2*U,1.7*U,gui,1.4),sd,fl=2); w.box(-.6,2.6,0,.9,Z-.5,Z-.04,t_wood('kzc2',3.2,.9,'#7a4f34',False,planks=3),fl=2)
    fr=bake('kzct',3.4*U,.82*U,lambda g:(g.fill(rect(3.4*U,.82*U),'#8a5c3e'),[g.shp(R4(18+i*156,18,160+i*156,138),'#a3734e',3,BR,lambda i=i:g.ln(np.array([[24+i*156.,40],[154+i*156,46]]),1.6,'#6a4028',.5,.2,.2)) for i in range(4)]),1.4); w.box(-.5,2.9,0,.80,KTZ-.3,KTZ+.32,fr,sd,t_wood('kztop',3.4,.62,'#a9744c',False,planks=2),fl=2); w.box(-.58,2.98,.80,.86,KTZ-.38,KTZ+.4,t_wood('kzed',3.6,.06,'#6d4632',False),top=t_wood('kztop',3.4,.62,'#a9744c',False,planks=2),fl=2)
    red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); [w.cyl(x,6.1,.16,0,H,red,fl=2) for x in (-1.1,3.6)]; br=t_wood('beam2',4.6,.3,'#8d5a40',False); [w.box(a,a+X,H-.32,H,z-.13,z+.13,br,fl=2) for z in (1.6,6.1) for a in (-X,0)]
    w.quad([(-3.7,2.6,Z-.03),(-1.7,2.6,Z-.03),(-1.7,1.0,Z-.03),(-3.7,1.0,Z-.03)],t_lattice(),(0,.02,.8,.62),fl=38,L=(.95,0),key=-.05); w.quad([(-3.7,2.6,Z-.05),(-1.7,2.6,Z-.05),(-1.7,1.0,Z-.05),(-3.7,1.0,Z-.05)],bake('ziguang',40,20,lambda g:g.fill(rect(40,20),'#8f86d6'),1),fl=36,L=(1,0),op=.40,key=-.07)
    table(w,-2.9,4.9,1.2,.8,.60,n='kztab'); s2=t_wood('ftst',.4,.42,'#9a6846'); [w.box(x-.2,x+.2,0,.42,z-.2,z+.2,s2,fl=2) for x,z in ((-3.8,4.9),(-2.0,4.9))]
    w.box(.1,2.1,2.70,3.10,Z-.12,Z-.03,t_sign('客栈',2.,.4,'#5a2a24','#f3dca0'),br,fl=2); return w,S
def kz_props(w,S,cam):
    o=[]; put(w,S,'lantern',-1.1,5.8,cam,o,y=2.0,fl=0,L=(1.05,0),key=-.1); put(w,S,'lantern',3.35,3.9,cam,o,y=2.1,fl=0,L=(1.05,0),key=-.1); put(w,S,'bowl',-3.1,4.8,cam,o,y=.6,fl=0,key=-.1); put(w,S,'bowl',-2.6,4.9,cam,o,y=.6,fl=0,key=-.1); put(w,S,'ce',2.2,KTZ,cam,o,y=.86,fl=0,key=-.1); return o
DGL=dict(IN,amb=(.60,.52,.50),lamps=[(0,1.6,4.6,.14,.48,.86,5.4)])
KZL=dict(IN,amb=(.72,.68,.70),lamps=[(-1.1,2.2,5.3,.12,.38,.70,4.4),(3.0,2.2,3.7,.12,.38,.70,4.6)])
PKN=dict(DAY,amb=(.98,.98,.98),sun=(.66,.86,1.08),sky=sky('#7fb0c4','#f3eeda','#fff0c8',-.4,.8)); TJL=dict(DAY,amb=(.88,.93,1.02),sun=(.46,.66,1.02),sky=sky('#8a9cc4','#f6dcc4','#ffe2b0',.1,1.),fog=('#eed8cc',16,130,.70))
SEA=dict(NIGHT,amb=(.86,.76,.68),sun=(.44,.38,.30),lamps=[(0,1.6,9.2,.70,.66,.24,7.5)],sky=sky('#182a48','#53718c','#a9c4d6',.4,.5),fog=('#42607a',14,110,.7)); QJD=dict(DUSK,amb=(.86,.86,.95),sun=(.40,.72,1.2)); QJN=dict(DUSK,amb=(.70,.68,.78),sun=(.30,.52,.90),lamps=[(.2,.6,6.3,.10,.48,.95,5.)],sky=sky('#3f4f78','#d98f6a','#ffb870',-.5,.9),fog=('#b98a78',14,120,.6))
def redd(kind,cave): return (lambda:setsxz.hs_build(cave)),(lambda w,S,c:setsxz.hs_props(w,S,c,cave))
import sets2
def cjn_build(): a=CJW[0]; CJW[0]=(.36,0); r=cj_build(); CJW[0]=a; return r
SETSX=dict(SETS7,GK=sets2.SETS['GK'],CJY=(cjn_build,cj_props),HSH=redd(0,False),CKD=redd(0,True),CJG=(cj_build,cj_props),DG=(dg_build,dg_props),KZ=(kz_build,kz_props))
for k_,n_ in (('stairs','TJ'),('plain','PK'),('sea','HAI'),('table','QJ')): SETSX[n_]=((lambda k_=k_:pk_build(k_)),pk_props(k_))
def st1(fn,k,li,cam,ms,foc=6.,dof=.6,pre=None):
    w,S=SETSX[k][0](); w.flat=True; V=View(); V.clean=True; o=[]; st=pack(w.T+SETSX[k][1](w,S,cam)); pre and pre(w,S,cam,o); [w.man(*m[:3],cam,o,**m[3]) for m in ms]; cv2.imwrite(fn,V.draw(w,st,o,cam,li=li,foc=foc,dof=dof),[1,92]); print(fn,flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a=='TJ': st1('p_tj.jpg','TJ',TJL,look_at(1.6,1.2,-1.6,0,3.6,12,1050),[('xzlg',-.5,6.6,dict(rear=True,armR=.2))],9)
        if a=='PK': st1('p_pk.jpg','PK',PKN,look_at(.4,1.6,-.2,0,1.7,7,1300),[('hanq',-2.2,6,dict(eyes='angry',mouth='teeth',armR=-1.)),('xzlg',0,6.2,dict(eyes='happy',mouth='none',armR=-.8,armL=.8)),('feng',2.3,6,dict(flip=True,eyes='angry',mouth='frown',armR=-1.2))])
        if a=='HAI': st1('p_hai.jpg','HAI',SEA,look_at(.4,1.7,-.6,0,2.2,9,1200),[('xzlg',.1,6.4,dict(eyes='happy',mouth='none')),('feng',-1.6,6.8,dict(rear=True)),('hu',1.7,6.9,dict(rear=True))],7,pre=lambda w,S,c,o:w.bill(world.reg('portal',portal()),0,15,7,7,c,y=-1.,fl=36,out=o,L=(1,0)))
        if a=='QJ': st1('p_qj.jpg','QJ',QJD,look_at(.2,1.6,-.2,0,1.7,7,1300),[('hanq',-1.2,5.6,dict(eyes='open')),('xzl3',1.0,5.7,dict(flip=True,eyes='happy',mouth='none',armR=-1.2)),('xie1',2.6,6.6,dict(flip=True,eyes='angry',mouth='teeth',red=1)),('xie2',-2.8,6.6,dict(eyes='angry',mouth='teeth',red=1))])
        if a=='DG': st1('p_dg.jpg','DG',DGL,look_at(.3,1.5,.6,0,1.35,5,1300),[],5,pre=lambda w,S,c,o:[w.bill(t_fire(),x,LZ3+.1,.36,.40,c,y=1.12,fl=36,out=o,L=(1.05,0),key=-.2) for x in LX3])
        if a=='KZ': st1('p_kz.jpg','KZ',KZL,look_at(-.6,1.55,-.3,.4,1.35,5,1300),[('xzl3',1.2,5.0,dict(eyes='closed',mouth='none',lean=.3,flip=True)),('hanq',-.9,3.7,dict(eyes='wide',mouth='o'))],5)
