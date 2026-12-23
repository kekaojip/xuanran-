# -*- coding: utf-8 -*-
"""第5集的场景（二）：TP 杂役通铺，QS 青石岭山路和百药园；GK 谷口加门槛"""
from sets import *
import scene_gukou as gk
def gk_build():
    w,S=gk.build(); S=dict(things(),**S); w.box(-2.66,2.66,gk.EL,gk.EL+.13,THZ-.08,THZ+.08,t_wood('sill',4.,.16,'#7d4c38',False)); return w,S
THZ=11.55 # 门槛：就在前柱那一排
def far_behind(o): # 把一组立牌转到镜头背后那一边（往谷外看时用）
    q=[]
    for t in o:
        t=list(t)
        for i in range(3): t[i*7]=-t[i*7]; t[i*7+2]=10-t[i*7+2]
        q.append(t)
    return q
def gk_props(w,S,cam):
    if math.cos(cam[3])>0: return gk.props(w,S,cam)
    o=[]; c2=(-cam[0],cam[1],10-cam[2],cam[3]+math.pi,cam[4],cam[5]); p=[]; mountains(w,p)
    for k,x,z,s in (('pine',-7,8,1.),('maple',6.5,9,1.),('pine',8.5,16,1.1),('maple',-10,18,1.),('pine',-4.6,21,1.),('maple',5,25,1.),('pine',12,27,1.1),('pine',-13,28,1.2)): tree(w,k,x,z+6,c2,p,s)
    o=far_behind(p); q=np.random.RandomState(12)
    for k,x,z,s in (('rock',-4.2,6.4,.8),('rock2',4.4,5.2,.85),('rock',-3.4,-1,.7)): put(w,S,k,x,z,cam,o,s,y=-.05)
    for _ in range(420):
        x,z=q.uniform(-10,10),q.uniform(-9,10)
        if abs(x)>1.95: put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.6,1.15),y=-.01,fl=0)
    return o
# ================= 通铺 =================
KZ=3.1
def plaster(n,w_,h_,c='#b9a98c'):
    def d(g):
        W_,H_=w_*U,h_*U; g.fill(rect(W_,H_),c)
        for _ in range(int(w_*h_*3)): x,y=r.uniform(0,W_),r.uniform(0,H_); q=r.uniform(30,110); g.fill(np.array([[x+q*math.cos(t),y+q*.7*math.sin(t)] for t in np.linspace(0,6.28,14)]),['#a08e70','#cbbd9f','#8f8168'][r.randint(3)],.28,12)
        for _ in range(int(w_*h_*.8)): x,y=r.uniform(0,W_),r.uniform(0,H_); g.ln(cr([[x,y],[x+r.normal(0,30),y+30],[x+r.normal(0,40),y+80]],4),1.4,'#5f523f',.6,.3,.6)
        g.fill(np.array([[0,H_*.86],[W_,H_*.86],[W_,H_],[0,H_]]),'#7f735c',.7); g.ln(np.array([[0,H_*.86],[W_,H_*.86]]),2,'#4f4536',.9,0,0)
    return bake(n,w_*U,h_*U,d,1.1)
