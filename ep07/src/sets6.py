# -*- coding: utf-8 -*-
"""第6集新场景：DF 炼丹房，YT 药田小圃，YM 杂役院门口，ZS 执事的屋子，FT 饭堂，SJ 山路和五座山头。都是我们的设计"""
from sets3 import *
C=people.CAST; K=people.LOOK
C['zhong']=dict(cloth='#b8994c',light='#d2b56c',belt='#7a5a34',hair='#2b2f33',tie='#7a5a34') # 种药的师兄：草帽、白毛巾、裤腿泥点
def zfront(P,O,ink,G,E): P('M-24 -93Q0 -78 26 -93L23 -84Q0 -70 -22 -84Z','#f2ecdc',ink,1.8); P('M-18 -84L-21 -56L-11 -56L-10 -81Z','#f2ecdc',ink,1.6); P('M-20 -62h9',None,'#6f8fae',2)
def zhat(P,O,ink,G,E): P('M-62 -158Q-30 -168 -22 -184Q2 -204 26 -184Q36 -168 66 -158Q34 -144 2 -146Q-32 -144 -62 -158Z','#d9bf7c',ink,2.4); P('M-24 -178Q2 -168 28 -178',None,'#8a5a34',4); [P(f'M{x} {y}l{dx} 8',None,'#9c7f42',1.2) for x,y,dx in ((-46,-162,10),(-30,-164,6),(-8,-164,2),(14,-164,-2),(36,-164,-6),(50,-161,-10))]
K['zhong']=dict(front=zfront,over=zhat)
C['mai3']=dict(cloth='#b8994c',light='#d2b56c',belt='#8c4a5e',hair='#2b2f33',tie='#8c4a5e'); C['mai5']=dict(cloth='#b8994c',light='#d2b56c',belt='#355f5a',hair='#3a2c25',tie='#355f5a') # 要三株的、要五株的
def bang(P,O,ink,G,E): P('M-30 -136Q-40 -118 -34 -104',None,ink,5); P('M33 -136Q42 -120 37 -106',None,ink,5)
def beard(P,O,ink,G,E): P('M0 25Q14 36 30 25Q30 44 15 50Q1 44 0 25Z','#3a2c25',ink,1.6); P('M12 13Q4 13 -1 19M18 13Q25 13 30 19',None,'#3a2c25',2.4)
K['mai3']=dict(faceExtra=lambda P,O,ink,G,E:(O(-6,-30,4,4,'#d9788e',ink,1.2),O(36,-30,4,4,'#d9788e',ink,1.2))); K['mai5']=dict(faceExtra=beard)
C['fei']=dict(cloth='#b8994c',light='#d2b56c',belt='#9a3d2e',hair='#22272b',tie='#c4503a') # 御剑去找人的急性子师兄：红发带
K['fei']=dict(back=people.sword,faceExtra=lambda P,O,ink,G,E:(P('M-12 -15L4 -9',None,ink,4),P('M34 -15L19 -9',None,ink,4)))
C['zhishi6']=dict(C['zhishi']) # 杂役院执事：老衣服，加一撮胡子、腰上一串钥匙
def zhanz(P,O,ink,G,E): P('M10 13Q2 12 -5 19M20 13Q28 12 34 19',None,'#3a3530',2.8); P('M10 31Q15 34 21 31Q21 40 15 48Q10 40 10 31Z','#3a3530',ink,1.2)
def yaoshi(P,O,ink,G,E): O(14,-40,7,7,None,'#8a6a2c',2.2); [P(f'M{14+d} -34l{d*.7} 15l4 0m-4 -5l3 0',None,'#8a6a2c',2.4) for d in (-5,0,5)]
K['zhishi6']=dict(faceExtra=zhanz,front=yaoshi)
El=lambda x,y,a,b,n=30:np.array([[x+a*math.cos(t),y+b*math.sin(t)] for t in np.linspace(0,6.283,n)])
R4=lambda a,b,c,d:np.array([[a,b],[c,b],[c,d],[a,d]],float)
BR='#2f2019'
def plaster(n,w_,h_,c='#c8b898'): # 灰泥墙：淡淡的抹痕、墙裙、几道细裂
    def d(g):
        W_,H_=w_*U,h_*U; g.fill(rect(W_,H_),g.lg([(0,mix(c,'#fff4dc',.22)),(1,c)],0,0,0,H_)); q=np.random.RandomState(len(n))
        for _ in range(int(w_*h_*5)): x,y=q.uniform(0,W_),q.uniform(0,H_*.84); L_=q.uniform(40,150); g.ln(cr([[x,y],[x+L_*.5,y+q.normal(0,5)],[x+L_,y+q.normal(0,7)]],4),q.uniform(1,2.4),mix(c,['#8a7654','#fff6e0'][q.randint(2)],.4),.55,.3,.5)
        for _ in range(int(w_*.6)): x,y=q.uniform(0,W_),q.uniform(0,H_*.6); g.ln(cr([[x,y],[x+q.normal(0,16),y+22],[x+q.normal(0,24),y+56]],4),1.3,mix(c,'#4f4232',.6),.7,.2,.7)
        g.fill(R4(0,H_*.86,W_,H_),mix(c,'#6a5a44',.5)); g.ln(np.array([[0,H_*.86],[W_,H_*.86]]),2.2,'#5a4a38',.9,0,0)
    return bake(n,w_*U,h_*U,d,1.1)
# ---------- 小件 ----------
def qyc(g): # 青叶草：十年份，阔叶带青边，中间一根嫩芽
    for a,s,c in ((-1.25,66,'#3f8f78'),(1.25,66,'#3f8f78'),(-.85,84,'#4fa588'),(.85,84,'#4fa588'),(-.4,98,'#63b894'),(.42,96,'#63b894'),(0,104,'#7fcaa0')):
        x,y=60,128; d=np.array([math.sin(a),-math.cos(a)]); q=np.array([-d[1],d[0]]); P=lambda u,v:[x+d[0]*s*u+q[0]*v,y+d[1]*s*u+q[1]*v+ (abs(a)*s*.34)*u*u]; g.shp(cr([P(0,0)+[1],P(.3,s*.13),P(.65,s*.16),P(1,0)+[1],P(.65,-s*.16),P(.3,-s*.13)],4,True),c,1.8,'#1f4a44'); g.ln(cr([P(0,0),P(.5,0),P(.95,0)],4),1.5,'#d8f0c8',.9,.1,.4)
    g.ln(cr([[60,128],[60,74],[63,42]],4),3,'#b5d98a',1,0,.3); g.shp(El(64,36,6,9),'#f2e08a',1.4,'#6b5a24')
