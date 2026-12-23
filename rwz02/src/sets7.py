# -*- coding: utf-8 -*-
"""第7集新场景：TT 谷口茶亭；新人物：易容的青纹、沈师姐、三个散修。都是我们的设计"""
import lib6
from lib6 import *
C7=people.CAST; K7=people.LOOK
# 易容：灰发老头，粗布褐衣、白汗巾；只有发带还是青纹自己的青绿色，留给细心的观众
C7['cha']=dict(cloth='#86705a',light='#a68f76',belt='#5d4a3a',hair='#a9a69c',tie='#3f8a80')
def chaface(P,O,ink,G,E): P('M-16 -26q8 -5 16 -2M18 -28q8 -3 14 2',None,'#b9b6ac',5); P('M-26 -2q5 4 3 9M-21 -6q6 5 5 13M34 -4q-4 4 -2 9M-14 -20q12 -5 24 0M-10 -26q9 -3 18 0',None,'#b09a7c',1.7,.9); P('M-2 22Q12 30 28 21Q30 40 14 58Q0 42 -2 22Z','#d9d6cc',ink,1.6); P('M8 30l3 18M18 30l-2 18',None,'#a9a69c',1.4); P('M10 13Q2 13 -5 20M18 13Q26 13 33 20',None,'#d9d6cc',5); P('M10 13Q2 13 -5 20M18 13Q26 13 33 20',None,ink,.8,.5)
K7['cha']=dict(front=zfront,faceExtra=chaface)
# 沈师姐：高马尾、银簪、细长的眼尾、银蓝腰带、袖口收紧；跟炼丹房师姐（披发、花、青绿腰带）一眼分开
C7['shen']=dict(cloth='#b8994c',light='#dcc27e',belt='#59608f',hair='#232433',tie='#8f97c4')
def tailh(P,O,ink,G,E): P('M-16 -176Q-58 -196 -70 -150Q-78 -112 -58 -62Q-54 -46 -64 -34Q-40 -42 -36 -66Q-32 -100 -38 -128Q-38 -152 -10 -160Z','#232433',ink,2.6); P('M-30 -172Q-58 -164 -60 -126Q-60 -92 -48 -62M-24 -164Q-46 -154 -48 -120',None,'#6a6f9c',1.6,.8)
def shenf(P,O,ink,G,E): P('M10 -50L-34 -39',None,ink,5.4); P('M10 -50L-34 -39',None,'#dfe6ee',3); O(-36,-38.5,4.8,4.8,'#9fb2e0',ink,1.4); P('M-36 -34q-3 6 0 11',None,ink,1.4); O(-36,-21,2.6,3.4,'#dfe6ee',ink,1); P('M-13 -3l-5 -3M33 -3l5 -3',None,ink,2.2); O(-41,14,3,5,'#9fb2e0',ink,1.2); P('M-30 -32Q-20 -22 -24 -8Q-32 -16 -38 -14Q-38 -26 -30 -32Z','#232433',None)
def shenb(P,O,ink,G,E): P('M-12 -62q-5 14 -2 26',None,'#8f97c4',4); P('M-12 -62q-5 14 -2 26',None,ink,.8,.6); O(-14,-34,4,5,'#dfe6ee',ink,1.2)
K7['shen']=dict(back=tailh,faceExtra=shenf,beltItems=shenb)
# 三个散修：一高一矮一疤
C7['san1']=dict(cloth='#6f6a5c',light='#8f8976',belt='#7a3f30',hair='#2b2d31',tie='#7a3f30'); K7['san1']=dict(faceExtra=lambda P,O,ink,G,E:P('M-18 2l14 14M-13 3l-3 5M-8 8l-3 5',None,'#a8604c',2.2),back=people.sword)
C7['san2']=dict(cloth='#5f6f5c',light='#82927c',belt='#3a3a30',hair='#3a2c25',tie='#3a3a30'); K7['san2']=dict(faceExtra=beard)
C7['san3']=dict(cloth='#75606f',light='#97808f',belt='#3a2c34',hair='#2b2d31',tie='#c9a661'); K7['san3']=dict(over=lambda P,O,ink,G,E:(P('M-46 -154Q0 -176 48 -154L44 -146Q0 -160 -42 -146Z','#3f3a44',ink,2)))
# ---------- 小件 ----------
def cbot(P,O,ink,G,E): P('M-14 46Q-18 70 0 74Q20 72 17 46Z','#7a4a34',ink,2); P('M-11 44h26v5h-26Z','#8f5a40',ink,1.5); O(2,41,4,3,'#5a3424',ink,1.2); P('M17 52Q28 52 31 40L35 42Q32 62 17 62Z','#7a4a34',ink,1.6); P('M-12 46Q-6 30 4 30Q14 30 15 46',None,ink,3.4) # 长嘴茶壶
def dao(g): g.shp(cr('6,24! 60,10 130,8 176,20! 132,32 62,34!',4,True),g.lg([(0,'#dfe9ea'),(1,'#8fa6ab')],0,8,0,34),2.4,'#2c3a3c',lambda:g.ln(np.array([[40.,22],[168,20]]),2,'#5f7f86',.8,.1,.2)); g.shp(R4(0,16,18,32),'#2f4a48',2,BR); g.shp(cr('0,20! -0,36! 14,52 8,58 2,48!',3,True),'#3f8a80',1.4,BR) # 青纹的飞刀，尾上一缕青穗
def fuz(g): g.shp(cr([[8,8,1],[92,8,1],[90,130],[92,232,1],[50,240],[8,232,1],[10,120]],4,True),'#f2c53d',3,'#7a5418'); [g.ln(cr(p,5),6,'#c4332a',1,.1,.1) for p in ([[26,36],[50,26],[74,36]],[[50,30],[34,66],[66,86],[34,112],[66,136],[50,160]],[[24,176],[50,166],[76,178]],[[50,166],[50,214]],[[30,200],[70,200]])] # 梁上的阵符
def wallq(g): # 光壁：一层黄光，隐约有符纹
    W_,H_=700,420; g.fill(rect(W_,H_),g.lg([(0,'#ffd75a'),(.5,'#ffe98f'),(1,'#ffc23a')],0,0,0,H_),.55); [g.ln(cr([[x,30],[x+18,110],[x-14,200],[x+16,290],[x,390]],6),3.4,'#fff6cf',.75,.1,.1) for x in range(50,700,100)]; [g.shp(El(x,y,26,26),None,0) if False else g.ln(El(x,y,26,26),3.4,'#fff6cf',.8,0,0) for x,y in ((100,120),(300,250),(500,130),(620,300))]; g.ln(np.array([[3.,3],[W_-3,3],[W_-3,H_-3],[3,H_-3],[3,3]]),7,'#fff6cf',.95,0,0,0)