def tp_build():
    w=World(sun=(-.35,.85,-.4)); S=things(); pw=plaster('pl1',7.,2.9); ps=plaster('pl2',9.,2.9)
    w.quad([(-3.5,0,5),(3.5,0,5),(3.5,0,-4),(-3.5,0,-4)],t_slabs('brick',7,9,.32,['#a3937a','#93856e','#b0a086','#8b7e69'],.05,1.,(.3,.6)),fl=2); w.quad([(-3.5,2.9,5),(3.5,2.9,5),(3.5,0,5),(-3.5,0,5)],pw,fl=2); w.quad([(-3.5,2.9,-4),(-3.5,2.9,5),(-3.5,0,5),(-3.5,0,-4)],ps,fl=2); w.quad([(3.5,2.9,5),(3.5,2.9,-4),(3.5,0,-4),(3.5,0,5)],ps,fl=2)
    br=t_wood('tpbeam',3.5,.2,'#6d4632',False); pt=t_wood('tppost',.18,2.9,'#6d4632')
    for x in (-3.4,-1.15,1.15,3.4): w.box(x-.09,x+.09,0,2.9,4.86,5.,pt,fl=2)
    for z in (-1.,1.6,4.2): w.box(-3.5,0,2.66,2.9,z-.1,z+.1,br,fl=2); w.box(0,3.5,2.66,2.9,z-.1,z+.1,br,fl=2)
    w.quad([(-3.5,2.9,-4),(3.5,2.9,-4),(3.5,2.9,5),(-3.5,2.9,5)],t_raft(8.,44),fl=2,L=(.5,0))
    w.box(-.95,.95,1.22,1.30,4.84,5,br,fl=2); w.box(-.95,.95,2.36,2.44,4.84,5,br,fl=2); w.quad([(-.95,2.36,4.97),(.95,2.36,4.97),(.95,1.30,4.97),(-.95,1.30,4.97)],t_lattice(),(0,0.02,1,.62),fl=38,L=(.62,0),key=-.05)
    fb=t_slabs('kang',6,.42,.21,['#a08a6c','#927d62','#ad9878'],.05,wm=(.3,.5)); w.box(-3.5,2.3,0,.42,KZ,5,fb,fl=2); w.box(-3.5,2.3,.36,.45,KZ-.04,KZ+.10,t_wood('kedge',3,.09,'#7d5038',False),fl=2)
    def mat(g): W_,H_=1.1*U,1.9*U; g.fill(rect(W_,H_),'#c9b27c'); [g.ln(np.array([[0.,y],[W_,y]]),1.3,'#8a7444',.6,0,0) for y in range(6,int(H_),11)]; [g.ln(np.array([[x,0.],[x,H_]]),2.4,'#9c8450',.9,0,0) for x in (W_*.2,W_*.5,W_*.8)]; g.shp(np.array([[2,2],[W_-2,2],[W_-2,H_-2],[2,H_-2]]),None,2.4,'#4f4028')
    mt=bake('mat',1.1*U,1.9*U,mat,1.2)
    def quilt(c):
        def d(g):
            W_,H_=.8*U,.3*U; g.fill(rect(W_,H_),c); [g.ln(cr([[0,y],[W_*.3,y+4],[W_*.7,y-2],[W_,y+2]],4),2.2,'#2f2a2e',.85,0,0) for y in (H_*.34,H_*.67)]; [g.ln(cr([[x,4],[x+6,H_*.5],[x-3,H_-4]],3),1.1,mix(c,'#2a2026',.4),.6,.3,.5) for x in np.linspace(14,W_-14,9)]; g.shp(np.array([[2,2],[W_-2,2],[W_-2,H_-2],[2,H_-2]]),None,2.6,'#33282b')
        return bake('quilt'+c[1:],.8*U,.3*U,d,1.6)
    cs=['#6f7f86','#8a6f5c','#7c8468','#9a7f5a','#6d6478']
    for i in range(5): x=-2.95+i*1.12; w.quad([(x-.5,.46,4.9),(x+.5,.46,4.9),(x+.5,.46,KZ+.12),(x-.5,.46,KZ+.12)],mt,fl=2); q=quilt(cs[i]); w.box(x-.38,x+.38,.46,.74,4.35,4.8,q,fl=2)
    dr=t_door('x') if False else t_shop('fboards',2.,2.4,'boards'); w.quad([(3.48,2.3,2.4),(3.48,2.3,1.2),(3.48,0,1.2),(3.48,0,2.4)],dr,(0,0,.6,1),fl=2)
    table(w,LX,LZ,.85,.6,.58,n='tptab'); return w,S
LX,LZ=2.45,2.5 # 小桌和油灯
def lampdraw(g): # 油灯
    g.shp(cr('22,92! 58,92! 52,84 44,80 44,60 36,60 36,80 28,84',2,True),'#8a6a4c',1.8,'#33231e'); g.shp(cr('14,48! 66,48! 60,60 50,64 30,64 20,60',2,True),'#b08a5c',1.8,'#33231e'); g.fill(np.array([[40+30*math.cos(t),34+30*math.sin(t)] for t in np.linspace(0,6.28,20)]),'#ffd88a',.35,10); g.shp(cr([[40,8,1],[48,28],[46,42],[40,47],[34,42],[33,28]],3,True),g.rg([(0,'#fffbe0'),(.5,'#ffc65a'),(1,'#e0702e')],40,36,24),1.2,'#b5502a')
