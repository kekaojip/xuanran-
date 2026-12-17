# -*- coding: utf-8 -*-
"""第5集《第二刀》镜头表。python3 film.py mem | n | grid 文件 起 止 隔 | seg 起帧 止帧 文件"""
from kit import *
import kit
SH=kit.SH; R_=look_at; DEG=180/math.pi
# ---------- 回忆小画面：先渲成小图 ----------
MEM={}
def mem(name,st,li,cam,sec,foc=4.):
    def dec(fn): MEM[name]=dict(set=st,li=li,cam=cam,sec=sec,foc=foc,fn=fn); return fn
    return dec
def render_mem():
    os.makedirs('mem',exist_ok=True); V=View(1.)
    for k,m in MEM.items():
        if os.path.exists(f'mem/{k}_ok'): continue
        w,S=SETS3[m['set']][0](); w.flat=True; A,B=m['cam']; st=pack(w.T+SETS3[m['set']][1](w,S,lerp_(A,B,.5))); V.clean=True; V.last=None
        for i in range(round(m['sec']*12.5)+1):
            t=i/12.5; c=C(); c.w,c.S=w,S; c.cam=lerp_(A,B,ease(t/m['sec'])); c.out=[]; c.fx=[]; c.t=c.T=t; c.u=t/m['sec']; m['fn'](c); V.shot(w,st,lambda q:lerp_(A,B,ease(q/m['sec'])),t,m['sec'],c.out,m['li'],foc=m['foc'],mem=1 if k!='chase' else .35,tag=k)
            for f,a in c.fx: f(V,*a)
            cv2.imwrite(f'mem/{k}_{i:03d}.jpg',cv2.resize(V.out,(BW,BH),interpolation=cv2.INTER_AREA),[1,93])
        open(f'mem/{k}_ok','w').close(); print('mem',k,flush=True)
def bub(c,x,y,a,b,src,lab,head=None,sc=1.): # a,b 出现收起的时刻
    k=ease((c.T-a)/.35)*(1-ease((c.T-b+.3)/.3))
    if k<=0: return
    def f(V):
        n=min(round(MEM[src]['sec']*12.5),max(0,int((c.T-a)*12.5))); im=cv2.imread(f'mem/{src}_{n:03d}.jpg'); yy=y+4*math.sin(c.T*1.3)+18*(1-k)
        if head is not None:
            px,py=proj(c.cam,head[0],head[2],head[1])
            for u,R in ((.30,9),(.55,14),(.80,20)):
                tx=min(max(px,x+90),x+BW*sc-90); ty=yy+BH*sc; X,Y=px+(tx-px)*u,py+(ty-py)*u
                if ty<py: q=pic(('dot',R),2*R+6,2*R+6,lambda g:g.add(f'<circle cx="{R+3}" cy="{R+3}" r="{R}" fill="#fbf3dc" stroke="#4a3a2c" stroke-width="3"/>'),1.); ov(V,q,X-R,Y-R,k)
        e=ED[...,None]; col=im*(1-e)+np.array([206,236,250],np.float32)*e; q=np.dstack([col*MK[...,None],MK*255]).clip(0,255).astype(np.uint8); sh=np.dstack([np.zeros((BH,BW,3),np.uint8),(MK*70).astype(np.uint8)])
        if sc!=1: sh,q=[cv2.resize(z,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA) for z in (sh,q)]
        ov(V,sh,x+8,yy+12,k); ov(V,q,x,yy,k)
        if lab: q=pic(('lab',lab),60+34*len(lab),54,lambda g:g.add(f'<rect x="3" y="3" width="{54+34*len(lab)}" height="48" rx="10" fill="#fbf3dc" stroke="#4a3a2c" stroke-width="3"/><text x="{30+17*len(lab)}" y="39" {SF} font-size="32" text-anchor="middle" fill="#7a2c20">{lab}</text>'),1.); ov(V,q,x+34,yy-18,k)
    c.post(f)
# ---------- 道具 ----------
def ph(name,f): return people._n(f,name)
def zd(ang,arm): a=round((ang-arm*DEG)/5)*5; return ph(f'zhu{a}',zhudao(a)) # 竹刀：ang 刀身在空间里的方向，0 朝下，-90 朝前，-180 朝上
def danh(n=1): # 手里的丹
    def f(P,O,ink,G,E): [O(1+(i-(n-1)/2)*10,52,5,5,'#eeb93e',ink,1.6) for i in range(n)]
    return ph(f'danh{n}',f)
def zhiy(P,O,ink,G,E): P('M-10 44L14 40L17 56L-7 60Z','#f4ecd4',ink,1.5); P('M-4 48l14 -2M-2 53l10 -2',None,'#b9a888',1.2) # 空药纸
def muj(P,O,ink,G,E): G('translate(1 50) rotate(-78)'); P('M-4 -8h8v10h-8Z','#6f4a30',ink,1.5); P('M-9 1h18v4h-18Z','#8a5a34',ink,1.4); P('M-5 5H5V40Q0 48 -5 40Z','#c8975c',ink,1.6); E()
def pg_(arm): # 手里的药瓶，瓶口总朝上
    q=round(-arm*DEG/6)*6
    def f(P,O,ink,G,E): G(f'translate(1 46) rotate({q})'); P('M-5 -14h10v8q8 5 8 15q0 10 -13 10t-13 -10q0 -10 8 -15Z','#eef0e6',ink,1.7); P('M-6 -20h12v7h-12Z','#c4503a',ink,1.4); E()
    return ph(f'ping{q}',f)
def bingh(n): # 抱着一摞饼
    def f(P,O,ink,G,E): [(O(2,-52-i*6,24,7.5,'#d19a4c',ink,1.7),O(2,-54-i*6,21,5.5,'#f0cc80')) for i in range(n)]
    return ph(f'bingh{n}',f)
def halfh(P,O,ink,G,E): P('M-14 52A18 18 0 0 1 20 44L12 52L6 50L0 56L-6 53Z','#ecc374',ink,1.7); P('M-4 47l3 -2M6 45l3 1',None,'#a8682e',2)
def wholeh(P,O,ink,G,E): O(2,54,18,17,'#ecc374',ink,1.9); P('M-6 50l4 -2M6 56l4 1M4 46l3 1',None,'#a8682e',2.4)
def shuz(P,O,ink,G,E): G('translate(1 46) rotate(-8)'); P('M-1 -14L3 34',None,ink,5); P('M-1 -14L3 33',None,'#9a7350',2.8); P('M1 6l8 5',None,ink,2.4); E()
def crumbs(P,O,ink,G,E): xunface(P,O,ink,G,E); O(21,24,2.6,2.2,'#d19a4c',ink,.9); O(5,27,2.2,1.9,'#d19a4c',ink,.9); O(16,29,1.8,1.6,'#d19a4c',ink,.8)
def extra(S):
    if 'bl' in S: return
    def hb(sg):
        def d(g):
            th=np.linspace(math.pi/2,3*math.pi/2,24) if sg<0 else np.linspace(-math.pi/2,math.pi/2,24); z=[[40+3*(-1)**i*(1 if i%2 else 1.6),42-30+i*7.5] for i in range(9)]; z=z if sg<0 else z[::-1]; Pn=np.vstack([np.stack([40+31*np.cos(th),42+30*np.sin(th)],1),z]); g.shp(Pn,g.rg([(0,'#f6dc9c'),(.7,'#ecc374'),(1,'#d19a4c')],32,34,38),2.2,'#4a2f1a'); g.ln(np.array(z,float),3,'#fff0c8',.9,0,0,0); [g.fill(np.array([[40+sg*x+a*math.cos(t),42+y+a*.7*math.sin(t)] for t in np.linspace(0,6.28,12)]),'#a8682e',.55,.8) for x,y,a in ((14,-10,5),(18,8,5),(10,14,4))]
        return d
    S['bl']=(bake('bingl',80,78,hb(-1),3),.40,.39); S['br']=(bake('bingr',80,78,hb(1),3),.40,.39)
    def ant(g): [g.ln(np.array([[x,20.],[x+q*7,30]]),2,'#2a1c18',1,0,0,0) for x in (16,24,32) for q in (-1,1)]; [g.shp(np.array([[x+a*math.cos(t),y+b*math.sin(t)] for t in np.linspace(0,6.28,18)]),'#5a3226',1.6,'#2a1c18') for x,y,a,b in ((11,18,8,6),(24,19,6,4.6),(36,17,6,5.4))]; [g.ln(cr([[39,13],[44,6],[49,8+q]],3),1.6,'#2a1c18',1,0,.2,0) for q in (0,5)]; g.fill(np.array([[38+1.6*math.cos(t),15.6+1.6*math.sin(t)] for t in np.linspace(0,6.28,8)]),'#fff')
    S['ant']=(bake('ant',54,34,ant,6),.085,.054); S['spk']=(bake('spk',40,40,lambda g:(g.fill(np.array([[20+15*math.cos(t),20+15*math.sin(t)] for t in np.linspace(0,6.28,20)]),'#c9fff4',.5,4),g.shp(cr([[20,4,1],[23,17],[36,20,1],[23,23],[20,36,1],[17,23],[4,20,1],[17,17]],2,True),'#fffdf0',.5,'#9fe0d0')),2),.14,.14)
    def st(n,brk):
        def d(g):
            r2=np.random.RandomState(n)
            for i in range(n):
                y=92-i*9; x=75+r2.uniform(-4,4); E=lambda a,b,q=0:np.array([[x+a*math.cos(t),y+q+b*math.sin(t)] for t in np.linspace(0,6.28,30)]); g.shp(E(44,11,3),'#b9843f',1.8,'#4a2f1a'); g.shp(E(43,10),'#ecc374',1.4,'#8a5a28')
                if brk: g.ln(cr([[x-6,y-10],[x+3,y-3],[x-4,y+3],[x+5,y+12]],2),4.5,'#5a3a20',1,0,0,0)
        return d
    for n in range(1,9): S[f'sh{n}']=(bake(f'stackw{n}',150,110,st(n,False),2.4),.62,.455); S[f'sb{n}']=(bake(f'stackb{n}',150,110,st(n,True),2.4),.62,.455)
    S['cloth']=bake('bcloth',200,130,lambda g:(g.shp(cr('8,10! 100,4 192,12! 196,64 190,122! 100,126 10,120! 4,60',3,True),'#7e93ad',2.4,'#3f4f66',lambda:[g.ln(cr([[10,y],[100,y+5],[190,y]],4),1.5,'#5b6f8a',.7) for y in (30,60,92)]),),1.6)
    def arc(g): g.ln(cr([[40,150],[60,70],[130,30],[200,60],[226,130]],8),14,'#5f4a26',.95,.05,.15); g.ln(np.array([[226.,130],[206,116]]),13,'#5f4a26',.95,0,.1,0); g.ln(np.array([[226.,130],[234,106]]),13,'#5f4a26',.95,0,.1,0)
    def strt(g): g.ln(np.array([[40.,150],[130,141],[222,133]]),14,'#a8372a',.95,.02,.1); [g.ln(np.array([[222.,133],[204,q]]),13,'#a8372a',.95,0,.1,0) for q in (120,148)]; g.shp(np.array([[40+12*math.cos(t),150+9*math.sin(t)] for t in np.linspace(0,6.28,20)]),None,9,'#5f4a26')
    S['arc']=bake('sandarc',260,180,arc,2); S['strt']=bake('sandstr',260,180,strt,2)
