# -*- coding: utf-8 -*-
"""第6集《下一颗丹从哪来》镜头表。python3 film.py mem | n | grid 文件 起 止 隔 | seg 起帧 止帧 文件"""
from sets6 import *
from kit2 import *
import kit
proj=kit.proj; SH=kit.SH; R_=look_at; DEG=180/math.pi
def mker(w,S,camf,t0,sec):
    def mk(cl,T_): c=cl(); c.w,c.S=w,S; c.t=T_-t0; c.cam=camf(c.t); c.out=[]; c.fx=[]; c.ff=[]; c.ms=[]; c.cnt={}; c.T=T_; c.u=c.t/sec; c.d=sec; return c
    return mk
def prep(S):
    hlthings(S); herbs(S); tian(S)
    if 'fsw' not in S: S['fsw']=(bake('fsw',300,46,fsw,4),1.75,.27); S['spk']=(bake('spk',40,40,lambda g:(g.fill(El(20,20,15,15,20),'#c9fff4',.5,4),g.shp(cr([[20,4,1],[23,17],[36,20,1],[23,23],[20,36,1],[17,23],[4,20,1],[17,17]],2,True),'#fffdf0',.5,'#9fe0d0')),2),.14,.14); S['dan2']=(bake('zhang',80,50,lambda g:(g.shp(R4(6,8,74,42),'#f6ecd0',2.4,BR),[g.ln(np.array([[14.,y],[60,y]]),1.8,'#8a7a5c',.8,0,0) for y in (18,26,34)]),3),.30,.19)
def fsw(g): # 师兄的飞剑，横着
    g.shp(cr('70,15! 262,15! 296,24 262,33! 70,33!',3,True),g.lg([(0,'#f4fbf8'),(1,'#9fb9bd')],0,14,0,34),2.2,'#2c3a3c',lambda:g.ln(np.array([[74.,24],[286,24]]),2,'#6f8f94',.8,.05,.2)); g.shp(R4(60,6,70,42),'#d8b56c',2,BR); g.shp(R4(14,17,60,31),'#7a3f30',2,BR); [g.ln(np.array([[x,17.],[x+5,31]]),2,'#3a2018',.9,0,0) for x in (22,32,42,52)]; g.shp(El(10,24,7,9),'#d8b56c',2,BR)
# ---------- 回忆小画面：先渲成小图 ----------
MEM={}
def mem(name,st,li,cam,sec,foc=4.):
    def dec(fn): MEM[name]=dict(set=st,li=li,cam=cam,sec=sec,foc=foc,fn=fn); return fn
    return dec
def render_mem():
    os.makedirs('mem',exist_ok=True); V=View(1.)
    for k,m in MEM.items():
        if os.path.exists(f'mem/{k}_ok'): continue
        w,S=SETS6[m['set']][0](); w.flat=True; A,B=m['cam']; st=pack(w.T+SETS6[m['set']][1](w,S,lerp_(A,B,.5))); V.clean=True; V.last=None
        for i in range(round(m['sec']*12.5)+1):
            t=i/12.5; c=run(m['fn'],mker(w,S,lambda q:lerp_(A,B,ease(q/m['sec'])),0.,m['sec']),0.,t,S,w,lerp_(A,B,ease(t/m['sec']))); V.shot(w,st,lambda q:lerp_(A,B,ease(q/m['sec'])),t,m['sec'],c.out,m['li'],foc=m['foc'],mem=1 if k!='zuo' else .2,tag=k)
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

def lvp(P,O,ink,G,E): P('M-3 30h9v7q8 4 8 13q0 9 -12 9t-12 -9q0 -9 7 -13Z','#4fae7c',ink,1.7); P('M-5 50q1 5 5 6',None,'#c9f5d8',2); P('M-4 25h11v7h-11Z','#2f7f58',ink,1.3)
def dai(P,O,ink,G,E): P('M-14 40Q0 33 16 40L22 74Q2 82 -19 74Z','#d9c08a',ink,2); P('M-13 40Q1 46 15 40',None,'#8a6a3a',2); O(-2,39,8,6,'#f0cc80',ink,1.4); O(8,38,7,5.5,'#ecc374',ink,1.4) # 一袋饼
def zhih(P,O,ink,G,E): P('M-15 38L17 34L21 66L-11 70Z','#f6ecd0',ink,1.7); P('M-8 45l19 -2.4M-7 52l19 -2.4M-6 59l13 -1.7',None,'#8a7a5c',1.4) # 一张单子
def zhes(P,O,ink,G,E): P('M-10 42L11 40L13 56L-8 58Z','#f6ecd0',ink,1.7); P('M-9 50L12 48M1 41L3 57',None,'#b9a888',1.3) # 折好的
def qych(n): # 手里一把青叶草
    def f(P,O,ink,G,E):
        for i in range(n):
            a=(i-(n-1)/2)*.42
            for q,l in ((-.45,24),(.45,24),(0,29)): x,y=l*math.sin(a+q),-l*math.cos(a+q); P(f'M1 48Q{1+x*.5-y*.22:.1f} {48+y*.5+x*.22:.1f} {1+x:.1f} {48+y:.1f}Q{1+x*.5+y*.22:.1f} {48+y*.5-x*.22:.1f} 1 48Z','#5fb894' if q else '#8fd8b0',ink,1.2)
        P('M-4 46h11v5h-11Z','#c9ad6e',ink,1.2)
    return ph(f'qych{n}',f)
def zhxh(P,O,ink,G,E): [P(f'M1 52Q{q*5} 34 {q*9} {22+abs(q)*4}',None,'#5f8a4a',2.6) for q in (-1.5,-.6,.3,1.2)]; [O(q*9,22+abs(q)*4,3.6,2.6,'#86ad5e',ink,.8) for q in (-1.5,-.6,.3,1.2)]; P('M-4 47h11v6h-11Z','#c9ad6e',ink,1.2)
def dkk(P,O,ink,G,E): P('M-8 42Q1 37 11 42Q18 56 12 64Q2 69 -9 64Q-15 54 -8 42Z','#8a5c44',ink,1.8); P('M-7 43Q2 47 10 43',None,'#e2c994',2.4) # 钱袋
def stn(n): return hold('stone',n)
def bih(P,O,ink,G,E): G('translate(1 44) rotate(150)'); P('M-2 -26h4v34h-4Z','#a8753f',ink,1.3); P('M-3 8h6L0 19Z','#2a2420',ink,1); E() # 笔
def ceh(P,O,ink,G,E): P('M-18 40L20 36L23 58L-15 62Z','#6f8f9a',ink,1.8); P('M-15 42L18 39L20 55L-12 58Z','#f6ecd0',ink,1.2); P('M1 40L4 57',None,'#8a7a5c',1.2)
def jian(ang): a=round(ang/5)*5; return ph(f'jian{a}',blade(1.,a))
K['shu']=dict(faceExtra=lambda P,O,ink,G,E:(P('M-12 -13L4 -15',None,ink,3.4),P('M18 -15L34 -13',None,ink,3.4))); C_=people.CAST; C_['shu']=dict(cloth='#b8994c',light='#d2b56c',belt='#4a6fa0',hair='#3a2c25',tie='#4a6fa0') # 炼法术的那位师兄：蓝腰带
def jieface(P,O,ink,G,E): people.flowers(P,O,ink,G,E)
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

def gl_(F,J,x,y,z,r,a=.5,c=QI): p,k=J(x,y,z); F.glow(*p,k*r,c,a)
# ---------- 画面上的单子、石子、账本 ----------
def big(k): # 大图标
    if k=='stone': return pic('ic_st',120,120,lambda g:stone(g,60,58,40,4),1.)
    return pic('ic_qy',120,132,qyc,.95)
def strip(V,a,h,lab=None,y0=96,w=1500): # 一条纸，垫在石子和药草底下
    if a<=.01: return None
    im=pic(('strip',w,h),w,h+20,lambda g:(g.fill(R4(16,20,w-10,h+14),'#1c2624',.35,8),g.shp(cr([[10,12,1],[w*.3,8],[w*.7,13],[w-12,9,1],[w-8,h*.5],[w-13,h,1],[w*.6,h-4],[w*.3,h+1],[9,h-3,1],[13,h*.5]],5,True),'#f3e8c8',4,'#4a3a2c',lambda:[g.fill(El(x,y,70,40),'#d9c592',.35,16) for x,y in ((90,h*.8),(w-120,h*.25),(w*.5,h*.9))])),1.); w0=w; x=(1920-w)//2 if w<=1000 else 1895-w; y=y0-26*(1-a); ov(V,im,x,y,a)
    if lab: txt(V,lab,x+w/2,y+46,42,a,'#7a2c20')
    return x,y
def txt(V,s,x,y,sz,a=1.,c='#2a2420'): im=pic(('t',s,sz,c),int(sz*len(s)*1.1)+30,int(sz*1.5),lambda g:g.add(f'<text x="{(int(sz*len(s)*1.1)+30)/2}" y="{sz*1.08}" {SF} font-size="{sz}" text-anchor="middle" fill="{c}">{s}</text>'),1.); ov(V,im,x-im.shape[1]/2,y-im.shape[0]/2,a)
def row(V,k,n,x,y,dx,a=1.,app=None): # 一排图标；app(i) 每个出现多少、抬高多少
    q=big(k)
    for i in range(n):
        e,u=app(i) if app else (1.,0.); ov(V,q,x+(i-(n-1)/2)*dx-q.shape[1]/2,y-q.shape[0]/2-u-14*math.sin(math.pi*min(1,e))*(e<1),a*min(1,e*1.4))
def sheet(V,a,w,h,x,y,sway=0.): # 一张大纸
    im=pic(('sheet',w,h),w,h,lambda g:(g.fill(R4(20,24,w-6,h-4),'#1c2624',.35,9),g.shp(cr([[12,12,1],[w*.5,8],[w-18,14,1],[w-14,h*.5],[w-20,h-18,1],[w*.5,h-14],[14,h-20,1],[10,h*.5]],5,True),'#f6ecd0',4.5,'#4a3a2c',lambda:[g.fill(El(q,p,90,60),'#dcc894',.35,18) for q,p in ((70,h-90),(w-90,80))])),1.); ov(V,im,x,y+sway,a)
PALM={}
def palmd(V,n,a,dy=0.,roll=0.): # 主角手心：一颗丹 / 几块灵石 / 一块灵石
    kit.palm(V,0,False,a,dy)
    if n==0: q=pic('danb',150,150,lambda g:(g.fill(El(75,122,52,12),'#5a4a30',.35,5),g.shp(El(75,70,50,50,44),g.rg([(0,'#fff6c4'),(.5,'#eeb93e'),(1,'#a8701c')],58,50,74),5,'#5a3a10'),g.ln(cr([[44,78],[75,92],[106,78]],4),3.5,'#a8701c',.8)),1.2); ov(V,q,1010+90*(1-roll),600+dy-60*(1-roll),a)
