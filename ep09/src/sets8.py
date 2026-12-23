# -*- coding: utf-8 -*-
"""第8集《万人皆师》：新人物和新场景。python3 sets8.py card | sj | df | bs | gk | cg | hx"""
from sets7 import *
import lib6
C8=people.CAST; K8=people.LOOK
# ================= 新人物 =================
# 沈长青：沈师姐的爹，管炼丹房。跟女儿同一套银蓝，袍子深；短须，腰上挂药葫芦
C8['shenc']=dict(cloth='#3f4b72',light='#5d6a94',belt='#9fb2e0',hair='#2c2c36',tie='#9fb2e0')
def shencf(P,O,ink,G,E): P('M-14 -20q9 -4 17 -1M19 -21q8 -2 14 2',None,'#2c2c36',3.2); P('M2 24Q14 32 27 24Q27 38 15 50Q4 38 2 24Z','#55556a',ink,1.5); P('M10 14Q3 13 -2 19M18 14Q25 13 30 19',None,'#55556a',2.6); P('M-28 -36q-6 10 -2 20',None,'#b9b6c4',2.4,.9)
def hulu(P,O,ink,G,E): O(-16,-40,6,6,'#c9974c',ink,1.3); O(-16,-28,8.5,9,'#c9974c',ink,1.5); P('M-16 -47v-4',None,'#7a3f2c',2.2); P('M-12 -52q4 -10 -2 -12',None,'#c4332a',1.4)
K8['shenc']=dict(faceExtra=shencf,beltItems=hulu)
# 陆振南：传功阁管事。赭褐深袍，一字浓眉，方胡子；腋下夹一卷册子（给传功阁的身份）
C8['luz']=dict(cloth='#6a4a35',light='#8a6a50',belt='#2b2420',hair='#211e1b',tie='#2b2420')
def luzf(P,O,ink,G,E): P('M-14 -14L5 -15',None,ink,6.4); P('M17 -15L35 -14',None,ink,6.4); P('M14 16Q4 15 -2 24M18 16Q27 15 33 24',None,'#211e1b',3.6); P('M10 30Q16 34 22 30Q21 42 16 48Q11 42 10 30Z','#211e1b',ink,1.2)
def juan(P,O,ink,G,E): G('translate(-30 -62) rotate(-18)'); P('M-8 -22h16v44h-16Z','#e9dcb4',ink,1.6); P('M-10 -24h20v5h-20ZM-10 19h20v5h-20Z','#8a5a34',ink,1.3); E()
K8['luz']=dict(faceExtra=luzf,back=juan)
# 陆鸣：陆振南的另一个侄子，双灵根、炼气四层。月白长衫、蓝腰带、银发冠，背一柄上品飞剑（剑鞘发蓝光）
C8['lum']=dict(cloth='#dfe5ea',light='#f6f8fa',belt='#3d6a9a',hair='#1f2228',tie='#3d6a9a')
def lumf(P,O,ink,G,E): P('M-4 -44h22l-3 -9h-16Z','#d6dde6',ink,1.6); O(7,-49,3.4,3.4,'#7fb3e8',ink,1.1); P('M-12 -12L4 -15M18 -15L33 -12',None,ink,3.2)
def lumsw(P,O,ink,G,E): P('M-22 -96L-54 -26L-47 -23L-15 -92Z','#2f4f78',ink,2); P('M-21 -100L-9 -94L-13 -86L-25 -92Z','#d6dde6',ink,1.6); P('M-17 -100L-10 -112',None,'#1f2a3a',5); P('M-48 -38l6 3',None,'#7fb3e8',3)
K8['lum']=dict(faceExtra=lumf,back=lumsw)
# 三位授业师兄，都是伪灵根的老弟子，谷里黄衫；靠一件东西认人
# 赵师兄（教御器）：红发带、额前一道红抹额，腰上挂铁木靶的小木牌
C8['zhao']=dict(cloth='#b8994c',light='#d2b56c',belt='#a8452f',hair='#2b2f33',tie='#a8452f')
def zhaof(P,O,ink,G,E): P('M-40 -30Q8 -44 52 -28',None,'#a8452f',6); P('M-44 -28l-12 14M-42 -26l-4 18',None,'#a8452f',3.4); P('M-12 -12L4 -13M18 -13L33 -12',None,ink,3.6)
K8['zhao']=dict(faceExtra=zhaof)
# 钱师兄（教画符）：耳后别一支符笔，脸上一点朱砂
C8['qian']=dict(cloth='#b8994c',light='#d2b56c',belt='#2f6a5a',hair='#2b2f33',tie='#2f6a5a')
def qianf(P,O,ink,G,E): P('M-34 -14L-12 -44',None,'#3a2a20',4.4); P('M-12 -44l4 -7',None,'#c4332a',4); O(30,8,4,2.6,'#c4332a',op=.8)
K8['qian']=dict(faceExtra=qianf,beltItems=lambda P,O,ink,G,E:(P('M-20 -48h16v20h-16Z','#f2c53d',ink,1.3),P('M-12 -45v14',None,'#c4332a',1.6)))
# 陈师兄（教行气）：四灵根、炼气十二层，年纪最大，花白头发，长白须
C8['chen']=dict(cloth='#a8936a',light='#c4b088',belt='#5a4a32',hair='#6f6c66',tie='#5a4a32')
def chenf(P,O,ink,G,E): P('M-14 -16q8 -3 17 0M19 -16q8 -2 14 1',None,'#dad7cc',4); P('M0 22Q12 30 27 21Q28 40 14 50Q2 40 0 22Z','#b9b6ac',ink,1.5); P('M10 13Q2 13 -5 20M18 13Q26 13 33 20',None,'#b9b6ac',4.4)
K8['chen']=dict(faceExtra=chenf)
# 陈师兄的孙子：小个子（身高按 1.15 米放），红小褂，两个小发髻
C8['sun']=dict(cloth='#c4573f',light='#de7a5f',belt='#5a3a2c',hair='#2b2b2e',tie='#5a3a2c')
K8['sun']=dict(faceExtra=lambda P,O,ink,G,E:(O(-24,-40,9,9,'#2b2b2e',ink,1.5),O(38,-40,9,9,'#2b2b2e',ink,1.5),O(-4,10,5,3,'#e88a86',op=.6)))
# 闭关三年刚出来的师兄：头发乱、胡茬、灰袍
C8['bg']=dict(cloth='#8d877a',light='#a9a395',belt='#4a453c',hair='#3a3530',tie='#4a453c')
K8['bg']=dict(faceExtra=lambda P,O,ink,G,E:(P('M-40 -40l-10 -10M-30 -48l-4 -14M-14 -52l2 -14M4 -54l8 -12M22 -50l12 -8',None,'#3a3530',4),P('M2 22Q16 36 30 22Q28 40 16 42Q4 40 2 22Z','#8d877a',None,1,.35)))
# 结丹师祖：紫袍金腰带、白发长须，坐在主看台上
C8['jd']=dict(cloth='#5a3f6e',light='#7d5f92',belt='#d4a84a',hair='#e6e3da',tie='#d4a84a')
K8['jd']=dict(faceExtra=lambda P,O,ink,G,E:(P('M-2 22Q12 30 28 21Q34 52 14 76Q-6 50 -2 22Z','#f2efe6',ink,1.6),P('M10 13Q2 13 -6 22M18 13Q26 13 34 22',None,'#f2efe6',5)))
# 后山扫地的白发老头：灰布袍、白发白须，扫帚横在膝上（第3集定妆，换新画法）
C8['old']=dict(cloth='#a29d90',light='#bab5a8',belt='#6b665c',hair='#e8e6de',tie='#8a857a')
K8['old']=dict(faceExtra=lambda P,O,ink,G,E:(P('M-14 -16q8 -4 17 -1M19 -17q8 -2 14 2',None,'#e8e6de',4.6),P('M0 23Q13 31 28 22Q30 44 15 58Q2 44 0 23Z','#f0eee6',ink,1.5),P('M10 14Q3 13 -3 19M18 14Q25 13 31 19',None,'#f0eee6',4)))
# 陆家另一个侄子，腿被沈师姐打断：黄衫，小腿缠白布，拄拐
C8['lu2']=dict(cloth='#b8994c',light='#d2b56c',belt='#6a4a35',hair='#2b2f33',tie='#6a4a35')
def guai(P,O,ink,G,E): P('M-2 30L2 136',None,'#8a6444',6); P('M-12 30h22',None,'#8a6444',6)
K8['lu2']=dict(faceExtra=lambda P,O,ink,G,E:P('M-6 -30q10 -6 20 0',None,ink,2))
# 新入谷的弟子：粗布便衣
C8['xin']=dict(cloth='#8c7a62',light='#a99880',belt='#4a3c2e',hair='#2b2f33',tie='#4a3c2e')
NEW8=['shenc','luz','lum','zhao','qian','chen','sun','bg','jd','old','lu2','xin']