def SW(c,x,y,z=PZ-.08,r=0.,s=1.,key=-.14,fl=32): # 木剑：x,y 剑身中心，r 逆时针弧度
    t,a,b=c.S['sword']; a*=s; b*=s; c.w.bill(t,x,z,a,b,c.cam,y=y-b/2,fl=fl,key=key,rot=r,piv=(0,b/2),out=c.out,L=(1.08,0))
def gl(c,x,y,z,n=7,r=.35,p=0.): # 几点亮光
    for i in range(n): a=i*2.399+p; q=((c.t*.9+i*.37)%1); c.P('spk',x+r*q*math.cos(a),z,.8*(1-q),y=y+r*q*math.sin(a),fl=36,key=-.2)
def bread(c,x=PX,sway=0.,y=.95,half=False,k=1.): # 挂着的饼
    z=PZ; c.P('br' if half else 'bing',x+sway*.9,z,1.,y=y-.18,key=-.02); t,b,_=c.S['rope']; L=2.80-(y+.15); c.w.bill(t,x+sway*.45,z,b,L,c.cam,y=y+.15,out=c.out,fl=0,rot=-sway*.9/L*-1 if sway else 0.,piv=(0,L/2))
HX0,WX,XX=-2.4,-3.5,1.05
def XU(c,arm=-.2,D=None,x=XX,z=PZ+.15,**o): # 巡山师兄，面朝左；D 刀身方向
    h=o.pop('handR',zd(D,arm) if D is not None else None); c.M('xun',x,z,flip=True,armR=arm,handR=h,**dict(dict(armL=-.25,mouth='flat'),**o))
def YO(c,x=HX0,z=PZ-.25,cast=1.,**o): c.M('you',x,z,**dict(dict(armR=-1.45*cast-.1+.03*math.sin(c.t*5)*cast,handR=jue if cast>.4 else None,armL=-.25,eyes='open',brow=-.5*cast,mouth='flat'),**o))
def WA(c,x=WX,z=PZ+.5,**o): c.M('wan',x,z,**dict(dict(armL=-.3,armR=-.2,eyes='open',mouth='flat'),**o))
UP,HIT,LOW,REST=(-2.35,-178),(-1.75,-122),(-1.05,-62),(-.30,-14) # 刀举起、碰到剑、劈到底
def mixp(a,b,u): return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u
def chop(u,to=HIT): # 一刀：0 举着，.45~.6 落下，之后弹回
    if u<.42: return UP
    if u<.60: return mixp(UP,to,((u-.42)/.18)**1.6)
    return mixp(to,UP,ease((u-.66)/.34))