def zhixue(g): [(g.ln(cr([[40+q*4,88],[40+q*13,50],[40+q*19,18+abs(q)*8]],4),3,'#5f8a4a',1,0,.4),[g.shp(El(40+q*(8+k*5),70-k*17,6,3.6),'#86ad5e',1,'#36552f') for k in range(3)]) for q in (-1.4,-.7,0,.7,1.4)]; g.shp(R4(26,66,54,76),'#c9ad6e',1.5,BR)
def lu(g): # 丹炉：三足，盖上有孔，肚子开一道火口
    br=g.lg([(0,'#d3a862'),(.45,'#a8743c'),(1,'#5d3a22')],60,0,420,0)
    for x in (96,240,384): g.shp(cr([[x-26,470,1],[x-34,560],[x-20,626],[x-34,648,1],[x+34,648,1],[x+20,626],[x+34,560],[x+26,470,1]],4,True),br,4,BR)
    g.shp(cr([[40,250,1],[20,340],[60,470],[240,530],[420,470],[460,340],[440,250,1]],7,True),br,5,BR,lambda:[cloudscroll(g,x,430,60,'#6b4526',4,f) for x,f in ((110,1),(370,-1))])
    for s in (-1,1): x=240+s*226; g.shp(cr([[x,300,1],[x+s*40,262],[x+s*36,196],[x+s*2,206,1],[x+s*14,262],[x-s*10,286,1]],4,True),br,4,BR)
    g.shp(R4(26,232,454,262),'#c08d4c',4.5,BR); g.shp(cr([[60,232,1],[90,150],[240,96],[390,150],[420,232,1]],7,True),br,5,BR); [g.shp(El(x,y,15,11),'#ffb14a',3,BR) for x,y in ((130,184),(190,160),(240,186),(290,160),(350,184))]; g.shp(cr([[214,98],[222,64],[240,44],[258,64],[266,98]],4,True),br,4,BR); g.shp(El(240,36,15,15),'#d3a862',3.5,BR)
    g.fill(El(240,370,96,78),'#ff9a2e',.5,18); g.shp(cr([[164,420,1],[160,340],[200,298],[280,298],[320,340],[316,420,1]],6,True),'#3a1a12',5,BR); g.shp(cr([[176,416,1],[186,366],[206,384],[222,330],[244,366],[264,322],[278,376],[296,358],[304,416,1]],4,True),'#ff8a24',2,'#b83a16'); g.shp(cr([[200,416,1],[214,386],[232,396],[246,360],[262,396],[280,390],[284,416,1]],4,True),'#ffe07a',0)
def yaogui(g): # 药柜：一格格小抽屉
    W_,H_=3.4*U,2.7*U; g.fill(rect(W_,H_),'#8a5a3c'); n,m=9,7; L='参芝苓术归芎芍连柏芩附桂草姜枣麻杏蒲槐艾菊荷藕榆桑梅竹兰'
    for j in range(m):
        for i in range(n): a,b=14+i*(W_-28)/n,14+j*(H_-28)/m; c,d=(W_-28)/n-6,(H_-28)/m-6; o=r.rand()<.07; g.shp(R4(a,b,a+c,b+d),['#a9744c','#b5805a','#9c6a44'][r.randint(3)],1.8,BR); g.shp(R4(a+c*.28,b+5,a+c*.72,b+d*.5),'#f0e4c4',1.1,BR); g.add(f'<text x="{a+c*.5:.0f}" y="{b+d*.45:.0f}" font-family="Noto Serif CJK SC" font-weight="900" font-size="22" text-anchor="middle" fill="#3a2a20">{L[(i*3+j*5)%len(L)]}</text>'); g.shp(El(a+c*.5,b+d*.74,5.5,5.5,14),'#d8b56c',1.3,BR)
    g.ln(np.array([[4.,4],[W_-4,4],[W_-4,H_-4],[4,H_-4],[4,4]]),9,'#5d3a28',1,0,0,0)
def hangherb(g): # 梁上倒挂的药草
    g.ln(np.array([[0.,10],[300,10]]),5,'#8a6a44',1,0,0)
    for i,c in enumerate(('#7d9a5c','#a38a4a','#8fae6a','#9a7fae','#b59a4e')): x=32+i*59; g.ln(np.array([[x,10.],[x,38]]),2.4,'#6b4a2e',1,0,0); [g.ln(cr([[x,38],[x+q*9,72],[x+q*15,118+r.uniform(-12,14)]],4),4,mix(c,'#33402c',r.uniform(0,.3)),1,.1,.5) for q in (-1.4,-.8,-.3,.3,.8,1.4)]; g.shp(R4(x-9,40,x+9,50),'#c9ad6e',1.4,BR)
def cheng(g): # 小戥子和药包
    g.shp(R4(10,78,150,90),'#9a6846',2,BR); g.ln(np.array([[80.,78],[80,14]]),5,'#8a5a3c',1,0,0); g.ln(np.array([[26.,20],[136,12]]),4,'#d8b56c',1,0,0); [(g.ln(np.array([[x,y],[x-13,y+36]],float),1.5,BR,1,0,0),g.ln(np.array([[x,y],[x+13,y+36]],float),1.5,BR,1,0,0),g.shp(cr([[x-17,y+36,1],[x,y+48],[x+17,y+36,1]],4,True),'#d8b56c',1.7,BR)) for x,y in ((28,20),(134,12))]