def cardpic8(): # 定妆卡：第8集新面孔
    Wd,Hd=1920,1080; V=View(); V.out=np.full((Hd,Wd,3),(176,196,188),np.uint8)
    def fig(who,x,ybase,h,**o):
        p=dict(armR=-.25,armL=.12); p.update(o); R=dict(lean=0,tilt=o.get('tilt',0),hx=0,hy=0,stR=1,stL=1,hem=0,fA=(-13,0),fB=(13,0),iR=0,iL=0); aR,aL=p.pop('armR'),p.pop('armL'); eR,eL=p.pop('eR',-.35),p.pop('eL',-.35); R.update(sR=aR-eR*.5,eR=eR,sL=aL-eL*.5,eL=eL,iR=aR,iL=aL,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in (-20,-15))); p.pop('tilt',None); q=dict(K8.get(who,{}),**p); q['rig']=R; q['contact']=1
        t=svgimg(420,340,lambda g:person_rig(g,210,328,300,1,who,q),3.2); k=h/300; t=cv2.resize(t,(int(420*k),int(340*k)),interpolation=cv2.INTER_AREA); m_=int(55*k); t=t[:,m_:-m_]; W2=t.shape[1]; V.put(t.astype(np.uint8),int(x-W2/2),int(ybase-328*k))
    for x,w_,y,h_ in ((30,1860,40,500),(30,1860,560,500)): ov(V,pic(('cd8',y),w_,h_,lambda g:g.shp(cr([[8,8,1],[w_-8,8,1],[w_-8,h_-8,1],[8,h_-8,1]],2,True),'#f6ecd0',5,'#4a3a2c'),1.),x,y,1)
    H=330; row1=[('shenc','沈长青','沈师姐的爹 · 管炼丹房',dict(eyes='half',mouth='flat',armR=-.5,eR=-1.1)),('luz','陆振南','管传功阁 · 夹着册子',dict(eyes='angry',mouth='frown',armR=-.9,eR=-.3)),('lum','陆鸣','陆家侄子 · 背上品飞剑',dict(eyes='half',mouth='flat')),('lu2','陆家另一个侄子','腿断了 · 拄拐',dict(eyes='half',mouth='frown',armR=-.2,handR=guai)),('jd','结丹师祖','主看台上',dict(eyes='half',mouth='flat',armR=-.3)),('old','白发老头','后山扫地 · 头顶没有框',dict(eyes='happy',mouth='smile',armR=-.4,handR=people.broom))]
    row2=[('zhao','赵师兄','教御器 · 红抹额',dict(eyes='open',mouth='talk',armR=-1.3,eR=-.2,fR='jue')),('qian','钱师兄','教画符 · 耳后符笔',dict(eyes='happy',mouth='smile',armR=-.8,eR=-.9)),('chen','陈师兄','教行气 · 花白胡子',dict(eyes='half',mouth='smile',armR=-.5,eR=-.9)),('sun','陈师兄的孙子','',dict(eyes='wide',mouth='o',armR=-1.4,eR=-.3)),('bg','闭关三年的师兄','刚出关',dict(eyes='half',mouth='o')),('xin','新入谷的弟子','六个一格，一个六十二',dict(eyes='open',mouth='smile'))]
    for row,y0 in ((row1,40),(row2,560)):
        for i,(w,n,s,o) in enumerate(row):
            x=190+i*308; fig(w,x,y0+410,H*(.66 if w=='sun' else 1),**o); txt(V,n,x,y0+448,36,1.,'#7a2c20'); s and txt(V,s,x,y0+486,26,1.,'#2a2420')
    cv2.imwrite('m8_card.jpg',V.out,[1,93]); print('m8_card.jpg')