def tp_props(w,S,cam):
    S['lamp']=(bake('oillamp',80,96,lampdraw,3),.30,.36); S['broomw']=(bake('broomw',70,300,lambda g:(g.shp(np.array([[31,4],[38,4],[38,190],[31,190]]),'#b08a54',1.8,'#33282b'),g.shp(cr('20,186! 50,186! 66,292! 4,292!',2,True),'#c9ad6e',2,'#33282b',lambda:[g.ln(np.array([[35+(i-4)*3,190.],[35+(i-4)*7,290]]),1.2,'#7a5a34',.9,0,0) for i in range(9)]),g.ln(np.array([[19,198.],[51,198]]),4,'#7a3f2c',1,0,0)),1.6),.36,1.5)
    o=[]; put(w,S,'lamp',LX,LZ,cam,o,y=.58,fl=0,key=-.1,L=(1.6,0)); put(w,S,'broomw',-3.2,2.6,cam,o); put(w,S,'broomw',-2.85,2.75,cam,o,.96); put(w,S,'bowl',LX-.28,LZ-.1,cam,o,y=.58,fl=0,key=-.1); return o
# ================= 青石岭 · 百药园 =================
QE=.8; QZ=10.; HUT=(-1.6,3.0,20.)
def t_thatch():
    def d(g):
        W_,H_=4*U,2.4*U; g.fill(rect(W_,H_),g.lg([(0,'#c9b075'),(1,'#9a8250')],0,0,0,H_))
        for j in range(7):
            y0=H_*j/7
            for i in range(120): x=r.uniform(-10,W_+10); L=r.uniform(.5,1.1)*H_/7*1.3; g.ln(cr([[x,y0+r.uniform(-10,10)],[x+r.normal(0,4),y0+L*.5],[x+r.normal(0,7),y0+L]],3),r.uniform(1.4,3.2),['#e0c98c','#b89c5f','#8a7040','#d1b878','#6f5a34'][r.randint(5)],r.uniform(.6,1),.1,.6)
            g.ln(np.array([[0.,y0+H_/7],[W_,y0+H_/7]]),2.2,'#5a4628',.55,0,0)
    return bake('thatch',4*U,2.4*U,d,1.2)
def t_bamboo(n,w_,h_):
    def d(g):
        W_,H_=w_*U,h_*U; m=round(w_/.11)
        for i in range(m): x0=W_*i/m; x1=W_*(i+1)/m; c=['#c3b26e','#b3a25f','#d0c07c','#a7985a'][r.randint(4)]; g.fill(np.array([[x0,0],[x1,0],[x1,H_],[x0,H_]]),g.lg([(0,mix(c,'#4a4020',.4)),(.35,mix(c,'#fff4c8',.4)),(1,mix(c,'#4a4020',.45))],x0,0,x1,0)); [g.ln(np.array([[x0,y],[x1,y]]),2,'#5a4c24',.9,0,0) for y in np.arange(r.uniform(0,90),H_,96)]; g.ln(np.array([[x1,0.],[x1,H_]]),1.5,'#4a3e1e',.9,0,0)
        [g.ln(np.array([[0.,y],[W_,y]]),9,'#8a7440',1,0,0) for y in (H_*.2,H_*.8)]
    return bake(n,w_*U,h_*U,d,1.2)
