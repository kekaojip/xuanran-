# -*- coding: utf-8 -*-
"""人物志·向之礼 新场景：HS 荒山（禁地前夜）、CK 禁地出口、CJ 天符门藏经阁一层"""
import sys
from sets6 import *
import xzl,people,world
C['xzl2']=dict(cloth='#7488a0',light='#93a8bd',belt='#9a5a34',hair='#cdc4b1',tie='#9a5a34')   # 天符门低阶老弟子，灰袍
C['hanq']=dict(cloth='#1f8f7c',light='#4fb596',belt='#c98a34',hair='#2b2f33',tie='#2f6a60')   # 元婴韩立，青袍
C['huang']=dict(cloth='#cf9a35',light='#e6b85c',belt='#8a4a28',hair='#8a6a3c',tie='#7a5a34')  # 跟着老头的愣小子
K['xzl2']=dict(faceExtra=xzl.beardw); K['hanq']=dict(beltItems=people.pouches(2))
RK=['#b8764c','#a9653f','#c78a5c','#9c5c3c','#cf9a6a']; RL='#4a2a20'
R8=np.random.RandomState
def t_red(n,W_,H_,seed,dens=1.,sc=1.): # 红褐石地：大块裂纹、碎石
    def d(g):
        q=R8(seed); g.fill(rect(W_,H_),'#b57a50')
        for _ in range(int(W_*H_/9000)): x,y=q.uniform(0,W_),q.uniform(0,H_); a=q.uniform(40,170); g.fill(np.array([[x+a*math.cos(t),y+a*.45*math.sin(t)] for t in np.linspace(0,6.28,16)]),['#c78f60','#a4663f','#d3a273','#965838'][q.randint(4)],q.uniform(.2,.5),16)
        for _ in range(int(W_*H_/26000*dens)): # 层层石片的边
            x,y=q.uniform(0,W_),q.uniform(0,H_); L=q.uniform(80,330); P=cr([[x+k*L/5,y+q.normal(0,9)] for k in range(6)],6); g.fill(np.vstack([P,P[::-1]+[0,q.uniform(8,18)]]),'#6b3a28',.42,2); g.ln(P,2.2,RL,.85,.2,.3); g.ln(P-[0,3],1.6,'#efc592',.7,.2,.3)
            if q.rand()<.6: a=P[q.randint(len(P))]; g.ln(cr([a,a+[q.normal(0,18),30],a+[q.normal(0,30),q.uniform(50,90)]],5),1.5,RL,.7,.1,.6)
        for _ in range(int(W_*H_/5200)): x,y=q.uniform(0,W_),q.uniform(0,H_); a=q.uniform(2,7); g.shp(np.array([[x+a*math.cos(t),y+a*.55*math.sin(t)] for t in np.linspace(0,6.28,7)]),RK[q.randint(5)],1,RL)
    def fade(q): h_,w_=q.shape[:2]; y,x=np.mgrid[0:h_,0:w_].astype(np.float32); m=np.clip(np.minimum(np.minimum(x,w_-1-x),np.minimum(y,h_-1-y))/(w_*.08),0,1); return np.dstack([q[...,:3],(m*255).astype(np.uint8)])
    return bake(n,W_,H_,d,sc,3,fade if n=='redgr' else None)
def t_strata(): # 一层层的石壁，横向能接
    def d(g):
        q=R8(4); W_,H_=1200,520; g.fill(rect(W_,H_),'#b06c45'); y=0
        while y<H_:
            h=q.uniform(16,58); c=RK[q.randint(5)]; P=np.array([[x,y+7*math.sin(x/W_*6.283*2+y)+3*math.sin(x/W_*6.283*7+y*2)] for x in np.linspace(0,W_,60)]); g.fill(np.vstack([P,[[W_,H_],[0,H_]]]),c); g.fill(np.vstack([P,P[::-1]+[0,h*.25]]),'#f3cf9c',.35); g.fill(np.vstack([P+[0,h*.72],P[::-1]+[0,h]]),'#5a2f22',.35,2); g.ln(P,q.uniform(1.8,3),RL,.9,0,0)
            for _ in range(int(W_/70)): x=q.uniform(0,W_); g.ln(cr([[x,y+5],[x+q.normal(0,5),y+h*.5],[x+q.normal(0,8),y+h]],4),q.uniform(1,2.2),RL,.75,.1,.4)
            y+=h
        for _ in range(70): x,yy=q.uniform(0,W_),q.uniform(0,H_); L=q.uniform(12,40); g.ln(np.array([[x,yy],[x+L*.2,yy+L]]),1,RL,.45,.2,.5)
    return bake('strata',1200,520,d,1.3)