def zao(g): # 小茶炉
    g.shp(cr('30,96! 22,150 36,186! 124,186! 138,150 130,96!',4,True),'#a8674a',3,BR); g.shp(El(80,96,52,12),'#7d4632',2.6,BR); g.fill(El(80,146,26,20),'#ff9a2e',.6,7); g.shp(cr('58,164! 60,136 80,126 100,136 102,164!',4,True),'#3a1a12',2.4,BR); g.shp(cr('64,162! 70,146 78,152 84,136 92,162!',3,True),'#ff9a2e',0); g.shp(cr('44,88! 38,50 60,30 100,30 122,50 116,88!',5,True),'#4f5557',3,'#1c1e1f'); g.ln(cr([[50,40],[80,2],[110,40]],5),5,'#1c1e1f',1,0,0); g.shp(cr('116,60! 146,34 150,40 120,76!',3,True),'#4f5557',2.4,'#1c1e1f')
def tian7(S):
    for n,w_,h_,d,sc,a,b in (('dao',180,62,dao,4,.62,.214),('fuz',100,248,fuz,3,.30,.744),('zao',160,190,zao,2.6,.85,1.01)): S[n]=(bake(n,w_,h_,d,sc),a,b)
    return S
# ================= 谷口茶亭 =================
TX,TZ0,TZ1,TH=3.5,4.7,9.9,.32 # 亭子半宽、前沿、后沿、台基高
def tt_build():
    w=World(sun=(-.60,.64,-.46)); S=tian7(tian(hxthings())); turf(w,'#a3b07c')
    def path(g):
        X=lambda x:(x+13)*U*.75; Z=lambda z:(24-z)*U*.75
        def lane(f,a,b,wd_):
            for z in np.arange(a,b,.66):
                x=f(z)-wd_
                while x<f(z)+wd_*.9: wd=r.uniform(.55,.95); slab(g,[[X(x),Z(z+.62)],[X(x+wd-.05),Z(z+.63)],[X(x+wd-.04),Z(z+.02)],[X(x),Z(z+.02)]],STC[r.randint(len(STC))],1.3,mossy=.4); x+=wd
        lane(lambda z:0,-3.6,4.0,1.5); lane(lambda z:-(z-10.2)*.62,10.2,23.4,1.2)
    w.quad([(-13,0,24),(13,0,24),(13,0,-4),(-13,0,-4)],t_grass('ttgr',26*.75,28*.75,1.1,path,('#a8b680',['#88a06c','#c0c08c','#7d9a62','#b4b47a'])),fl=2)
    fl=t_slabs('ttfl',7,5.2,.65,['#c9c2a6','#bdb698','#d2ccb2'],.12,wm=(.6,1.)); w.box(-TX,TX,0,TH,TZ0,TZ1,t_slabs('ttba',7,.32,.32,['#b5b29c'],.25,wm=(.8,1.2)),t_slabs('ttbb',5.2,.32,.32,['#a5a38e'],.25),fl); steps(w,-1.1,1.1,TZ0,2,t_slabs('ttst',2.2,.34,.34,['#c4c0a8'],.1))
    pt=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); PX_,PZ_=TX-.32,(TZ0+.32,TZ1-.32)
    for x in (-PX_,PX_):
        for z in PZ_: w.cyl(x,z,.15,TH,3.5,pt); w.cyl(x,z,.23,TH,TH+.14,t_slabs('zhuchu',1.5,.2,.2,['#c9c6b0'],0))
    br=t_wood('beam2',4.6,.3,'#8d5a40',False)
    for z in PZ_: w.box(-PX_,PX_,3.12,3.42,z-.11,z+.11,br)
    for x in (-PX_,PX_): w.box(x-.11,x+.11,3.12,3.42,PZ_[0],PZ_[1],br)
    w.box(-PX_,PX_,3.16,3.40,7.35,7.57,br,fl=2) # 中间这道梁贴阵符
    ra=t_wood('ttrail',3.2,.1,'#9a6846',False); se=t_wood('ttseat',3.2,.4,'#a9744c',False)
    z=PZ_[1]
    for a,b in ((-PX_,-.95),(.95,PX_)): w.box(a,b,TH+.36,TH+.43,z-.36,z+.04,ra,top=se); w.box(a,b,TH+.80,TH+.88,z-.02,z+.06,ra); [w.box(x-.03,x+.03,TH,TH+.80,z-.01,z+.05,ra) for x in np.arange(a+.2,b,.28)]
    for x in (-PX_,PX_): w.box(x-.04,x+.04,TH+.80,TH+.88,PZ_[0],PZ_[1],ra); [w.box(x-.03,x+.03,TH,TH+.80,q-.03,q+.03,ra) for q in np.arange(PZ_[0]+.3,PZ_[1],.34)]
    hiproof(w,0,(TZ0+TZ1)/2,TX+.75,(TZ1-TZ0)/2+.75,1.3,3.42,5.3,S=S); w.quad([(-TX-.5,3.44,TZ0-.4),(TX+.5,3.44,TZ0-.4),(TX+.5,3.44,TZ1+.4),(-TX-.5,3.44,TZ1+.4)],t_raft(8.,44),fl=2,L=(.62,0))
    w.quad([(-.75,3.42,TZ0+.16),(.75,3.42,TZ0+.16),(.75,2.92,TZ0+.16),(-.75,2.92,TZ0+.16)],t_sign('歇脚亭',1.5,.5,'#5a3a28','#f3e2b0'),key=-.08)
    for i,(x,q,l) in enumerate(((-.55,6.4,1.5),(2.2,8.3,1.2))): 
        n0=len(w.T); table(w,x,q,l,.8,.60,n='tttab'); up(w,n0,TH); st=t_wood('ftst',.4,.42,'#9a6846'); n0=len(w.T); [w.box(x+a-.2,x+a+.2,0,.42,q+b-.2,q+b+.2,st) for a,b in ((-l/2-.35,.1),(l/2+.35,.1))]; up(w,n0,TH)
    gatehouse(w,-7.4,25,S); wall(w,-16,-11.6,25,S); wall(w,-3.2,14,25,S); return w,S