def hut(w,x0,x1,z,d,y,ye=2.3,yr=4.2): # 草顶竹屋
    f=t_bamboo('bamw',4.6,2.4); s=t_bamboo('bamw',4.6,2.4); w.quad([(x0,y+ye+.1,z),(x1,y+ye+.1,z),(x1,y,z),(x0,y,z)],f); w.quad([(x0,y+ye+.1,z+d),(x0,y+ye+.1,z),(x0,y,z),(x0,y,z+d)],s); w.quad([(x1,y+ye+.1,z),(x1,y+ye+.1,z+d),(x1,y,z+d),(x1,y,z)],s)
    m=(x0+x1)/2; w.quad([(m-1.75,y+1.75,z-.02),(m-.65,y+1.75,z-.02),(m-.65,y+.95,z-.02),(m-1.75,y+.95,z-.02)],t_lattice(),(0,.02,1,.6),fl=WINF[0],L=(1.05,0),key=-.05); w.quad([(m+.2,y+2.05,z-.02),(m+1.15,y+2.05,z-.02),(m+1.15,y,z-.02),(m+.2,y,z-.02)],t_shop('fboards',2.,2.4,'boards'),(0,0,.5,1),key=-.05)
    th=t_thatch(); zm=z+d/2; o=.75; e=.7
    for sg in (-1,1): w.grid(lambda a,b,sg=sg:(x0-e+(x1-x0+2*e)*a,y+yr-(yr-ye+.35)*b**.92,zm+sg*(d/2+o)*b),8,6,th,uv=lambda a,b:(a,b))
    for x in (x0-e,x1+e): w.tri([np.array([x,y+yr,zm]),np.array([x,y+ye-.3,z-o]),np.array([x,y+ye-.3,z+d+o])],[(.5,0),(0,1),(1,1)],th,3,1.,0.,[(.6,.1)]*3)
    w.box(x0-e-.05,x1+e+.05,y+yr-.12,y+yr+.12,zm-.16,zm+.16,th)
WINF=[38]
def qs_build():
    w=World(sun=(-.62,.66,-.42)); S=things(); turf(w,'#93a572')
    def path(g):
        X=lambda x:(x+12)*U*.8; Z=lambda z:(10-z)*U*.8
        for z in np.arange(-6,8.4,.62):
            x=math.sin(z*.32)*.9*min(1,(8.2-z)/5); 
            for k in range(2): a=x-.8+k*.82; slab(g,[[X(a+r.normal(0,.05)),Z(z+.56)],[X(a+.76+r.normal(0,.05)),Z(z+.54)],[X(a+.78),Z(z+r.normal(0,.04))],[X(a-.02),Z(z+r.normal(0,.04))]],STC[r.randint(len(STC))],1.3,mossy=.5)
    w.quad([(-12,0,10),(12,0,10),(12,0,-8),(-12,0,-8)],t_grass('qsground',19.2,14.4,1.2,path),fl=2)
    ws=t_slabs('wall',4.,2.4,.36)
    for i in range(10): a=-20+i*4; w.quad([(a,QE,QZ-1.8),(a+4,QE,QZ-1.8),(a+4,0,QZ-1.8),(a,0,QZ-1.8)],ws,(0,0,1,.33))
    w.quad([(-20,QE,QZ+24),(20,QE,QZ+24),(20,QE,QZ-1.8),(-20,QE,QZ-1.8)],t_grass('qsg2',40*.6,25.8*.6,1.1),fl=2); w.quad([(-1.7,QE+.006,QZ+10),(1.7,QE+.006,QZ+10),(1.7,QE+.006,QZ-1.75),(-1.7,QE+.006,QZ-1.75)],t_slabs('qspave',3.4,11.7,.6,sc=.9),fl=2)
    st=t_slabs('step',3.6,.34,.34,['#b4b19c','#c2bda2','#a9ab98'],.5,wm=(.6,1.1)); steps(w,-1.6,1.6,QZ-1.8,5,st)
    for a,b in ((-18,-1.75),(1.75,18)): wall(w,a,b,QZ,S,h=QE+2.1)
    pl=t_wood('qspost',.34,2.9,'#7d5038')
    for x in (-1.55,1.55): w.box(x-.17,x+.17,QE,QE+3.0,QZ-.2,QZ+.2,pl)
    br=t_wood('beam2',4.6,.3,'#8d5a40',False); w.box(-2.0,2.0,QE+2.72,QE+2.96,QZ-.15,QZ+.15,br); w.box(-.85,.85,QE+2.78,QE+3.42,QZ-.36,QZ-.26,t_sign('百药园',1.7,.64,'#2c4a38')); th=t_thatch()
    for sg in (-1,1): w.grid(lambda a,b,sg=sg:(-2.4+4.8*a,QE+4.15-.95*b**.9,QZ+sg*1.15*b),6,4,th)
    w.box(-2.45,2.45,QE+4.05,QE+4.25,QZ-.12,QZ+.12,th)
    so=bake('soil',3*U,2.2*U,lambda g:(g.fill(rect(3*U,2.2*U),'#8a6a4a'),[g.fill(np.array([[x+q*math.cos(t),y+q*.5*math.sin(t)] for t in np.linspace(0,6.28,12)]),c,.5,3) for x,y,q,c in zip(r.uniform(0,3*U,90),r.uniform(0,2.2*U,90),r.uniform(8,34,90),['#6f5238','#a5825c','#7d5f42']*30)],[g.ln(cr([[0,y],[U,y+6],[2*U,y-4],[3*U,y+3]],5),3.4,'#553c28',.8,0,0) for y in np.linspace(30,2.2*U-30,7)]),1.1); sd=t_slabs('bedge',3,.2,.2,['#a9ab98','#8f9c88'],.5,wm=(.4,.8))
    for s in (-1,1):
        for j in range(4):
            for i in range(2): x=s*(3.7+i*3.5); z=QZ+2.6+j*2.8; w.box(x-1.5,x+1.5,QE,QE+.2,z-1.1,z+1.1,sd,top=so)
    hut(w,HUT[0]-.6,HUT[1]-.8,HUT[2]+1.5,3.4,QE); gt=t_grass('hill',6,6,1.2,None,('#6f8f62',['#5d7f58','#86a06c','#4f7352','#94a873']))
    for cx,cz,rx,rz,h in ((-21,32,15,11,10),(22,34,16,12,11)): w.grid(lambda a,b:(cx-rx+2*rx*a,h*max(0,1-((a*2-1)**2+(b*2-1)**2))**.7-.1,cz+rz-2*rz*b),14,10,gt,fl=2)
    return w,S