# ================= 沈家正堂：吃早饭的地方 =================
# 我们的设计：筑基世家的正堂，管炼丹房的人家，墙上一排药柜、桌上一盆粥；后墙三扇隔扇门透晨光
SJX,SJZ=4.6,8.2
def sj_build():
    w=World(sun=(-.3,.8,-.4)); S=tian7(tian(hxthings())); H=4.0
    pw=plaster('sjpl',9.2,4.,'#d8c9a6'); ps=plaster('sjpl2',12.,4.,'#d8c9a6')
    shell(w,SJX,-4,SJZ,H,t_wood('sjfl',9.2,12.2,'#9a6e4c',True,planks=22),pw,ps)
    for x in (-2.4,0,2.4): w.quad([(x-1.05,2.85,SJZ-.03),(x+1.05,2.85,SJZ-.03),(x+1.05,0,SJZ-.03),(x-1.05,0,SJZ-.03)],t_lattice('sjlat',2.1,2.85),fl=38,L=(1.1,0),key=-.05)
    w.quad([(-1.2,3.75,SJZ-.06),(1.2,3.75,SJZ-.06),(1.2,3.05,SJZ-.06),(-1.2,3.05,SJZ-.06)],t_sign('丹霞居',2.4,.7,'#3f4b72','#f0d79a'),fl=2,key=-.07)
    yg=bake('yaogui',3.4*U,2.7*U,yaogui,1.2); sd=t_wood('tppost',.18,2.9,'#6d4632'); w.box(SJX-.5,SJX-.02,0,2.7,1.0,4.4,sd,yg,fl=2)
    red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False); ba=t_slabs('base',1.6,.2,.2,['#c4c0a8'],0)
    for x in (-3.4,3.4):
        for z in (1.2,6.6): w.cyl(x,z,.3,0,.18,ba,r1=.26,fl=2); w.cyl(x,z,.17,.16,H,red,fl=2)
    br=t_wood('beam2',4.6,.3,'#8d5a40',False); [w.box(a,a+SJX,H-.34,H,z-.14,z+.14,br,fl=2) for z in (1.2,6.6) for a in (-SJX,0)]
    table(w,0,4.6,2.6,1.15,.60,n='sjtab'); st=t_wood('ftst',.4,.42,'#9a6846'); [w.box(a-.2,a+.2,0,.42,b-.2,b+.2,st,fl=2) for a,b in ((-1.75,4.6),(1.75,4.6),(-.7,5.55),(.7,5.55))]
    lt=bake('sjlight',300,200,lambda g:[g.fill(np.array([[20+i*56,20],[64+i*56,20],[114+i*56,180],[70+i*56,180]]),'#fff3c4',.5,3) for i in range(4)],1.5)
    for x in (-2.4,0,2.4): w.quad([(x-1.,.012,SJZ-.2),(x+1.,.012,SJZ-.2),(x+1.4,.012,SJZ-2.6),(x-.6,.012,SJZ-2.6)],lt,fl=36,L=(1.,0),key=-.05,op=.45)
    return w,S