def scare(g): # 稻草人
    g.ln(np.array([[100.,60],[100,330]]),9,'#8a6a44',1,0,0); g.ln(np.array([[16.,130],[184,124]]),8,'#8a6a44',1,0,0); g.shp(cr('40,112! 160,108! 150,170 158,236! 100,246 44,236! 52,170',3,True),'#7e93ad',2.6,BR,lambda:(g.fill(R4(60,190,92,220),'#a8604c'),g.ln(np.array([[60.,190],[92,220]]),2,'#e7c9a0'))); [g.ln(cr([[x,y],[x+s*18,y+6+k*5],[x+s*30,y-6+k*9]],3),3,'#d3b25e',1,0,.4) for x,y,s in ((40,122,-1),(160,118,1)) for k in range(4)]
    g.shp(El(100,78,34,32),'#e8cf8c',2.6,BR); [g.ln(np.array([[x-5,72.],[x+5,80]]),3,BR) or g.ln(np.array([[x+5,72.],[x-5,80]]),3,BR) for x in (88,112)]; g.ln(cr([[88,92],[100,97],[112,92]],3),2.4,BR); g.shp(cr('40,56! 76,44 100,10 124,44 160,56! 100,66',4,True),'#cdb173',2.6,BR)
def post3(g): # 岔路口的指路牌
    g.shp(R4(84,20,98,330),'#8a5a3c',2.4,BR)
    for y,s,t,a in ((40,1,'炼丹房',-4),(98,-1,'药田',5),(156,1,'杂役院',3)): g.add(f'<g transform="rotate({a} 91 {y+22})">'); P=[[70,y],[170,y],[194,y+22],[170,y+44],[70,y+44]] if s>0 else [[112,y],[14,y],[-8,y+22],[14,y+44],[112,y+44]]; g.shp(np.array(P,float),'#b5835a',2.4,BR); g.add(f'<text x="{122 if s>0 else 58}" y="{y+33}" font-family="Noto Serif CJK SC" font-weight="900" font-size="31" text-anchor="middle" fill="#2a1c14">{t}</text></g>')
def steam(g): [g.fill(cr([[x-12,190],[x-30,130],[x+6,80],[x-14,24],[x+22,20],[x+38,84],[x+14,130],[x+26,190]],5,True),'#fbf6e6',.34,11) for x in (60,130,200)]
def wok(g): g.shp(R4(6,90,314,230),'#a99a80',3,BR,lambda:[g.ln(np.array([[0.,y],[320,y]]),1.6,'#6f624e',.8,0,0) for y in (126,162,198)]); g.fill(El(160,178,34,30),'#ff9a2e',.6,9); g.shp(cr([[128,212,1],[126,170],[160,148],[194,170],[192,212,1]],4,True),'#3a1a12',3,BR); g.shp(cr([[144,210,1],[152,180],[160,192],[168,172],[178,210,1]],3,True),'#ff9a2e',0); g.shp(cr([[34,66,1],[60,104],[260,104],[286,66,1]],4,True),'#3a3d3e',3.4,'#1c1e1f'); g.shp(El(160,66,126,20),'#54595a',3,'#1c1e1f'); g.shp(El(160,66,108,14),'#e9d9a8',1.6,'#8a6a34')
def cai0(g): [g.shp(El(x,y,17,14),'#f7ecd2',2,BR) or g.ln(cr([[x-6,y-8],[x,y-11],[x+6,y-8]],3),1.5,'#b59a6a') for x,y in ((40,52),(78,52),(60,34),(60,54))]; g.shp(cr([[10,58,1],[34,80],[86,80],[110,58,1]],4,True),'#8fb3b0',2.2,BR) # 一盘馒头
def cai1(g): [g.ln(cr([[x,60],[x+q,44],[x+q*2,34+abs(q)]],3),6,c,1,.1,.3) for x,q,c in ((34,-6,'#5f9a4a'),(46,-2,'#8fbc5a'),(58,3,'#4f8a42'),(70,4,'#8fbc5a'),(82,7,'#5f9a4a'),(52,5,'#c4503a'),(76,-4,'#c4503a'))]; g.shp(cr([[10,58,1],[34,80],[86,80],[110,58,1]],4,True),'#efe6d2',2.2,BR) # 一盘青菜
def tian(S):
    for n,w_,h_,d,sc,a,b in (('qyc',120,132,qyc,3.4,.52,.572),('zhx',80,94,zhixue,2.4,.34,.40),('lu',480,656,lu,1.7,1.9,2.6),('hang',300,140,hangherb,2,1.8,.84),('cheng',160,96,cheng,2.6,.55,.33),('scare',200,336,scare,1.8,1.1,1.85),('post3',204,334,post3,2,1.15,1.88),('steam',260,200,steam,1,1.5,1.15),('wok',320,232,wok,1.7,1.7,1.23),('cai0',120,90,cai0,2.6,.42,.315),('cai1',120,90,cai1,2.6,.42,.315)): S[n]=(bake(n,w_,h_,d,sc),a,b)
    return S
def shell(w,X,z0,z1,H,fl_,wl,ws,raft=1): # 一间屋：地、后墙、两侧墙、顶
    w.quad([(-X,0,z1),(X,0,z1),(X,0,z0),(-X,0,z0)],fl_,fl=2); wl and w.quad([(-X,H,z1),(X,H,z1),(X,0,z1),(-X,0,z1)],wl,fl=2); frame_wall(w,-X,z0,z1,H,ws); frame_wall(w,X,z0,z1,H,ws); w.quad([(-X,H,z0),(X,H,z0),(X,H,z1),(-X,H,z1)],t_raft(8.,44),fl=2,L=(.5,0))