def mesa(w,x,z,rx,rz,h,seed,steps_=3,y0=-.05,fl=3,taper=.80): # 石台：一级一级收进去，边缘不规则
    q=R8(seed); t=t_strata(); tp=t_red('redtop',500,500,9,.8,1.); n=30; ph=q.uniform(0,6.28,4); wob=lambda a:1+.10*math.sin(2*a+ph[0])+.07*math.sin(3*a+ph[1])+.05*math.sin(5*a+ph[2])+.04*math.sin(9*a+ph[3])
    lv=[(1.,0.)]; k=1.; y=0.
    for i in range(steps_): y1=(i+1)/steps_; lv+=[(k*(.97-.02*i),y1)]; k*=taper+q.uniform(-.05,.05); lv+=[(k,y1)] if i<steps_-1 else []
    for (a,ya),(b,yb) in zip(lv[:-1],lv[1:]):
        f=lambda u,v,a=a,b=b,ya=ya,yb=yb:(lambda th,s,yy:(x-rx*s*wob(th)*math.sin(th),y0+yy*h,z-rz*s*wob(th)*math.cos(th)))(u*6.28319,b+(a-b)*v,yb+(ya-yb)*v)
        if abs(ya-yb)>1e-6: 
            for m in range(4): w.grid(lambda u,v,m=m:f((m+u)/4,v),n//4+2,2,t,fl,nz=1,uv=lambda u,v:(u,.05+.9*((1-yb)+(yb-ya)*v)))
        else: w.grid(f,n,1,tp,fl,uv=lambda u,v:((.5+.45*math.sin(u*6.283)),(.5+.45*math.cos(u*6.283))))
    a,ya=lv[-1]; w.grid(lambda u,v:(x-rx*a*(1-v)*wob(u*6.283)*math.sin(u*6.283),y0+ya*h+.02,z-rz*a*(1-v)*wob(u*6.283)*math.cos(u*6.283)),n,1,tp,fl,uv=lambda u,v:(.5+.45*(1-v)*math.sin(u*6.283),.5+.45*(1-v)*math.cos(u*6.283)))
def farred(k): # 远处的平顶石山
    def d(g):
        q=R8(20+k)
        for x,top,wd in [(q.uniform(0,1920),q.uniform(430,640),q.uniform(120,330)) for _ in range(9)]:
            c=mix(RK[q.randint(5)],'#e9c39a',.30+.16*(1-k)); L=[[x-wd*.95,930]]; yy=930; xx=x-wd*.95
            for s in (.75,.45,.2,0): yy=top+(930-top)*s; xx=x-wd*(.42+.50*s); L+=[[xx-wd*.05,yy+30],[xx,yy]]
            P=np.array(L+[[2*x-a+q.normal(0,8),b+q.normal(0,6)] for a,b in L[::-1]]); 
            def inn(): 
                for j in range(9): y=top+(930-top)*j/9; g.ln(cr([[x-wd,y+q.normal(0,5)],[x,y+q.normal(0,5)],[x+wd,y+q.normal(0,5)]],9),2,mix(RL,c,.35),.55,.1,.1)
                for _ in range(26): a=q.uniform(-1,1)*wd; b=q.uniform(top,860); g.ln(np.array([[x+a,b],[x+a+q.normal(0,4),b+q.uniform(30,90)]]),1.5,mix(RL,c,.4),.5,.1,.5)
                g.fill(np.array([[x+wd*.15,top-20],[x+wd*1.1,top-20],[x+wd*1.1,940],[x+wd*.3,940]]),'#5a3326',.20,8)
            g.shp(P,g.lg([(0,c),(.75,mix(c,'#ecd0a8',.5)),(1,'#ecd0a8',0)],0,top,0,930),2.4,mix(RL,c,.25),inn,.8)
    return bake(f'farred{k}',1920,1080,d,1.2,4)
def redmts(w,out):
    for k,z,W_ in ((1,120,210),(0,62,112)):
        t=farred(k); H_=W_*1080/1920
        for j in (-1,0,1): x0=-W_/2+j*W_*.93; zz=z+abs(j); w.quad([(x0,H_*.80,zz),(x0+W_,H_*.80,zz),(x0+W_,-H_*.20,zz),(x0,-H_*.20,zz)],t,(1,0,0,1) if j else (0,0,1,1),4,1,0,(.96,0),out)
    for nm,z,W_,h,y,sd in (('rA',90,300,16,-4,3),('rB',46,190,6,-2.4,5)): w.quad([(-W_/2,y+h,z),(W_/2,y+h,z),(W_/2,y,z),(-W_/2,y,z)],soft(nm,'#eac59c',sd),fl=4,op=.8,L=(1,0),out=out)
def t_dead(): # 枯树
    def d(g):
        c='#6b5146'; T=[([[250,700],[262,560],[236,430],[270,300],[250,200]],46,20),([[240,440],[170,360],[120,330],[60,250]],24,5),([[262,330],[340,250],[390,230],[440,150]],22,4),([[252,210],[200,130],[210,60]],18,3),([[254,205],[310,130],[300,50]],16,3),([[130,335],[90,350],[40,330]],9,2),([[375,236],[420,250],[470,235]],9,2),([[205,140],[150,110],[120,60]],8,2),([[306,135],[350,100],[380,50]],8,2),([[345,250],[350,180],[330,140]],8,2)]
        for P,a,b in T[::-1]: limb(g,cr(P,5),a,b,g.lg([(0,mix(c,'#ffe0b0',.2)),(1,mix(c,'#2a1c24',.3))],0,0,500,0),'#2c1c1a','x',2)
    return bake('dead',500,720,d,1.6,6)
def t_fire(): 
    def d(g):
        g.fill(El(120,150,110,100),'#ffb040',.30,20)
        for s,c in ((1.,'#e8622a'),(.74,'#f7a032'),(.46,'#ffe07a')): T=lambda a,b:(120+a*s,226-b*s); g.shp(cr('-58,0 -66,50 -40,96 -46,150! -14,112 6,196! 22,120 48,150! 44,92 66,44 56,0',4,True,T),c,0)
        for a in (-1,1): g.ln(np.array([[120-a*70,240],[120+a*58,216]]),17,'#4a2c20',1,0,0); g.ln(np.array([[120-a*66,236],[120+a*54,213]]),5,'#a8683c',.8,0,0)
    return bake('gfire',240,260,d,2)
def hs_build(cave=False):
    w=World(sun=(-.72,.42,-.30)); S=hxthings(); far=t_red('redfar',900,900,7,.5,.8); w.quad([(-70,-.04,70),(70,-.04,70),(70,-.04,-12),(-70,-.04,-12)],far,(0,0,1,1),fl=2)
    w.quad([(-11,0,17),(11,0,17),(11,0,-5),(-11,0,-5)],t_red('redgr',22*70,22*70,5,1.3,1.8),fl=2)
    if cave: mesa(w,0,14.5,7.5,4.2,6.2,31,3,taper=.88); mesa(w,-8.5,11.2,2.6,2.,2.6,32,2); mesa(w,8.2,10.8,2.4,1.9,2.2,33,2)
    else: mesa(w,4.6,8.9,1.9,1.25,1.5,11,2); mesa(w,-6.4,11.5,3.2,2.,3.4,12,3); mesa(w,9.6,15,3.6,2.6,5.0,13,3); mesa(w,-1.2,17.5,2.6,1.6,1.5,14,2); mesa(w,-13,18,4,3,6.4,15,4)
    return w,S
def redrock(g): # 没有青苔的碎石
    P=cr([[26,150,1],[40,88],[84,46,1],[128,34],[176,52,1],[222,96],[238,150,1]],3,True); g.shp(P,g.lg([(0,'#d99a68'),(1,'#8a4e34')],0,34,0,150),2.4,RL,lambda:(g.fill(np.array([[150,20],[250,60],[250,160],[120,160],[165,90]],float),'#4a2420',.35),[g.ln(cr([[40+k*30,150],[56+k*28,104],[84+k*22,60]],4),1.6,RL,.7,.1,.4) for k in range(5)],g.ln(cr([[44,96],[88,54],[128,42]],4),3,'#f6cf9c',.8,.2,.3)))
def hs_props(w,S,cam,cave=False):
    o=[]; q=R8(6)
    if not cave: w.bill(t_dead(),6.3,8.6,3.6,5.2,cam,out=o,y=-.05); w.bill(t_dead(),-9.2,14.,3.6,5.2,cam,out=o,y=-.05,flip=True)
    for _ in range(46):
        x,z=q.uniform(-9,9),q.uniform(1.,15); s=q.uniform(.12,.42)
        if abs(x)<4.2 and z<9.5: s*=.55
        t=bake('redrock',260,170,redrock,2,5); w.bill(t,x,z,1.35*s,.88*s,cam,out=o,y=-.02,fl=0)
    for _ in range(70): x,z=q.uniform(-10,10),q.uniform(1,15); w.bill(bake('drytuft',90,70,lambda g:grass(g,45,66,46,13,('#8a6a3c','#b89a58','#6f5230')),2,3),x,z,.30,.24,cam,out=o,y=-.01,fl=0)
    redmts(w,o); return o
def El(x,y,a,b): return np.array([[x+a*math.cos(t),y+b*math.sin(t)] for t in np.linspace(0,6.283,40)])
SKD=sky('#6d6f86','#eeb27a','#ffd08a',-.35,.9)
HSN=dict(amb=(.70,.64,.68),sun=(.30,.50,.86),lamps=[(-2.55,.7,6.5,.12,.46,.86,6.4)],fog=('#c98f6a',13,120,.72),sky=SKD,sat=1.,bright=1.02)
CKD=dict(amb=(.80,.82,.86),sun=(.52,.72,.98),lamps=[(.0,1.7,8.6,.75,.62,.20,5.5)],fog=('#e0b78c',14,120,.7),sky=sky('#8fa3ac','#f0cf9c','#ffe0a8',-.5,.8),sat=1.,bright=1.)
def portal(n=900): # 快关上的青光通道
    y,x=np.mgrid[0:n,0:n].astype(np.float32); X,Y=(x-n/2)/(n/2),(y-n/2)/(n/2); r=np.hypot(X,Y); th=np.arctan2(Y,X); e=.76+.035*np.sin(th*5+1)+.03*np.sin(th*9)+.02*np.sin(th*17); u=r/e
    sw=.5+.5*np.sin(th*3+u*11); b=np.array([128,132,38],np.float32)*(1-sw[...,None])+np.array([196,226,120],np.float32)*sw[...,None]; co=np.exp(-(u/.36)**2)[...,None]; c=b*(1-co)+np.array([255,253,232],np.float32)*co
    rim=np.exp(-((u-1)/.045)**2)[...,None]; c=c*(1-rim)+np.array([226,252,196],np.float32)*rim; a=np.where(u<1,.95,0)+.9*np.exp(-((u-1)/.05)**2)+np.where(u>1,.45*np.exp(-((u-1)/.12)),0); a=np.clip(a*np.clip((1-r)/.08,0,1),0,1)
    return np.dstack([(c*a[...,None]).astype(np.uint8),(a*255).astype(np.uint8)])
def t_crack(): # 通道边上裂开的缝
    def d(g):
        q=R8(3)
        for i in range(13):
            a=i*.4833+q.normal(0,.1); P=[]; r0=205
            for k in range(6): P.append([300+r0*math.cos(a),300+r0*math.sin(a)]); r0+=q.uniform(8,22); a+=q.normal(0,.055)
            g.ln(np.array(P),7,'#2c6a68',.9,0,.7); g.ln(np.array(P),3.2,'#e6fff2',1,0,.7)
        for i in range(24): a,rr=q.uniform(0,6.28),q.uniform(215,290); x,y=300+rr*math.cos(a),300+rr*math.sin(a); s=q.uniform(5,15); g.shp(np.array([[x-s,y],[x-s*.1,y-s*.9],[x+s*.8,y+s*.1],[x,y+s*.7]]),'#bff0dc',1.6,'#2f7a74')
    return bake('pcrack',600,600,d,2)
# ---------- 藏经阁一层 ----------
CX,CH,CZ=4.6,3.5,7.4
CJW=[(.96,0)]
def t_jian(): # 书架：玉简、卷轴、册子
    def d(g):
        W_,H_=2.0*U,2.6*U; q=R8(8); g.fill(rect(W_,H_),'#3c2a24')
        for j in range(5):
            y=H_*(.195+.195*j); x=14
            while x<W_-30:
                k=q.rand()
                if k<.42: # 玉简
                    t=q.uniform(9,13); h=q.uniform(42,58); c=['#8fc7a8','#a9d8c4','#d9e6c4','#7fb4b8'][q.randint(4)]; g.shp(R4(x,y-h,x+t,y),g.lg([(0,mix(c,'#ffffff',.4)),(1,c)],x,0,x+t,0),1.4,'#2c3a34'); g.fill(R4(x+2,y-h+8,x+t-2,y-h+11),'#5f8f80')
                elif k<.72: t=44; [ (g.shp(El(x+12+m*18,y-9-(n_*15),8.5,8),'#ead9ae',1.5,BR),g.fill(El(x+12+m*18,y-9-(n_*15),3.4,3.2),'#a8683c')) for n_ in range(3) for m in range(3-n_) if x+12+m*18<W_-14]; t=60
                else: t=q.uniform(12,24); h=q.uniform(40,60); g.shp(R4(x,y-h,x+t,y),['#6f8f9a','#b08a54','#8c4a3c','#5f7a5c'][q.randint(4)],1.5,BR); g.fill(R4(x+3,y-h+7,x+t-3,y-h+20),'#f0e4c4')
                x+=t+4
            g.fill(R4(5,y,W_-5,y+11),'#a8764a'); g.ln(np.array([[5.,y+11],[W_-5,y+11]]),2,BR,1,0,0)
        g.ln(np.array([[3.,3],[W_-3,3],[W_-3,H_-3],[3,H_-3],[3,3]]),10,'#8a5a3c',1,0,0,0)
    return bake('cjjia',2.0*U,2.6*U,d,1.4)
def cj_build():
    w=World(sun=(-.35,.85,-.4)); S=hlthings(hxthings()); pl=plaster('cjpl',9.,3.5,'#c2b394'); shell(w,CX,-4,CZ,CH,t_wood('cjfl',9.2,11.4,'#a3764e',True,planks=18),pl,pl)
    j=t_jian(); sd=t_wood('tppost',.18,2.9,'#6d4632')
    for x in (-3.4,3.4): w.box(x-1.,x+1.,0,2.6,CZ-.5,CZ-.04,j,sd,fl=2)
    for z in (1.2,3.4,5.6): # 两侧顺墙的架子
        for s in (-1,1): a,b=sorted((s*(CX-.04),s*(CX-.5))); w.box(a,b,0,2.6,z-.98,z+.98,sd,j,sd,fl=2)
    q=[(-2.0,2.75,CZ-.02),(2.0,2.75,CZ-.02),(2.0,.85,CZ-.02),(-2.0,.85,CZ-.02)]
    for i in range(3): a=-2.0+i*1.3333; w.quad([(a,2.75,CZ-.03),(a+1.333,2.75,CZ-.03),(a+1.333,.85,CZ-.03),(a,.85,CZ-.03)],t_lattice(),(0,.02,.5,.62),fl=38,L=CJW[0],key=-.05); w.quad([(-2.0,2.75,CZ-.04),(2.0,2.75,CZ-.04),(2.0,.85,CZ-.04),(-2.0,.85,CZ-.04)],bake('qingjin',40,20,lambda g:g.fill(rect(40,20),'#7fd6c4'),1),fl=36,L=(CJW[0][0],0),op=.26,key=-.07)
    br=t_wood('beam2',4.6,.3,'#8d5a40',False); w.box(-2.12,2.12,2.75,2.9,CZ-.16,CZ,br,fl=2); w.box(-2.12,2.12,.72,.85,CZ-.22,CZ,br,fl=2)
    red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); [w.cyl(x,z,.17,0,CH,red,fl=2) for x in (-2.25,2.25) for z in (CZ-.75,)]
    [w.box(a,a+CX,CH-.32,CH,z-.14,z+.14,br,fl=2) for z in (2.,CZ-.75) for a in (-CX,0)]
    w.box(-.85,.85,2.92,3.36,CZ-.12,CZ-.03,t_sign('藏经阁',1.7,.44),br,fl=2)
    lt=bake('cjlight',300,240,lambda g:[g.fill(np.array([[14+i*46,14],[14+i*46+36,14],[30+i*46+36,226],[30+i*46,226]]),'#d6fff0',.6,5) for i in range(6)],1.5); w.quad([(-2.1,.012,CZ-.6),(2.1,.012,CZ-.6),(2.5,.012,CZ-3.6),(-1.7,.012,CZ-3.6)],lt,fl=36,L=(1,0),key=-.05,op=.42)
    table(w,1.75,5.1,1.25,.62,.42,n='cjtab'); return w,S