def up(w,n0,h): # 把刚放的面整体抬到台基上
    for i in range(n0,len(w.T)):
        t=list(w.T[i])
        for k in range(3): t[k*7+1]+=h
        w.T[i]=tuple(t) if isinstance(w.T[i],tuple) else t
def tt_props(w,S,cam):
    o=[]; q=np.random.RandomState(11); put(w,S,'zao',-2.55,8.6,cam,o,y=TH); put(w,S,'vat',-5.2,6.2,cam,o,.85); put(w,S,'basket',2.9,5.6,cam,o,y=TH); put(w,S,'flag',-4.2,4.6,cam,o) if 'flag' in S else None; None
    [put(w,S,'bowl',x,6.35+dz,cam,o,y=TH+.60,key=-.08) for x,dz in ((-.95,0),(-.2,.05),(-.55,-.2))]; [put(w,S,'bowl',x,8.25,cam,o,y=TH+.60,key=-.08) for x in (1.95,2.4)]
    for k,x,z,s in (('pine',-9.,11,1.),('maple',7.6,12.5,1.),('pine',10.8,17,1.1),('maple',-12.6,17,1.05),('pine',4.6,19,1.),('maple',13,22,1.1)): tree(w,k,x,z,cam,o,s)
    for k,x,z,s in (('rock',-5.6,4.0,.9),('rock2',5.3,5.6,.9),('rock',6.2,9.6,.9)): put(w,S,k,x,z,cam,o,s,y=-.05)
    for _ in range(420):
        x,z=q.uniform(-12,12),q.uniform(-1,22)
        if not(abs(x)<4 and 4.2<z<10.4) and not(abs(x)<1.9 and z<4.6) and not(z>10 and abs(x+(z-10.2)*.62)<1.7): put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.6,1.2),y=-.01,fl=0)
    mountains(w,o); return o