# ================= 炼丹房 =================
LUX,LUZ=-2.3,5.9
def df_build():
    w=World(sun=(-.3,.8,-.4)); S=tian(hxthings()); H=3.9; ws=t_slabs('dfwall',8,3.9,.46,['#a08f7a','#b09f86','#94836f','#8a7d6c'],.02,1.,(.5,1.)); shell(w,4.4,-4,7.6,H,t_slabs('dffl',9,11.6,.8,['#9f917c','#b3a48c','#8f8270'],0,1.,(.7,1.2)),ws,ws)
    def huo(g): # 地火沟
        g.fill(R4(0,10,600,70),'#ff8a24',.5,9); g.shp(cr([[0,26],[120,20],[260,30],[420,20],[600,28],[600,56],[430,50],[260,60],[120,52],[0,58]],5,True),'#3a1a12',3,BR); g.ln(cr([[0,42],[140,36],[280,46],[430,35],[600,43]],6),15,'#ff9a2e',1,0,0,.4); g.ln(cr([[0,42],[140,36],[280,46],[430,35],[600,43]],6),5,'#ffe07a',1,0,0,.4)
    h=bake('dihuo',600,80,huo,1.3); w.quad([(-4.4,.012,LUZ+.32),(LUX-.5,.012,LUZ+.32),(LUX-.5,.012,LUZ-.12),(-4.4,.012,LUZ-.12)],h,fl=36,L=(1.05,0),key=-.05)
    w.cyl(LUX,LUZ,1.35,0,.16,t_slabs('base',1.6,.2,.2,['#c4c0a8'],0),fl=2); w.grid(lambda a,b:(LUX+1.35*b*math.sin(a*6.283),.161,LUZ+1.35*b*math.cos(a*6.283)),24,1,t_slabs('lutop',2.7,2.7,.5,['#8f8270','#a3957e'],0),fl=2)
    yg=bake('yaogui',3.4*U,2.7*U,yaogui,1.2); sd=t_wood('tppost',.18,2.9,'#6d4632'); w.box(.55,3.95,0,2.7,7.05,7.55,yg,sd,fl=2); table(w,1.75,4.6,2.7,.85,.60,n='dftab')
    w.quad([(-.95,3.,7.56),(.25,3.,7.56),(.25,1.6,7.56),(-.95,1.6,7.56)],t_lattice(),(0,.02,.5,.62),fl=38,L=(1.02,0),key=-.05); br=t_wood('beam2',4.6,.3,'#8d5a40',False); [w.box(a,a+4.4,H-.34,H,z-.14,z+.14,br,fl=2) for z in (1.6,5.2) for a in (-4.4,0)]; return w,S
def df_props(w,S,cam):
    hlthings(S); o=[]; put(w,S,'lu',LUX,LUZ,cam,o,y=.16,fl=0,L=(1.1,0)); put(w,S,'hang',1.5,5.15,cam,o,y=2.75,fl=0); put(w,S,'hang',3.25,5.15,cam,o,y=2.75,fl=0); put(w,S,'cheng',2.55,4.55,cam,o,y=.6,fl=0,key=-.1); [put(w,S,'ping',x,4.75,cam,o,y=.6,fl=0,key=-.08) for x in (.75,.98,1.2)]; put(w,S,'basket',3.7,5.4,cam,o); return o
DFL=dict(IN,amb=(.74,.76,.82),lamps=[(LUX+.1,1.3,LUZ-1.1,.16,.44,.85,4.6),(-.4,2.3,6.8,.22,.26,.28,4.)])
# ================= 药田小圃 =================
def plotpos(i): return -2.+i%5*.86,7.0+(i//5)*.95 # 十株的位置，两排
def yt_build():
    w=World(sun=(-.66,.62,-.42)); S=tian(hxthings()); turf(w,'#9aad72')
    def path(g):
        X=lambda x:(x+13)*U*.75; Z=lambda z:(17-z)*U*.75
        for z in np.arange(-3.6,5.6,.7):
            x=-1.3+.5*math.sin(z*.5)
            while x<1.2+.5*math.sin(z*.5): wd=r.uniform(.55,.95); slab(g,[[X(x),Z(z+.64)],[X(x+wd-.05),Z(z+.66)],[X(x+wd-.05),Z(z+.02)],[X(x),Z(z+.02)]],STC[r.randint(len(STC))],1.3,mossy=.5); x+=wd
    w.quad([(-13,0,17),(13,0,17),(13,0,-4),(-13,0,-4)],t_grass('ytgr',26*.75,21*.75,1.2,path,('#a5b87c',['#88a06a','#bdbd88','#7a9860','#b0b276'])),fl=2)
    def soil(rows,seed):
        def d(g):
            q=np.random.RandomState(seed); g.shp(R4(4,4,996,516),'#7a5a40',4,'#4a3424'); H_=512/rows
            for j in range(rows):
                y=4+j*H_; g.shp(cr([[14,y+H_*.22],[300,y+H_*.12],[700,y+H_*.14],[986,y+H_*.2],[988,y+H_*.78],[640,y+H_*.88],[300,y+H_*.86],[12,y+H_*.8]],5,True),'#946e4c',2.4,'#4a3424'); [g.fill(El(q.uniform(30,970),y+q.uniform(.2,.8)*H_,q.uniform(4,14),q.uniform(2,6),10),['#b08a62','#6a4c34','#a57d56'][q.randint(3)],.8) for _ in range(70)]; g.ln(cr([[20,y+H_*.3],[400,y+H_*.24],[980,y+H_*.3]],5),3,'#b8936a',.7,.1,.1)
        return d
    for x0,x1,z0,z1,n,rw in ((-2.6,2.0,6.45,8.45,'soilA',2),(-8.6,-3.6,6.6,9.8,'soilB',4),(-8.6,-3.6,11,14,'soilB',4),(3.4,8.8,5.0,7.8,'soilC',3),(-2.6,2.2,10.6,13.4,'soilC',3)): w.quad([(x0,.02,z1),(x1,.02,z1),(x1,.02,z0),(x0,.02,z0)],bake(n,1000,520,soil(rw,len(n)+rw),1.2),fl=2,key=-.04)
    p=t_wood('sdpost',.12,1.,'#8a6444'); b=t_wood('sdrail',3.,.1,'#9a7350',False)
    for s,xs in ((0,np.arange(-3.1,2.7,1.4)),): 
        for x in xs: w.box(x-.05,x+.05,0,.62,10.1,10.2,p); 
        for x in xs[:-1]: [w.quad([(x,h,10.1),(x+1.4,h,10.1),(x+1.4,h-.09,10.1),(x,h-.09,10.1)],b) for h in (.55,.32)]
    w.box(2.75,4.35,0,.46,5.6-1.9,6.3-1.9,t_slabs('ytst',1.7,.46,.46,['#b5b29c'],.2,wm=(1.6,1.8)),t_slabs('ytst2',.7,.46,.46,['#a5a38e'],.2),t_slabs('ytst3',1.7,.7,.7,['#c9c6b0'],.05,wm=(1.6,1.8))); hut(w,4.3,8.1,10.6,3.6,0,2.2,4.0); return w,S
def yt_props(w,S,cam):
    herbs(S); o=[]; q=np.random.RandomState(6); put(w,S,'scare',-6.1,10.3,cam,o); put(w,S,'basket',2.55,6.3,cam,o); put(w,S,'vat',3.9,9.9,cam,o,.8)
    for k,x,z,s in (('pine',-11.5,12,1.),('maple',-10,17,1.),('pine',10.5,12,1.1),('maple',3.2,17.5,1.),('pine',-3.4,20,1.1),('pine',13,20,1.1),('maple',9.4,21,1.1),('pine',-15,21,1.2)): tree(w,k,x,z,cam,o,s)
    ks=[k for k in S if k.startswith('h') and k not in('hleaf','hang')] or ['tuft']
    for x0,x1,z0,rw,dz in ((-8.3,-3.8,6.9,4,.82),(-8.3,-3.8,11.3,4,.75),(3.7,8.6,5.4,3,.92),(-2.4,2.,10.95,3,.98)):
        for j in range(rw):
            k=ks[(j+int(abs(x0)*3))%len(ks)]
            for x in np.arange(x0,x1,.52): put(w,S,k,x+q.uniform(-.05,.05),z0+j*dz,cam,o,q.uniform(.7,.95),fl=0)
    for _ in range(330):
        x,z=q.uniform(-11,11),q.uniform(-1,16)
        if not(-9<x<-3.3 and 6.2<z<14.3) and not(-3<x<2.5 and 6<z<14) and not(3.1<x<9 and 4.6<z<14.5) and not(abs(x)<1.9 and z<6): put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.6,1.1),y=-.01,fl=0)
    mountains(w,o); return o