def cj_props(w,S,cam):
    o=[]; S['cush']=(bake('cush',120,52,cushion,2),.95,.41); put(w,S,'lamp',2.15,4.95,cam,o,y=.42,fl=0,key=-.1); put(w,S,'ce',1.55,4.9,cam,o,y=.42,fl=0,key=-.1); return o
CJL=dict(IN,amb=(.78,.77,.75),lamps=[(0,1.9,6.9,.34,.36,.26,4.),(2.1,.95,4.9,.08,.22,.38,3.)])
CJN=dict(IN,amb=(.56,.48,.44),lamps=[(0,2.2,6.2,.10,.44,.74,4.6),(2.1,.95,4.7,.08,.24,.42,3.)])
def yujian(P,O,ink,G,E): G('translate(2 48) rotate(14)'); P('M-6 -22h12v36h-12Z','#a9e0c6',ink,1.7); P('M-3 -14h6M-3 -7h6M-3 0h6',None,'#4f8f7c',1.4); E()
def wipe(P,O,ink,G,E): G('translate(2 46) rotate(-62)'); P('M-3 -12h7v16h-7Z','#3b2a27',ink,1.4); P('M-3 5H4V46L.5 56L-3 46Z','#e4eceb',ink,1.6); E()
def go(fn,b,p,li,cam,f,foc,dof=.7,hud='',cue=''):
    w,S=b(); w.flat=True; V=View(); o=[]; st=p(w,S,cam); f(w,S,lambda n,x,z,**k:w.man(n,x,z,cam,o,**k),cam,o,st); cv2.imwrite(fn,V.draw(w,pack(w.T+st),o,cam,li=li,foc=foc,dof=dof,hud=hud,cue=cue),[1,93]); print(fn,flush=True)