def spread(V,a,wr=None,flip=0.,hand=0.,row_=0.): # 账本。左页买、右页卖；wr 写「韩」写了多少；flip 从买页翻到卖页
    if a<=.01: return
    soften(V,a,.5); W2,H2=600,740; X,Y=440,70
    def pg(t,c,names):
        def d(g):
            g.shp(R4(6,6,W2-6,H2-6),'#f3e8c8',4.5,'#33282b',lambda:[g.fill(El(x,y,110,60),'#d9c592',.3,18) for x,y in ((90,H2-90),(W2-80,120))]); [g.ln(np.array([[40.,y],[W2-40,y]]),1.8,'#b5624a',.45,0,0) for y in range(190,H2-30,96)]; g.shp(R4(W2/2-62,36,W2/2+62,150),c,4,'#33282b'); g.add(f'<text x="{W2/2}" y="126" {SF} font-size="88" text-anchor="middle" fill="#fff6de">{t}</text>')
            for i,n in enumerate(names): y=262+i*96; g.add(f'<text x="74" y="{y}" {SF} font-size="54" fill="#2a2420">{n}</text>'); q=np.random.RandomState(i+len(t)*7+len(names)); [g.ln(cr([[x,y-22+q.uniform(-6,6)],[x+18,y-30+q.uniform(-8,8)],[x+34,y-10+q.uniform(-8,8)],[x+46,y-24]],3),4.5,'#2a2420',.75,.1,.3) for x in range(170,170+q.randint(4,7)*54,54)]
        return pic(('pg',t),W2,H2,d,1.)
    L,R=pg('买','#3f7f78',['孙','李','赵']),pg('卖','#b5523a',['周','钱','吴']); bk=pic('bkb',2*W2+60,H2+50,lambda g:g.shp(R4(6,6,2*W2+54,H2+44),'#4f6f7a',6,'#33282b'),1.); ov(V,bk,X-30,Y-25,a); ov(V,L,X,Y,a); ov(V,R,X+W2,Y,a)
    if wr: 
        im=pic('han1',110,110,lambda g:g.add(f'<text x="55" y="88" {SF} font-size="72" text-anchor="middle" fill="#2a2420">韩</text>'),1.); w_=max(2,int(im.shape[1]*min(1,wr))); ov(V,im[:,:w_],X+54,Y+462,a)
    if 0<wr<1 if wr else False: pen(V,X+64+100*wr,Y+540,a)
    if flip<1 and flip is not None and flip>=0: # 卖页先盖着，韩立伸手掀开
        c=abs(math.cos(math.pi/2*min(1,flip*1.0))); cov=pic('cov',W2,H2,lambda g:(g.shp(R4(6,6,W2-6,H2-6),'#e6d6ac',4.5,'#33282b'),g.add(f'<text x="{W2/2}" y="{H2/2}" {SF} font-size="60" text-anchor="middle" fill="#b59f70">账</text>')),1.); w_=max(3,int(W2*c)); ov(V,cv2.resize(cov,(w_,H2),interpolation=cv2.INTER_AREA),X+W2,Y,a)
    if row_>0: ov(V,pic('hl',W2-60,96,lambda g:g.fill(R4(6,10,W2-66,90),'#ffd27a',.55,6),1.),X+W2+30,Y+472,a*row_)
    if hand>0: hb=pic('fing',1000,300,lambda g:(g.shp(cr('250,60! 1000,-60! 1000,290! 270,210',4,True),'#e0c46a',6,'#33282b'),g.shp(cr('236,64! 276,54! 290,212! 250,222!',3,True),'#f0e3b4',5,'#33282b'),g.shp(cr('250,74 150,70 40,84 14,104 40,124 140,126 120,150 130,196 190,214 252,204',6,True),'#fffdf4',6,'#33282b'),[g.ln(cr([[130,y],[170,y+4],[190,y+2]],3),3.4,'#b9a888',.9,.1,.3) for y in (150,176)]),1.25); ov(V,hb,X+W2+(W2-60)*(1-flip if flip<1 else 0)+60*(flip>=1),Y+430+6*math.sin(hand*6),a*min(1,hand*1.5))
def pen(V,x,y,a): q=pic('bi2',260,300,lambda g:(g.shp(cr('6,294! 14,262 30,246 44,258 30,280',3,True),'#2a2420',3,'#1a1614'),g.shp(np.array([[26,250],[40,262],[66,232],[52,218]]),'#e9dcb8',3.5,'#33282b'),g.shp(np.array([[52,218],[66,232],[250,26],[234,12]]),'#a8753f',4,'#33282b')),1.); ov(V,q,x,y-290,a)
def fan5(V,a,k,fold=0.): # 五张单子摊开；k 0~1 一张张抽出来，fold 叠起来
    for i,n in enumerate('孙李赵周钱'):
        e=ease(k*5-i)*a; 
        if e<=0: continue
        im=pic(('f5',n),190,250,lambda g,n=n:(g.shp(cr([[10,10,1],[180,14,1],[176,240,1],[12,236,1]],3,True),'#f6ecd0',4.5,'#4a3a2c'),g.add(f'<text x="95" y="112" {SF} font-size="84" text-anchor="middle" fill="#2a2420">{n}</text>'),[g.ln(np.array([[36.,y],[152,y]]),5,'#b9a888',.9,0,.1) for y in (150,180,208)]),1.1); x=1170+(i-2)*222*(1-fold)-105; ov(V,im,x,34+abs(i-2)*8+40*(1-e),e*(1-fold**3))