def herbs(S):
    L='#2f4a35'
    def a(g): # 人参样，红果
        for x in (34,50,64): g.ln(cr([[50,112],[x,80],[x+(x-50)*.6,52]],3),2.4,L,1,.1,.2)
        for x,y in ((24,58),(40,40),(62,40),(78,58),(50,62)): [g.shp(cr([[x,y,1],[x+16*math.cos(q)-5*math.sin(q),y+16*math.sin(q)+5*math.cos(q)],[x+26*math.cos(q),y+26*math.sin(q),1],[x+16*math.cos(q)+5*math.sin(q),y+16*math.sin(q)-5*math.cos(q)]],2,True),'#6fa05c',1.2,L) for q in (-2.6,-1.57,-.5)]
        for x,y in ((46,24),(54,22),(50,16),(50,28)): g.shp(np.array([[x+4*math.cos(t),y+4*math.sin(t)] for t in np.linspace(0,6.1,10)]),'#d8483a',1.1,'#6b1f1a')
    def b(g): # 卷须蓝叶，形状怪
        for s,h in ((-1,30),(1,18),(-.4,10),(.6,40)): C=cr([[50,112],[50+s*14,70],[50+s*34,h+14],[50+s*26,h],[50+s*16,h+8],[50+s*22,h+16]],5); g.ln(C,6,L,1,.05,.5); g.ln(C,3.6,'#6fb0a8',1,.05,.5)
    def c(g): # 紫穗
        for x in (30,50,70): g.ln(cr([[50,112],[x,70],[x+(x-50)*.2,20]],3),2.2,L,1,0,.2); [g.shp(np.array([[x+(x-50)*.2*(1-(y-12)/60)+4.4*math.cos(t)+(3 if k%2 else -3),y+3.6*math.sin(t)] for t in np.linspace(0,6.1,9)]),'#9a78b8',.9,'#47305f') for k,y in enumerate(range(12,62,7))]
        [g.shp(cr([[50,110,1],[50+s*20,92],[50+s*40,84,1],[50+s*24,104]],2,True),'#7fa668',1.2,L) for s in (-1,1)]
    def d(g): # 阔叶
        [g.shp(cr([[50,112,1],[50+18*math.cos(q)-9*math.sin(q),112+34*math.sin(q)],[50+46*math.cos(q),112+70*math.sin(q),1],[50+18*math.cos(q)+12*math.sin(q),100+34*math.sin(q)]],3,True),c_,1.4,L) for q,c_ in ((-2.6,'#88a860'),(-.55,'#88a860'),(-2.0,'#9dba70'),(-1.1,'#9dba70'),(-1.57,'#b0c97e'))]
    for n,f in zip('abcd',(a,b,c,d)): S['h'+n]=(bake('herb'+n,100,116,f,2.4),.50,.58)