# ================= 杂役院门口 =================
GX=1.2
def ym_build():
    w=World(sun=(-.60,.66,-.42)); S=tian(hxthings()); turf(w,'#a0ab78')
    def gr(g):
        W_,H_=24*U*.7,16*U*.7; g.fill(rect(W_,H_),'#c6b78f'); [g.fill(El(x,y,q,q*.5,16),c,.3,20) for x,y,q,c in zip(r.uniform(0,W_,70),r.uniform(0,H_,70),r.uniform(60,220,70),['#a9986c','#dccfa6','#b0a878','#a2a773']*18)]; X=lambda x:(x+12)*U*.7; Z=lambda z:(12-z)*U*.7
        for z in np.arange(3.2,8.2,.72):
            x=-12+r.uniform(-.4,0)
            while x<12: wd=r.uniform(.7,1.2); r.rand()<.86 and slab(g,[[X(x+.02),Z(z+.68)],[X(x+wd-.04),Z(z+.69)],[X(x+wd-.03),Z(z+.02)],[X(x+.02),Z(z+.03)]],STC[r.randint(len(STC))],1.3,mossy=.35); x+=wd
    w.quad([(-12,0,12),(12,0,12),(12,0,-4),(-12,0,-4)],bake('ymgr',24*U*.7,16*U*.7,gr,1.3),fl=2); wz=11.
    pl=plaster('ymplb',8.,2.4,'#c8b898')
    for a,b in ((-13,GX-1.5),(GX+1.5,13)):
        n=max(1,round((b-a)/4)); d=(b-a)/n
        for i in range(n): x=a+i*d; w.box(x,x+d,0,2.35,wz-.16,wz+.16,pl,top=t_tiles()); [w.quad([(x,2.72,wz),(x+d,2.72,wz),(x+d,2.3,wz+s*.46),(x,2.3,wz+s*.46)],t_tiles(),(0,0,d/4,.2)) for s in (-1,1)]; w.quad([(x,2.39,wz-.465),(x+d,2.39,wz-.465),(x+d,2.2,wz-.465),(x,2.2,wz-.465)],t_eave(),(0,0,d/4,1))
    pt=t_wood('tppost',.18,2.9,'#6d4632'); [w.box(GX+s*1.4-.13,GX+s*1.4+.13,0,3.0,wz-.3,wz-.04,pt) for s in (-1,1)]; w.box(GX-1.55,GX+1.55,2.72,3.0,wz-.3,wz-.06,t_wood('beam2',4.6,.3,'#8d5a40',False)); w.quad([(GX-.85,3.0,wz-.46),(GX+.85,3.0,wz-.46),(GX+.85,2.42,wz-.46),(GX-.85,2.42,wz-.46)],t_sign('杂役院',1.7,.58,'#5a3a28','#f3e2b0'),key=-.08)
    [w.quad([(GX-1.95,3.95,wz-.1),(GX+1.95,3.95,wz-.1),(GX+1.95,3.05,wz+s*1.0-.1),(GX-1.95,3.05,wz+s*1.0-.1)],t_tiles(),(0,0,1,.5)) for s in (-1,1)]; w.quad([(GX-1.95,3.14,wz-1.105),(GX+1.95,3.14,wz-1.105),(GX+1.95,2.94,wz-1.105),(GX-1.95,2.94,wz-1.105)],t_eave(),(0,0,1,1))
    dr=t_wood('ymdoor',1.2,2.6,'#8a5f44',planks=5); [w.quad([(GX+s*1.27,2.65,wz+.1),(GX+s*1.02,2.65,wz+1.2),(GX+s*1.02,0,wz+1.2),(GX+s*1.27,0,wz+.1)][::1 if s<0 else 1],dr) for s in (-1,1)]
    house(w,-3.6,4.6,16.,4.,S,t_shop('home',6.,3.3,'home'),2.9,4.6); house(w,-11.5,-5.,14.6,4.,S,t_shop('home',6.,3.3,'home'),2.7,4.3); house(w,6.,12.5,14.8,4.,S,t_shop('home',6.,3.3,'home'),2.7,4.3); table(w,-2.3,7.3,2.0,.85,.60,n='ymtab'); return w,S