def s1(w,S,M,cam,o,st): # 老头挨个问人
    w.bill(t_fire(),-2.55,6.5,.95,1.03,cam,y=-.02,fl=36,out=o,L=(1.05,0),key=-.1); N=(1.06,0)
    M('han',2.45,5.5,flip=True,sit=True,eyes='half',look=(4,0),brow=.6,mouth='flat',armR=-.5,armL=.3,L=N)
    M('xzl',.85,5.3,eyes='happy',mouth='none',armR=-1.25,armL=.12,tilt=.10,lean=.12,look=(2,0),L=N)
    M('huang',-.35,6.2,eyes='open',mouth='smile',armR=-.2,look=(3,0),L=N)
    M('dizi',-4.0,6.3,sit=True,eyes='closed',mouth='flat',armR=-.5,armL=.5,L=N); M('meng',-1.55,7.0,flip=True,sit=True,eyes='open',look=(0,4),mouth='flat',armR=-.9,handR=wipe,L=N)
    M('jie',-4.55,9.3,eyes='happy',mouth='smile',armR=-.8,L=N); M('shou',-3.35,9.4,flip=True,eyes='open',mouth='talk',armR=-.6,L=N)
    M('dizi',4.55,8.55,y=1.42,flip=True,sit=True,eyes='open',look=(-2,4),mouth='frown',L=(1.0,0))