def lwall(c,a=.4): # 四面光壁
    t=bake('guangbi',700,420,wallq,1.2); X,H=TX-.32,3.12; w=c.w
    for P in ([(-X,H,TZ1-.3),(X,H,TZ1-.3),(X,TH,TZ1-.3),(-X,TH,TZ1-.3)],[(-X,H,TZ0+.3),(-X,H,TZ1-.3),(-X,TH,TZ1-.3),(-X,TH,TZ0+.3)],[(X,H,TZ1-.3),(X,H,TZ0+.3),(X,TH,TZ0+.3),(X,TH,TZ1-.3)]): w.quad(P,t,fl=36,L=(1,0),op=a,out=c.out)
SETS7=dict(SETS6,TT=(tt_build,tt_props))
LATE=dict(AFT,amb=(.84,.92,1.0),sun=(.48,.80,1.26))
def still(fn,k,li,cam,foc,name,t=1.2,dof=.8):
    w,S=SETS7[k][0](); prep(S); tian7(S); w.flat=False; V=View(); V.clean=True; st=pack(w.T+SETS7[k][1](w,S,cam)); c=run(fn,mker(w,S,lambda q:cam,0.,4.),0.,t,S,w,cam); V.draw(w,st,c.out,cam,li,foc=foc); [f(V,*a) for f,a in c.fx]; cv2.imwrite(name,V.out,[1,93]); print(name,flush=True)