def sj_props(w,S,cam):
    hlthings(S); o=[]
    [put(w,S,'bowl',x,4.6+dz,cam,o,y=.6,fl=0,key=-.1) for x,dz in ((-.9,-.3),(-.3,-.32),(.35,-.3),(.95,-.28),(-.6,.3),(.6,.3))]
    put(w,S,'pot',0,4.75,cam,o,.8,y=.6,fl=0,key=-.12); put(w,S,'cai0',-.55,4.95,cam,o,y=.6,fl=0,key=-.12); put(w,S,'cai1',.55,4.95,cam,o,y=.6,fl=0,key=-.12)
    put(w,S,'hang',3.0,6.6,cam,o,y=2.95,fl=0); put(w,S,'lu',-3.7,7.2,cam,o,.45,fl=0); put(w,S,'vat',-3.9,2.0,cam,o,.7,fl=0)
    return o
SJL=dict(IN,amb=(1.0,1.0,1.0),lamps=[(0,2.2,7.0,.26,.32,.36,6.5),(0,2.2,2.0,.16,.19,.22,6.)])
# ================= 沈师姐要来的洞府：崖壁石门、院里一眼灵泉 =================
DQZ=9.0; LQ=(2.9,5.6,1.55) # 崖壁位置；灵泉中心和半径
def t_cliff(n='cliff3',w_=36,h_=12):
    W_,H_=int(w_*U*.5),int(h_*U*.5)
    def d(g):
        import nature
        for a_,s_ in [((W_*.18,H_*.02,H_*1.15,W_*.16),3),((W_*.5,0,H_*1.15,W_*.2),7),((W_*.82,H_*.05,H_*1.15,W_*.17),11),((W_*.34,H_*.12,H_*1.15,W_*.14),15),((W_*.66,H_*.1,H_*1.15,W_*.14),19)]:
            nature.mass(g,*a_,'#9fb5a2','#4f6a5e','#f1eedf',1.6,seed=s_,dens=1.,tree=1.,ochre='#c9b892')
    return bake(n,W_,H_,d,1.)
def t_cave(n='cavedoor'):
    W_,H_=2.6*U,3.2*U
    def d(g):
        g.fill(rect(W_,H_),'#00000000'); A=cr([[.1*W_,H_,1],[.1*W_,.45*H_],[.5*W_,.08*H_],[.9*W_,.45*H_],[.9*W_,H_,1]],8,True)
        g.shp(A,g.rg([(0,'#7a5a3a'),(.5,'#3a2c22'),(1,'#1c1714')],W_*.5,H_*.75,W_*.6),0); g.fill(El(W_*.5,H_*.78,W_*.22,H_*.12),'#ffd27a',.35,20)
        g.shp(cr([[.36*W_,.97*H_,1],[.64*W_,.97*H_,1],[.6*W_,.88*H_],[.4*W_,.88*H_]],3,True),'#cbb06c',2,'#3a2c1c')
        g.ln(A,14,'#8a8e7c',1,0,0,0); g.ln(A,4,'#5f6658',1,0,0,0)
        for k in range(9): t=k/8; x=W_*(.5+.42*math.cos(math.pi*(1-t))); y=H_*(.45-.37*math.sin(math.pi*t)); g.shp(El(x,y,26,18),'#b3ae95',2,'#5f6658')
    return bake(n,int(W_),int(H_),d,1.2)
def t_spring(n='spring'):
    R=300
    def d(g):
        g.fill(El(R,R,R,R),g.rg([(0,'#c8fff2'),(.55,'#6fd6c8'),(1,'#2f8f8a')],R,R*.9,R),1)
        for k in range(6): g.ln(El(R+20*k,R-10*k,R*(.25+.11*k),R*(.2+.1*k)),3,'#e8fffa',.5,0,0)
        [g.fill(El(R+q,R+v,10,6),'#ffffff',.6,2) for q,v in ((-90,-60),(60,-120),(120,50),(-40,100))]
    return bake(n,2*R,2*R,d,1.)