def mapp(V,a,u): # 谷口到坊市的长路划掉，三家直接连到药田
    if a<=.01: return
    x0,y0=strip(V,a,330,None,60,1430)
    def house_(g,x,y,t,c): g.shp(R4(x-44,y-34,x+44,y+26),'#efe0bc',4,BR); g.shp(cr([[x-64,y-30,1],[x-34,y-70,1],[x+34,y-70,1],[x+64,y-30,1]],3,True),c,4,BR); g.add(f'<text x="{x}" y="{y+70}" {SF} font-size="34" text-anchor="middle" fill="#2a2420">{t}</text>')
    b=pic('mapb',1430,330,lambda g:(house_(g,1310,130,'坊市','#c4503a'),[house_(g,150+i*170,130,t,'#4f8f8c') for i,t in enumerate(('师姐','三株','五株'))],[g.shp(El(800+i%5*34,110+(i//5)*34,14,11),'#63b894',2.4,'#1f4a44') for i in range(10)],g.add(f'<text x="868" y="200" {SF} font-size="34" text-anchor="middle" fill="#2a2420">药田</text>'),g.ln(cr([[560,262],[760,290],[1000,270],[1200,288],[1330,236]],8),7,'#a08a60',.9,0,0)),1.); ov(V,b,x0,y0,a)
    if u>0: q=pic('mapx',200,130,lambda g:(g.ln(cr([[20,16],[90,62],[180,112]],4),17,'#c4332a',1,.05,.1),g.ln(cr([[180,12],[100,62],[24,116]],4),17,'#c4332a',1,.05,.1)),1.); ov(V,q,x0+900,y0+212,a*min(1,u*2.2))
    if u>.3: e=ease((u-.3)/.5); q=pic('mapl',300,90,lambda g:(g.ln(np.array([[6.,44],[280,44]]),11,'#3f8f78',1,0,0),g.ln(np.array([[280.,44],[246,20]]),11,'#3f8f78',1,0,0),g.ln(np.array([[280.,44],[246,68]]),11,'#3f8f78',1,0,0)),.75); w_=max(2,int(q.shape[1]*e)); ov(V,q[:,:w_],x0+552,y0+78,a)
def halo(V,a): cv2.convertScaleAbs(V.out,V.out,alpha=1-a)
# ---------- 灯光、左上角的牌 ----------
DAWN=dict(DAY,amb=(.96,.88,.86),sun=(.46,.66,1.02),sky=sky('#9fb2cc','#f4d8c6','#ffdcb0',-.5,.9),fog=('#e9cfc6',14,120,.70)); AFT=dict(DAY,amb=(.90,.96,1.0),sun=(.52,.83,1.24),sky=sky('#8fb0bd','#f7e3b8','#ffe0a0',-.5,.9),fog=('#f5dfb8',14,120,.72)); NOON=dict(DAY,amb=(.98,1.0,1.0),sun=(.72,.92,1.15)); EVE=dict(DUSK,amb=(.84,.87,.95),sun=(.42,.74,1.2),fog=('#e9bd92',14,120,.6))
TPN=dict(NT_TP,amb=(.78,.72,.72),lamps=[(LX,.95,LZ,.24,.48,.78,6.2),(-.2,1.5,2.6,.12,.20,.26,4.)])
def hudof(t):
    if t<T(2): return ''
    D=next(d for b,d in ((86,60),(83,59),(65,58),(60,57),(59,55),(58,53),(8,52),(2,51)) if t>=T(b)); return f'第{D}天 · 好感{D}%|炼气一层|灵石 {2 if t>=T(51,.35) else 1} 块'
POPS=[T(51,.35)]
def hudput(V,h,t):
    im,x,y=V.text('hud',h); p=next((t-b for b in POPS if 0<=t-b<.55),None)
    if p is not None: k=1-ease(p/.55); im=im.copy(); im[...,:3]=np.minimum(im[...,3:],im[...,:3].astype(np.float32)*(1+.9*k)).astype(np.uint8)
    V.put(im,x,y)
def HAN(c,**o): c.M('han',0,HTZ+.1,sit=True,**dict(dict(eyes='half',mouth='flat',armL=-.35,armR=-.3),**o))
# ================= 回忆 =================
@mem('zha','BJ',DAY,(R_(0,1.5,1.6,0,1.15,4.8),R_(0,1.48,1.9,0,1.15,4.8)),3.2)
def _(c): k=ease((c.t-.4)/.5); c.M('zhou',.75,4.9,flip=True,eyes='half',mouth='flat',armL=-.9,eL=-.7,handL=ceh,armR=-1.0+.12*math.sin(c.t*9),eR=-.9,handR=bih); c.M('jie',-.75,4.9,eyes='happy' if c.t<1.4 else 'half',mouth='smile' if c.t<1.4 else 'frown',armR=-1.3 if c.t<1.4 else -.3,handR=hold('bowl') if c.t<1.4 else None,flip=c.t>2.0); c.B(32 if c.t<1.5 else 0,-.75,4.9)
@mem('d25','BJ',AFT,(R_(0,1.5,1.7,0,1.15,4.8),R_(0,1.48,2.1,0,1.15,4.8)),3.2)
def _(c): g=ease((c.t-.5)/.5); c.M('meng',.66,4.85,flip=True,eyes='half',mouth='flat',tilt=.14*math.sin(c.t*7)*(c.t<2.2),armR=-.2-1.05*g,handR=stn(1) if c.t<1.35 else None); c.M('you',-.66,4.8,eyes='open' if c.t<1.3 else 'wide',mouth='flat' if c.t<1.3 else 'o',armR=-.2-1.0*ease((c.t-.8)/.4),handR=stn(1) if c.t>=1.35 else None)
def door_(li,nm):
    @mem(nm,'YT',li,(R_(5.9,1.5,6.2,6.35,1.3,10.5),R_(5.95,1.5,6.5,6.4,1.3,10.5)),2.0,3.4)
    def _(c): k=abs(math.sin(c.t*9))*(c.t<.9); c.M('han',6.15,9.5,rear=c.t<1.2,flip=c.t>1.2,eyes='half',mouth='flat',armR=-1.7-.4*k if c.t<1.0 else -.2,eR=-.6-.5*k if c.t<1. else -.3,tilt=.10*(c.t>1.2))
door_(DAY,'men1'); door_(EVE,'men2')
@mem('zuo','TP',TPM,(R_(-.6,1.4,-.4,-.75,1.05,3.4),R_(-.7,1.4,-.2,-.75,1.05,3.4)),6.,3.6)
def _(c): c.M('you',-.9,3.5,y=.45,sit=True,eyes='closed',armR=-.8,eR=-1.2,armL=-.8,eL=-1.2); c.F(lambda F,J:gather(F,J,-.9,3.45,c.t,.8,.85))
# ================= 一 =================
def lvq(P,O,ink,G,E): G('translate(1 46) rotate(-92) translate(-1 -44)'); lvp(P,O,ink,G,E); E() # 瓶口朝下倒
def huap(g): g.shp(cr([[14,26,1],[126,26,1],[112,86,1],[98,94],[42,94],[28,86,1]],4,True),'#a5643f',3,BR); g.shp(El(70,26,58,13,40),'#5a3b28',2.6,BR); g.ln(cr([[24,44],[70,52],[116,44]],6),2.4,'#7d4528',.8,.1,.1)
def cao(g): # 一株催熟的灵药，根在正下方
    g.ln(cr([[110,396],[104,300],[118,200],[100,110],[84,40]],10),9,'#3f8a52',1,.05,.3); g.ln(cr([[108,390],[102,300],[115,200],[98,112]],10),3,'#8fd08a',.9,.1,.3)
    for x,y,d,s in ((106,330,-1,.9),(107,300,1,1.),(112,240,-1,1.05),(117,205,1,1.05),(110,150,-1,.9),(104,120,1,.85)): g.shp(cr([[x,y,1],[x+d*34*s,y-34*s],[x+d*88*s,y-30*s,1],[x+d*50*s,y+6*s]],6,True),g.lg([(0,'#8fd67c'),(1,'#3f9a5c')],x,y-30,x+d*70*s,y),2.6,'#24553a'); g.ln(cr([[x,y],[x+d*40*s,y-16*s],[x+d*78*s,y-28*s]],5),1.6,'#2f7a4a',.8,.1,.4)
    [g.shp(El(84+26*math.cos(a),34+22*math.sin(a),15,12,20),'#f6e7a0',2,'#8a6a2a') for a in np.arange(0,6.2,1.047)]; g.shp(El(84,34,11,10,20),'#f2b04a',2,'#8a6a2a')
def prepx(S):
    if 'cao' not in S: S['cao']=(bake('caoo6',220,400,cao,2.4),.60,1.09); S['pen']=(bake('peno6',140,100,huap,2.4),.30,.214)
DRP=.30; GRW=.46
@tk(0,0,0,1,'HL',HLN,[(0,0,R_(.05,1.32,-.35,.22,.96,3,1380),3.0),(0,.22,R_(.05,1.30,-.5,.16,1.08,3,1370),3.2),(0,1,R_(.02,1.28,-.35,.12,1.06,3,1380),3.0)])
def _(c): # 第一秒：一滴绿液，小苗嗖地蹿到韩立鼻子前
    prepx(c.S); f=c.T; k=lambda a,d:ease((f-a)/d); s=f-GRW; u=min(1,max(0,s/.16)); g_=.10+.90*(u+.16*math.exp(-max(0,s-.16)*7)*math.sin(max(0,s-.16)*26) if s>.16 else u) if s>0 else .10
    hit=s>.10; bk=k(GRW+.10,.10)*(1-k(1.55,.4)); hide=k(2.95,.22); lk=-1 if 1.75<f<2.3 else 1 if 2.3<=f<2.85 else 0
    c.P('lamp',-.78,HTZ-.5,y=.40,fl=0,key=-.1,L=(1.5,0))
    HAN(c,eyes='half' if not hit else 'wide' if f<2.95 else 'half',look=(4,4) if not hit else (2,0) if not lk else (6*lk,0),mouth='flat' if not hit else 'o' if f<1.7 else 'flat',armR=-2.25+1.15*k(.62,.35)-.2*hide,eR=-.55,handR=lvq if f<.74 else lvp,armL=-.6-.5*bk,eL=-1.1,lean=-.22*bk+.05*hide,tilt=-.10*bk+.10*lk+.05*hide,sweat=.7<f<3.2,hx=-5*bk)
    c.P('pen',.57,HTZ-.52,y=.40,fl=0,key=-.06,L=(1.15,0)); c.P('cao',.57,HTZ-.50,g_,y=.58,fl=0,key=-.08,rot=.05*math.sin(f*2.2)+(.16*math.exp(-s*4)*math.sin(s*17) if s>.16 else 0),L=(1.2,0))
    def fx(F,J):
        z=HTZ-.56; X=.58
        if f<GRW: y=.97-.36*max(0,min(1,(f-.02)/(GRW-.02)))**1.7; p,q=J(X,y,z); F.glow(*p,q*.20,(120,230,110),.9); F.poly([p+q*np.array(v) for v in ((0,-.052),(.020,-.008),(.017,.016),(0,.026),(-.017,.016),(-.020,-.008))],(105,205,95),1,False); F.dot(p[0]-q*.005,p[1]+q*.003,q*.007,(225,250,225),.9,False)
        0<=s<.45 and (burst(F,J,X,.64,z,s/.45,1,.42,4),[F.rib([J(X+d_*(.05+.02*i)+.02*math.sin(v*9),.62+.95*v*min(1,s/.16),z)[0] for v in np.linspace(max(0,s*2-.3),1,9)],J(0,1,z)[1]*.018,(150,235,150),1-s/.45,False) for i in range(3) for d_ in (-1,1)])
        s>.1 and gl_(F,J,.50,1.45,z,.32,.45*max(.35,1-s*.4),(130,225,150)); s>0 and [F.dot(*J(X+.34*math.sin(i*2.1)+.04*math.sin(f*3+i),.70+.9*((f*.35+i*.23)%1),z)[0],J(0,1,z)[1]*.010,(150,240,170),.8*(1-((f*.35+i*.23)%1)),False) for i in range(9)]
    c.F(fx); 0<=s<.3 and c.post(lambda V:_shk(V,7*math.exp(-s*9),f))
def _shk(V,a,t): n=int(t*25); V.out[:]=cv2.warpAffine(V.out,np.float32([[1,0,a*math.sin(n*2.4)],[0,1,a*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)
MX,MZ=.35,6.2
CROWD=(('dizi',-.95,6.75,-4.6,8.0,'bao'),('shou',1.62,6.7,GX,10.6,'zd'),('mai3',-.35,7.15,GX-.6,10.8,0),('fei',1.02,7.2,GX+.4,11.2,'bao'),('mai5',-1.75,6.35,-5.6,7.2,'zd'),('shu',2.45,6.35,5.6,7.4,'bao'),('dizi',2.0,7.5,GX+.2,11.8,0),('shou',-1.5,7.6,-5.2,9.0,'bao'),('mai3',3.3,7.1,6.6,8.2,0),('dizi',-2.7,7.2,-6.6,8.2,0),('mai5',.40,7.9,GX-.2,12.2,0))
rb=np.random.RandomState(7); BINGS=[]
for row_,(n_,y_,w_) in enumerate(((8,.02,1.75),(7,.25,1.40),(6,.47,1.05))):
    for q_ in range(n_): BINGS.append((MX+(q_-(n_-1)/2)*(w_/max(1,n_-1))+rb.uniform(-.03,.03),y_+rb.uniform(-.02,.03),MZ-.42-.02*row_+rb.uniform(-.02,.02),rb.uniform(-.5,.5)))
BINGS.append((MX+.01,1.46,MZ-.10,.12))
@tk(1,0,1,1,'YM',DAWN,[(1,0,R_(.0,1.5,2.5,.30,.98,6.2,1390),3.7),(1,.26,R_(.02,1.5,2.4,.32,1.0,6.2,1390),3.8),(1,.55,R_(.05,1.75,.2,.38,1.35,6.6,1340),6.0),(1,1,R_(.12,1.65,1.3,.36,1.15,6.4,1360),5.0)])
def _(c): # 你学他伸手等着，等来一院子人
    f=c.T; A=T(1,.27); st=lambda i:A+.05*i; m=c.S
    c.M('you',MX,MZ,sit=True,eyes='closed' if f<T(1,.15) else 'open' if f<A-.06 else 'wide' if f<T(1,.93) else 'half',look=(5,2) if f<A-.06 else (0,-5) if f>T(1,.80) else (0,0),mouth='flat' if f<A else 'o' if f<T(1,.72) else 'smile',armR=-1.35,eR=-.2,handR=None,armL=-.5,eL=-1.1,tilt=.07*(f>T(1,.15))*(f<A))
    for i,(n,X,Z,x0,z0,h) in enumerate(CROWD):
        u=min(1,max(0,(f-st(i))/.75)); e=1-(1-u)**2; x,z=x0+(X-x0)*e,z0+(Z-z0)*e; go=0<u<1; fl=X>MX
        if u<=0: continue
        arm=-1.45 if h else -2.0-.35*math.sin(f*11+i*1.7); c.M(n,x,z,walk=go,run=1,flip=fl,eyes='happy' if i%2 else 'open',mouth='grin' if i%3 else 'talk',armR=-.6 if go else arm,eR=-.25,handR=dai if h=='bao' else zd(-150,-1.45) if h=='zd' else None,lean=.14,y=.05*abs(math.sin(f*8+i))*(u>=1)); u>=1 and i in (0,1,4,5,8) and c.B(51,x,z,a=min(1,(f-st(i)-.75)/.2))
    for k,(x,y,z,r) in enumerate(BINGS): # 饼一个个飞过来，把人埋住
        t0=T(1,.47)+k*.052 if k<21 else T(1,.84); u=(f-t0)/.34; s_=-1 if k%2 else 1
        if u<=0: continue
        u=min(1,u); X=x+s_*1.5*(1-u); Y=y+(1-u)*.9+.75*math.sin(math.pi*u)*(u<1); c.P('bing',X,z,.92,y=Y,fl=0,key=-.10-.004*k,rot=r+s_*5*(1-u))
    def g(F,J):
        for i,(n,X,Z,x0,z0,h) in enumerate(CROWD):
            u=(f-st(i))/.75; .2<u<1.3 and puff(F,J,x0+(X-x0)*min(1,u),min(x0,z0) if 0 else Z-.05,(u-.2)/1.1,-.5 if X>MX else .5,5,.8,20+i)
        v=f-A; 0<=v<.35 and lines(F,1-v/.35,int(f*25),J(GX,1.4,10.4)[0]) if 0 else None
    c.F(g); v=f-A; 0<=v<.5 and c.post(lambda V:_shk(V,9*math.exp(-v*7),f))
def XL(c,a,D,x=XX,z=PZ+.15,**o): # 巡山师兄左手刀
    h=o.pop('handL',zd(D,a) if D is not None else None); c.M('xun',x,z,flip=True,armL=a,handL=h,**dict(dict(armR=-.15,eL=-.25,mouth='flat'),**o))
@tk(2,0,5,1,'HX',DAWN,[(2,0,R_(-1.6,1.9,.2,-.8,1.8,8,1330),7.5),(3,.4,R_(-.6,1.6,2.4,.2,1.35,PZ,1380),5.2),(5,.2,R_(-.1,1.5,3.1,.35,1.2,PZ,1400),4.4),(5,1,R_(.0,1.48,3.3,.4,1.15,PZ,1400),4.2)],fade=.45)
def _(c):
    x,z,_,w,d=way(c,(2,.1,-5.4,7.0),(3,.75,-.75,PZ-.1)); up=c.on(4,.15,.35); g=c.on(5,.55,.35); bl=c.on(5,.45,.3); ate=c.T>T(5,.98)
    c.M('you',x,z,walk=w,eyes='open' if c.T<T(4) else 'happy',mouth='o' if has(c,4,0,.6) else 'smile' if c.T>T(4,.6) else 'flat',armL=-.2-.9*c.on(4,.6,.4),tilt=.05)
    XL(c,-.25-1.0*bl,-30-110*bl,eyes='happy',mouth='grin',armR=-.25-1.05*up,eR=-.35,handR=dai,walk=False,tilt=-.06*up); a=c.on(3,.1,.3); a>0 and c.B(1,XX,PZ+.15,a=a)
    if c.T>T(4): c.F(lambda F,J:[F.rib([J(XX-.55+.07*i+.04*math.sin(c.t*3+i+v*5),1.15+.35*v,PZ-.1)[0] for v in np.linspace(0,1,12)],J(0,1,PZ)[1]*.02,PALE,.5*up,False,ta=.4,tb=.6) for i in range(3)])
def foesw(t): # 第 6 段：三个回合，每回合木剑被磕飞。返回 回合里 0~1，第几回合
    d=(T(6,.80)-T(6))/3; i=min(2,int((t-T(6))/d)); return min(1,(t-T(6)-i*d)/d),i
def sw6(t):
    u,i=foesw(t); s0=(-1.35,1.25); s1=(.30,1.15)
    if u<.18: return s0[0],s0[1],0.
    if u<.48: k=((u-.18)/.30)**1.4; return s0[0]+(s1[0]-s0[0])*k,s0[1]+(s1[1]-s0[1])*k+.15*math.sin(math.pi*k),0.
    k=(u-.48)/.52; q=[(-1.6,.05),(-1.3,.05),(-1.9,.05)][i]; return s1[0]+(q[0]-s1[0])*k,max(.07,s1[1]+1.9*k-2.95*k*k),k*13
@tk(6,0,6,1,'HX',DAY,[(6,0,R_(-.75,1.5,2.9,-.45,1.25,PZ,1390),4.8),(6,1,R_(-.75,1.5,3.1,-.45,1.2,PZ,1390),4.6)])
def _(c):
    u,i=foesw(c.T); over=c.T>T(6,.80); hit=.48; cst=u>.08 and u<.5 and not over
    YO(c,cast=0,armR=-1.6 if cst else (.5 if u<.08 else -.35),eR=-.05 if cst else -1.9 if u<.08 else -.7,stR=1.15 if cst else 1.,lean=.16 if cst else -.14*(u>.5),hy=9 if cst else 5,handR=jue if not over else None,eyes='angry' if cst else 'wide' if u>hit and not over else 'half' if over else 'open',mouth='teeth' if cst else 'o' if u>hit and not over else 'flat',sweat=i>0,brow=0)
    a,D=UP if u<.36 else mixp(UP,LOW,ease((u-.36)/.16)) if u<.56 else mixp(LOW,UP,ease((u-.66)/.3)); a,D=(a,D) if not over else mixp(UP,REST,c.on(6,.82,.3)); XL(c,a,D,eyes='open' if u<.5 else 'happy',mouth='grin' if u>.5 else 'smile',lean=.10*(.40<u<.6),hy=7*(.36<u<.62),eL=-.2 if .4<u<.6 else -.6)
    if not over: x,y,r=sw6(c.T); SW(c,x,y,r=r)
    else: SW(c,-1.9,.07,fl=0)
    d=(T(6,.80)-T(6))/3; th=T(6)+(i+hit)*d
    def f(F,J):
        k=J(0,1,PZ)[1]; not over and u<.6 and u>.18 and trail(F,[J(*sw6(max(T(6)+i*d,c.T-j*.012))[:2],PZ-.1)[0] for j in range(14,-1,-1)],k,w=.13); s=c.T-th; 0<=s<.36 and burst(F,J,.30,1.15,PZ-.2,s/.36,-1,.75,i+3); 0<=s<.5 and puff(F,J,XX-.3,PZ-.1,s/.5,-.4,5,.8,i)
        if .36<u<.60 and not over: F.rib([J(XX-.45-1.0*math.sin(v),1.0+1.0*math.cos(v),PZ-.05)[0] for v in np.linspace(.0,2.1*ease((u-.36)/.16),16)],k*.13,(170,225,235),.75*(1-ease((u-.5)/.1)),False,ta=.9,tb=.1)
    c.F(f); s=c.T-th; 0<=s<.25 and c.post(lambda V:shake(V,8*math.exp(-s*9),c.T))
def shake(V,a,t): n=int(t*25); V.out[:]=cv2.warpAffine(V.out,np.float32([[1,0,a*math.sin(n*2.4)],[0,1,a*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)
@tk(7,0,7,1,'TP',TPN,[(7,0,R_(-.4,1.4,-.5,-.7,1.1,3.4,1400),4),(7,1,R_(-.7,1.38,.4,-.8,1.1,3.4,1400),3.2)],fade=.45)
def _(c): # 吃一颗，瓶里还剩一颗，化开
    e=c.on(7,.12,.35); m=c.on(7,.42,.18); q=c.on(7,.55,.4); c.M('you',-.9,3.5,y=.45,sit=True,eyes='open' if c.u<.38 else 'closed',mouth='o' if .34<c.u<.46 else 'flat',armR=-.8-1.1*e*(1-m),eR=-.9-.7*e*(1-m)-.3*m,handR=danh() if c.u<.42 else None,armL=-.8,eL=-.9-.3*m,handL=pg_(-.8) if c.u<.5 else None,tilt=-.08*e*(1-m)); c.F(lambda F,J:(gather(F,J,-.9,3.42,c.t,q,.95),gl_(F,J,-.9,.95,3.4,.35,.6*q,GOLD)))
# ================= 二 · 第二天 =================
def hov(t): return .15+.10*math.sin(t*1.7),1.42+.07*math.sin(t*2.6)
@tk(8,0,10,1,'HX',DAY,[(8,0,R_(-.9,1.6,2.0,-.35,1.35,PZ,1380),5.6),(9,.2,R_(-.4,1.6,2.3,.6,1.5,8.2,1380),5.8),(10,.0,R_(-.9,1.5,2.6,-.6,1.45,PZ,1390),5),(10,1,R_(-1.0,1.42,3.3,-.85,1.4,PZ,1400),4.3)],fade=.5)
def _(c):
    f=c.T; d=.62; n=int((f-T(8))/d); u=((f-T(8))/d)%1; go=f>T(9,.1); X,Z,_,W_,dd=way(c,(9,.30,XX,PZ+.15),(10,.6,-5.2,10.6))
    if not go: a,D=UP if u<.3 else mixp(UP,LOW,ease((u-.3)/.25)) if u<.6 else mixp(LOW,UP,ease((u-.62)/.35)); XL(c,a,D,eyes='happy',mouth='grin',hy=6*(.3<u<.6),lean=.08*(.3<u<.6))
    else: XL(c,-.2-1.2*has(c,9,.1,.32),-20-80*has(c,9,.1,.32),x=X,z=Z,walk=W_,eyes='wide' if f<T(9,.5) else 'open',mouth='o' if f<T(9,.5) else 'smile',look=(-3,-2),armR=-2.2+.3*math.sin(c.t*10) if f>T(9,.5) else -.3,L=(1.0,0))
    if f>T(9,.0): e=c.on(9,.02,.3); c.M('shou',-4.6,10.8,eyes='open',mouth='talk' if f<T(9,.5) else 'smile',armR=-2.4+.45*math.sin(c.t*11) if f<T(9,.7) else -.2)
    sx,sy=hov(c.T); dz=0
    if not go: q=ease((u-.28)/.22)-ease((u-.70)/.3); sx,sy=sx+.18-.45*q,sy-.15+.42*q; r=.5*q
    else: r=.06*math.sin(c.t*3); sy+=.62*c.on(9,.12,.6)
    SW(c,sx,sy,r=r); YO(c,armR=-1.55-.12*math.sin(c.t*3),eR=-.15,hy=5,eyes='open' if f<T(10,.35) else 'happy',brow=-.5 if f<T(10,.35) else 0,mouth='flat' if f<T(10,.35) else 'smile',look=(2,-4) if go else (0,0))
    def F_(F,J): k=J(0,1,PZ)[1]; h=lambda t:hov(t); trail(F,[J(*( (sx,sy) if j==0 else (sx-.02*j,sy-.004*j*math.sin(c.t*5))),PZ-.1)[0] for j in range(16,-1,-1)],k,a=.7,w=.11); gl_(F,J,sx,sy,PZ-.1,.34,.45); ring(F,J,HX0,PZ-.3,(c.t*.8)%1,.9,QI,.55); (not go) and .48<u<.75 and burst(F,J,sx+.35,sy+.1,PZ-.15,(u-.48)/.3*.9,1,.42,n)
    c.F(F_)
@tk(11,0,12,1,'HX',DAY,[(11,0,R_(-1.4,1.45,3.6,-1.5,1.2,PZ,1420),4),(12,1,R_(-1.6,1.4,4.2,-1.9,1.15,PZ,1430),3.3)])
def _(c): f=c.T; a=c.on(11,.22,.25)*(1-c.on(12,.12,.25)); r=c.on(11,.42,.4); YO(c,cast=0,armL=-1.05,eL=-1.0,armR=-1.1,eR=-1.0,handR=pg_(-1.1),eyes='open' if f<T(12,.4) else 'half',look=(2,5) if f<T(12,.4) else (4,-3),brow=.5*(f>T(12,.2)),tilt=.08*(f>T(12,.4))); SW(c,-3.2,.08,fl=0); a>0 and c.post(lambda V:palmd(V,0,a,40*(1-a),r))
# ================= 三 · 炼丹房 =================
def JIE(c,x=1.1,z=5.4,**o): c.M('jie',x,z,**dict(dict(flip=True,eyes='open',mouth='flat',armL=-.5,eL=-1.2,armR=-.5,eR=-1.2),**o))
def flame(c): c.F(lambda F,J:(gl_(F,J,LUX+.05,1.25,LUZ-.2,.55,.30+.08*math.sin(c.t*9)+.05*math.sin(c.t*23),GOLD),[F.dot(*J(LUX+.35*math.sin(i*2.1+c.t*.9),1.7+1.5*((c.t*.35+i*.23)%1),LUZ-.2)[0],J(0,1,LUZ)[1]*.013*(1-((c.t*.35+i*.23)%1)),AMB,.9*(1-((c.t*.35+i*.23)%1)),False) for i in range(8)]))
@tk(13,0,19,1,'DF',DFL,[(13,0,R_(-.2,1.8,-2.2,-.3,1.6,6,1280),7.5),(13,.9,R_(.0,1.6,-.6,.1,1.35,5.2,1320),5.6),(14,.6,R_(.5,1.45,.9,.7,1.15,5.2,1380),4.2),(15,1,R_(.45,1.45,1.0,.6,1.15,5.2,1380),4.1),(17,.0,R_(.1,1.5,.5,.25,1.2,5.1,1360),4.5),(18,1,R_(.2,1.48,.9,.35,1.2,5.1,1370),4.1),(19,1,R_(.5,1.45,1.0,.7,1.15,5.2,1380),4.1)],fade=.45)
def _(c):
    f=c.T; flame(c); x,z,_,w,d=way(c,(13,.0,-3.4,3.2),(14,.2,-.35,4.7)); cov=c.on(14,.35,.22)*(1-c.on(17,.5,.5)); sp=c.on(19,.15,.3); pn=f>T(17,.35)
    JIE(c,eyes='open' if f<T(14,.3) else 'half' if f<T(17) else 'wide' if f<T(18) else 'open' if f<T(19) else 'happy',mouth=say(c,(15,.02,.95),(19,.15,.9),e='flat' if f<T(18) else 'smile'),armR=-.5-.1*cov if cov>.3 else (-1.1-.12*math.sin(c.t*6) if f<T(14,.3) else -.45-.75*sp),eR=-1.7 if cov>.3 else -.8,armL=-.45 if cov>.3 else (-.6 if f<T(19) else -1.3*sp-.3),eL=-1.9 if cov>.3 else -.9,handL=fing(2) if sp>.6 else None,lean=-.10*cov,tilt=-.10*has(c,15,0,.9)+.06*(f>T(19)))
    c.M('you',x,z,walk=w,eyes='open' if not has(c,16,0,1) else 'wide',mouth=say(c,(16,.02,.96),(17,.02,.95),(18,.02,.9),e='smile'),armR=(-1.2-.35*math.sin(c.t*8)) if has(c,16,0,1) else (-1.15 if pn else -.15),eR=-.8,armL=(-1.1+.35*math.sin(c.t*8+1)) if has(c,16,0,1) else (-1.0 if pn else -.1),eL=-.9,handL=zhih if pn else None,handR=bih if pn else None,sweat=has(c,15,.5,1) or has(c,16,0,1))
    bub(c,1200,70,T(16,.02),T(16,.98),'zha','第32天',(x,z,1.95)); a=c.on(19,.22,.3)
    def v(V):
        strip(V,a,236,'还缺',84,640); [(ov(V,pic('emp',130,130,lambda g:[g.ln(np.array([[65+52*math.cos(t),65+52*math.sin(t)],[65+52*math.cos(t+.2),65+52*math.sin(t+.2)]]),5,'#3f8f78',.9,0,0) for t in np.arange(0,6.28,.42)],1.),820+i*150,150,a),ov(V,big('q'),828+i*150,150,a*.45*c.on(19,.35+.2*i,.2))) for i in range(2)]
    c.post(v)
# ================= 四 · 山路 =================
MATES=[('dizi',-4.2,8.4),('mai3',-5.6,9.8),('shou',3.6,8.2),('dizi',5.2,9.4),('mai5',-2.2,10.0),('shu',3.0,10.8),('dizi',7.2,10.6),('mai3',-7.6,11.0)]
@tk(20,0,22,1,'SJ',DAY,[(20,0,R_(-.4,1.9,-1.4,-.2,2.2,8,1290),6),(21,.2,R_(-.3,1.8,-.4,.0,2.0,8,1300),5.8),(22,1,R_(-.1,1.9,-.9,.1,2.0,9,1290),6.6)],fade=.45)
def _(c):
    f=c.T; x,z,_,w,d=way(c,(20,-.1,-.3,1.6),(21,.5,-.35,5.4),(21,.9,-.4,5.6)); c.M('you',x,z,walk=w,rear=f<T(21,.2),flip=has(c,22,.35,.7),eyes='open' if f<T(22,.3) else 'wide',mouth='flat' if f<T(22,.3) else 'o',armL=-1.0,eL=-.9,handL=zhih,look=(-3,0) if f<T(22,.5) else (3,0))
    for i,(n,X,Z) in enumerate(MATES):
        t0=T(21,-.15+.16*i); e=ease((f-t0)/.5)
        if f<t0: continue
        x0=X+(5 if X>0 else -5)*(1-min(1,(f-t0)/1.1)); wk=f<t0+1.1; wv=i%3==0; c.M(n,x0,Z,walk=wk,run=1,flip=X>0 if i%2 else X<0 if not wk else X>0,eyes='open' if i%3 else 'happy',mouth='talk' if (i+int(c.t*1.4))%3 else 'o',armR=-2.4+.4*math.sin(c.t*10+i) if wv and not wk else -1.15,eR=-.3 if wv else -.7,handR=None if wv else zhih,L=(1.02,0))
def fl_(t): # 御剑的路线：(x,y,z)
    if t<T(24,.2): k=ease((t-T(23,.75))/(T(24,.2)-T(23,.75))); return .95,.02+.34*k,5.6
    if t<T(25): k=min(1,(t-T(24,.2))/(T(24,1)-T(24,.2)))**1.8; return .95+7.5*k,.36+5.6*k,5.6+13*k
    k=ease((t-T(25,-.0))/(T(25,.50)-T(25))); return 7.5*(1-k)+.95,.02+.30+4.6*(1-k)**1.3-.30*ease((t-T(25,.5))/.25),5.6+10*(1-k)
@tk(23,0,25,1,'SJ',DAY,[(23,0,R_(-.1,1.6,.4,.1,1.5,6,1330),5.4),(24,.2,R_(.0,1.5,.6,.5,1.7,7,1320),5.4),(24,.95,R_(-.2,1.6,.0,1.6,2.6,9,1290),7),(25,.45,R_(.1,1.6,.1,.7,1.6,6.5,1310),5.8),(25,1,R_(.2,1.5,1.2,.75,1.25,5.8,1350),4.5)])
def _(c):
    f=c.T; x,z,_,w,d=way(c,(23,-.05,-4.6,4.6),(23,.62,.95,5.6)); on=f>=T(23,.72); off=f>T(25,.62); c.M('you',-.75,5.4,eyes='open' if not has(c,24,0,1) else 'wide',mouth='flat' if f<T(23,.5) else 'o' if f<T(25,.6) else 'smile',look=(3,-5) if has(c,24,.3,1) else (0,0),armL=-.9,eL=-.9,handL=zhih)
    for n,X,Z in (MATES[0],MATES[2],MATES[3],MATES[5]): c.M(n,X,Z,flip=X>0,eyes='open' if f<T(24) else 'wide',mouth='o' if has(c,24,.1,1) else 'smile',look=(0,-4) if has(c,24,.1,1) else (0,0),armR=-1.0,eR=-.7,handR=zhih)
    if not on: c.M('fei',x,z,walk=w,run=1,eyes='angry',mouth='teeth',armR=-.2)
    else:
        X,Y,Z=fl_(f); sc=1.; 
        if not off: c.P('fsw',X,Z-.03,1.,y=Y-.12,fl=0,key=.02,rot=.25*has(c,24,.2,1)) 
        gone=f>=T(24,.97) and f<T(25)
        if not gone:
            c.M('fei',X if not off else .95,Z,y=Y if not off else 0.,eyes='angry' if f<T(25) else 'happy',mouth='flat' if f<T(25) else 'grin',armR=-1.3 if has(c,24,.15,1) else (.3 if not off else -1.2),eR=-.3,armL=.5 if not off else -.1,hy=10 if not off else 2,lean=.16 if has(c,24,.1,1) else 0,flip=False if f<T(25) else not off,snap=f<T(25,.1) and f>=T(25))
            if f>=T(25): c.M('zhong',X+.75 if not off else 1.95,Z+.05,y=Y if not off else 0.,flip=True,eyes='wide' if not off else 'open',mouth='o' if not off else 'smile',armL=-2.2 if not off else .1,armR=-2.0 if not off else -.1,hy=8 if not off else 3,sweat=1,snap=f<T(25,.1))
    def F_(F,J):
        if on and not off and (f<T(24,.97) or f>=T(25)):
            lo=T(23,.75) if f<T(25) else T(25); P=[J(*[a+b for a,b in zip(fl_(max(lo,f-j*.018)),(0,-.02,0))])[0] for j in range(26,-1,-1)]; k=J(*fl_(f))[1]; sp=math.dist(fl_(f),fl_(max(lo,f-.06)))/.06; trail(F,P,k,a=.95*min(1,sp/2.5),w=.20); gl_(F,J,*fl_(f)[:2],fl_(f)[2]-.1,.55,.35)
        ring(F,J,.95,5.6,(f-T(23,.78))/.6,1.4,QI,.9); puff(F,J,.95,5.5,(f-T(24,.18))/.6,-.8,9,1.2,3); ring(F,J,.95,5.6,(f-T(25,.60))/.6,1.6,QI,.9); [puff(F,J,1.2,5.5,(f-T(25,.60))/.6,s,8,1.1,4+s) for s in (-1,1)]
        not on and [puff(F,J,-4+i*1.1,5.0,(f-T(23,.06+.1*i))/.5,-.4,4,.8,i) for i in range(5)]
    c.F(F_)
# ================= 五 · 药田 =================
def plants(c,gone=0,k='qyc'): [c.P(k,*plotpos(i),1.,fl=1) for i in range(gone,10)]
ZH=lambda c,x=-1.9,z=9.0,**o: c.M('zhong',x,z,**dict(dict(eyes='open',mouth='flat',armR=-.1,armL=.0),**o))
@tk(26,0,29,1,'YT',DAY,[(26,0,R_(-.8,1.2,3.4,-.9,.55,7.4,1380),4),(26,.9,R_(-.5,1.6,3.2,-.6,1.0,8.4,1380),5.6),(27,.85,R_(-1.2,1.6,4.0,-1.2,1.2,9,1400),4.8),(28,.3,R_(-1.1,1.6,3.9,-1.1,1.45,9,1390),5.1),(29,1,R_(-1.1,1.6,4.1,-1.1,1.45,9,1390),5)],fade=.45)
def _(c):
    f=c.T; plants(c); hug=c.on(27,.15,.35)*(1-c.on(28,.05,.4)); pt=c.on(28,.12,.3); no=.14*math.sin(c.t*9)*has(c,27,.3,.95)
    ZH(c,eyes='happy' if f<T(27) else 'half' if f<T(28) else 'open',mouth=say(c,(28,.05,.95),(29,.05,.95),e='smile' if f<T(27) else 'frown'),armR=-.2-1.35*hug-1.5*pt*(1-c.on(29,.0,.3))-.8*c.on(29,.1,.3),eR=-.2 if hug>.3 else -.5,armL=.1+1.2*hug,eL=.3 if hug>.3 else -.6,tilt=no,hy=8*hug)
    c.M('you',-.55,9.0,flip=True,eyes='open',mouth=say(c,(27,.0,.25),e='flat'),armL=-.95,eL=-.9,handL=zhih,brow=.4*(f>T(28)),look=(0,0)); f<T(27) and c.M('fei',1.1,9.1,flip=True,eyes='happy',mouth='grin',armR=-1.2)
    a1=c.on(28,.22,.3)*(1-c.on(28,.94,.15)); a2=c.on(29,.06,.25)*(1-c.on(29,.95,.12))
    def v(V):
        if strip(V,a1,216,'坊市药铺 · 十株一起收',70,1100): row(V,'stone',8,1345,212,118,a1,lambda i:(ease(c.at(28,.34+.05*i)/.16),0))
        if strip(V,a2,216,'拆开卖',70,1420): u=c.on(29,.22,.4); q=c.on(29,.55,.3); row(V,'q',10,1185,212,130,a2,lambda i:(1. if i>1 else 1-u,(190*u if i<2 else 0)+5*math.sin(c.t*5+i)*q*(i>1)))
    c.post(v)
@tk(30,0,35,1,'YT',DAY,[(30,0,R_(-1.15,1.5,4.6,-1.15,1.4,9,1400),4.5),(31,1,R_(-1.2,1.48,4.9,-1.2,1.25,9,1400),4.2),(32,.4,R_(-1.1,1.42,5.4,-1.05,1.05,9,1420),3.7),(34,1,R_(-.9,1.42,5.5,-.8,1.1,9,1420),3.6),(35,.75,R_(-.7,1.5,5.0,-.5,1.28,9,1400),4.1),(35,1,R_(-.7,1.5,4.95,-.5,1.28,9,1400),4.1)])
def _(c):
    f=c.T; plants(c); ok=f>=T(31); sh=.18*math.sin(c.t*16)*has(c,31,0,1.6); lk=f>T(32); bg=c.on(32,.35,.3)
    ZH(c,x=-1.9+.12*ok,eyes='open' if f<T(30,.8) else 'wide' if not ok else 'happy' if f<T(32) else 'open' if f<T(33,.6) else 'half',mouth='flat' if not ok else 'grin' if f<T(32) else 'flat' if f<T(34) else 'o',armR=(-1.45+sh) if ok and f<T(32) else -.15,eR=-.2 if ok and f<T(32) else -.5,armL=-1.3+sh if ok and f<T(32) else 0,hy=5*ok*(f<T(32)),look=(4,5) if lk and f<T(35) else (0,0),lean=.12*lk*(f<T(35)))
    c.M('you',-.62,9.0,flip=True,eyes='open' if f<T(33) else 'half' if f<T(35) else 'open',mouth=say(c,(30,.05,.95),e='smile' if f<T(33) else 'flat'),armR=-1.5+.10*math.sin(c.t*7) if f<T(31) else (-1.4+sh if f<T(32) else -.9*bg-.1),eR=-.3 if f<T(32) else -1.2,handR=fing(5) if f<T(30,.9) else dkk if bg>.4 else None,armL=-.1 if f<T(32) else -.9*bg,eL=-1.1,look=(0,0) if f<T(33) or f>T(35) else (2,6),sweat=has(c,33,.3,1) or has(c,34,0,1),tilt=.08*has(c,33,0,2))
    a=c.on(30,.34,.3)*(1-c.on(30,.97,.12)); p=c.on(33,.42,.25)*(1-c.on(35,.0,.25))
    def v(V):
        if strip(V,a,216,'十株一起 · 比药铺多一块',70,1220): row(V,'stone',9,1285,212,118,a,lambda i:(ease(c.at(30,.40+.035*i+(.10 if i==8 else 0))/.14),18*c.on(30,.78,.15)*(1-c.on(30,.88,.15)) if i==8 else 0))
        p>0 and kit.palm(V,1,False,p,40*(1-p))
    c.post(v); bub(c,1180,80,T(35,.04),T(35,.98),'d25','第25天',(-.62,9.0,1.95))
@tk(36,0,42,1,'DF',DFL,[(36,0,R_(-.2,1.6,-.9,-.1,1.4,5.2,1320),6),(36,.95,R_(.2,1.48,.8,.35,1.2,5.1,1370),4.2),(38,.5,R_(.1,1.5,.6,.2,1.42,5.1,1340),4.5),(42,1,R_(.0,1.52,.3,.1,1.48,5.1,1330),4.8)],fade=.45)
def _(c):
    f=c.T; flame(c); x,z,_,w,d=way(c,(36,.1,-3.4,3.6),(36,.85,-.35,4.7)); b1=c.on(38,.15,.2); b2=c.on(38,.55,.2); c.M('you',x,z,walk=w,run=w,eyes='open' if f<T(40) else 'happy',mouth=say(c,(37,.03,.96),(42,.05,.9),e='smile'),armR=-1.3-.15*math.sin(c.t*7) if has(c,37,0,1) else -1.15,eR=-.5 if has(c,37,0,1) else -.9,handR=bih if f>T(38) else None,armL=-1.0,eL=-.9,handL=zhih,tilt=.05*math.sin(c.t*6)*has(c,38,.2,1))
    JIE(c,eyes='open' if f<T(37,.6) else 'half' if f<T(38) else 'happy',mouth=say(c,(38,.05,.95),(39,.0,.9),e='flat' if f<T(38) else 'smile'),armR=-.5-1.4*(b1-b2)-.2,eR=-.4,armL=-.4-1.3*b2*(1-c.on(39,.6,.3)),eL=-.5 if b2>.3 else -1.2,handR=fing(1) if b1-b2>.4 else None,look=(0,-3) if has(c,37,.4,1) else (0,0))
    a=c.on(39,.02,.3)*(1-c.on(42,.0,.2)); m=c.on(42,.08,.3)
    def v(V):
        if strip(V,a,300 if f<T(41) else 360,None,60,1430):
            for lab,n,i0,t0 in (('师姐',2,0,(38,.9)),('缺三株',3,2,(39,.05)),('缺五株',5,5,(39,.5))):
                e=c.on(*t0,.25); X=sum(558+(i0+i)*134 for i in range(n))/n; e>0 and (txt(V,lab,X,110,44,a*e,'#7a2c20'),[ov(V,big('q'),558+(i0+i)*134-57,150,a*e) for i in range(n)])
            u=c.on(40,.35,.4); u>0 and f<T(41) and (ov(V,pic('brk',1320,40,lambda g:g.ln(cr([[10,8],[40,26],[640,24],[660,36],[680,24],[1280,26],[1310,8]],4),5,'#3f8f78',1,0,0),1.),496,278,a*u),txt(V,'正好十株',1156,338,44,a*u,'#2a5a4c'))
            [ov(V,big('stone'),558+i*134-60,290,a*ease(c.at(41,.15+.06*i)/.15)) for i in range(10)] if f>T(41) else None
        mapp(V,m,(c.T-T(42,.3))/(T(42,1)-T(42,.3)))
    c.post(v)
BUY=(('jie',.35,9.0,2),('mai3',1.35,9.1,3),('mai5',2.4,9.0,5))
@tk(43,0,49,1,'YT',AFT,[(43,0,R_(.6,1.9,1.4,.4,1.3,8.6,1330),7.3),(43,.9,R_(.2,1.8,2.2,.1,1.15,8.6,1360),6.6),(44,.75,R_(.6,1.6,3.0,.7,1.05,8.8,1380),5.9),(45,.7,R_(.2,1.65,2.5,.2,1.4,8.8,1370),6.4),(49,1,R_(.2,1.62,2.9,.2,1.25,8.8,1370),6)],fade=.5)
def _(c):
    f=c.T; tkn=sum(f>T(44,.18+.07*i) for i in range(10)); plants(c,tkn); ds=c.on(46,.3,.5)
    ZH(c,x=-2.5,eyes='open' if f<T(46) else 'happy',mouth='smile' if f<T(49,.5) else 'grin',tilt=.2*abs(math.sin(c.at(49,.1)*8))*has(c,49,.1,.6),armR=-.6*has(c,44,0,1)-.1,eR=-1.0)
    c.M('you',-1.15,8.95,flip=has(c,46,0,.9),eyes='open' if f<T(49) else 'happy',mouth=say(c,(45,.05,.9),(46,.03,.95),(47,.03,.95),(48,.03,.95),e='smile'),armR=-1.3-.2*math.sin(c.t*6) if has(c,45,0,3) else (-1.7 if has(c,48,0,1) else -.1),eR=-.5 if not has(c,48,0,1) else -.15,armL=-.1 if f<T(47) else (.5 if has(c,48,0,1) else -.5),eL=-1.0,fR='palm' if has(c,48,0,1) else 'open',tilt=.09*math.sin(c.t*8)*has(c,48,.5,1))
    for j,(n,X,Z,m) in enumerate(BUY):
        x,z,_,w,d=way(c,(43,.05+.1*j,6.2+j*.8,8.9),(43,.75+.1*j,X,Z)); pick=has(c,44,.1,.85); got=f>T(44,.55+.1*j); nd=has(c,49,.05+.22*j,.40+.22*j)
        c.M(n,x,z,walk=w,flip=True,eyes='half' if pick else 'happy' if f>T(49) else 'open',look=(0,6) if pick else (0,0),mouth='flat' if f<T(45) else 'smile',hy=17*pick,lean=.28*pick,armR=-.9 if pick or got else -.1,eR=-.3 if pick else -1.1,armL=-.8*pick-.1,handR=qych(min(3,m)) if got else None,tilt=.30*abs(math.sin(c.at(49,.05+.22*j)*9))*nd+.06*has(c,45,.2,1)*math.sin(c.t*4+j))
    a=c.on(45,.45,.3)*(1-c.on(48,.0,.2))
    def v(V):
        if strip(V,a,250,None,62,1430): u=c.on(46,.35,.4); r_=c.on(47,.25,.3); [ov(V,big('stone'),555+i*124+(-25*u if i<9 else 60*u)-60,172-(16*math.sin(math.pi*r_) if i==9 else 0),a) for i in range(10)]; txt(V,'十块灵石',1180,118,46,a*(1-u)); u>0 and (txt(V,'师兄 · 九块',1010,118,46,a*u,'#7a2c20')); r_>0 and txt(V,'跑腿 · 一块',1735,118,42,a*r_,'#2a5a4c')
    c.post(v)
@tk(50,0,52,1,'YT',AFT,[(50,0,R_(-1.0,1.5,5.2,-1.05,1.2,9,1410),3.9),(51,.9,R_(-1.0,1.48,5.4,-1.0,1.2,9,1410),3.7),(52,.8,R_(.0,1.6,4.4,.3,1.45,9,1390),4.4),(52,1,R_(.25,1.6,4.7,.35,1.45,9,1390),4.3)])
def _(c):
    f=c.T; [c.M(n,X,Z,flip=True,eyes='happy',mouth='smile',armR=-.9,eR=-1.1,handR=qych(min(3,m)),tilt=.04*math.sin(c.t*3+X)) for n,X,Z,m in BUY]; ZH(c,x=-2.5,eyes='happy',mouth='grin',armR=-.9,eR=-1.0,handR=stn(3)); a=c.on(50,.28,.25)*(1-c.on(52,.0,.25)); two=c.on(51,.30,.12)
    c.M('you',-1.1,8.95,eyes='open' if f<T(51,.3) else 'happy',mouth='flat' if f<T(51,.3) else 'grin',armL=-1.0,eL=-1.0,armR=-1.0,eR=-1.0,look=(2,5) if f<T(52) else (3,-2)); a>0 and c.post(lambda V:kit.palm(V,2 if two>.5 else 1,False,a,40*(1-a)-14*math.sin(math.pi*two))); b=c.on(52,.12,.3); b>0 and c.B(20,.35,9.0,a=b*(1+.10*math.sin(c.t*6)*b))
def namesheet(V,a,u1,u2): # 下个月要用的药；再展开一折，后头三个名字
    if a<=.01: return
    sheet(V,a,560,470+int(210*u2),1270,60); txt(V,'下月用药',1550,120,52,a,'#7a2c20')
    for i,(n,q) in enumerate((('青叶草','四株'),('紫穗草','六把'),('红果参','两支'),('止血草','十把'))): e=ease(u1*4.5-i); y=205+i*72; e>0 and (txt(V,n,1450,y,44,a*e),txt(V,q,1670,y,44,a*e,'#2a5a4c'))
    if u2>.25: ov(V,pic('zhel',520,10,lambda g:g.ln(np.array([[8.,5],[510,5]]),3,'#b9a888',1,0,0),1.),1290,500,a); [txt(V,n,1400+i*150,610,46,a*ease(u2*4-1-i),'#2a2420') for i,n in enumerate(('孙师姐','李师兄','赵师兄'))]
@tk(53,0,57,1,'YT',AFT,[(53,0,R_(.0,1.6,1.4,-.1,1.35,5.6,1340),5),(53,.95,R_(.1,1.5,1.9,.1,1.2,5.4,1370),4),(54,.5,R_(.6,1.48,2.0,.75,1.2,5.4,1370),3.9),(55,1,R_(.6,1.48,2.1,.75,1.2,5.4,1370),3.9),(56,.3,R_(.2,1.45,2.2,.25,1.15,5.4,1380),3.6),(57,1,R_(.25,1.42,2.6,.3,1.12,5.4,1390),3.2)])
def _(c):
    f=c.T; x,z,_,w,d=way(c,(53,-.1,-.4,7.0),(53,.40,-.45,5.6)); X,Z,_,W_,_=way(c,(53,.15,2.9,8.4),(53,.72,.85,5.65)); g=c.on(53,.72,.25); got=f>T(53,.93); pt=c.on(56,.35,.3)*(1-c.on(57,.0,.3)); wr=has(c,57,.0,1)
    c.M('you',x,z,walk=w,rear=False,flip=f<T(53,.40),eyes='open' if f<T(55) else 'wide' if f<T(56) else 'open' if f<T(57,.3) else 'happy',mouth=say(c,(56,.1,.9),e='o' if has(c,55,0,1) else 'smile'),armL=-1.0 if got else -.1,eL=-1.0,handL=zhih if got else None,armR=-.1-1.35*pt,eR=-.25 if pt>.3 else -.5,handR=fing(1) if pt>.4 else None,look=(2,4) if has(c,54,0,1) or has(c,55,0,1) else (0,0)); JIE(c,X,Z,walk=W_,run=W_,eyes='happy' if f<T(56) else 'open' if f<T(57) else 'happy',mouth=say(c,(57,.02,.7),e='smile' if f<T(56) else 'flat'),armR=-.25-1.0*g*(1-c.on(54,.0,.3)),eR=-.3,handR=zhih if not got else None,armL=-.2 if f<T(56) else -.5-.5*wr,eL=-.6-.5*wr,handL=people.vase if f>T(55,.9) else None,tilt=.2*abs(math.sin(c.at(57,.05)*8))*has(c,57,.02,.35))
    a=c.on(54,.10,.3)*(1-c.on(56,.0,.2)); c.post(lambda V:namesheet(V,a,(c.T-T(54,.2))/(T(54,1)-T(54,.2)),c.on(55,.15,.4)))
# ================= 六 · 生意找上门 =================
YMC=R_(-.2,1.65,1.2,.1,1.35,7.6,1340)
def GATE(c,n,**o): pass
@tk(58,0,58,1,'YM',DAY,[(58,0,R_(-.4,1.7,.7,-.1,1.45,7.6,1330),6.4),(58,1,YMC,6)],fade=.5)
def _(c):
    c.M('you',-1.3,7.1,eyes='happy',mouth=say(c,(58,.55,.9),e='smile'),armR=-1.3*c.on(58,.5,.3)-.1,tilt=.05)
    for i,(n,X) in enumerate((('shou',.1),('dizi',1.1))): x,z,_,w,d=way(c,(58,.05+.08*i,5.5+i,6.9),(58,.60+.08*i,X,7.1+.1*i)); c.M(n,x,z,walk=w,flip=True,eyes='open',mouth='talk' if not w else 'smile',armR=-1.1,eR=-.8,handR=zhih)
@tk(59,0,59,1,'YM',AFT,[(59,0,YMC,6),(59,1,R_(-.1,1.7,.7,.4,1.4,7.6,1330),6.4)],fade=.25)
def _(c):
    c.M('you',-1.3,7.1,eyes='wide',mouth='o',sweat=1,armR=-1.3+.25*math.sin(c.t*9),armL=-1.2-.25*math.sin(c.t*9),eR=-.6,eL=-.6,tilt=.09*math.sin(c.t*7))
    for i,(n,X,Z) in enumerate((('shou',-.2,7.0),('dizi',.65,7.3),('mai3',1.4,6.9),('fei',2.2,7.3),('mai5',2.95,6.9),('dizi',3.7,7.3),('shu',4.4,6.9))): x=X+3.4*(1-ease(c.at(59,.02+.03*i)/.75)); c.M(n,x,Z,walk=c.at(59,.02+.03*i)<.7,run=1,flip=True,eyes='open' if i%2 else 'happy',mouth='talk' if (i+int(c.t*3))%2 else 'o',armR=-1.2-.9*(i%2)+.15*math.sin(c.t*8+i),eR=-.5,handR=zhih)
@tk(60,0,64,1,'YT',DAY,[(60,0,R_(-.8,1.8,1.9,-.9,1.1,8.6,1350),6.8),(61,.3,R_(-.9,1.4,4.4,-1.0,.85,8.8,1390),4.5),(62,.2,R_(-1.1,1.45,4.9,-1.15,1.1,9,1400),4.2),(64,.5,R_(-1.0,1.48,4.7,-1.0,1.15,9,1400),4.4),(64,1,R_(-.85,1.5,4.4,-.8,1.17,9,1390),4.7)],fade=.5)
def _(c):
    f=c.T; pk=sum((f>T(61,.45),f>T(61,.70))); [c.P('zhx',*plotpos(i),1.2,y=-.11,fl=0) for i in range(10) if not(i==6 and pk>0) and not(i==7 and pk>1)]
    x,z,_,w,d=way(c,(60,.0,3.4,8.9),(60,.85,-.55,8.95),(64,.45,-.55,8.95),(64,1.1,1.5,8.9)); pick=has(c,61,.15,.88); pay=c.on(62,.10,.25); psh=c.on(62,.42,.22); bk=f>T(62,.72); wk2=f>T(64,.45)
    c.M('you',x,z,walk=w,flip=not wk2,eyes='open' if f<T(62,.5) else 'wide' if f<T(63) else 'happy',mouth='flat' if f<T(62,.5) else 'o' if f<T(63) else 'smile',hy=17*pick,lean=.26*pick,look=(0,6) if pick else (0,0),armR=-.9 if pick else (-.1-1.15*pay*(1-psh*.45) if f<T(62,.85) else -.1),eR=-.35,handR=stn(1) if pay>.5 and not bk else None,armL=-.95 if pk or f>T(62) else -.1,eL=-1.1,handL=zhxh if pk else None,tilt=.06*(f>T(63)))
    ZH(c,eyes='happy' if f>T(63) or f<T(61) else 'open',mouth=say(c,(63,.02,.95),(64,.02,.6),e='smile'),armR=(-.1-1.35*psh*(1-c.on(62,.85,.25)) if f<T(63) else (-1.6 if has(c,63,.35,1) else -.3) if f<T(64) else -2.0-.3*math.sin(c.t*9)),eR=-.2 if psh>.3 and f<T(63) else -.45,fR='palm' if has(c,62,.3,1) else 'open',tilt=-.12*math.sin(c.t*9)*has(c,62,.35,.9),lean=.08*psh*(f<T(63)))
# ================= 七 · 执事 =================
def ZS(c,x=-.95,z=4.2,**o): c.M('zhishi6',x,z,**dict(dict(eyes='half',mouth='flat',armR=.15,armL=.1),**o))
@tk(65,0,67,1,'ZS',ZSL,[(65,0,R_(.2,1.6,-1.7,.0,1.45,4,1230),5.6),(65,.9,R_(.1,1.5,-.8,-.05,1.3,4,1260),4.9),(66,1,R_(.0,1.48,-.4,-.05,1.3,4,1280),4.5),(67,1,R_(.0,1.45,-.1,.0,1.25,4,1290),4.3)],fade=.45)
def _(c):
    f=c.T; k=c.on(67,.45,.4); zs_door(c.w,k,c.out); x,z,_,w,d=way(c,(65,.05,.1,8.2),(65,.85,.80,4.0)); X,Z,_,W_,dd=way(c,(67,.05,-.95,4.2),(67,.40,-.45,4.75),(67,.80,-.45,4.75),(67,1.05,-.85,4.2)); cl=has(c,67,.30,.80)
    if k<.9: [c.M(n,(c.t*.75+i*2.1)%6.5-3.2,6.6+.5*i,walk=True,eyes='happy',mouth='talk',handR=zhih,armR=-1.0,L=(1.1,0)) for i,n in enumerate(('dizi','mai3','shou'))]
    c.M('you',x,z,walk=w,flip=f>T(65,.7) or not w,eyes='open' if f<T(66) else 'wide',mouth=say(c,(67,.0,.28),e='flat' if f<T(67,.5) else 'o'),sweat=f>T(66),armR=-1.0*has(c,67,0,.35)-.1+.1*math.sin(c.t*9)*has(c,67,0,.35),eR=-.6,armL=-.1,hy=4*(f>T(67,.5))); ZS(c,X,Z,walk=W_,rear=cl,eyes='half',mouth=say(c,(66,.03,.95)),armR=-1.5*c.on(65,.05,.2)*(1-c.on(65,.6,.2))+.15 if f<T(66) else (-1.0 if has(c,66,.1,.8) else -1.5 if cl else .1),eR=-.3,armL=-1.5 if cl else .1,look=(4,-1) if has(c,66,0,1) else (0,0))
    h=c.T-T(67,.55); 0<h<.3 and c.post(lambda V:shake(V,5*math.exp(-h*10),c.T))
@tk(68,0,73,1,'ZS',ZSC,[(68,0,R_(-.1,1.45,.2,-.15,1.2,4,1330),4),(68,.8,R_(-.2,1.4,.8,-.2,1.12,4,1370),3.4),(70,.5,R_(.2,1.42,1.0,.35,1.18,4,1380),3.2),(71,1,R_(.3,1.4,1.2,.45,1.12,4,1390),3),(72,.6,R_(.0,1.45,.6,-.02,1.2,4,1350),3.6),(73,1,R_(.0,1.48,.0,.0,1.25,4,1310),4.2)])
def _(c):
    f=c.T; ex=c.on(73,.55,.5); zs_door(c.w,1-ex*.8,c.out); dr=c.on(68,.15,.5); of=c.on(69,.05,.3); on=f>T(68,.25); D=-25-75*dr-12*of; arm=-.3-.95*dr
    ZS(c,-.75,4.1,eyes='half' if f<T(69) else 'open' if f<T(70) else 'half' if f<T(72) else 'open' if f<T(73,.5) else 'happy',mouth=say(c,(69,.02,.95),e='flat' if f<T(73,.5) else 'smile'),armR=arm,eR=-.4,handR=jian(D-arm*DEG) if on else None,armL=-.9 if has(c,69,.0,1) else -.2,eL=-1.4,lean=.14*of*(1-c.on(70,.0,.3)),look=(3,-2) if has(c,69,.5,1) else (0,0))
    lf=c.on(70,.12,.2)*(1-c.on(70,.62,.2)); wd=c.on(71,.35,.25)*(1-c.on(72,.0,.25)); ask=f>T(72); x,z,_,w,d=way(c,(73,.35,.75,4.0),(73,1.1,.15,6.0)); g_=f>T(73,.35)
    c.M('you',x,z,walk=w,flip=True,rear=g_ and w,eyes='wide' if f<T(69) else 'open' if not has(c,71,.3,1) else 'half',mouth='o' if f<T(69) or has(c,70,.1,.6) else say(c,(72,.05,.95),(73,.02,.5),e='flat' if f<T(73) else 'smile'),armR=-.1-2.0*lf-1.1*wd-(1.0 if ask else 0),eR=-.25 if lf>.3 else -.9,handR=fing(1) if lf>.4 else muj if wd>.4 else bih if ask else None,armL=-.1-(1.0 if ask else 0),eL=-1.0,handL=zhih if ask else None,look=(2,5) if has(c,71,.3,1) else (0,0),sweat=has(c,70,.4,1) or has(c,71,0,.6),tilt=.10*math.sin(c.t*9)*has(c,70,.6,1))
    def F_(F,J): # 旧剑抽出来闪一下
        s=(f-T(68,.35))/.7; p,k=J(-.1,1.1,3.95); 0<s<1 and [F.rib([p+k*q*np.array([math.cos(v),math.sin(v)]) for q in np.linspace(-.40*math.sin(math.pi*s),.40*math.sin(math.pi*s),13)],k*.045*math.sin(math.pi*s),PALE,.95,False,ta=.5,tb=.5) for v in (.1,1.67)]
    c.F(F_)
# ================= 八 · 拉万小山入伙 =================
def duo(c,yo={},wa={}): # 炕上两个人，中间摊着账本
    c.P('ce',-.2,3.22,1.25,y=.46,fl=0,key=-.1); c.M('you',-1.05,3.5,y=.45,sit=True,**dict(dict(eyes='open',mouth='smile',armR=-.7,eR=-.9,armL=-.6,eL=-1.0),**yo)); c.M('wan',.68,3.5,y=.45,sit=True,flip=True,**dict(dict(eyes='open',mouth='smile',armR=-.7,eR=-.9,armL=-.6,eL=-1.0),**wa))
@tk(74,0,76,1,'TP',TPN,[(74,0,R_(-.2,1.55,-1.6,-.1,1.3,3.5,1330),5.1),(74,1,R_(-.2,1.42,-.4,-.18,1.18,3.4,1380),3.9),(75,1,R_(-.2,1.42,-.3,-.18,1.25,3.4,1380),3.8),(76,1,R_(-.2,1.4,.0,-.18,1.2,3.4,1390),3.5)],fade=.45)
def _(c):
    f=c.T
    if f<T(74,.62): x,z,_,w,d=way(c,(74,.0,3.0,2.0),(74,.5,.3,2.6)); c.M('you',x-.75,z,walk=w,flip=True,eyes='happy',mouth='talk',armR=.9,eR=-.2,armL=-.4); c.M('wan',x,z+.05,walk=w,flip=True,eyes='wide',mouth='o',armL=-1.4,armR=-1.2,eL=-.2)
    else: t_=has(c,75,.0,.5); duo(c,dict(eyes='open' if t_ else 'happy',mouth=say(c,(75,.5,.95),(76,.1,.8)),armR=-1.2-.2*math.sin(c.t*6) if has(c,75,.5,1) else -1.1+.0*c.t if f>T(76,.3) else -.6,eR=-.5),dict(eyes='open' if f<T(76,.6) else 'happy',mouth='smile' if f<T(76,.6) else 'grin',armR=-1.0+.1*math.sin(c.t*10)*t_,eR=-.8,handR=bih if f<T(76) else None,tilt=.16*abs(math.sin(c.at(76,.6)*7))*has(c,76,.6,1)),)
    a=c.on(75,.10,.3)*(1-c.on(76,.02,.2)); b=c.on(76,.12,.3)*(1-c.on(76,.96,.1))
    def v(V):
        if strip(V,a,190,None,64,1240): txt(V,'万小山',960,118,52,a,'#7a2c20'); txt(V,'登记 · 跑腿',960,196,46,a); u=c.on(75,.5,.3); txt(V,'你',1580,118,52,a*u,'#7a2c20'); txt(V,'找人 · 谈价',1580,196,46,a*u)
        if strip(V,b,200,None,64,1240): u=c.on(76,.45,.4); [ov(V,big('stone'),1275+(i-2.5)*112+(-95 if i<3 else 95)*u-60,108,b) for i in range(6)]
    c.post(v)
@tk(77,0,80,1,'TP',TPN,[(77,0,R_(.0,1.4,.1,.1,1.15,3.4,1390),3.5),(78,.5,R_(-.15,1.42,-.3,-.15,1.4,3.4,1380),3.9),(80,1,R_(-.3,1.42,-.1,-.3,1.35,3.4,1390),3.6)])
def _(c):
    f=c.T; k=(f-T(78,.05))/(T(78,.85)-T(78,.05)); fo=c.on(79,.55,.4)*(1-c.on(80,.0,.3)); duo(c,dict(eyes='open',mouth='flat',look=(2,4) if f<T(78) or f>T(80) else (0,0),armR=-1.1 if f>T(80) else -.6,tilt=.07*c.on(80,.2,.3)),dict(eyes='open' if f<T(79) else 'happy',look=(2,5) if f<T(78,.6) else (0,0),mouth=say(c,(79,.02,.95),e='smile'),armR=-.9-.5*abs(math.sin(c.t*5))*has(c,77,0,1)-.5*has(c,78,0,1)-(.6+.2*math.sin(c.t*7))*has(c,79,0,1),eR=-.7,handR=dan5 if f>T(79,.6) and f<T(80) else None)); a=c.on(78,.05,.2)
    has(c,77,.1,1) and c.F(lambda F,J:[F.rib([J(-.2+.34*math.cos(v),.50+.30*math.sin(v),3.15)[0] for v in np.linspace(.2+2.4*u,.9+2.4*u,12)],J(0,1,3.2)[1]*.03,PALE,.8*math.sin(math.pi*u),False) for u in [((c.at(77)*1.9)%1)]]); c.post(lambda V:fan5(V,a,max(0,k),fo))
def dan5(P,O,ink,G,E): [P(f'M{-12+i*2} {40-i*2}L{14+i*2} {37-i*2}L{17+i*2} {60-i*2}L{-9+i*2} {63-i*2}Z','#f6ecd0',ink,1.4) for i in range(5)]
@tk(81,0,81,1,'SJ',DAY,[(81,0,R_(-.3,3.2,1.5,-.2,6.0,20,1180),30),(81,1,R_(.2,3.4,2.6,.2,6.4,20,1200),30)],fade=.4)
def _(c):
    def v(V):
        for k,(n,i) in enumerate(zip('孙李赵周钱',(0,1,2,3,4))):
            e=c.on(81,.10+.15*k,.3)
            if e<=0: continue
            X,Y=PK[i]; px,py=kit.proj(c.cam,X,Y-1.8+1.6,34); im=pic(('tag',n),110,140,lambda g,n=n:(g.shp(cr([[8,8,1],[102,10,1],[100,104,1],[66,104,1],[55,132,1],[44,104,1],[9,102,1]],3,True),'#f6ecd0',4.5,'#4a3a2c'),g.add(f'<text x="55" y="80" {SF} font-size="66" text-anchor="middle" fill="#7a2c20">{n}</text>')),1.15); ov(V,im,px-im.shape[1]/2,py-im.shape[0]-60*(1-e)+4*math.sin(c.t*3+k),e)
    c.post(v)
@tk(82,0,82,1,'TP',TPN,[(82,0,R_(-.5,1.4,.2,-.55,1.18,3.4,1400),3.3),(82,1,R_(-.5,1.4,.3,-.5,1.18,3.4,1400),3.2)],fade=.25)
def _(c): duo(c,dict(eyes='wide',mouth=say(c,(82,.0,.9)),armR=-1.3,eR=-.5,tilt=-.08),dict(eyes='happy',mouth='grin',armR=-.9,eR=-1.1))
FT5=[('fei',-1.75,4.75,False),('mai5',1.75,4.75,True),('shou',-1.25,5.55,False),('dizi',.42,5.62,True),('mai3',1.22,5.55,True)]
@tk(83,0,84,1,'FT',FTL,[(83,0,R_(.0,2.0,-1.2,.0,1.4,6,1240),6.4),(83,.9,R_(-.1,1.75,.3,-.05,1.15,5.2,1290),5),(84,1,R_(.0,1.65,.9,.0,1.05,5.2,1320),4.4)],fade=.45)
def _(c):
    f=c.T; ds=c.on(84,.05,.3); c.M('wan',-.42,5.62,chair=True,eyes='happy',mouth=say(c,(83,.05,.95),e='grin'),armR=-1.25-.3*math.sin(c.t*11)*ds*(1-c.on(84,.8,.2)),eR=-.4,handR=hold('bowl') if f<T(83,.8) else dan5 if f<T(84,.75) else None,armL=-.6,eL=-.9)
    for i,(n,x,z,fl) in enumerate(FT5): g=c.on(84,.12+.12*i,.25); ea=(c.t*1.1+i*.31)%1<.4 and f<T(84); c.M(n,x,z,chair=True,flip=fl,eyes='happy' if (i+int(c.t))%2 else 'open',mouth=('teeth' if int(c.t*7)%2 else 'smile') if ea else 'smile' if g<.5 else 'grin',armR=-1.9 if ea else -.9-.4*g,eR=-.9 if ea else -.7,handR=hold('bowl') if g<.5 else zhih,armL=-.5,eL=-.9)
    c.F(lambda F,J:[F.rib([J(x+.05*math.sin(v*6+c.t*2+i),.82+.6*v,4.45)[0] for v in np.linspace(0,1,14)],J(0,1,4.5)[1]*.035,PALE,.30,False,ta=.4,tb=.6) for i,x in enumerate((-.3,-.12,.2,.34))])
@tk(85,0,85,1,'TP',TPM,[(85,0,R_(-.6,1.4,-.6,-.8,1.1,3.4,1390),4),(85,1,R_(-.75,1.38,-.1,-.85,1.1,3.4,1400),3.5)],fade=.4)
def _(c): # 日影从炕这头挪到那头
    u=c.u; x=-3.1+1.7*u; c.w.quad([(x,2.3,4.97),(x+1.1,2.3,4.97),(x+.7,1.0,4.97),(x-.4,1.0,4.97)],t_lattice(),(0,.02,1,.62),fl=36,L=(1.0,0),key=-.1,out=c.out,op=.35); c.M('you',-.9,3.5,y=.45,sit=True,eyes='closed',mouth='flat' if u<.7 else 'smile',armR=-.8,eR=-1.2,armL=-.8,eL=-1.2); c.F(lambda F,J:(gather(F,J,-.9,3.42,c.t*1.25,ease(u*3),1.1),ring(F,J,-.9,3.45,(c.t*.9)%1,1.1,QI,.5))); c.post(lambda V:V.out.__setitem__(slice(None),(V.out*np.array([1-.10*u,1-.03*u,1.],np.float32)).astype(np.uint8)))
# ================= 九 · 韩立来排队 =================
QU=['shu','dizi','mai3','fei','dizi','mai5','shou','dizi','mai3','dizi','zhou' and 'shou','dizi']
def queue(c,n0=0,gap=0.): [c.M(n,-.55+i*.78+gap*(i>0),7.1+.12*(i%2),flip=True,eyes=('open','half','happy')[(i+int(c.t*.5))%3],mouth='talk' if (i+int(c.t*1.7))%5==0 else 'flat',armR=-.9 if i%2 else -.1,eR=-.9,handR=zhih if i%2 else None,tilt=.05*math.sin(c.t*1.4+i*1.7)) for i,n in enumerate(QU) if i>=n0]
def WAN(c,**o): c.P('ce',-2.1,7.2,1.1,y=.6,fl=0,key=-.1); c.P('dan2',-2.75,7.2,1.,y=.6,fl=0,key=-.1); c.M('wan',-2.3,7.9,**dict(dict(eyes='open',mouth='smile',armR=-.9,eR=-.8,armL=-.6,eL=-.9),**o))
@tk(86,0,90,1,'YM',AFT,[(86,0,R_(-3.4,1.8,.2,-3.0,1.6,8,1310),7),(87,.25,R_(-1.0,1.8,-.6,.2,1.6,8,1290),8),(88,.95,R_(-2.1,1.55,2.4,-2.1,1.35,7,1380),4.7),(89,.4,R_(-2.4,1.5,2.5,-2.2,1.4,7,1380),4.5),(90,1,R_(-2.4,1.5,2.6,-2.2,1.4,7,1380),4.4)],fade=.5)
def _(c):
    f=c.T; x,z,_,w,d=way(c,(86,.0,-8.2,5.8),(86,1.,-4.2,6.0),(88,.1,-4.2,6.0),(88,.55,-3.7,6.1)); WAN(c,armR=-.9-.15*math.sin(c.t*10),handR=bih); queue(c); c.M('han',x,z,walk=w,eyes='open' if f<T(88) else 'half' if f>T(89) else 'wide' if f<T(88,.6) else 'open',mouth='flat' if f<T(87) or f>T(88,.6) else 'o',look=(4,0) if f>T(88) else (0,0),tilt=.06*(f>T(89)))
    e=c.on(88,.35,.3)*(1-c.on(89,.3,.3)); e>0 and c.F(lambda F,J:[F.rib([J(-.55+.62*math.cos(v),1.75+.16*math.sin(v),6.95)[0] for v in np.linspace(a,a+2.2,18)],J(0,1,7)[1]*.035,CREAM,.9*e,False,ta=.3,tb=.3) for a in (c.t*2,c.t*2+3.14)]); bub(c,1190,90,T(89,.10),T(89,1.0)+.05,'men1','头一回',(x,z,1.95)); bub(c,1190,90,T(90,.02),T(90,.98),'men2','第二回',(x,z,1.95))
@tk(91,0,94,1,'YM',AFT,[(91,0,R_(-1.3,1.55,2.6,-1.4,1.3,7.4,1380),4.8),(92,.8,R_(-1.4,1.5,3.1,-1.45,1.25,7.4,1390),4.3),(94,1,R_(-1.2,1.52,2.7,-1.2,1.25,7.4,1380),4.7)])
def _(c):
    f=c.T; bd=1-c.on(94,.25,.3); st=f>T(94,.45); queue(c,1,.25*c.on(94,.2,.4)); c.M('shu',-.95+.45*c.on(94,.3,.5),7.05,flip=True,eyes='open' if f<T(94) else 'happy',mouth=say(c,(92,.02,.95),(94,.02,.8),e='smile'),lean=.34*bd,hy=6*bd,armR=-1.0*bd-.1+(-.8 if has(c,91,.5,1) else 0),eR=-.5,armL=-.6*bd,eL=-.9,tilt=-.10*bd); WAN(c,eyes='open' if f<T(93) else 'half',mouth='smile',tilt=.16*math.sin(c.at(93)*9)*has(c,93,.05,.9),armR=-.9-.12*math.sin(c.t*8),handR=bih if f<T(93) else None); c.M('han',-4.1,6.3,eyes='half',mouth='flat',look=(4,0)); bub(c,1200,60,T(91,.45),T(93,.5),'zuo','屋里',None)
@tk(95,0,99,1,'YM',AFT,[(95,0,R_(-3.0,1.55,1.9,-2.8,1.35,7.2,1370),5),(96,.5,R_(-3.2,1.46,3.0,-3.0,1.2,7.3,1400),4.1),(97,.5,R_(-3.0,1.46,3.2,-2.85,1.18,7.4,1400),4),(99,1,R_(-2.95,1.42,3.7,-2.8,1.12,7.4,1410),3.5)])
def _(c):
    f=c.T; x,z,_,w,d=way(c,(95,.62,-4.1,6.3),(96,.1,-3.75,7.0)); g=c.on(97,.05,.3); dr=c.on(96,.35,.35); lk=has(c,95,.05,.62); queue(c,0,.35); c.M('han',x,z,walk=w,flip=lk and has(c,95,.05,.33),eyes='half' if not lk else 'open',look=(-5,0) if has(c,95,.05,.33) else (5,0) if lk else (0,0),mouth=say(c,(97,.02,.95),(99,.2,.9)),armR=-.25-.45*dr-.75*g,eR=-1.3+.95*g,handR=zhes if dr>.4 and f<T(98) else None,armL=-.1,tilt=.05*lk); WAN(c,flip=f>T(96,.5),eyes='open',mouth=say(c,(98,.1,.95),e='smile'),armR=-.9-.3*c.on(98,0,.3),eR=-.7,handR=bih if f<T(97,.5) or f>T(98,.1) else None,armL=-.5-.7*c.on(97,.6,.3)*(1-c.on(98,.1,.3)),handL=zhes if f>=T(98) and f<T(99) else None)
@tk(100,0,102,1,'YM',AFT,[(100,0,R_(-2.95,1.42,3.8,-2.8,1.12,7.4,1410),3.4),(101,.6,R_(-2.95,1.42,3.9,-2.8,1.12,7.4,1410),3.3),(102,1,R_(-2.95,1.42,3.9,-2.8,1.12,7.4,1410),3.3)])
def _(c):
    f=c.T; fl=c.on(101,.30,.55); hd=c.on(101,.02,.25); c.M('han',-3.75,7.0,eyes='half',mouth=say(c,(102,.02,.8),e='flat' if f<T(102,.85) else 'smile'),armR=-1.35,eR=-.2); WAN(c,flip=True,eyes='open' if f<T(101,.4) else 'wide',mouth='flat' if f<T(101,.4) else 'o',armR=-1.0,handR=bih); a=c.on(100,.10,.3); wr=(f-T(100,.35))/(T(100,.98)-T(100,.35)); c.post(lambda V:spread(V,a,min(1,max(.001,wr)),fl,hd,c.on(102,.05,.3)*(.75+.25*math.sin(c.t*5))))
SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,bad
ST2={}; PV=[None]; WD_={}; TWIN=[None]
def raw(i,t):
    V=kit.V=getattr(kit,'V',None) or View(); s=SH[i]; V.clean=True; sec=s['t1']-s['t0']; u=(t-s['t0'])/sec
    if ST2.get('i')!=i:
        ST2.clear(); gc.collect(); ST2['i']=i
        if WD_.get('k')!=s['set']: WD_.clear(); gc.collect(); WD_['k']=s['set']; WD_['w']=SETS6[s['set']][0](); WD_['w'][0].flat=True
        w,S=WD_['w']; prep(S); m=track(s,(s['t0']+s['t1'])/2)[0]; ST2['p']=pack(w.T+SETS6[s['set']][1](w,S,m)); V.last=None
    w,S=WD_['w']; camf=lambda q:track(s,s['t0']+min(sec,max(0,q)))[0]; c=run(s['fn'],mker(w,S,camf,s['t0'],sec),s['t0'],t,S,w,camf(t-s['t0']))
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
    h=hudof(t)
    if h: hudput(V,h,t)
    q=next((x[2] for x in CUES if x[0]<=t<x[1]),'')
    if q: V.put(*V.text('cue',q))
    return V.out
    im,x,y=0,0,0; p=next((t-b for b in POPS if 0<=t-b<.55),None)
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
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; TWIN[0]=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); TWIN[0].stdin.close(); TWIN[0].wait()