def s2(w,S,M,cam,o,st): # 通道要碎了，他最后一个滚出来
    w.bill(world.reg('portal',portal()),0,9.35,4.5,4.5,cam,y=-.35,fl=36,out=o,L=(1,0),key=-.2); w.bill(t_crack(),0,9.3,5.6,5.6,cam,y=-.9,fl=36,out=o,L=(1,0),key=-.3)
    M('xzl',.15,6.0,rot=-.95,dy=.24,eyes='strain',mouth='none',armR=-2.3,armL=-1.7,legs=22,walk=True,t=.12,sweat=1,contact=0,L=(1.06,0))
    M('han',-2.35,6.4,eyes='wide',mouth='flat',brow=.7,armR=-.25,L=(1.06,0)); M('dizi',-3.75,7.0,eyes='wide',mouth='o',armR=-.7,L=(1.05,0)); M('jie',2.75,6.6,flip=True,eyes='wide',mouth='o',armR=-1.6,armL=-.6,L=(1.05,0)); M('shou',4.25,7.2,flip=True,eyes='open',mouth='flat',L=(1.05,0))
    for i in range(9): q=R8(i); w.bill(soft('dust','#e8c39a',3,256,160),-.6+q.uniform(-1.1,1.3),5.9+q.uniform(-.1,.4),q.uniform(.6,1.2),q.uniform(.3,.55),cam,y=-.1,fl=4,op=.75,out=o,L=(1,0))