def df8_build():
    w=World(sun=(-.62,.66,-.42)); S=tian7(tian(hxthings())); turf(w,'#a3b07c')
    w.quad([(-11,0,DQZ),(11,0,DQZ),(11,0,-4),(-11,0,-4)],t_slabs('dqfl',22,13,.6,['#c9c2a6','#bdb698','#d2ccb2','#b7b49c'],.3,1.,(.6,1.)),fl=2)
    cf=t_cliff(); w.quad([(-6,12,DQZ+.02),(6,12,DQZ+.02),(6,0,DQZ+.02),(-6,0,DQZ+.02)],cf,(1/3,0,2/3,1),fl=2); w.quad([(-15,12,1.5),(-6,12,DQZ+.02),(-6,0,DQZ+.02),(-15,0,1.5)],cf,(0,0,1/3,1),fl=2); w.quad([(6,12,DQZ+.02),(16,12,2.0),(16,0,2.0),(6,0,DQZ+.02)],cf,(2/3,0,1,1),fl=2)
    w.quad([(-1.3,3.2,DQZ-.04),(1.3,3.2,DQZ-.04),(1.3,0,DQZ-.04),(-1.3,0,DQZ-.04)],t_cave(),fl=34,L=(1.0,0),key=-.05)
    w.quad([(-.9,3.95,DQZ-.06),(.9,3.95,DQZ-.06),(.9,3.35,DQZ-.06),(-.9,3.35,DQZ-.06)],t_sign('流云洞',1.8,.6,'#3a4a48','#e9e0c0'),fl=2,key=-.07)
    x,z,r_=LQ; w.cyl(x,z,r_+.28,0,.22,t_slabs('lqrim',2.,.3,.3,['#b5b29c','#a5a38e'],.2),r1=r_+.32,fl=2)
    w.grid(lambda a,b:(x+(r_+.28)*b*math.sin(a*6.283),.221,z+(r_+.28)*b*math.cos(a*6.283)),28,1,t_slabs('lqtop',2.6,2.6,.5,['#c4c0a8','#b5b29c'],.2),fl=2)
    w.grid(lambda a,b:(x+r_*b*math.sin(a*6.283),.23,z+r_*b*math.cos(a*6.283)),28,1,t_spring(),fl=36,uv=lambda a,b:(.5+.5*b*math.sin(a*6.283),.5+.5*b*math.cos(a*6.283)))
    steps(w,-1.4,1.4,DQZ-.02,1,t_slabs('dqst',2.8,.34,.34,['#c4c0a8'],.1))
    return w,S
def df8_props(w,S,cam):
    o=[]; q=np.random.RandomState(12); x,z,r_=LQ
    for k,X,Z,s_ in (('pine',-7.2,5.2,1.),('maple',8.2,4.6,.95),('pine',-4.2,10.4,.8),('pine',3.6,10.6,.75),('pine',9.5,9.8,.9)): tree(w,k,X,Z,cam,o,s_)
    [put(w,S,'vine',X,DQZ-.06,cam,o,1.4,y=Y,fl=0,key=-.03) for X,Y in ((-3.4,7.4),(3.8,6.2),(-.2,9.6))]
    for k,X,Z,s_ in (('rock',x+1.6,z+.8,.7),('rock2',x-1.7,z+.6,.6),('rock',-4.6,7.9,.8),('rock2',4.4,8.2,.7)): put(w,S,k,X,Z,cam,o,s_,y=-.05)
    for _ in range(140):
        X,Z=q.uniform(-10,10),q.uniform(-2,8.6)
        if math.hypot(X-x,Z-z)>r_+.6 and not(abs(X)<2 and Z>6): put(w,S,['tuft','tuft2','flower'][q.randint(3)],X,Z,cam,o,q.uniform(.5,1.),y=-.01,fl=0)
    [put(w,S,'steam',x+dx,z+dz,cam,o,1.6,y=.25,fl=32,op=.7) for dx,dz in ((-.5,0),(.6,.3))]; put(w,S,'lantern',-1.55,DQZ-.2,cam,o,y=2.4,fl=0,L=(1.05,0)); put(w,S,'lantern',1.55,DQZ-.2,cam,o,y=2.4,fl=0,L=(1.05,0))
    mountains(w,o); return o
# ================= 小比会场：八座擂台、主看台、山坡上的人 =================
# 我们的设计（小比规则、场地都是本系列改编）：谷中一块平坦大坪，八座石擂台分两排；北面高台是主看台；东边一面山坡，坡上石阶，看的人坐满坡
LH=.9
def t_crowd(n,w_,rows,seed=1,dens=.9):
    W_,H_=int(w_*U*.35),int(rows*1.1*U*.35)
    def d(g):
        q=np.random.RandomState(seed)
        for j in range(rows):
            y=H_*(j+.98)/rows; x=q.uniform(0,16)
            while x<W_:
                if q.rand()<dens:
                    c=['#b8994c','#b8994c','#c9a640','#b8994c','#8a7f6c','#6a4a35','#3f4b72','#dfe5ea'][q.randint(8)]; r=q.uniform(11,13); yy=y+q.uniform(-4,4)
                    g.shp(cr([[x-r*1.05,yy,1],[x-r*.85,yy-r*1.5],[x+r*.85,yy-r*1.5],[x+r*1.05,yy,1]],2,True),c,1.1,'#33282b')
                    g.shp(El(x,yy-r*2.35,r*1.1,r*1.1),'#fbf6e6',1.1,'#33282b'); g.fill(El(x,yy-r*3.25,r*.5,r*.42),'#2b2f33'); g.fill(cr([[x-r*1.05,yy-r*2.6],[x,yy-r*3.5],[x+r*1.05,yy-r*2.6],[x+r*.9,yy-r*3.1],[x-r*.9,yy-r*3.1]],2,True),'#2b2f33')
                    g.fill(El(x-r*.35,yy-r*2.3,r*.12,r*.2),'#2b2f33'); g.fill(El(x+r*.35,yy-r*2.3,r*.12,r*.2),'#2b2f33')
                x+=q.uniform(22,30)
    return bake(n,W_,H_,d,1.)