def s_tea(c): # 歇脚亭：老头提壶凑过来
    y=TH; c.M('wan',-1.65,6.5,y=y,chair=True,eyes='open',mouth='flat',armR=-.9,eR=-.9); c.M('you',.55,6.5,y=y,chair=True,flip=True,eyes='open',look=(0,-4),mouth='flat',armR=-.9,eR=-.8); c.M('cha',-.55,7.15,y=y,eyes='happy',mouth='smile',armR=-1.05,eR=-.4,handR=cbot,armL=-.5,eL=-1.1,lean=.08); c.B(59,-.55,7.15,y=2.02+TH)
    c.M('san2',1.35,8.4,y=y,chair=True,eyes='half',mouth='flat',armR=-.8); c.M('san1',3.0,8.4,y=y,chair=True,flip=True,eyes='open',mouth='talk',armR=-1.2,eR=-.8); [c.M('xun' if i==0 else 'shou',x,13.2+i*.5,flip=i==1,eyes='open',mouth='flat') for i,x in enumerate((4.6,5.7))]
def s_fight(c): # 光壁升起，阵符在梁上，青纹现出真脸
    y=TH; lwall(c,.60); c.P('fuz',.95,7.33,1.,y=2.50,fl=32,key=-.12); c.M('wan',-2.35,6.2,y=y,eyes='wide',mouth='teeth',lean=-.22,hy=9,armR=-1.2,eR=-.9,armL=-.9,eL=-1.2,sweat=1); c.M('qing',.35,6.5,y=y,flip=True,eyes='angry',mouth='teeth',armR=-1.65,eR=-.1,armL=.7,eL=-.5,lean=.14,hy=8,fR='jue'); c.M('you',1.95,6.9,y=y,flip=True,eyes='open',brow=-.6,look=(0,-4),mouth='flat',armR=-1.2,eR=-.7,fR='jue',hy=4); c.P('dao',-1.05,6.2,1.,y=TH+.98,fl=32,key=-.1); [c.M(n,x,12.6,flip=x>0,eyes='angry',mouth='teeth',armR=-2.0,eR=-.3,handR=jian(-60)) for n,x in (('xun',-1.7),('shou',3.2))]
    def f(F,J):
        k=J(0,1,6.2)[1]; P=[J(x,TH+1.085+.22*((x+.78)/.95)**2,6.15)[0] for x in np.linspace(.12,-.78,22)]; F.rib(P,k*.17,(84,150,40),.75,False,ta=.95,tb=.05); F.rib(P,k*.07,(190,245,205),.95,False,ta=.95,tb=.05); o,_=J(.95,2.87,7.3); F.glow(*o,k*.42,GOLD,.75); [F.rib([o+k*np.array([r_*math.cos(v),r_*1.2*math.sin(v)]) for v in np.linspace(a,a+1.5,18)],k*.028,AMB,.9,False,ta=.4,tb=.4) for r_,a in ((.42,.4),(.42,2.5),(.42,4.6))]; puff(F,J,.75,6.4,.35,.6,8,1.,3)
    c.F(f)
def s_shen1(c): # 门口等你，翻袖子
    c.M('shen',.15,7.2,eyes='open',mouth='frown',armR=-1.0,eR=-.6,armL=-.9,eL=-.9,lean=.10,tilt=.06); c.M('you',1.15,7.25,flip=True,eyes='open',mouth='o',armR=-1.25,eR=-.3,armL=-1.15,eL=-.5); c.M('wan',2.5,7.6,flip=True,eyes='half',mouth='flat',armL=-.8,eL=-1.4)
def s_shen2(c): # 没人了，取出传音符
    c.M('shen',-.2,7.2,eyes='half',look=(4,2),mouth='flat',armR=-1.35,eR=-.9,handR=lambda P,O,ink,G,E:P('M-8 22L12 20L14 58L-6 60Z','#f2c53d',ink,1.7) or P('M2 28q6 6 0 12q-5 6 2 12',None,'#c4332a',2.2),armL=.1)
    c.F(lambda F,J:(gl_(F,J,.45,.86,7.1,.42,.55,GOLD),[F.rib([J(.45+.05*math.sin(v*7+i),.95+.5*v,7.1)[0] for v in np.linspace(0,1,14)],J(0,1,7)[1]*.02,CREAM,.8,False,ta=.4,tb=.6) for i in (0,2)]))