def qs_props(w,S,cam):
    herbs(S); o=[]; q=np.random.RandomState(6)
    for k,x,z,s in (('pine',-8.5,7.0,1.),('maple',7.6,6.8,1.),('pine',12,4,1.1),('pine',-13,2.5,1.1),('maple',-15,9,1.1),('pine',-8,30,1.1),('pine',9,30,1.2),('maple',3.8,31,1.1),('pine',17,16,1.1),('pine',-17,17,1.1),('pine',-15,25,.9),('maple',14.5,25.5,.8)): tree(w,k,x,z,cam,o,s)
    for k,x,z,s in (('rock',-3.3,6.6,1.2),('rock2',3.3,6.9,1.1),('rock',5.4,3.2,1.5),('rock2',-5.2,1.6,1.4),('rock',-2.5,-1.8,.8),('rock2',2.8,-.6,.8)): put(w,S,k,x,z,cam,o,s,y=-.05)
    for _ in range(520):
        x,z=q.uniform(-11,11),q.uniform(-5,8)
        if abs(x-math.sin(z*.32)*.9)>1.2 and not (z>6.2 and abs(x)<1.8): put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.7,1.3),y=-.01,fl=0)
    for s in (-1,1):
        for j in range(4):
            for i in range(2):
                n='h'+'abcd'[(j*2+i+(s>0)*1)%4]
                for a in range(5):
                    for b in range(3): put(w,S,n,s*(3.7+i*3.5)-1.2+a*.6+q.normal(0,.05),QZ+2.6+j*2.8-.75+b*.75,cam,o,q.uniform(.8,1.1),y=QE+.18,fl=0)
    for x in (-1.85,1.85): put(w,S,'lantern',x,QZ-.45,cam,o,y=QE+1.55,fl=0,L=(1.05,0),key=-.1)
    mountains(w,o); return o
SETS=dict(GK=(gk_build,gk_props),BJ=(bj_build,bj_props),CT=(ct_build,ct_props),TP=(tp_build,tp_props),QS=(qs_build,qs_props))
NT_TP=dict(NIGHT,amb=(.60,.55,.57),sun=(0,0,0),lamps=[(LX,.95,LZ,.24,.50,.80,6.2)],fog=('#33455f',60,90,0.),bright=1.04)
NT_QS=dict(NIGHT,lamps=[(x,QE+2.,QZ-.6,.25,.6,1.05,5.) for x in (-1.85,1.85)])
NT_GK=dict(NIGHT,lamps=[(x,3.1,gk.GZ-1.7,.25,.6,1.05,6.) for x in (-1.75,1.75)])
if __name__=='__main__':
    V=View()
    def t1(fn,k,li,cam,ms,foc=8): w,S=SETS[k][0](); st=pack(w.T+SETS[k][1](w,S,cam)); out=[]; [w.man(*m[:3],cam,out,**m[3]) for m in ms]; cv2.imwrite(fn,V.draw(w,st,out,cam,li,foc=foc),[1,90])
    a=sys.argv[1:]
    if 'tp' in a: t1('c_tp.jpg','TP',NT_TP,look_at(.2,1.5,-2.4,.1,1.15,3,1300),[('you',-.9,3.5,dict(y=.45,sit=True)),('wan',1.0,2.0,dict(flip=True,walk=True))],5)
    if 'qs' in a: t1('c_qs.jpg','QS',NT_QS,look_at(-3.6,2.0,-1.5,.5,2.1,10,1350),[('you',.2,5.5,{}),('han',0,10.9,dict(y=QE))],8)
    if 'qd' in a: t1('c_qd.jpg','QS',DAY,look_at(-1.2,2.7,10.8,2.4,1.55,18,1350),[('han',2.0,14.2,dict(y=QE,sit=True))],5)
    if 'gk' in a: t1('c_gk.jpg','GK',DAY,look_at(1.6,2.0,18.6,-.3,1.55,11,1350),[('you',.5,15.4,dict(y=.48)),('qing',-.6,9,{})],6)