def qi(g): g.ln(np.array([[14.,2],[14,420]]),8,'#6b4a2e',1,0,0); g.ln(np.array([[14.,20],[110,20]]),5,'#6b4a2e',1,0,0); g.shp(cr('26,24! 106,24! 103,90 108,160 104,206! 66,190! 28,206! 31,120',3,True),g.lg([(0,'#e0b84a'),(1,'#c9973a')],26,0,108,0),2,'#5a3a18',lambda:g.ln(cr([[34,30],[36,110],[33,196]],3),1.6,'#fff1c4',.8)); g.add('<text x="67" y="100" font-family="Noto Serif CJK SC" font-weight="900" font-size="46" text-anchor="middle" fill="#7a2c20">黄</text><text x="67" y="152" font-family="Noto Serif CJK SC" font-weight="900" font-size="46" text-anchor="middle" fill="#7a2c20">枫</text>')
def t_bagua(n='bagua'):
    R=400
    def d(g):
        g.fill(El(R,R,R,R),'#cfc8ac'); paving(g,0,2*R,0,2*R,90,90,170,['#d6cfb2','#c7c0a2','#ddd6bc','#c0ba9e'],.15,1.2); g.clip(El(R,R,R,R))
        g.end(); g.ln(El(R,R,R*.96,R*.96,60),10,'#8a7a52',.9,0,0); g.ln(El(R,R,R*.62,R*.62,60),5,'#b0893a',.9,0,0); g.ln(El(R,R,R*.32,R*.32,60),4,'#b0893a',.9,0,0)
        for k in range(8):
            a_=k*math.pi/4+math.pi/8; c,s_=math.cos(a_),math.sin(a_)
            for j,yao in enumerate([(k>>i)&1 for i in range(3)]):
                rr=R*(.70+.07*j); L=R*.16; P=np.array([[R+rr*c-L*s_,R+rr*s_+L*c],[R+rr*c+L*s_,R+rr*s_-L*c]])
                if yao: g.ln(P,9,'#9a6a2c',.95,0,0)
                else: m=(P[0]+P[1])/2; g.ln(np.array([P[0],m+(P[0]-m)*.25]),9,'#9a6a2c',.95,0,0); g.ln(np.array([m+(P[1]-m)*.25,P[1]]),9,'#9a6a2c',.95,0,0)
        g.ln(np.array([[R,R*.68],[R,R*1.32]]),3,'#b0893a',.7,0,0)
    return bake(n,2*R,2*R,d,1.)
def t_guangmu(n='guangmu'):
    def d(g):
        g.fill(rect(400,300),g.lg([(0,'#fff6c8',0.),(.6,'#ffe9a0',.08),(1,'#ffe08a',.30)],0,0,0,300))
        for k in range(14): x=k*30+8; g.ln(np.array([[x,300.],[x+6,0]]),1.2,'#fffbe6',.22,.2,.2)
        g.ln(np.array([[0.,296],[400,296]]),5,'#fff2b0',.6,0,0)
    return bake(n,400,300,d,1.)
LR=3.6 # 八角擂台外接半径
def leitai(w,x,z,num,S):
    st=t_slabs('ltside',8,.9,.3,['#b5b29c','#a9a690','#c3b998'],.2)
    w.cyl(x,z,LR+.35,0,.25,st,n=8,fl=2); w.cyl(x,z,LR,.25,LH,st,n=8,fl=2)
    w.grid(lambda a,b:(x+LR*b*math.sin(a*6.283+math.pi/8)*1.0,LH+.002,z+LR*b*math.cos(a*6.283+math.pi/8)),8,1,t_bagua(),fl=2,uv=lambda a,b:(.5+.5*b*math.sin(a*6.283+math.pi/8),.5-.5*b*math.cos(a*6.283+math.pi/8)))
    steps(w,x-.9,x+.9,z-LR*.92,4,t_slabs('ltst',1.8,.34,.34,['#c4c0a8'],.1),rise=.17)
    w.quad([(x-.6,1.,z-LR*.93-.04),(x+.6,1.,z-LR*.93-.04),(x+.6,.35,z-LR*.93-.04),(x-.6,.35,z-LR*.93-.04)],t_sign(num,1.2,.65,'#7a2c20','#f3e2b0'),fl=2,key=-.06)