def ym_props(w,S,cam):
    o=[]; q=np.random.RandomState(8); put(w,S,'vat',4.1,10.3,cam,o); put(w,S,'lantern',GX-1.75,10.6,cam,o,y=2.0,fl=0,L=(1.05,0)); put(w,S,'lantern',GX+1.75,10.6,cam,o,y=2.0,fl=0,L=(1.05,0)); put(w,S,'broomw',-4.7,10.6,cam,o) if 'broomw' in S else None
    for k,x,z,s in (('maple',-7.4,12.6,1.05),('pine',8.6,12.8,1.),('maple',5.4,20.5,1.1),('pine',-3.4,21.5,1.1),('pine',13,20,1.1),('pine',-13,18,1.1)): tree(w,k,x,z,cam,o,s)
    for x in np.arange(-11,11,.5):
        if abs(x-GX)>1.9: put(w,S,['tuft','tuft2','flower'][q.randint(3)],x,10.6+q.uniform(-.15,.1),cam,o,q.uniform(.6,1.1),fl=0)
    for _ in range(120):
        x,z=q.uniform(-11,11),q.choice([q.uniform(-1,2.8),q.uniform(8.6,10.4)]); abs(x-GX)>1.5 and put(w,S,['tuft','tuft','flower'][q.randint(3)],x,z,cam,o,q.uniform(.5,.9),y=-.01,fl=0)
    mountains(w,o); return o
# ================= 执事的屋子 =================
def zs_build():
    w=World(sun=(-.35,.85,-.4)); S=tian(hxthings()); X,H,Z=3.3,3.0,5.4; ps=plaster('zspl2b',9.,3.,'#bfae90'); shell(w,X,-4,Z,H,t_slabs('brick',7,9,.32,['#a3937a'],.05,1.,(.3,.6)),None,ps); pb=plaster('zspl1b',2.4,3.,'#bfae90')
    for a,b in ((-X,-.95),(.95,X)): w.quad([(a,H,Z),(b,H,Z),(b,0,Z),(a,0,Z)],pb,fl=2)
    w.quad([(-.95,H,Z),(.95,H,Z),(.95,2.5,Z),(-.95,2.5,Z)],pb,(0,0,.8,.17),fl=2)
    def out(g): g.fill(rect(900,520),g.lg([(0,'#bfe0e0'),(.55,'#f4eed0'),(1,'#e2d3a4')],0,0,0,520)); [g.shp(cr([[x-90,130],[x-70,60],[x,24],[x+74,58],[x+92,128],[x,150]],6,True),c,2.4,'#7a4a22') for x,c in ((250,'#e0a24a'),(640,'#8fb07a'))]; g.shp(R4(-10,190,910,332),'#b9a582',3,'#6f624e'); g.shp(R4(-10,140,910,192),'#5f8f8a',3,'#33484a'); [(g.ln(np.array([[x,142.],[x,190]]),4,'#33565a',.8,0,0),g.shp(El(x+11,192,10,8),'#7fa9a2',2,'#33484a')) for x in range(-10,900,24)]; g.fill(R4(0,330,900,520),'#d8c79a'); [g.fill(El(x,y,w_,8),'#b7a577',.6,2) for x,y,w_ in ((120,400,70),(420,440,110),(760,390,80))]
    w.quad([(-3.2,3.4,Z+3.4),(3.2,3.4,Z+3.4),(3.2,-.2,Z+3.4),(-3.2,-.2,Z+3.4)],bake('zsout',900,520,out,1.2),fl=34,L=(1.02,0)); w.quad([(-3.2,0,Z+3.4),(3.2,0,Z+3.4),(3.2,0,Z),(-3.2,0,Z)],t_slabs('zsout2',6.4,3.4,.6,['#d8c79a','#c9b78a'],0),fl=34,L=(.98,0))
    pt=t_wood('tppost',.18,2.9,'#6d4632'); [w.box(x-.09,x+.09,0,2.6,Z-.16,Z+.02,pt,fl=2) for x in (-1.02,1.02)]; w.box(-1.1,1.1,2.5,2.66,Z-.16,Z+.02,t_wood('tpbeam',3.5,.2,'#6d4632',False),fl=2)
    def jia(g): # 册子架
        W_,H_=1.7*U,2.1*U; g.fill(rect(W_,H_),'#4a3428')
        for j in range(5):
            y=H_*(.19+.195*j); x=12
            while x<W_-26:
                if r.rand()<.8: t=r.uniform(9,22); h=r.uniform(38,58); g.shp(R4(x,y-h,x+t,y),['#6f8f9a','#b08a54','#8c4a3c','#d8c7a0','#5f7a5c','#7a6a8c'][r.randint(6)],1.5,BR); g.fill(R4(x+3,y-h+7,x+t-3,y-h+17),'#f0e4c4')
                else: t=26; [g.shp(El(x+13,y-7-k*11,12,5),'#e6d6ae',1.3,BR) for k in range(3)]
                x+=t+2
            g.fill(R4(5,y,W_-5,y+9),'#a87a4e'); g.ln(np.array([[5.,y+9],[W_-5,y+9]]),1.8,BR,1,0,0)
        g.ln(np.array([[3.,3],[W_-3,3],[W_-3,H_-3],[3,H_-3],[3,3]]),8,'#7d5038',1,0,0,0)
    j=bake('zsjia',1.7*U,2.1*U,jia,1.4); w.box(1.35,3.05,0,2.1,Z-.42,Z-.04,j,pt,fl=2); w.box(-3.05,-1.35,0,2.1,Z-.42,Z-.04,j,pt,fl=2); table(w,-1.75,3.5,1.7,.8,.60,n='zstab'); return w,S
def zs_door(w,k,out): # 两扇门：k=0 敞开贴墙，1 关严
    Z=5.4; a=(1-k)*1.45; d=t_wood('zsdoor',.95,2.5,'#8a5f44',planks=4); c,s=math.cos(a)*.95,math.sin(a)*.95
    w.quad([(-.95,2.5,Z-.02),(-.95+c,2.5,Z-.02-s),(-.95+c,0,Z-.02-s),(-.95,0,Z-.02)],d,fl=2,out=out); w.quad([(.95-c,2.5,Z-.02-s),(.95,2.5,Z-.02),(.95,0,Z-.02),(.95-c,0,Z-.02-s)],d,fl=2,out=out)