def s3(w,S,M,cam,o,st): # 藏经阁再碰上
    put(w,S,'cush',.55,5.0,cam,o,y=-.12,fl=0,L=(1.05,0))
    M('xzl2',.55,4.95,sit=True,flip=True,dy=.10,eyes='wide',mouth='none',brow=.6,armR=-.95,armL=.3,handR=yujian,look=(0,0),L=(1.06,0)); M('hanq',-1.35,4.7,eyes='open',mouth='o',brow=.5,armR=-.5,armL=.15,look=(2,0),L=(1.06,0))
def s4(w,S,M,cam,o,st): # 看不透：墙上的影子不是他的影子
    g=world.reg('ghost',xzl.ghost()); h=world.reg('halo',xzl.halo()); w.bill(h,-.05,7.2,4.3,4.3,cam,y=.10,fl=36,L=(1,0),out=o,op=1.,key=-.1); w.bill(g,-.05,7.1,6.4,6.4*340/420,cam,y=-.95,fl=36,L=(1.06,0),out=o,key=-.2)
    put(w,S,'cush',1.0,4.55,cam,o,y=-.12,fl=0,L=(1.05,0)); M('xzl2',1.0,4.5,sit=True,flip=True,dy=.10,eyes='happy',mouth='none',armR=-.6,armL=.4,handR=yujian,L=(1.1,0)); M('hanq',-1.55,4.45,eyes='wide',brow=1,mouth='flat',sweat=1,armR=-.3,armL=.5,lean=-.08,look=(1,-3),L=(1.1,0))