LEI=[(0,6,'八'),(-13,9,'七'),(13,9,'六'),(-19,24,'五'),(-6.5,26,'四'),(6.5,26,'三'),(19,24,'二'),(0,40,'一')]
def bs_build():
    w=World(sun=(-.58,.70,-.42)); S=tian7(tian(hxthings()))
    ft=t_slabs('bsfl2',13,13,1.1,['#c4c6b2','#b7bba6','#cfd0bc','#adb39f'],.55,.6,(1.,1.8))
    for x in (-26,-13,0,13,26):
        for z in (-19,-6,7,20,33): w.quad([(x,0,z+13),(x+13,0,z+13),(x+13,0,z),(x,0,z)],ft,fl=2)
    # 坪边石栏，栏外是悬崖和云海
    ra=t_slabs('bsrail',4,1.,.3,['#c9c6b0','#b5b29c'],.1)
    for z in np.arange(-19,46,4.): w.box(-26.2,-25.9,0,1.,z,z+3.8,ra,fl=2)
    for x in np.arange(-26,26,4.): w.box(x,x+3.8,0,1.,45.9,46.2,ra,fl=2)
    sea=soft('yunhai','#fbf8ec',3,1024,512); w.quad([(-160,-7,170),(160,-7,170),(160,-7,-40),(-160,-7,-40)],sea,fl=32); w.quad([(-160,-12,170),(160,-12,170),(160,-12,-40),(-160,-12,-40)],t_slabs('seab',8,8,2,['#e9efe6','#dfe8e2'],0),fl=32)
    w.quad([(-26,0,46),(26,0,46),(26,-30,46),(-26,-30,46)],t_slabs('bscl',26,15,.8,['#9fa08c','#a9a690','#8f9686'],.4,.5),fl=2); w.quad([(-26,0,-19),(-26,0,46),(-26,-30,46),(-26,-30,-19)],t_slabs('bscl',26,15,.8,['#9fa08c','#a9a690','#8f9686'],.4,.5),fl=2)
    for x,z,n in LEI: leitai(w,x,z,n,S); w.cyl(x,z,LR+.1,LH,LH+3.4,t_guangmu(),n=24,fl=36)
    # 主看台：坪后一座孤峰上的殿，石阶从坪上爬上去
    w.box(-8,8,0,6.,48,56,t_slabs('ktside',16,6,.5,['#b5b29c','#a9a690','#9a9f8c'],.4),top=t_slabs('kttop',16,8,.8,['#cfc8ac','#c2bb9e'],.1))
    for k in range(18): y=k*.33; zz=46.4+k*.0; w.box(-2.2,2.2,0,y+.33,40.6+k*.42,41.0+k*.42+8,t_slabs('ktst',4.4,.34,.34,['#c4c0a8'],.1),fl=2) if False else None
    steps(w,-2.2,2.2,48,18,t_slabs('ktst',4.4,.34,.34,['#c4c0a8'],.1),rise=.333)
    red=t_wood('pillar',1.4,3.4,'#9a5540',edge=False)
    for x in (-6.5,-2.2,2.2,6.5): w.cyl(x,49.2,.2,6.,10.,red,fl=2)
    hiproof(w,0,52,7.8,3.4,4.6,10.,13.,S=S); w.quad([(-1.8,9.95,49.1),(1.8,9.95,49.1),(1.8,9.2,49.1),(-1.8,9.2,49.1)],t_sign('演武坪',3.6,.75),fl=2,key=-.06)
    # 东边：顺着山势凿出来的一层层石阶看台
    for i in range(9):
        y=i*.9; x0=26+i*1.6
        w.box(x0-1.6,x0,0,y+.9,-4,44,t_slabs('kt%d'%(i%2),1.6,.9,.3,['#c4c0a8','#b5b29c'],.15),top=t_slabs('kttp',1.6,48,.8,['#cfc8ac','#c2bb9e'],.1),fl=2)
        if NOC[0]: continue
        for za,zb in (((-4,18.8),(21.2,44)) if i==4 else ((-4,44),)): w.quad([(x0-1.3,y+.9+1.55,za),(x0-1.3,y+.9+1.55,zb),(x0-1.3,y+.88,zb),(x0-1.3,y+.88,za)],t_crowd('crowd%d_%d'%(i%3,zb-za),zb-za,1,seed=i%3+1),fl=2,key=-.03)
    w.box(39,60,0,9.,-4,44,t_slabs('ktbk',21,9,.5,['#9fa08c','#a9a690'],.4),fl=2)
    # 候场棚
    pt=t_wood('tppost',.18,2.9,'#6d4632'); [w.box(x-.07,x+.07,0,2.4,z-.07,z+.07,pt) for x in (7.4,11.4) for z in (1.4,4.2)]
    w.quad([(7.1,2.75,4.6),(11.7,2.75,4.6),(11.7,2.25,1.0),(7.1,2.25,1.0)],bake('peng',400,300,lambda g:(g.fill(rect(400,300),'#e9dcb4'),[g.ln(np.array([[x,0.],[x,300]]),3,'#c9b27c',.8,0,0) for x in range(20,400,40)]),1.),fl=2)
    return w,S