def cardpic(): # 定妆卡
    Wd,Hd=1920,1080; im=np.full((Hd,Wd,3),(176,196,188),np.uint8); V=View()
    def fig(who,x,ybase,h,**o):
        p=dict(armR=-.25,armL=.12); p.update(o); R=dict(lean=0,tilt=o.get('tilt',0),hx=0,hy=0,stR=1,stL=1,hem=0,fA=(-13,0),fB=(13,0),iR=0,iL=0); aR,aL=p.pop('armR'),p.pop('armL'); eR,eL=p.pop('eR',-.35),p.pop('eL',-.35); R.update(sR=aR-eR*.5,eR=eR,sL=aL-eL*.5,eL=eL,iR=aR,iL=aL,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in (-20,-15))); p.pop('tilt',None); q=dict(K7.get(who,{}),**p); q['rig']=R; q['contact']=1
        t=svgimg(420,340,lambda g:person_rig(g,210,328,300,1,who,q),3.2); k=h/300; t=cv2.resize(t,(int(420*k),int(340*k)),interpolation=cv2.INTER_AREA); m_=int(55*k); t=t[:,m_:-m_]; H,W2=t.shape[:2]; V.put(t.astype(np.uint8),int(x-W2/2),int(ybase-328*k))
    V.out=im.copy()
    for x,w_ in ((40,900),(980,900)): ov(V,pic(('cd',x),w_,960,lambda g:g.shp(cr([[8,8,1],[w_-8,8,1],[w_-8,950,1],[8,950,1]],2,True),'#f6ecd0',5,'#4a3a2c'),1.),x,80,1)
    fig('cha',285,900,520,eyes='happy',mouth='smile',armR=-1.05,eR=-.4,handR=cbot); fig('qing',690,900,520,eyes='angry',mouth='frown',armR=-1.2,eR=-.7,fR='jue'); fig('jie',1200,900,520,eyes='happy',mouth='smile',armR=-.4); fig('shen',1640,900,520,eyes='half',mouth='smile',armR=-.6,eR=-1.2)
    [txt(V,s,x,y,z,1.,c) for s,x,y,z,c in (('青纹道人',490,140,56,'#7a2c20'),('易容卖茶',270,975,42,'#2a2420'),('真脸（不变）',700,975,42,'#2a2420'),('两位师姐，别认混',1430,140,56,'#7a2c20'),('炼丹房师姐（不变）',1200,975,42,'#2a2420'),('沈师姐（新）',1640,975,42,'#2a2420'))]; cv2.imwrite('m_card.jpg',V.out,[1,93])
if __name__=='__main__':
    a=sys.argv[1:] or ['tea','fight','shen1','shen2','card']
    if 'tea' in a: still(s_tea,'TT',LATE,look_at(-.1,1.75,-.2,-.05,1.75,7,1330),6.8,'m_tea.jpg')
    if 'fight' in a: still(s_fight,'TT',LATE,look_at(.2,1.75,.0,-.1,1.75,7,1340),6.4,'m_fight.jpg',1.3)
    if 'shen1' in a: still(s_shen1,'YM',EVE,look_at(.6,1.6,2.6,.85,1.35,7.2,1380),4.7,'m_shen1.jpg')
    if 'shen2' in a: still(s_shen2,'YM',dict(NIGHT,lamps=[(GX-1.75,2.2,10.3,.2,.48,.85,4.5),(GX+1.75,2.2,10.3,.2,.48,.85,4.5),(.5,1.2,6.6,.10,.34,.50,2.2)]),look_at(.1,1.5,3.6,.1,1.3,7.2,1400),3.7,'m_shen2.jpg')
    if 'card' in a: cardpic()