# ---------- 特写 ----------
def palm2(V,a,x1,x2,dy=0.,sw=0.): # 韩立的手心和药瓶。x1,x2 两颗丹滚到哪（0 瓶口，1 手心，None 没有）；a 显出；sw 光：0 夜 1 早
    soften(V,a,.50 if sw<.5 else .72)
    def d(g):
        g.shp(cr('60,420! 250,300 360,318 330,440 170,560! 60,560!',3,True),g.lg([(0,'#e0c46a'),(1,'#b08f34')],60,300,330,560),6,'#33282b',lambda:[g.ln(cr([[90+i*60,330+i*4],[120+i*60,430],[110+i*56,540]],4),3,'#6b5328',.7) for i in range(4)]); g.shp(cr('270,296! 345,300 372,330 348,450! 300,462! 320,380',3,True),'#f0e3b4',5,'#33282b')
        P=cr('340,318 440,250 560,226 700,222 820,236 846,262 826,286 742,290 852,296 884,322 862,350 758,346 850,362 872,390 846,414 742,402 812,426 822,450 794,470 690,458 560,480 430,470 350,440',6,True); g.shp(P,g.lg([(0,'#fffdf4'),(.7,'#f4eedd'),(1,'#dccfb4')],560,220,600,480),6,'#33282b'); [g.ln(cr(q,5),3.4,'#b9a888',.9,.1,.5) for q in ([[742,290],[690,296],[650,300]],[[758,346],[700,348],[656,350]],[[742,402],[690,400],[650,396]],[[440,290],[520,330],[540,420]])]; g.shp(cr('430,262 452,196 500,168 538,186 532,230 506,262',5,True),'#fffdf4',6,'#33282b')
    ov(V,pic('palmh',960,600,d,1.35),330,200+dy,a)
    def pg(g): g.add('<g transform="rotate(118 150 150)">'); g.shp(cr('110,40! 190,40! 190,90 246,140 250,220 214,262! 86,262! 50,220 54,140 110,90',4,True),g.lg([(0,'#fbf7ea'),(.6,'#e2e4d8'),(1,'#a9b5ac')],50,0,250,0),5,'#33403e',lambda:cloudscroll(g,150,186,66,'#6f9aa4',5)); g.shp(np.array([[150+42*math.cos(t),40+12*math.sin(t)] for t in np.linspace(0,6.28,30)]),'#3a3230',4,'#33403e'); g.add('</g>')
    ov(V,pic('pingbig',320,300,pg,1.5),1235,90+dy*.5+8*math.sin(a*3),a)
    def di(g): g.fill(np.array([[60+44*math.cos(t),98+10*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#5a4a30',.35,4); g.shp(np.array([[60+42*math.cos(t),56+42*math.sin(t)] for t in np.linspace(0,6.28,44)]),g.rg([(0,'#fff6c4'),(.5,'#eeb93e'),(1,'#a8701c')],46,40,60),4.5,'#5a3a10'); g.ln(cr([[34,62],[60,74],[86,62]],4),3,'#a8701c',.8)
    q=pic('danbig',120,116,di,1.25)
    for x,tx,ty in ((x1,1010,650),(x2,1150,690)):
        if x is None: continue
        u=min(1,max(0,x)); X=1612+(tx-1612)*u**1.7; Y=400+(ty-400)*u**.85; ov(V,q,X-75,Y-70+dy,a*min(1,x*8+.0) if x<.12 else a)
def swpalm(V,a,u): # 木剑放在主角掌心，镜头慢慢掠过剑尖
    soften(V,a,.55)
    def d(g):
        g.shp(cr('40,470! 230,340 350,350 330,480 170,620! 40,620!',3,True),g.lg([(0,'#a99d86'),(1,'#7a705e')],60,330,330,600),6,'#33282b',lambda:[g.ln(cr([[80+i*60,380],[110+i*60,480],[100+i*56,600]],4),3,'#4f463a',.7) for i in range(4)]); g.shp(cr('262,330! 340,336 366,366 344,486! 296,498! 314,420',3,True),'#d8cdb4',5,'#33282b')
        P=cr('334,354 440,290 560,266 700,262 820,276 846,302 826,326 742,330 852,336 884,362 862,390 758,386 850,402 872,430 846,454 742,442 812,466 822,490 794,510 690,498 560,520 430,510 344,476',6,True); g.shp(P,g.lg([(0,'#fffdf4'),(.7,'#f4eedd'),(1,'#dccfb4')],560,260,600,520),6,'#33282b'); g.shp(cr('430,302 452,236 500,208 538,226 532,270 506,302',5,True),'#fffdf4',6,'#33282b')
        g.add('<g transform="translate(470 420) rotate(-24) scale(1.12)">'); g.fill(np.array([[-70,34],[330,34],[330,48],[-70,48]],float),'#5a4a30',.25,6); g.shp(cr('0,-30! 260,-30! 320,-26 344,0 320,26 260,30! 0,30!',4,True),g.lg([(0,'#e6bf88'),(1,'#a8753f')],0,-30,0,30),5,'#4a2f1c',lambda:[g.ln(cr([[q,-20+i*9],[q+70,-17+i*9],[q+150,-21+i*9]],4),1.8,'#8a5c34',.6,.2,.4) for i in range(5) for q in (10+i*13,160-i*9)]); g.ln(np.array([[18.,0],[300,0]]),3.4,'#7a4f2a',.9,.05,.2)
        for i in range(4): x=44+i*56; g.ln(cr([[x,-18],[x+20,-8],[x+6,2],[x+24,16]],3),3.2,'#7a4f2a',.9,.1,.2)
        g.shp(np.array([[-20,-56],[2,-56],[2,56],[-20,56]],float),'#8a5a34',4.5,'#4a2f1c'); g.shp(np.array([[-104,-20],[-20,-20],[-20,20],[-104,20]],float),'#6f4a30',4.5,'#4a2f1c'); [g.ln(np.array([[x,-20.],[x+12,20]]),3.6,'#3a2418',.9,0,0) for x in (-92,-74,-56,-38)]; g.add('</g>')
    ov(V,pic('swpalm',960,680,d,1.5),250-60*u,60-40*u,a)
def fist(V,a,k): # 左手掐诀（k=0）攥成拳（k=1）
    soften(V,a,.55)
    def h(cl):
        def d(g):
            g.shp(cr('250,600! 262,470 400,470 420,600!',3,True),g.lg([(0,'#a99d86'),(1,'#7a705e')],250,470,420,600),6,'#33282b'); g.shp(cr('244,480! 330,462 420,480! 414,520! 330,504 250,522!',3,True),'#d8cdb4',5,'#33282b')
            if not cl:
                for x,y,q in ((304,100,0),(349,86,0)): g.add(f'<g transform="rotate({q} {x} 300)">'); g.shp(cr(f'{x-27},320 {x-27},{y+30} {x},{y} {x+27},{y+30} {x+27},320',5,True),'#fffdf4',6,'#33282b'); g.add('</g>')
                g.shp(cr('226,330 240,270 330,262 430,274 448,340 430,440 340,478 250,450',5,True),'#fffdf4',6,'#33282b'); [g.shp(cr(f'{x},300 {x+42},296 {x+46},350 {x+8},362',4,True),'#f6f0e0',5,'#33282b') for x in (376,396)]; g.shp(cr('232,350 300,336 392,350 396,384 310,396 236,400',4,True),'#fffdf4',5.5,'#33282b')
            else:
                g.shp(cr('214,330 230,250 330,232 440,250 462,330 444,440 340,482 240,452',5,True),'#fffdf4',6,'#33282b'); [g.shp(cr(f'{x-30},262 {x},240 {x+30},262 {x+32},340 {x},362 {x-32},340',4,True),'#fffdf4',5.5,'#33282b') for x in (262,318,374,428)]; g.shp(cr('216,362 300,346 404,362 410,404 310,416 222,416',4,True),'#fffdf4',6,'#33282b'); [g.ln(np.array([[x,y],[x+dx,y+dy]],float),5,'#d9784f',.9,0,.2,0) for x,y,dx,dy in ((196,220,-30,-26),(330,206,0,-40),(474,220,30,-26))]
        return d
    A,B=pic('hjue',680,620,h(False),1.35),pic('hfist',680,620,h(True),1.35); s=3*math.sin(k*40)*(0<k<1); ov(V,A,500+s,110,a*(1-ease((k-.45)/.1))); ov(V,B,500+s,110,a*ease((k-.45)/.1))
def book(V,a,n,last,txt,hl=None): # 薄册一页：十行，每行五道；下面写字
    soften(V,a,.55)
    def d(g): g.shp(np.array([[20,20],[1080,12],[1092,800],[14,806]]),'#eee2c2',5,'#33282b',lambda:[g.fill(np.array([[x+90*math.cos(t),y+60*math.sin(t)] for t in np.linspace(0,6.28,14)]),'#cbb98a',.28,16) for x,y in ((110,130),(960,690),(820,90),(160,720))]); [g.ln(np.array([[60+k*98.,52],[60+k*98,764]]),1.8,'#b5624a',.45,0,0) for k in range(11)]; g.ln(np.array([[54.,372],[1046,372]]),1.8,'#b5624a',.35,0,0)
    X0,Y0=560,64; ov(V,pic('bookp',1110,820,d,1.12),X0-60,Y0,a); X=lambda k:X0-60+1.12*(60+98*(9-k)+49); K=1.12
    for i in range(min(n,50)):
        k,j=divmod(i,5); q=pic(('stk',i%4),84,30,lambda g,i=i:g.ln(cr([[8,15+(i%3)-1],[40,12+(i%2)*3],[76,14-(i%3)]],4),8.5,'#2a2420',1,.05,.25),1.1); r=1. if i<49 else last
        if r>0: w_=max(2,int(q.shape[1]*r)); ov(V,q[:,:w_],X(k)-46,Y0+K*(76+j*58),a)
    pen=(X(9)-40+80*min(1,last),Y0+K*(90+4*58)) if 0<last and txt<=0 else None; cols=['往后若想送','此人东西，','当日就送。']; m=0
    for ci,s_ in enumerate(cols):
        for j,ch in enumerate(s_):
            o=min(1,max(0,txt-m)); m+=1
            if o>0: im=pic(('ch',ch),84,84,lambda g,ch=ch:g.add(f'<text x="42" y="66" font-family="Noto Serif CJK SC" font-weight="900" font-size="66" text-anchor="middle" fill="#2a2420">{ch}</text>'),1.12); pu=ch in '，。'; ov(V,im,X(2.4+ci*1.35)-46+(26 if pu else 0),Y0+K*(388+j*76)-(40 if pu else 0),a*o); pen=(X(2.4+ci*1.35)+10,Y0+K*(388+j*76)+60)
    if pen and txt<14.9: q=pic('bi',260,300,lambda g:(g.shp(cr('6,294! 14,262 30,246 44,258 30,280',3,True),'#2a2420',3,'#1a1614'),g.shp(np.array([[26,250],[40,262],[66,232],[52,218]]),'#e9dcb8',3.5,'#33282b'),g.shp(np.array([[52,218],[66,232],[250,26],[234,12]]),'#a8753f',4,'#33282b')),1.1); ov(V,q,pen[0]-6,pen[1]-322,a)
# ---------- 灯光、左上角的牌 ----------
NOON=dict(DAY,amb=(.98,1.0,1.0),sun=(.72,.92,1.15)); AFT=dict(DAY,amb=(.90,.96,1.0),sun=(.52,.83,1.24),sky=sky('#8fb0bd','#f7e3b8','#ffe0a0',-.5,.9),fog=('#f5dfb8',14,120,.72)); EVE=dict(DUSK,amb=(.84,.87,.95),sun=(.42,.74,1.2),fog=('#e9bd92',14,120,.6)); HXNQ=NIGHT
def hudof(t):
    if t<T(1): return '第50天 · 好感50%'
    if t<T(3): return '第49天 · 好感49%'
    if t<T(6): return '第50天 · 好感50%'
    D=35
    if T(27)<=t<T(28): D=36+min(13,int((t-T(27))/(T(28)-T(27))*14))
    elif t>=T(28): D=50
    h=f'第{D}天 · 好感{D}%'
    if t<T(6,.62): return h
    h+='|炼气一层'; q=next((s for b,f,s in ((74,.25,'能破第二刀'),(56,.55,'能拨第一刀'),(28,.5,'绕树一圈'),(26,.45,'到膝盖'),(19,.35,'一只蚂蚁高'),(15,.5,'未离地')) if t>=T(b,f)),'')
    return h+('|御剑 '+q if q else '')
POPS=[T(6,.62),T(15,.5),T(19,.35),T(26,.45),T(28,.5),T(56,.55),T(74,.25)]
# ================= 回忆 =================
@mem('dan','BJ',DAY,(R_(0,1.5,1.6,0,1.2,4.8),R_(0,1.48,2.0,0,1.2,4.8)),2.8)
def _(c): k=ease((c.t-.3)/.5); c.M('you',-.62,4.8,eyes='open' if k<.5 else 'happy',mouth='o' if k<.5 else 'smile',armR=-1.2*k,handR=danh() if k>.95 else None); c.M('jie',.62,4.8,flip=True,eyes='happy',mouth='smile',armR=-.3-1.05*k,handR=danh() if k<=.95 else None); c.B(10,.62,4.8)
@mem('qing','CT',DAY,(R_(.2,1.6,5.6,.6,1.35,10),R_(.3,1.55,6.4,.8,1.3,10)),3.2,4)
def _(c): k=min(1,c.t/1.0); s=c.t>1.1; c.M('qing',.2+1.0*k,9.9+.5*k,flip=s,walk=not s,eyes='angry' if s else 'open',mouth='frown' if s else 'flat',red=.2*s,armL=-.75,handL=hilt)
def lin(c,kill): # 林子：吴九指的刀
    if not kill: # 第一刀：你把万小山扑倒
        k=ease((c.t-.55)/.28); f=ease((c.t-.75)/.3); a=-2.3+1.3*ease((c.t-.6)/.2); c.M('wan',-.5-.55*f,6.1,rot=1.25*f,y=.05*f,eyes='wide',mouth='o',brow=1); c.M('you',-1.9+1.15*k,5.95,rot=1.1*f,y=.22*f,eyes='strain' if f>.1 else 'open',mouth='teeth',armR=-1.4*k,armL=-1.2*k); c.M('wu9',.95,6.1,flip=True,eyes='angry',mouth='frown',armR=a,handR=ph(f'bl{round((-178-a*DEG+60*ease((c.t-.6)/.2))/5)}',blade(1.,round((-178-a*DEG+60*ease((c.t-.6)/.2))/5)*5)))
@mem('pu','LN',NIGHT,(R_(0,1.5,1.6,-.1,1.2,6.2),R_(-.1,1.45,2.1,-.3,1.1,6.2)),3.0,4.2)
def _(c): lin(c,0)
@mem('xun3','CT',DAY,(R_(0,1.55,5.4,.1,1.4,9.6),R_(0,1.52,5.8,.1,1.4,9.6)),3.0,4)
def _(c): k=ease((c.t-.5)/.4); g=ease((c.t-.9)/.3); c.M('you',-1.5,9.4,mouth='talk' if c.t<.8 else 'flat',armR=-1.4*(1-k)-.2,eyes='open',brow=1); c.M('xun',-.35,9.6,eyes='open' if g<.5 else 'angry',mouth='flat',armR=-.3-1.2*g,handR=blade(1.,-20) if g>.4 else None); c.B(round(3*(1-k)),-.35,9.6); c.M('qing',1.5+.5*g,9.7,flip=True,eyes='wide' if g>.5 else 'angry',mouth='o' if g>.5 else 'frown',armL=-.75,handL=hilt)
@mem('feng','CT',DAY,(R_(.1,2.9,6.7,.3,.95,10.0,1350),R_(.1,2.9,6.7,.3,.95,10.0,1350)),2.6,3.6)
def _(c): # 二楼窗缝里看下去
    a=ease((c.t-.5)/.3); c.M('you',-.45,9.7,flip=True,armR=-.2-1.4*a,mouth='talk',eyes='open',look=(3,-1)); c.M('qing',1.0,9.7,flip=True,eyes='open',look=(4*a,0),armL=-.75,handL=hilt)
    def f(V): V.out[:,:560]=(24,28,38); V.out[:,1400:]=(24,28,38); [V.out.__setitem__((slice(None),slice(x,x+16)),(52,70,104)) for x in (548,1396)]
    c.post(f)
# ---------- 第二刀的动作：共用 ----------
def second(c,u,chase,stop=False): # u 0~1：第一刀拨开，翻腕回刀。返回 (手臂,刀向),(剑x,剑y,剑角)
    if u<.14: p=UP
    elif u<.28: p=mixp(UP,LOW,((u-.14)/.14)**1.5)
    elif u<.44: p=LOW
    else: q=ease((u-.44)/(.36 if not stop else .40)); e=250 if not stop else 212; p=(LOW[0]+(-.95-LOW[0])*q,LOW[1]+(e-LOW[1]+0)*q)
    s0=(.02,1.24,0.); s1=(.27,1.04,-.75) # 斜着一推
    if u<.16: s=s0
    elif u<.30: k=ease((u-.16)/.12); s=tuple(a+(b-a)*k for a,b in zip(s0,s1))
    elif u<.44: s=s1
    elif chase: # 追着刀尖跑，慢半拍
        q=ease((u-.52)/.40); D=math.radians(LOW[1]+(250-LOW[1])*q*.72); s=(.52-.95*math.sin(-D)*1.0 if 0 else .52+.95*math.sin(D),.80-.95*math.cos(D),D-math.pi/2)
    else: # 直线贴着袖子到领口
        q=ease((u-.47)/.22); s=(.27+.37*q,1.04-.24*q,-.75+.95*min(1,q*1.3))
    return p,s
@mem('chase','HX',AFT,(R_(.35,1.3,4.1,.35,1.15,PZ,1450),R_(.35,1.3,4.1,.35,1.15,PZ,1450)),4.6,3.5)
def _(c): # 回放：木剑追着刀尖兜圈；后半截只看手腕
    extra(c.S); u=.30+.70*min(1,c.t/2.1) if c.t<2.1 else .42+.58*min(1,(c.t-2.1)/2.1); (a,D),s=second(c,u,True); bread(c); XU(c,a,D,eyes='open'); SW(c,*s[:2],r=s[2]); 
    if c.t>2.1: 
        k=ease((c.t-2.3)/.3); px,py=proj(c.cam,.56,.80,PZ+.1); c.post(lambda V:cv2.circle(V.out,(int(px),int(py)),int(150-60*k),(60,90,230),9,cv2.LINE_AA) if k>0 else None)
# ================= 一 · 韩立的犹豫 =================
def HAN(c,**o): c.M('han',0,HTZ+.1,sit=True,**dict(dict(eyes='half',mouth='flat',armL=-.35,armR=-.3),**o))
def desk(c,ping=True,ce=False,lamp=False): hlthings(c.S); ping and c.P('ping',.30,HTZ-.62,y=.40,fl=0,key=-.1); ce and c.P('ce',-.28,HTZ-.62,y=.40,fl=0,key=-.1); lamp and c.P('lamp',.64,HTZ-.5,y=.40,fl=0,key=-.1,L=(1.5,0))
@tk(0,0,0,1,'HL',HLD,[(0,0,R_(-.5,1.35,-1.0,.05,1.05,3,1330),3.6),(0,1,R_(-.15,1.2,-.1,.05,.98,3,1380),2.8)])
def _(c): # 给自己把脉，闻闻药瓶，再发愣
    p=c.u<.42; q=.45<c.u<.80; desk(c,ping=not q); HAN(c,eyes='closed' if p else 'half',brow=.5 if p else -.4*q,armL=-1.15 if p else -.35,armR=-1.0+.03*math.sin(c.t*9) if p else -2.0 if q else -.4,handR=pg_(-2.0) if q else None,tilt=.10*q,look=(0,0) if c.u<.82 else (3,4))
@tk(1,0,2,1,'HL',HLN,[(1,0,R_(.1,1.2,-.2,.05,1.0,3,1380),2.9),(2,1,R_(.05,1.18,.05,.05,.98,3,1380),2.7)],fade=.4)
def _(c):
    k=c.on(2,.48,.25); desk(c,ping=c.T>T(2,.62),lamp=True); HAN(c,eyes='half' if c.T<T(2,.75) else 'closed',armR=-.95,armL=-.9 if c.T<T(2,.66) else -.4,handR=pg_(-.95) if c.T<T(2,.62) else None)
    a=ease(c.at(1,.12)/.25)*(1-k); b=c.at(1,.30)/.55-1.0*ease(c.at(2,.12)/.5)*0; back=ease(c.at(2,.10)/.55); a>0 and c.post(lambda V:palm2(V,a,max(.0,min(1,b))*(1-back) if b>0 and back<1 else None,None,40*(1-ease(c.at(1,.12)/.3)),0.))
@tk(3,0,4,1,'HL',HLD,[(3,0,R_(.1,1.2,-.2,.05,1.0,3,1380),2.9),(4,1,R_(.05,1.18,.05,.05,.98,3,1380),2.7)],fade=.4)
def _(c):
    desk(c,ping=False); HAN(c,eyes='open',brow=.4,armR=-.95,handR=pg_(-.95),armL=-.9); a=ease(c.at(3,.06)/.22); s=c.at(4)
    def f(V): # 先滚一颗，停一下，又滚一颗；最后拨开、并上
        q1=min(1,max(0,c.at(3,.16)/.45)); q2=min(1,max(0,c.at(3,.60)/.45)); palm2(V,a,q1 if c.at(3,.16)>0 else None,q2 if c.at(3,.60)>0 else None,30*(1-a),1.)
    c.post(f)
# ================= 二 · 通铺 =================
@tk(5,0,5,1,'TP',TPM,[(5,0,R_(-.6,1.5,-1.9,.2,1.25,3.6,1330),5.2),(5,1,R_(.5,1.45,-1.6,.5,1.2,3.4,1330),4.6)],fade=.4)
def _(c): x,z,_,w,d=way(c,(5,-.1,3.2,1.9),(5,.45,1.7,2.1)); c.M('han',x,z,flip=True,walk=w,eyes='open' if c.u<.62 else 'half',look=(0,0) if c.u<.5 else (3,0) if c.u<.75 else (-4,0),mouth='flat',brow=.5*(c.u>.6),armL=-.3,armR=-.95,handR=pg_(-.95))
@tk(6,0,8,1,'TP',TPM,[(6,0,R_(-.4,1.4,-.3,-.6,1.1,3.4,1400),3.9),(7,.3,R_(-.75,1.42,.35,-.6,1.2,3.4,1400),3.2),(8,.2,R_(-.3,1.45,-.1,-.25,1.2,3.4,1400),3.7),(8,1,R_(-.1,1.45,-.4,-.1,1.2,3.4,1400),4)],fade=.45)
def _(c):
    up=c.on(6,.55,.3); g=c.T>T(6,.60); n=c.T>T(7); c.M('you',-.9,3.5,y=.45,sit=True,eyes='closed' if up<.5 else 'happy' if c.T<T(7,.5) else 'open',mouth='flat' if up<.5 else 'smile' if c.T<T(8) else 'flat',armL=-.75+.5*up,armR=-.75+(.5*up if not n else -.35),handR=zhiy if n and c.T<T(8,.25) else None,brow=.7*(c.T>T(8,.1)),look=(0,3) if n and c.T<T(8) else (3,0))
    k=c.at(6); up<1 and [c.P('spk',-.9+.55*math.cos(i*2.4+c.t)*(1-((k*.5+i*.31)%1)),3.35,.9,y=.75+.55*math.sin(i*2.4+c.t)*(1-((k*.5+i*.31)%1))+.3,fl=36,key=-.2) for i in range(12)]
    x,z,_,w,d=way(c,(7,.5,3.2,2.75),(8,.35,.72,2.85)); c.M('wan',x,z,flip=True,walk=w,eyes='happy' if c.T<T(8,.3) else 'wide',mouth='smile' if c.T<T(8,.3) else 'o',armR=-.55,armL=-.6,handR=broom,brow=1)
    bub(c,1190,70,T(7,.05),T(7,.92),'dan','第10天',(-.9,3.5,2.2)); bub(c,1190,70,T(8,.02),T(8,1),'qing','第3天',(-.9,3.5,2.2),.96)
# ================= 三 · 传功阁 =================
def WU(c,x=1.5,z=5.6,**o): c.M('wuf',x,z,**dict(dict(flip=True,eyes='open',mouth='flat',armL=-.15,armR=-.1),**o))
@tk(9,0,14,1,'CG',CGL,[(9,0,R_(.2,1.8,-2.6,-.9,1.7,6,1300),7.5),(10,.1,R_(-.2,1.6,-.9,-.5,1.45,5.4,1350),6),(11,.2,R_(.5,1.55,.5,.4,1.35,5.4,1400),5),(12,.1,R_(-.8,1.6,-1.1,-.9,1.35,5.2,1350),6),(13,.2,R_(-.8,1.6,-.9,-.9,1.35,5.2,1350),6),(14,.2,R_(-.8,1.45,.5,-.9,1.25,5.2,1380),4.6),(14,1,R_(-.8,1.42,.8,-.9,1.22,5.2,1380),4.4)],fade=.45)
def _(c):
    x,z,_,w,d=way(c,(9,0,-4.7,5.1),(9,.95,-1.7,5.2),(12,.12,-1.7,5.2),(12,.36,-1.0,5.2),(12,.42,-1.0,5.2),(12,.66,-.3,5.2),(12,.72,-.3,5.2),(12,.98,.45,5.2)); bk=c.T>T(12); X,Z,_,W_,_=way(c,(9,.15,-5.4,5.0),(9,1,-3.15,5.0)); r=c.on(14,.25,.3)
    c.M('you',x,z,flip=bk,walk=w,eyes='open',brow=.3 if c.T<T(12) else .7,mouth=say(c,(10,.05,.9),(13,0,.95),(14,.02,.8)),armR=(-1.5 if has(c,10,.1,.85) else -.2) if not bk else -.2-1.35*r,armL=-.2-.5*has(c,13,.1,.9),look=(2,-2) if has(c,10,0,1) else (0,0)); c.M('wan',X,Z,walk=W_,eyes='open' if c.T<T(13) else 'happy' if c.T<T(13,.6) else 'wide',mouth='flat' if c.T<T(13) else 'o',look=(3,0))
    q=has(c,11,.25,1) or has(c,12,0,.35); WU(c,eyes='open' if not has(c,11,0,.3) else 'half',mouth=say(c,(11,.05,.85),e='smile' if c.T<T(11) else 'o' if has(c,12,.5,1) else 'flat'),look=(-4,-3) if has(c,11,.3,1) else (0,0),armL=-.15-1.5*c.on(11,.35,.3)*(1-c.on(12,.0,.3)),flip=True); bub(c,1170,60,T(13,.04),T(13,.97),'pu','第1天',(x,z,1.95))
    if bk: [flat(c.w,kit_step(),-1.7+i*.72+.02,-1.7+(i+1)*.72-.02,4.72,4.98,.015,c.out,fl=36,op=.85*ease((c.T-T(12,(.36,.66,.98)[i]))/.15)) for i in range(3)]
def kit_step(): return bake('step3',140,50,lambda g:(g.ln(np.array([[8.,25],[132,25]]),5,'#c4502e',1,0,0,0),[g.ln(np.array([[x,10.],[x,40]]),5,'#c4502e',1,0,0,0) for x in (8,132)]),2)
@tk(15,0,16,1,'CG',CGL,[(15,0,R_(.9,1.5,.9,1.0,1.25,5.4,1400),4.5),(15,1,R_(.95,1.45,1.6,1.05,1.2,5.4,1400),3.8),(16,1,R_(.95,1.45,1.8,1.05,1.2,5.4,1400),3.6)])
def _(c):
    g=c.on(15,.45,.35); t=c.on(15,.75,.15); c.M('you',.45,5.2,eyes='open' if t<.5 else 'happy',mouth='flat' if t<.5 else 'smile',armR=-.2-1.0*g,handR=muj if t>.5 else None); WU(c,1.5,5.5,eyes='happy' if t>.5 else 'open',mouth='smile',armR=-.3-.95*g,handR=muj if t<=.5 else None); a=ease(c.at(16,.02)/.25)*(1-ease(c.at(16,.90)/.2)); a>0 and c.post(lambda V:swpalm(V,a,ease(c.at(16)/(T(16,1)-T(16)))))
def ground3(c,wan=True,wu=False,h=.03,yo={},wa={},wuo={}):
    extra(c.S); c.M('you',1.0,5.0,flip=True,sit=True,**dict(dict(eyes='open',mouth='flat',armR=-1.1,handR=jue,armL=-.7,brow=-.5),**yo)); SW(c,-.35,h+.05+.008*math.sin(c.t*7)*(h>.02),4.75,r=.03*math.sin(c.t*5)*(h>.02))
    if h>.02: flat(c.w,glowt(),-.75,.05,4.60,4.90,.014,c.out,fl=36,op=min(.8,h*9))
def glowt(): return bake('glowt',160,60,lambda g:(g.fill(np.array([[80+70*math.cos(t),30+20*math.sin(t)] for t in np.linspace(0,6.28,30)]),'#c9fff4',.8,8),),1.5)
@tk(17,0,20,1,'CG',CGL,[(17,0,R_(-.2,1.5,-.2,0,1.0,5.2,1380),5.3),(17,.75,R_(-.3,.75,1.9,-.15,.55,5,1400),3),(18,.5,R_(-.5,.5,2.1,-.55,.42,5,1400),2.9),(19,.15,R_(-.42,.16,3.25,-.36,.09,4.75,1450),1.5),(20,.0,R_(-.42,.15,3.35,-.36,.09,4.75,1450),1.4),(20,1,R_(-.40,.20,3.0,-.2,.14,4.75,1450),1.7)],fade=.35)
def _(c):
    k=c.on(17,.62,.5); ground3(c,h=.0+.055*k,yo=dict(eyes='strain' if k<.5 else 'wide',sweat=1,mouth='teeth' if k<.5 else 'o')); f=c.T
    for i,(x,z) in enumerate(((-2.2,6.4),(-3.1,6.8),(2.2,6.8))): X=x-3.6*ease((f-T(17)-.15*i)/1.6); f<T(17,.95) and c.M('dizi',X,z,flip=True,walk=True,eyes='happy',mouth='smile')
    q=c.on(18,.12,.35); x0=-2.0; c.M('wan',x0+.25*q,5.15,rot=-1.32*q,y=.16*q,eyes='open' if f<T(18,.5) else 'wide',mouth=say(c,(19,.02,.85)),armR=-.3-1.2*q,armL=-.3-.9*q) if f>T(17,.8) else c.M('wan',x0,5.15,eyes='open',look=(3,4))
    a=c.at(19,.0); a>-.3 and c.P('ant',-.62+.20*(a+.3),4.70,1.,y=.004+.004*abs(math.sin(c.t*18)),fl=0,key=-.2); h=c.on(20,.05,.3); h>0 and c.P('handg',.42+.5*(1-h),4.55,1.,y=.0,fl=0,key=-.25,op=1.) if 'handg' in c.S else None
def handg(S): S['handg']=(bake('handg',220,130,lambda g:(g.shp(cr('120,30! 216,2! 216,72! 150,92',3,True),'#d2b56c',3.4,'#33282b'),g.shp(cr('112,24! 134,18! 160,92! 136,100!',2,True),'#f0e3b4',3,'#33282b'),g.shp(cr('16,104 30,70 80,42 124,34 146,86 110,112 60,122 24,122',5,True),'#fffdf4',3.6,'#33282b'),[g.ln(cr([[x,104],[x+8,114],[x+6,121]],3),2.6,'#33282b',.9,0,.2) for x in (44,68,92)]),3),.50,.295)
@tk(21,0,26,1,'CG',CGL,[(21,0,R_(-.25,1.5,-.9,-.1,.95,5.2,1350),6),(22,.2,R_(.2,1.5,.2,.4,1.1,5.2,1380),5),(23,.4,R_(.3,1.42,.9,.35,.98,5.2,1400),4.3),(24,1,R_(.9,1.35,1.5,1.0,.95,5.1,1420),3.5),(25,.9,R_(.4,1.35,1.4,.4,.9,5.1,1400),3.7),(26,.35,R_(-.4,1.4,.2,-.3,.95,5.2,1380),4.9),(26,1,R_(-.5,1.4,.0,-.4,.95,5.2,1380),5)])
def _(c):
    f=c.T; drop=c.on(25,.55,.16); up=c.on(26,.28,.35); h=.055*(1-drop) if f<T(26) else .50*up+.02*math.sin(c.t*3)*up; pt=c.on(24,.15,.3)*(1-c.on(25,.05,.3)); ground3(c,h=h,yo=dict(look=(0,3) if f<T(24) else (2,2),eyes='open' if f<T(25) else 'strain' if f<T(26) else 'half' if up<.4 else 'happy',mouth='flat' if f<T(25) else 'teeth' if f<T(26) else 'flat' if up<.4 else 'smile',sweat=f>T(25) and f<T(26)))
    WU(c,2.0,5.2,sit=True,armR=-.3-.9*pt,eyes='half' if f<T(24) else 'happy' if f>T(26,.4) else 'open',look=(-2,4) if f<T(23,.5) else (-5,2),mouth=say(c,(24,0,.9),e='smile' if f>T(26,.4) else 'flat')); a=c.on(22,.02,.25)*(1-c.on(23,.35,.4)); a>0 and c.B(35,2.0,5.2,y=1.72,a=a)
    c.M('wan',-1.55,5.2,sit=f<T(26,.2),eyes='open' if f<T(26,.3) else 'wide',look=(2,4) if f<T(26) else (3,0),mouth='flat' if f<T(26,.3) else 'o',armL=-.4,armR=-.4-1.3*up); p=c.at(25); q=ease(c.at(25,.04)/.2)*(1-ease(c.at(25,.86)/.2)); q>0 and c.post(lambda V:fist(V,q,min(1,max(0,(p-.5)/1.0))))
@tk(27,0,27,1,'CG',CGL,[(27,0,R_(-.2,1.6,-1.6,0,1.35,5.2,1330),6.6),(27,1,R_(-.1,1.55,-.9,0,1.35,5.2,1330),6)],fade=.35)
def _(c): # 一天天练：抖得越来越小
    extra(c.S); u=c.u; n=int(u*14); s=(1-u)**1.3; a=c.t*4.2; x=-1.0*math.cos(a*.8)*(.35+.65*u); y=1.05+.35*u+.16*math.sin(a)+.16*s*math.sin(c.t*37); c.M('you',1.2,5.2,flip=True,eyes=['strain','open','open','happy'][min(3,int(u*4))],sweat=u<.5,mouth='teeth' if u<.3 else 'flat' if u<.75 else 'smile',armR=-1.5+.06*math.sin(a),handR=jue,brow=-.5); SW(c,x-.3,y,4.9,r=.5*s*math.sin(c.t*23)+.25*math.sin(a)); gl(c,x-.3,y,4.95,4,.25); c.M('wan',-2.4,5.6,eyes='happy',mouth='smile' if n%2 else 'grin',armR=-.55+osc(c,9,.25),armL=-.6+osc(c,9,.25),handR=broom); n>6 and WU(c,2.6,6.3,eyes='happy' if u>.7 else 'open',mouth='smile'); k=1-abs((u*14)%1-.5)*2; c.post(lambda V:V.out.__setitem__(slice(None),cv2.convertScaleAbs(V.out,alpha=.86+.14*k)))
# ================= 四 · 槐树下 =================
def orbit(a): return TREEX+1.25*math.cos(a),PZ+.12+1.15*math.sin(a)
@tk(28,0,31,1,'HX',DAY,[(28,0,R_(-.6,1.9,-.6,.6,2.0,8,1330),8),(28,.9,R_(-.9,1.8,-.4,-.2,1.9,8,1350),8),(29,.25,R_(-3.6,1.7,1.2,-4.6,1.5,11,1380),8),(29,.75,R_(-3.0,1.65,1.6,-3.2,1.45,9.5,1380),7),(30,.5,R_(-1.1,1.5,3.2,-.9,1.3,8,1400),4.9),(31,1,R_(-.5,1.45,3.7,-.2,1.25,7.6,1420),4)],fade=.5)
def _(c):
    extra(c.S); u=ease(min(1,c.at(28)/(T(28,.9)-T(28)))*.94+.03); a=math.pi*1.05+2*math.pi*u*-1; x,z=orbit(a); k=c.on(28,.86,.5); hx,hz=HX0+.45+.35,PZ-.3; X=x+(hx-x)*k; Z=z+(hz-z)*k; Y_=1.35+.12*math.sin(c.t*3)-.35*k; b=(-math.sin(a)*-1); SW(c,X,Y_,Z,r=.12*math.sin(c.t*4)); k<1 and gl(c,X,Y_,Z+.02,6,.3)
    f=c.T; lk=f>T(29,.2); YO(c,cast=1-c.on(29,.15,.3),eyes='open' if f<T(28,.8) else 'happy',mouth='flat' if f<T(28,.8) else 'smile',brow=-.4*(f<T(28,.8)),flip=has(c,29,.25,1)); WA(c,eyes='happy' if f<T(29,.3) else 'open',mouth='grin' if f<T(29,.3) else 'smile',armR=-2.0-.3*math.sin(c.t*14) if has(c,28,.7,1) else -.2,armL=-2.0+.3*math.sin(c.t*14) if has(c,28,.7,1) else -.3,flip=has(c,29,.25,.95))
    if f>T(29):
        x,z,_,w,d=way(c,(29,.02,-5.6,14.2),(29,.55,-5.0,11.4),(30,.75,-.5,8.6),(31,.5,XX,PZ+.15)); ar=f>T(31,.5); g=c.on(31,.12,.15); j=c.on(31,.62,.25)-c.on(31,.9,.2)
        bite=f<T(31,.1); c.M('xun',x,z,flip=ar,walk=w,eyes='happy' if f<T(30,.2) or j>.2 else 'open',mouth=('teeth' if int(c.t*8)%2 else 'grin') if bite else 'smile',armL=-.75 if bite and f>T(29,.5) else -.2-1.75*j,handL=halfh if bite else None,armR=(-1.1+.5*math.sin(c.t*6.5)) if f<T(31) else -.3,handR=zd(-120+40*math.sin(c.t*6.5),(-1.1+.5*math.sin(c.t*6.5))) if f<T(31) else zd(-14,-.3),faceExtra=crumbs if f<T(31,.75) else xunface,L=(.95,0) if 11.5<z<13.5 else (1.04,0))
@tk(32,0,34,1,'HX',DAY,[(32,0,R_(-.7,1.45,3.6,-.4,1.4,7.6,1400),4.2),(33,.5,R_(-.55,1.4,3.9,-.35,1.35,7.6,1400),3.9),(34,.3,R_(-.8,1.4,3.5,-.55,1.25,7.6,1400),4.2),(34,1,R_(-1.4,1.5,1.5,-1.1,1.4,7.6,1400),6)],fade=.0)
def _(c):
    extra(c.S); f=c.T; tip=c.on(33,.05,.2)*(1-c.on(33,.42,.2)); lo=c.on(33,.50,.6); y=1.32-.37*lo; bread(c,y=y,sway=.03*math.sin(c.t*5)*(1-c.on(34,.4,.5))) if f>T(32,.35) else None; x,z,_,w,d=way(c,(32,-.2,-1.9,7.7),(32,.25,-.42,PZ+.02),(34,.42,-.42,PZ+.02),(34,1,WX,PZ+.5)); rea=f<T(34,.35)
    c.M('wan',x,z,walk=w,flip=d<0,y=.10*tip,eyes='open' if f<T(34) else 'half' if f<T(34,.4) else 'open',look=(2,-3) if f<T(33,.6) else (3,0),mouth='flat' if f<T(33) else 'o' if tip>.4 else 'smile',armR=-2.5+.3*lo if rea and f>T(32,.2) else -.2,armL=-2.4+.3*lo if rea and f>T(32,.2) else (-1.5 if has(c,34,0,.35) else -.3),handR=wholeh if f<T(32,.35) else None,tilt=-.08*tip); 
    if has(c,34,.02,.5): a=c.on(34,.02,.2)*(1-c.on(34,.42,.1)); flat3(c,-.55,.12,.955,a)
    YO(c,HX0,cast=0,eyes='open',brow=.2,look=(3,0)); XU(c,*REST,eyes='open' if f<T(34) else 'happy',mouth='smile',look=(-3,0))
def flat3(c,x0,x1,y,a): c.w.quad([(x0,y+.016,PZ-.2),(x1,y+.016,PZ-.2),(x1,y-.016,PZ-.2),(x0,y-.016,PZ-.2)],bake('dash',120,10,lambda g:[g.ln(np.array([[x,5.],[x+13,5]]),6,'#c4502e',1,0,0,0) for x in range(2,118,20)],3),fl=36,L=(1,0),key=-.25,out=c.out,op=a)
FIX=R_(-.85,1.38,3.2,-.55,1.28,PZ,1400) # 试刀的固定机位
@tk(35,0,37,1,'HX',DAY,[(35,0,R_(-1.5,1.7,.2,-.9,1.75,8,1400),7.6),(35,.8,R_(-1.4,1.65,.6,-.85,1.7,8,1400),7.2),(36,.35,R_(-.9,1.4,2.9,-.55,1.3,PZ,1400),4.8),(37,.05,FIX,4.5),(37,1,R_(-.75,1.36,3.5,-.5,1.25,PZ,1400),4.2)])
def _(c):
    extra(c.S); f=c.T; s=T(36); n=9; d=(T(36,.80)-T(35,.35))/n; i=int((f-T(35,.35))/d) if f>T(35,.35) else -1
    if f<T(35,.35): u=.3; k=0
    elif i<n: u=((f-T(35,.35))/d)%1; k=i
    else: u=min(1,(f-T(36,.80))/1.15); k=9
    if f>=T(37): u=min(1,max(0,(f-T(37,.02))/1.75))
    sl=(f>=T(36,.80)) # 第十刀：剑慢了，刀临时拐过去
    a,D=chop(u); hit=ease((u-.5)/.1)*(1-ease((u-.66)/.25)); 
    if sl: lag=ease((u-.50)/.25); sx,sy=.42*(1-lag),1.62-.40*lag; a,D=(UP if u<.30 else mixp(UP,(-1.95,-143),ease((u-.30)/.16)) if u<.62 else mixp((-1.95,-143),HIT,((min(u,.78)-.62)/.16)) if u<.80 else mixp(HIT,UP,ease((u-.86)/.14))); hit=ease((u-.77)/.03)*(1-ease((u-.86)/.1))
    else: sx,sy=.25*math.sin(i*2.2)*(1-ease((u-.1)/.3))*(i>=0),1.22+.25*(1-ease((u-.1)/.3))*(i>=0)
    bread(c,sway=.02*math.sin(c.t*6)); XU(c,a,D,eyes='happy' if not sl else 'open' if u<.45 else 'wide',mouth='grin' if not sl else 'smile' if u<.45 else 'flat',look=(0,0) if not sl or u<.35 else (-3,-2),lean=-.05*hit); SW(c,sx+.03*hit,sy-.05*hit,r=-.12*hit); hit>.5 and gl(c,sx-.02,sy,PZ-.1,6,.3,c.t*9)
    YO(c,eyes='open' if not sl else 'wide' if u>.45 else 'open',sweat=f>T(36,.5),mouth='flat' if not sl else 'o',armR=-1.5+.10*math.sin(c.t*16)*(f>T(35,.35) and not sl)); WA(c,eyes='happy' if f<T(37) else 'open',mouth='grin' if f<T(37) else 'flat',armL=-1.3+.35*math.sin(c.t*18)*(f>T(35,.5) and f<T(36,.9)),armR=-1.3-.35*math.sin(c.t*18)*(f>T(35,.5) and f<T(36,.9)))
BX=-.36
@tk(38,0,44,1,'HX',DAY,[(38,0,FIX,4.5),(44,1,FIX,4.5)])
def _(c):
    extra(c.S); f=c.T; mv=c.on(38,.48,.4); bx=BX*mv; x,z,_,w,d=way(c,(38,.12,WX,PZ+.5),(38,.42,-.95,PZ+.06),(38,.72,-.95,PZ+.06),(39,.35,WX,PZ+.5)); rea=T(38,.42)<f<T(38,.74)
    def blow(t0,d=.92): u=(f-t0)/d; return u if 0<u<1 else None
    u1=blow(T(40,.15),1.15); u2=blow(T(44,.15),1.1); u=u1 if u1 is not None else u2; a,D=chop(u) if u is not None else (UP if f>T(39,.8) and not has(c,42,.2,1) and not has(c,43,0,.75) else REST); hit=ease((u-.56)/.05)*(1-ease((u-.68)/.2)) if u is not None else 0
    bread(c,bx,sway=.05*math.exp(-max(0,c.at(38,.75))*2)*math.sin(c.t*6)*(f>T(38,.6))); 
    nod=abs(math.sin(c.at(43,.55)*9))*.28 if has(c,43,.55,.95) else 0; after=f>T(41,.3)
    XU(c,a,D,eyes='open' if not after else 'wide' if f<T(43) else 'happy' if f<T(44) else 'open' if f<T(44,.6) else 'wide',mouth='flat' if f<T(40) else 'smile' if f<T(41,.4) else 'teeth' if f<T(43) else say(c,(43,.6,.9),e='smile') if f<T(44,.6) else 'o',look=((-6,2) if has(c,40,.05,.32) else (-2,-2)) if not after else (0,0),tilt=nod,sweat=f>T(42,.3) and f<T(43) or f>T(44,.65),lean=-.05*hit)
    SW(c,.03*hit,1.22-.05*hit,r=-.12*hit); hit>.4 and gl(c,0,1.2,PZ-.1,8,.35,c.t*9)
    ask=has(c,43,0,.55); YO(c,eyes='open' if f<T(41,.5) else 'half' if f<T(43) or f>T(44,.7) else 'open',brow=.0 if ask else -.5,mouth=say(c,(38,0,.3),(43,.05,.52)),armL=-.9 if ask else (-1.3 if has(c,38,0,.4) else -.25),flip=has(c,38,0,.2)); clap=f>T(41,.0) and f<T(42,.5); c.M('wan',x,z,walk=w,flip=d<0,eyes='open' if f<T(41) else 'happy' if f<T(42,.2) else 'wide',mouth='flat' if f<T(41) else 'grin' if f<T(42,.2) else 'o',armL=-2.3 if rea else (-1.3+.35*math.sin(c.t*18)*(f<T(42,.15)) if clap else -.3),armR=-2.4 if rea else (-1.3-.35*math.sin(c.t*18)*(f<T(42,.15)) if clap else -.2))
    a_=c.on(39,.15,.25)*(1-c.on(40,.0,.2)); a_>0 and flat3(c,BX-.02,.06,1.245,a_*.0)
def drainfx(c,x,z,k): [c.P('spk',x-.35+i*.05+.25*math.sin(i*2.1)*k,z-.1,.7*(1-k),y=2.2+(.35+.3*math.sin(i*1.7))*k,fl=36,key=-.5) for i in range(14)] if 0<k<1 else None
@tk(45,0,51,1,'HX',DAY,[(45,0,R_(-.8,1.5,3.1,-.45,1.5,PZ,1400),4.6),(46,.1,R_(-.5,1.62,3.3,-.15,1.62,PZ,1400),4.4),(47,.0,R_(.1,1.75,4.1,.55,1.62,PZ,1430),3.7),(48,.2,R_(-.75,1.5,3.1,-.45,1.4,PZ,1400),4.6),(49,.1,R_(-.3,1.7,3.5,.0,1.58,PZ,1400),4.2),(50,.0,R_(-.6,1.55,3.0,-.25,1.5,PZ,1400),4.7),(50,.8,R_(-.3,1.8,2.0,.6,2.0,PZ,1380),5.8),(51,.45,R_(1.3,2.1,3.0,3.4,2.3,10.5,1380),8),(51,1,R_(1.7,2.2,4.2,4.4,2.6,10.5,1400),7)])
def _(c):
    extra(c.S); f=c.T; m=c.on(46,.5,.6); bx=BX; q=c.on(49,.15,.75); p=47*(1-q); hb=T(50,.30); s=f-hb; hitn=s>0; a=c.on(46,.02,.3)*(1-c.on(51,.2,.3)); a>0 and c.B(round(p) if q<1 else 0,XX,PZ+.15,y=2.15,a=a*(1+.12*has(c,47,0,1))); drainfx(c,XX,PZ+.15,q)
    ar,D=UP if f>T(48,.5) else REST
    if f>T(50): u=min(1,(f-T(50))/(hb-T(50))); ar,D=mixp(UP,(-1.42,-92),u**2)
    if s>0: ar,D=mixp((-1.42,-92),(-1.0,-58),ease(s/.10)) if s<.5 else mixp((-1.0,-58),(-.5,-30),ease((s-.5)/.4))
    XU(c,ar,D,eyes='open' if f<T(49,.3) else 'half' if f<T(50) else 'angry' if s<.4 else 'open',brow=0,mouth='flat' if f<T(51) else 'o',lean=-.10*ease(s/.08)*(1-ease((s-.5)/.4)) if s>0 else 0)
    if not hitn: bread(c,bx); SW(c,bx*m+.0,1.22,r=0)
    else:
        for k,sg in (('bl',-1),('br',1)): t_=min(s,.46+.1*(sg>0)); y=max(.06,.95+.5*t_-4.9*t_*t_); c.P(k,bx+sg*(.05+.9*t_)+(.1*sg),PZ-.1,1.,y=y-.18,key=-.03,rot=-sg*min(1.45,s*5),piv=(0,.18),fl=0)
        u=min(1,s/.85); x=bx+(5.6-bx)*u; z=PZ-.08+(11.35-PZ)*u; y=1.22+(3.05-1.22)*u+2.3*math.sin(math.pi*u); SW(c,x,y,z,r=(u*21 if u<1 else -.55),s=1.15); t,b,_=c.S['rope']; c.w.bill(t,bx,PZ,b,1.35,c.cam,y=1.45,out=c.out,fl=0,rot=.35*math.exp(-s*1.5)*math.sin(s*8),piv=(0,1.35)); s<.35 and gl(c,bx,1.1,PZ-.1,12,.6,c.t*9)
    YO(c,eyes='open' if not hitn else 'wide',mouth=say(c,(48,.02,.95),e='flat' if not hitn else 'o'),cast=1. if not hitn else .3,brow=-.5 if not hitn else .8,look=(3,-4) if has(c,47,0,1) else (3,2) if has(c,46,.5,1) else (2,-5) if s>.5 else (0,0),armL=-1.35 if has(c,48,.1,.9) else -.25); WA(c,eyes='open' if not hitn else 'wide',mouth='flat' if not hitn else 'o',look=(0,0) if s<.4 else (3,4)); bub(c,60,170,T(45,.04),T(45,1)+.1,'xun3','第3天',(HX0,PZ-.25,1.95),.92)
RX,RZ,RY=6.05,11.55,3.0
@tk(52,0,52,1,'HX',NOON,[(52,0,R_(4.0,2.1,4.4,5.0,2.35,10.5,1400),7),(52,1,R_(4.1,2.1,5.0,5.1,2.35,10.5,1400),6.5)],fade=.0)
def _(c):
    extra(c.S); g=c.on(52,.42,.25); cr_=0; c.M('xun',RX,RZ+.1,y=RY-.05,flip=True,sit=True,armR=-1.1-.5*g,handR=muj if g>.6 else None,eyes='open' if g<.6 else 'happy',mouth='flat' if g<.6 else 'grin',L=(1.06,0)); g<=.6 and SW(c,5.6,RY+.12,RZ-.2,r=-.5,s=1.15); YO(c,4.35,9.6,cast=0,armR=-2.3,armL=-2.2,look=(3,-5),eyes='open',brow=.8,mouth='o'); WA(c,3.3,9.8,look=(3,-5),eyes='wide',mouth='o',armL=-1.6-.2*math.sin(c.t*6))
HALF=dict(half=True)
@tk(53,0,59,1,'HX',NOON,[(53,0,R_(-.2,1.45,3.7,.1,1.3,PZ,1400),4),(54,.1,R_(.25,1.5,4.0,.5,1.5,PZ,1420),3.6),(55,.2,R_(.1,1.95,4.9,.35,1.15,PZ,1430),2.9),(56,.6,R_(.0,1.6,4.6,.25,1.1,PZ,1420),3.2),(57,.4,R_(.2,1.62,4.0,.65,1.5,PZ,1420),3.7),(58,1,R_(.3,1.64,4.2,.7,1.52,PZ,1420),3.5),(59,.5,R_(-.6,1.5,3.0,-.3,1.3,PZ,1400),4.7),(59,1,R_(-.7,1.5,2.8,-.4,1.3,PZ,1400),4.9)],fade=.35)
def _(c):
    extra(c.S); f=c.T; gv=c.on(53,.12,.3); tk_=c.on(53,.34,.12); hv=f>T(53,.62); u=0.
    if f<T(54): ar,D=(-.4,-40); 
    elif f<T(55): ar,D=mixp((-.9,-120),UP,c.on(54,.1,.5)); e=c.on(54,.70,.5); ar,D=(ar,D) if e<=0 else mixp(UP,(-2.1,-158),e)
    elif f<T(56): e=ease((f-T(55,.15))/1.5); ar,D=mixp((-2.1,-158),(-1.6,-112),e)
    elif f<T(57): e=ease((f-T(56,.1))/.28); ar,D=mixp((-1.6,-112),LOW,e) if f<T(56,.75) else mixp(LOW,(-.4,-40),c.on(56,.75,.3))
    else: ar,D=(-.4,-40) if f<T(59,.5) else mixp((-.4,-40),UP,c.on(59,.55,.5))
    pu=c.on(55,.35,.9); x0=1.02 if f>T(54) or 1 else XX; near=has(c,53,0,.6); sc_=f>T(57) and f<T(59,.5); XU(c,ar if not near else -.3-1.0*gv,D if not near else None,x=XX-.9*(1-c.on(53,.55,.5)),walk=has(c,53,.55,.8),eyes='happy' if has(c,53,0,1) or sc_ else 'open',mouth=say(c,(53,.05,.95),(54,.05,.8),e='smile'),armL=-.25 if not has(c,57,.1,1) else -1.1+.15*math.sin(c.t*7),handR=(muj if tk_<.5 else None) if near else zd(D,ar))
    bread(c,half=True) if f>T(53,.45) else None; 
    if tk_>=.5 and f<T(54): YO(c,-1.25+(HX0+1.25)*c.on(53,.6,.5),PZ-.2,cast=0,flip=False,armR=-1.15,handR=muj,eyes='half',mouth='flat',brow=.6)
    elif f<T(54): YO(c,-1.25,PZ-.2,cast=0,armR=-.2-.95*gv,eyes='half',brow=.6)
    else: YO(c,eyes='open' if not has(c,56,.4,1) else 'happy',mouth='flat' if not has(c,56,.4,1) else 'grin',look=(3,-4) if has(c,57,0,1) or has(c,58,0,1) else (0,0),brow=-.4 if f<T(57) else .5)
    WA(c,eyes='open' if f<T(56,.4) else 'happy',mouth='flat' if f<T(56,.4) else 'grin')
    if f>=T(54): 
        if f<T(55): SW(c,.35,1.5,r=0.)
        else: w_=c.on(59,.15,.8); SW(c,(.36-.14*pu)*(1-w_)+.02*w_,(1.42-.22*pu)*(1-w_)+1.22*w_,r=-.75*pu*(1-w_)); has(c,55,.35,1) and gl(c,.25,1.25,PZ-.1,5,.22); 
    a=c.on(57,.15,.3)*(1-c.on(59,.55,.4)); a>0 and c.B(0,XX,PZ+.15,y=2.15,a=a)
def clo(c,n,brk=True,x=-1.25,z=6.55): flat(c.w,c.S['cloth'],x-.5,x+.5,z-.32,z+.32,.013,c.out,fl=4,L=(1,0)); n>0 and c.P(f'sb{n}' if brk else f'sh{n}',x,z,1.,y=.0,key=-.05,fl=0)
@tk(60,0,62,1,'HX',AFT,[(60,0,R_(1.0,1.5,2.6,1.2,1.25,7.2,1400),4.8),(61,.1,R_(.1,1.5,2.4,.2,1.25,7.4,1400),5.2),(61,1,R_(-.8,1.5,2.4,-.55,1.25,7.5,1400),5.2),(62,1,R_(-.75,1.48,2.8,-.5,1.22,7.5,1400),4.8)],fade=.45)
def _(c):
    extra(c.S); f=c.T
    if f<T(62):
        c.M('you',1.75,7.1,sit=True,eyes='closed' if f<T(61,.6) else 'open',armL=-.8,armR=-.8); SW(c,1.05,.09,6.95,fl=0); [c.P('spk',1.75+.5*math.cos(i*2.4+c.t)*(1-((c.t*.45+i*.31)%1)),6.95,.8,y=.7+.5*math.sin(i*2.4+c.t)*(1-((c.t*.45+i*.31)%1))+.25,fl=36,key=-.2) for i in range(9)]
        x,z,_,w,d=way(c,(60,.85,-5.2,9.6),(61,.85,-1.15,7.3)); c.M('wan',x,z,walk=w,eyes='happy',mouth='grin',armL=-.95,armR=-1.1,over=bingh(8),sweat=1); c.M('xun',3.6,9.2,flip=True,sit=True,eyes='half',mouth='smile'); 
    else:
        d=(T(62,1)-T(62))/7; i=min(6,int((f-T(62))/d)); u=((f-T(62))/d)%1; v=.10+.90*u; (a,D),s=second(c,v,True); cut=v>.80; XU(c,a,D,eyes='open',mouth='smile' if i<5 else 'flat'); clo(c,i+(u>.85))
        if not cut: bread(c); SW(c,*s[:2],r=s[2])
        else: k=(v-.80)/.2; [c.P(n,sg*(.05+.25*k),PZ-.1,1.,y=.77-.5*k*k,key=-.03,rot=-sg*k,piv=(0,.18),fl=0) for n,sg in (('bl',-1),('br',1))]; SW(c,*s[:2],r=s[2])
        YO(c,eyes='strain' if cut else 'open',sweat=i>1,mouth='teeth' if cut else 'flat'); WA(c,eyes='wide' if cut else 'open',mouth='o' if cut else 'flat',brow=1,armL=-1.1 if cut else -.4,armR=-1.1 if cut else -.4)
@tk(63,0,65,1,'HX',AFT,[(63,0,R_(-1.0,2.2,2.9,-1.0,.74,6.2,1380),4),(63,.7,R_(-1.0,2.25,3.0,-1.0,.68,6.1,1400),3.5),(65,1,R_(-1.0,2.25,3.1,-1.0,.68,6.1,1400),3.3)],fade=.35)
def _(c):
    extra(c.S); f=c.T; a=c.on(63,.3,1.2); b=c.on(65,.40,.6); flat(c.w,c.S['arc'],-1.85,-.85,5.55,6.30,.014,c.out,fl=4,L=(1,0),op=a); b>0 and flat(c.w,c.S['strt'],-1.85,-.85,5.55,6.30,.016,c.out,fl=4,L=(1,0),op=b); aha=f>T(65,.72); dr=.22*math.sin(c.t*4)*(has(c,63,.25,.95) or has(c,65,.35,.7)); c.M('you',-1.95,6.65,sit=True,eyes='half' if f<T(65) else 'open' if not aha else 'wide',look=(2,5) if not aha else (0,0),mouth='flat' if not aha else 'smile',armR=-.95+dr,handR=shuz,armL=-.4,brow=.4)
    c.M('wan',-.65,6.75,flip=True,sit=True,eyes='open',look=(-2,4),mouth='flat' if f<T(64) else 'o',armR=-1.0,handR=halfh); clo(c,7,x=.5,z=6.9); bub(c,1215,40,T(64,.02),T(65,.98),'chase','刚才',(-1.95,6.65,1.75))
LASTC=R_(-.9,1.5,2.6,-.5,1.35,PZ,1400); CLS=R_(.25,1.28,4.35,.5,1.16,PZ,1480)
@tk(66,0,68,1,'HX',EVE,[(66,0,R_(-1.5,1.75,.2,-.9,1.75,8,1400),7.5),(66,.9,R_(-1.1,1.6,1.8,-.65,1.45,PZ,1400),5.8),(67,.8,R_(-.1,1.35,3.7,.25,1.2,PZ,1440),3.9),(68,1,CLS,3.3)],fade=.5)
def _(c):
    extra(c.S); f=c.T; clo(c,7,x=-1.6,z=6.5); x,z,_,w,d=way(c,(66,-.2,-.42,PZ+.02),(66,.35,-.42,PZ+.02),(66,.95,WX,PZ+.5)); rea=f<T(66,.35); c.M('wan',x,z,walk=w,flip=d<0,armR=-2.3 if rea else -.2,armL=-2.2 if rea else -.3,eyes='open',brow=1,mouth='flat'); bread(c,sway=.03*math.exp(-max(0,c.at(66,.4)))*math.sin(c.t*5)); v=0 if f<T(67) else .14*min(1,(f-T(67))/(T(67,.35)-T(67)))+.28*ease((f-T(67,.35))/.45) if f<T(68) else .42+.20*ease((f-T(68,.1))/1.0); (a,D),s=second(c,min(v,.50),True if v<.44 else False); XU(c,a,D,eyes='open',mouth='flat' if f<T(68) else 'smile'); s=s if v>.14 else (.02,1.24,0.); SW(c,*s[:2],r=s[2]); YO(c,eyes='open',sweat=1)
@tk(69,0,70,1,'LN',NIGHT,[(69,0,R_(.2,1.5,1.2,.0,1.25,6,1400),4.8),(70,0,R_(.1,1.48,1.7,.1,1.25,6,1400),4.4),(70,1,R_(.6,1.55,1.4,1.0,1.4,7,1400),5.4)],fade=.12)
def _(c):
    f=c.T; k=ease((f-T(69,.15))/1.3); D=-62+312*k*.55; a=-1.0; n=round((D-a*DEG)/5)*5; c.M('wu9',.95,6.1,flip=True,eyes='angry' if f<T(70,.2) else 'wide',mouth='teeth' if f<T(70,.2) else 'o',armR=a,handR=ph(f'bl{n}',blade(1.,n)),look=(0,0) if f<T(70,.2) else (-5,0)); c.M('wan',-1.1,6.15,rot=1.2,y=.08,eyes='wide',mouth='o',brow=1); c.M('you',-.75,5.9,sit=True,eyes='wide',mouth='teeth',brow=1,sweat=1,armR=-1.5,armL=-1.3); x,z,_,w,d=way(c,(70,-.05,4.2,9.6),(70,1,2.6,7.4)); f>T(70,-.05) and c.M('han0',x,z,flip=True,walk=w,eyes='half',mouth='flat',armR=-1.2,L=(1.25,0)); f>T(70,.3) and [c.P('spk',x-.45,z-.1,1.6,y=.95,fl=36,key=-.2)]
@tk(71,0,78,1,'HX',EVE,[(71,0,CLS,3.3),(72,.6,R_(.35,1.22,4.7,.62,1.08,PZ,1500),2.9),(73,.4,R_(.05,1.3,4.3,.3,1.18,PZ,1480),3.3),(74,.25,R_(.55,1.18,5.0,.78,1.05,PZ,1500),2.6),(74,1,R_(.55,1.18,5.1,.78,1.05,PZ,1500),2.5),(75,.9,R_(-.6,1.5,3.0,-.4,1.35,PZ,1400),4.7),(77,0,R_(-.6,1.5,2.8,-.4,1.35,PZ,1400),4.8),(78,.25,R_(-2.0,1.45,3.5,-2.3,1.2,PZ,1420),4.1),(78,1,R_(-2.1,1.42,3.8,-2.4,1.18,PZ,1420),3.8)],fade=.12)
def _(c):
    extra(c.S); f=c.T; clo(c,7,x=-1.6 if f<T(77,.4) else -1.3,z=6.5); st=T(74,.15)
    if f<T(72): v=.50+.05*ease((f-T(71,.1))/1.2)
    elif f<T(73): v=.55+.17*ease((f-T(72,.15))/1.5)
    else: v=.72+.12*ease((f-T(73))/.5)
    (a,D),s=second(c,v,False,True); bk=c.on(75,.1,.5); done=f>T(75,.1); tap=c.on(76,.1,.25)*(1-c.on(76,.85,.2)); sw_=f>T(76,.8)
    sx,sy,sr=s
    if f>T(73): q=ease((f-T(73,.1))/.4); sx,sy,sr=.64+.03*q,.80+.0*q,.20+.16*q
    if done: sx,sy,sr=sx+(HX0+.75-sx)*bk,sy+(1.0-sy)*bk+.5*math.sin(math.pi*bk),sr*(1-bk)
    if not done: XU(c,a,D,eyes='open' if f<T(73) else 'wide',mouth='smile' if f<T(72,.5) else 'o',tilt=.10*c.on(73,.1,.2),sweat=f>T(74))
    elif not sw_: XU(c,-.5-1.35*0,-30,eyes='wide' if f<T(76,.5) else 'open',mouth='o' if f<T(76,.4) else 'flat',armL=-.25-1.65*tap)
    else: # 左手挽个刀花
        k=c.at(77,.35); fl=360*ease(k/.7) if k>0 else 0; al=-1.5; XU(c,-.1,None,eyes='happy',mouth=say(c,(77,0,.95),e='grin'),armL=al+.2*math.sin(c.t*5),handL=zd(-140-fl,al) if f<T(78) else zd(-150,al))
    if f<T(78,.08): bread(c,sway=.05*math.exp(-max(0,c.at(75)))*math.sin(c.t*6)*done)
    f<T(77,.2) and SW(c,sx,sy,r=sr); has(c,72,.1,1) and gl(c,sx-.1,sy,PZ-.1,6,.2); f>T(74,.05) and f<T(74,.35) and gl(c,.90,.87,PZ-.12,8,.3)
    x,z,_,w,d=way(c,(77,.55,WX,PZ+.5),(78,.02,-.5,PZ+.05),(78,.10,-.5,PZ+.05),(78,.45,-3.15,PZ-.15)) if 0 else way(c,(77,.35,WX,PZ+.5),(77,.95,-.5,PZ+.05),(78,.08,-.5,PZ+.05),(78,.40,-3.5,PZ-.2)); br=c.on(78,.50,.2); gv=c.on(78,.66,.3); got=gv>.9
    c.M('wan',x,z,walk=w,flip=d<0 and f<T(78,.40),eyes='wide' if f<T(75) and f>T(73) else 'open' if f<T(75,.3) else 'happy' if not has(c,77,.1,.4) else 'half',mouth='o' if f<T(75) else 'grin' if not has(c,77,.1,.4) else 'flat',look=(2,5) if has(c,77,.05,.4) else (0,0),armR=(-2.2 if has(c,78,0,.08) or has(c,77,.9,1) else -.9-.35*br) if f>T(77,.35) else -.2,armL=(-.9-.35*br if f>T(78,.1) else -.3),handR=(wholeh if br<.5 else halfh if not got else None) if f>T(78,.08) else None,handL=halfh if br>=.5 else None)
    YO(c,cast=1. if not done else 1-c.on(75,.5,.4) if f<T(77) else 0,eyes='open' if f<T(75) else 'happy',mouth='flat' if f<T(75) else 'smile',brow=-.5*(f<T(75)),flip=f>T(78,.35),**({} if f<T(77,.2) else dict(armL=-.5,handL=muj) if f<T(78,.5) else dict(armR=-.2-1.0*gv,handR=halfh if got else None)))
# ================= 五 · 山道、薄册 =================
@tk(79,0,81,1,'SD',DUSK,[(79,0,R_(-.6,1.7,-1.6,.2,1.65,8,1350),6.6),(79,.9,R_(-.35,1.6,.6,.15,1.45,7,1380),4.9),(80,1,R_(-.2,1.55,1.4,.15,1.35,7,1400),4.2),(81,.35,R_(.0,1.4,2.3,.15,1.2,6.4,1430),3.3),(81,1,R_(.0,1.45,1.9,.15,1.35,6.4,1420),3.7)],fade=.5)
def _(c):
    f=c.T; hlthings(c.S); x,z,_,w,d=way(c,(79,-.1,-2.7,4.6),(79,.6,-.6,5.6)); X,Z,_,W_,_=way(c,(79,-.1,2.1,11.0),(79,.85,.75,5.7)); g=c.on(81,.12,.35); got=c.on(81,.42,.12); c.M('you',x,z,walk=w,eyes='open' if f<T(81,.5) else 'wide' if f<T(81,.8) else 'happy',mouth='flat' if f<T(81,.5) else 'o' if f<T(81,.8) else 'smile',look=(2,4) if got>.5 and f<T(81,.85) else (0,0),armL=-.75,handL=halfh,armR=-.2-1.05*g,handR=pg_(-1.25) if got>.5 else None); xx,zz,_,ww,_=way(c,(79,-.1,-3.6,5.2),(79,.6,-1.75,6.2)); c.M('wan',xx,zz,walk=ww,eyes='happy' if f<T(79,.7) else 'open',mouth=('grin' if int(c.t*7)%2 else 'smile') if f<T(80,.6) else 'flat',armR=-2.0 if f<T(80,.6) else -1.0,handR=halfh)
    c.M('han',X,Z,flip=True,walk=W_,eyes='open' if not has(c,81,.5,1) else 'half',look=(0,0) if not has(c,81,.55,1) else (4,0),mouth=say(c,(80,.02,.95),(81,.02,.85)),armR=-.3-.95*g*(1-c.on(81,.55,.3)),handR=pg_(-.3-.95*g) if got<=.5 and f>T(80,.7) else None,armL=-.2)
    bub(c,1180,60,T(80,.04),T(80,1),'feng','第2天',(X,Z,1.95)); a=c.on(81,.02,.3); a>0 and c.B(50,X,Z,a=a); q=ease(c.at(81,.50)/.2)*(1-ease(c.at(81,.92)/.2)); q>0 and c.post(lambda V:two(V,q))
def two(V,a): # 瓶口往里看：两颗
    def d(g):
        g.add('<circle cx="170" cy="170" r="160" fill="#fbf3dc" stroke="#4a3a2c" stroke-width="5"/>'); E=lambda q:np.array([[170+q*math.cos(t),170+q*math.sin(t)] for t in np.linspace(0,6.28,50)]); g.shp(E(132),'#e2e4d8',5,'#33403e'); g.shp(E(108),g.rg([(0,'#5a4a40'),(1,'#2a2220')],170,180,110),4,'#33403e')
        for x,y in ((138,160),(206,186)): g.shp(np.array([[x+38*math.cos(t),y+38*math.sin(t)] for t in np.linspace(0,6.28,40)]),g.rg([(0,'#fff6c4'),(.5,'#eeb93e'),(1,'#a8701c')],x-12,y-14,54),4,'#5a3a10')
    q=pic('two',340,340,d,1.25); ov(V,q,1330,110,a)
@tk(82,0,87,1,'HL',HLN,[(82,0,R_(-.3,1.35,-1.1,.05,1.05,3,1330),3.8),(82,.9,R_(-.1,1.22,-.3,.0,.95,3,1380),3),(87,1,R_(-.1,1.2,-.1,.0,.93,3,1380),2.8)],fade=.5)
def _(c):
    f=c.T; desk(c,ping=False,ce=True,lamp=True); HAN(c,look=(-1,5),armR=-.95+.05*math.sin(c.t*8)*(f>T(83)),armL=-.6); a=ease(c.at(82,.62)/.35); n=c.at(83,.25); r=ease(n/.45); L1=(c.T-T(84,.55))/(T(85,.92)-T(84,.55))*10; t2=10+(c.T-T(86,.02))/(T(86,.80)-T(86,.02))*5; tx=0 if c.T<T(84,.55) else min(10,L1) if c.T<T(86,.02) else min(15,t2); a>0 and c.post(lambda V:book(V,a,50 if n>0 else 49,r,tx))
SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,bad
ST2={}; PV=[None]; WD_={}; TWIN=[None]
def raw(i,t):
    V=kit.V=getattr(kit,'V',None) or View(); s=SH[i]; V.clean=True; sec=s['t1']-s['t0']; u=(t-s['t0'])/sec
    if ST2.get('i')!=i:
        ST2.clear(); gc.collect(); ST2['i']=i
        if WD_.get('k')!=s['set']: WD_.clear(); gc.collect(); WD_['k']=s['set']; WD_['w']=SETS3[s['set']][0](); WD_['w'][0].flat=True
        w,S=WD_['w']; handg(S); extra(S); m=track(s,(s['t0']+s['t1'])/2)[0]; ST2['p']=pack(w.T+SETS3[s['set']][1](w,S,m)); V.last=None
    w,S=WD_['w']; camf=lambda q:track(s,s['t0']+min(sec,max(0,q)))[0]; c=C(); c.w,c.S=w,S; c.cam=camf(t-s['t0']); c.out=[]; c.fx=[]; c.t=t-s['t0']; c.u=u; c.d=sec; c.T=t; s['fn'](c)
    if s['set']=='HX': huaye(w,S,t,c.cam,c.out,16)
    V.shot(w,ST2['p'],camf,t-s['t0'],sec,c.out,s['li'],every=s['every'],foc=track(s,t)[1],dof=s['dof'],mem=0,tag=('b',i))
    for f,a in c.fx: f(V,*a)
    return V
def brush(im,p,seed): # 换地方：一笔墨扫过去
    pass
def frame(t):
    i=next(i for i,s in enumerate(SH) if t<s['t1']-1e-6 or i==len(SH)-1); s=SH[i]; f=s['fade']; q=(t-s['t0'])/f if f and i else 1
    if f and q<1 and (PV[0] is None or PV[0][0]!=i): PV[0]=(i,raw(i-1,s['t0']-.02).out.copy())
    V=raw(i,t)
    if f and q<1: V.out[:]=cv2.addWeighted(V.out,ease(q),PV[0][1],1-ease(q),0)
    if t>TOTAL-.6: V.out[:]=cv2.convertScaleAbs(V.out,alpha=ease((TOTAL-t)/.6))
    if TWIN[0] is not None: TWIN[0].stdin.write(V.out.tobytes())
    im,x,y=V.text('hud',hudof(t)); p=next((t-b for b in POPS if 0<=t-b<.55),None)
    if p is not None: k=1-ease(p/.55); im=im.copy(); im[...,:3]=np.minimum(im[...,3:],im[...,:3].astype(np.float32)*(1+.9*k)).astype(np.uint8); z=1+.05*k; im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR)
    V.put(im,x,y); q=next((x[2] for x in CUES if x[0]<=t<x[1]),'')
    if q: V.put(*V.text('cue',q))
    return V.out
if __name__=='__main__':
    a=sys.argv[1]
    if a=='mem': render_mem()
    if a=='n': print(len(SH),TOTAL/len(SH),[(s['b'],round(s['t1']-s['t0'],1)) for s in SH])
    if a in('grid','at'):
        I=[]; ts=[float(x) for x in sys.argv[3:]] if a=='at' else list(np.arange(*map(float,sys.argv[3:6])))
        for t in ts: q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{t:.1f}",(560,30),0,.7,(0,0,255),2); I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,93])
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; TWIN[0]=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); TWIN[0].stdin.close(); TWIN[0].wait()