def bs_props(w,S,cam):
    o=[]; q=np.random.RandomState(21); S['qi']=(bake('qi8',120,424,qi,1.6),.98,3.45)
    import nature
    S['yun']=(bake('yun8',900,260,lambda g:[nature.cloud(g,x,y,ww,n) for x,y,ww,n in ((250,200,420,6),(620,170,460,7))],1.),14.,4.)
    S['he']=(bake('he8',220,160,lambda g:nature.crane(g,110,110,150),1.),1.6,1.15)
    for x,z,_ in LEI[1:]:
        for k in (0,4): a_=k*math.pi/4+math.pi/8+math.pi*.75; put(w,S,'qi',x+LR*math.sin(a_),z-LR*math.cos(a_)*.0-LR*.6,cam,o,1.,y=LH)
    for X,Z,s_ in ((-22,20,1.1),(-23,36,1.),(22,42,1.),(24,-2,.9),(-12,44,1.1),(12,44,1.)): tree(w,'maple',X,Z,cam,o,s_)
    for X,Z,s_ in ((-24,8,1.1),(10,46,1.)): tree(w,'pine',X,Z,cam,o,s_)
    for X,Y,Z in ((-34,-3,6),(-36,-2.5,26),(-31,-4,44),(-12,-4,58),(14,-4,60),(-50,-3,-4),(-56,-2,30),(0,-5,86),(-40,-1.5,14)): put(w,S,'yun',X,Z,cam,o,1.8,y=Y,fl=32)
    for X,Y,Z in ((-14,16,30),(-9,18,34),(8,20,60)): put(w,S,'he',X,Z,cam,o,1.,y=Y,fl=32)
    G=[(t_crowd('grp%d'%k,3,2,seed=30+k),3.,2.2) for k in range(4)]
    for x,z,n in LEI[1:]:
        for t_ in np.linspace(0,1,10 if n!='一' else 14)[:-1]:
            a_=t_*6.283; R=LR+1.6; X=x+R*1.25*math.sin(a_); Z=z-R*1.25*math.cos(a_)
            if abs(X)<2.6 and Z<10: continue
            g_=G[q.randint(4)]
            if NOC[0]: continue
            w.bill(g_[0],X,Z,g_[1],g_[2],cam,out=o)
    mountains(w,o); return o
SETS8=dict(SETS,**SETS7); NOC=[0]
SETS8.update(SJ=(sj_build,sj_props),DQ=(df8_build,df8_props),BS=(bs_build,bs_props))
def br_build(): NOC[0]=1; r=bs_build(); return r
def br_props(w,S,cam): NOC[0]=1; r=bs_props(w,S,cam); NOC[0]=0; return r
SETS8['BR']=(br_build,br_props)
def still8(fn,k,li,cam,foc,name,t=1.2):
    w,S=SETS8[k][0](); prep(S); tian7(S); w.flat=False; V=View(); V.clean=True; st=pack(w.T+SETS8[k][1](w,S,cam)); c=run(fn,mker(w,S,lambda q:cam,0.,4.),0.,t,S,w,cam); V.draw(w,st,c.out,cam,li,foc=foc); [f(V,*a) for f,a in c.fx]; cv2.imwrite(name,V.out,[1,93]); print(name,flush=True)
def s_sj(c): # 沈家早饭：沈长青坐主位，陆振南放下粥勺，断腿的侄子拄拐坐在一边，沈师姐站着，你刚进门
    c.M('shenc',-1.75,4.6,chair=True,eyes='half',mouth='flat',armR=-.9,eR=-.8); c.M('luz',1.75,4.6,chair=True,flip=True,eyes='angry',mouth='talk',armR=-1.0,eR=-.6)
    c.M('lu2',.7,5.55,chair=True,flip=True,eyes='half',mouth='frown',handR=guai,armR=-.3); c.M('shen',-2.9,3.3,eyes='half',mouth='flat',armR=-.3,armL=.1,look=(3,0)); c.M('you',2.5,2.6,flip=True,eyes='open',mouth='flat',armR=-.2)
def s_df8(c): # 洞府：沈师姐领你看灵泉
    c.M('shen',.9,4.2,eyes='happy',mouth='smile',armR=-1.3,eR=-.2,look=(2,0)); c.M('you',-.4,3.8,eyes='open',mouth='o',look=(4,-2))
def s_bs(c): # 第八台：你站在台上；台下零零落落的人
    c.M('you',0,6.,y=LH,flip=True,eyes='open',mouth='flat'); q=np.random.RandomState(3)
    for i in range(16):
        x=q.uniform(-5,5); z=q.uniform(-1.6,1.6)
        if abs(x)<1.2: continue
        c.M(['dizi','xin','dizi','zhao'][i%4] if i!=7 else 'wan',x,z,flip=x>0,eyes='open',mouth='flat',look=(0,-3))
    c.M('lum',4.6,3.4,eyes='half',mouth='flat',flip=True)
if __name__=='__main__':
    a=sys.argv[1:] or ['card']
    if 'card' in a: cardpic8()
    if 'sj' in a: still8(s_sj,'SJ',SJL,look_at(0,1.7,-1.6,0,1.15,5.,1250),6.0,'m8_sj.jpg')
    if 'df' in a: still8(s_df8,'DQ',AFT,look_at(-3.6,2.2,-4.4,1.0,2.6,7,1000),7.,'m8_dq.jpg')
    if 'bs' in a: still8(s_bs,'BS',AFT,look_at(-3,2.4,-7.5,2,2.6,14,1050),9.,'m8_bs.jpg')
    if 'bsw' in a: still8(s_bs,'BS',AFT,look_at(-30,12,-16,-2,1,22,900),30.,'m8_bsw.jpg')