def zs_props(w,S,cam): hlthings(S); o=[]; put(w,S,'ce',-2.1,3.4,cam,o,y=.6,fl=0,key=-.1); put(w,S,'bowl',-1.2,3.35,cam,o,y=.6,fl=0,key=-.1); put(w,S,'vat',2.6,3.9,cam,o,.6,fl=0); return o
ZSL=dict(IN,amb=(.84,.87,.88),lamps=[(0,1.6,4.8,.26,.32,.36,4.)]); ZSC=dict(IN,amb=(.62,.64,.70),lamps=[(-1.6,1.6,3.2,.20,.30,.40,4.5)])
# ================= 饭堂 =================
FTT=[(-2.6,7.4),(2.6,7.4),(0,4.6)] # 三张方桌
def ft_build():
    w=World(sun=(-.35,.85,-.4)); S=tian(hxthings()); X,H,Z=5.6,3.7,10.6; pw=plaster('ftplb',11.2,3.7,'#cbb894'); ps=plaster('ftpl2b',9.,3.7,'#cbb894'); shell(w,X,-4,Z,H,t_slabs('ftfl',11,14.6,.6,['#ab9a7e','#bcab8d','#9d8d73'],.02,1.,(.6,1.)),pw,ps)
    for x in (-3.4,3.4): w.quad([(x-1.1,2.7,Z-.03),(x+1.1,2.7,Z-.03),(x+1.1,1.3,Z-.03),(x-1.1,1.3,Z-.03)],t_lattice(),(0,.02,1,.62),fl=38,L=(1.08,0),key=-.05)
    w.quad([(-1.1,3.3,Z-.05),(1.1,3.3,Z-.05),(1.1,2.65,Z-.05),(-1.1,2.65,Z-.05)],t_sign('饭堂',2.2,.65,'#5a3a28','#f3e2b0'),fl=2,key=-.06); br=t_wood('beam2',4.6,.3,'#8d5a40',False); pt=t_wood('pillar',1.4,3.4,'#9a5540',edge=False)
    for z in (3.,8.2): [w.box(a,a+5.6,H-.32,H,z-.14,z+.14,br,fl=2) for a in (-5.6,0)]; [w.cyl(x,z,.17,0,H,pt,fl=2) for x in (-4.6,4.6)]
    for i,(x,z) in enumerate(FTT): table(w,x,z,1.9 if i<2 else 2.75,1.0,.60,n='fttab'); st=t_wood('ftst',.4,.42,'#9a6846'); [w.box(x+a-.2,x+a+.2,0,.42,z+b-.2,z+b+.2,st,fl=2) for a,b in (((-1.75,.15),(1.75,.15),(-1.25,.95),(-.42,1.02),(.42,1.02),(1.22,.95)) if i==2 else ((-1.55,.3),(1.55,.3),(-.6,.92),(.6,.92)))]
    return w,S
def ft_props(w,S,cam):
    o=[]; put(w,S,'wok',-1.0,10.0,cam,o,fl=0); put(w,S,'wok',1.0,10.0,cam,o,fl=0); put(w,S,'steam',-1.0,9.9,cam,o,y=1.0,fl=32,op=.8); put(w,S,'steam',1.0,9.9,cam,o,y=1.0,fl=32,op=.8); put(w,S,'vat',-4.9,9.6,cam,o,fl=0); [put(w,S,'lantern',x,8.0,cam,o,y=2.75,fl=0,L=(1.05,0)) for x in (-2.6,2.6)]
    for x,z in FTT: [put(w,S,'bowl',x+dx,z+dz,cam,o,y=.6,fl=0,key=-.1) for dx,dz in ((-.75,-.2),(.75,-.25),(-.62,.2),(.6,.22),(0,.3))]; [put(w,S,'cai'+str(k),x+dx,z-.1,cam,o,y=.6,fl=0,key=-.12) for x,z in FTT for k,dx in ((0,-.22),(1,.24))]
    return o
FTL=dict(IN,amb=(.98,1.0,1.02),lamps=[(0,1.8,8.8,.18,.28,.34,6.),(0,2.,3.6,.14,.19,.22,6.)])
# ================= 山路岔口，望出去五座山头 =================
PK=[(-14.5,11.6),(-7.6,14.2),(.2,11.2),(7.4,15.0),(14.6,12.2)] # 五座山头：横向位置、峰顶高
def sj_build():
    w=World(sun=(-.62,.64,-.44)); S=tian(hxthings()); turf(w,'#9fb07a')
    def path(g):
        X=lambda x:(x+12)*U*.8; Z=lambda z:(14-z)*U*.8
        def lane(f,z0,z1,wd_):
            for z in np.arange(z0,z1,.62):
                x=f(z)-wd_
                while x<f(z)+wd_*.9: wd=r.uniform(.5,.85); slab(g,[[X(x),Z(z+.58)],[X(x+wd-.05),Z(z+.6)],[X(x+wd-.04),Z(z+.02)],[X(x),Z(z+.02)]],STC[r.randint(len(STC))],1.3,mossy=.45); x+=wd
        lane(lambda z:.3*math.sin(z*.4),-3.6,6.2,1.2); lane(lambda z:-(z-5.8)*1.05,6.2,11.6,.9); lane(lambda z:(z-5.8)*1.1,6.2,11.6,.9)
    w.quad([(-12,0,14),(12,0,14),(12,0,-4),(-12,0,-4)],t_grass('sjgr',24*.8,18*.8,1.15,path,('#a7b57e',['#88a06c','#c0bf8c','#7d9a62','#b5b47a'])),fl=2); return w,S