ALL=dict(
 a=lambda:go('s1.jpg',hs_build,hs_props,HSN,look_at(.55,1.75,-.6,.15,1.72,6,1330),s1,6.,.6,'人物志 · 向之礼|炼气期|禁地前夜','有个老头挨个问人，要不要搭个伙'),
 b=lambda:go('s2.jpg',lambda:hs_build(True),lambda w,S,c:hs_props(w,S,c,True),CKD,look_at(.6,1.55,-.2,.0,1.75,8,1400),s2,6.4,.6,'人物志 · 向之礼|炼气期|禁地关门','老头最后一个爬出来，跟他搭伙的，一个都没见着'),
 c=lambda:go('s3.jpg',cj_build,cj_props,CJL,look_at(-.5,1.5,-.2,-.25,1.42,5,1400),s3,5.,.7,'人物志 · 向之礼|两百多年后|天符门','老头说你认错人了，我姓李'),
 d=lambda:CJW.__setitem__(0,(.36,0)) or go('s4.jpg',cj_build,cj_props,CJN,look_at(-.3,1.35,-.15,-.2,1.52,5,1400),s4,5.2,.6,'人物志 · 向之礼|两百多年后|天符门','韩立一个元婴，愣是看不透这个炼气的老头'))
if __name__=='__main__':
    for k in sys.argv[1]: ALL[k]()