def t_peaks():
    def d(g):
        W_,H_=44*60,19*60; X=lambda x:(x+22)*60; Y=lambda y:(19-y)*60
        for i in (0,2,4,1,3): x,h=PK[i]; mass(g,X(x),Y(h),H_+20,[190,215,205,230,200][i],['#5f9482','#6b9c84','#588c80','#679a88','#5d907c'][i],'#2c5752','#cfe0c4',1.8,seed=21+i*3,dens=1.1,tree=1.6,ochre='#c6b68c')
        def wu(x,y,k): # 山头上的屋子，各不一样
            rf=['#4f8f8c','#8c5a44','#5f7f9a','#4f8f8c','#9a7a3c'][k]; s=1.3; n=2 if k in(1,3) else 1
            for j in range(n): yy=y-j*44*s; ww=(48-j*12)*s; g.shp(R4(x-ww*.72,yy-34*s,x+ww*.72,yy),'#efe0bc',2,BR); [g.fill(R4(x+q*ww*.4-6,yy-24*s,x+q*ww*.4+6,yy-8*s),'#6d4232') for q in (-1,0,1)]; g.shp(cr([[x-ww*1.15,yy-28*s,1],[x-ww*.6,yy-44*s],[x-ww*.35,yy-62*s,1],[x+ww*.35,yy-62*s,1],[x+ww*.6,yy-44*s],[x+ww*1.15,yy-28*s,1],[x,yy-34*s]],3,True),rf,2.2,BR)
            if k==2: g.ln(np.array([[x+60,y],[x+60,y-120]]),4,BR,1,0,0); g.shp(cr([[x+60,y-120,1],[x+100,y-108],[x+62,y-92,1]],3,True),'#c4503a',2,BR)
        for k,(x,h) in enumerate(PK): wu(X(x),Y(h)+26,k)
        for y,n,s in ((760,5,1.5),(900,6,1.9),(1010,7,2.2)): [cloud(g,r.uniform(W_*.14,W_*.86),y+r.uniform(-30,30),r.uniform(380,620),6,'#9fc0ba',s) for _ in range(n)]
        [crane(g,x,y,1.5) for x,y in ((760,300),(860,250),(1900,220))]
    def fade(q): h_,w_=q.shape[:2]; x=np.arange(w_)/w_; m=np.clip(np.minimum(x,1-x)/.05,0,1)[None,:,None]; return np.dstack([q[...,:3],(q[...,3:]*m).astype(np.uint8)])
    return bake('peaks5',44*60,19*60,d,1.05,4,fade)
def sj_props(w,S,cam):
    o=[]; q=np.random.RandomState(3); w.quad([(-22,17.2,34),(22,17.2,34),(22,-1.8,34),(-22,-1.8,34)],t_peaks(),fl=4,L=(1,0),out=o); put(w,S,'post3',1.7,6.9,cam,o)
    for k,x,z,s in (('pine',-9.6,9.5,1.),('maple',9.4,10,1.),('pine',12,14.5,1.1),('maple',-13.,14.,1.05)): tree(w,k,x,z,cam,o,s)
    for k,x,z,s in (('rock',-3.6,4.6,1.),('rock2',3.6,5.2,.9),('rock',1.3,9.6,.9)): put(w,S,k,x,z,cam,o,s,y=-.05)
    for _ in range(380):
        x,z=q.uniform(-10,10),q.uniform(-2,13); f=min(abs(x-.3*math.sin(z*.4)) if z<6.6 else 9,abs(x+(z-5.8)*1.05) if z>6 else 9,abs(x-(z-5.8)*1.1) if z>6 else 9); f>1.35 and put(w,S,['tuft','tuft','tuft2','flower'][q.randint(4)],x,z,cam,o,q.uniform(.6,1.2),y=-.01,fl=0)
    mountains(w,o); return o
SETS6=dict(SETS3,DF=(df_build,df_props),YT=(yt_build,yt_props),YM=(ym_build,ym_props),ZS=(zs_build,zs_props),FT=(ft_build,ft_props),SJ=(sj_build,sj_props))
if __name__=='__main__':
    V=View(); V.clean=True
    def go(k,li,cam,f,foc):
        w,S=SETS6[k][0](); st=pack(w.T+SETS6[k][1](w,S,cam)); o=[]; f(lambda n,x,z,**a:w.man(n,x,z,cam,o,**a),w,S,cam,o); cv2.imwrite(f'map_{k}.jpg',V.draw(w,st,o,cam,li,foc=foc),[1,93]); print(k,flush=True)
    def df(M,w,S,c,o): M('jie',1.1,5.4,eyes='half',mouth='flat',flip=True,armL=-.8); M('you',-.35,4.6,eyes='open',mouth='talk',armR=-.9)
    def yt(M,w,S,c,o): [put(w,S,'qyc',*plotpos(i),c,o,1.,fl=1) for i in range(10)]; M('zhong',-2.75,9.0,eyes='open',mouth='smile'); M('you',-1.5,9.05,flip=True,eyes='happy',mouth='smile'); M('jie',.2,9.0,flip=True,eyes='open'); M('mai3',1.3,9.1,flip=True,eyes='open',mouth='smile'); M('mai5',2.4,9.0,flip=True,eyes='half')
    def ym(M,w,S,c,o): M('wan',-2.3,7.9,eyes='happy',mouth='grin',armR=-.9); [M(n,-.9+i*.82,7.2+.12*(i%2),flip=True,eyes=['open','half','happy'][i%3],mouth='flat') for i,n in enumerate(('fei','mai5','dizi','mai3','zhong','dizi'))]
    def zs(M,w,S,c,o): zs_door(w,.12,o); M('zhishi6',-1.0,4.2,eyes='half',mouth='talk'); M('you',.75,4.0,flip=True,eyes='wide',sweat=1)
    def ft(M,w,S,c,o): M('wan',0,5.52,y=.0,chair=True,eyes='happy',mouth='grin',armR=-1.2); [M(n,x,z,chair=True,flip=f,eyes='happy' if i%2 else 'open',mouth='smile',armR=-.9) for i,(n,x,z,f) in enumerate((('fei',-1.55,4.9,False),('mai5',1.55,4.9,True),('dizi',-1.05,5.5,False),('mai3',1.05,5.5,True),('dizi',-2.6,8.2,False),('dizi',2.6,8.2,True)))]
    def sj(M,w,S,c,o): M('you',-.5,5.0,eyes='open',mouth='o'); M('wan',-1.6,5.2,eyes='happy',mouth='smile')
    a=sys.argv[1:]
    for k,li,cam,f,foc in (('DF',DFL,look_at(.2,1.6,-1.5,-.1,1.5,6,1250),df,6),('YT',DAY,look_at(.1,2.0,1.6,.0,1.15,8.4,1400),yt,6.4),('YM',DAY,look_at(-.2,1.75,-.8,-.1,1.75,8,1300),ym,8),('ZS',ZSL,look_at(.1,1.5,-1.3,-.05,1.3,4,1250),zs,5),('FT',FTL,look_at(.1,1.95,-.6,0,1.2,6,1250),ft,6.6),('SJ',DAY,look_at(-.3,1.7,-.8,0,2.6,9,1250),sj,6)):
        if not a or k in a: go(k,li,cam,f,foc)
