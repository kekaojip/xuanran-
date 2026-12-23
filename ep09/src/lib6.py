# -*- coding: utf-8 -*-
"""第6集留下的工具、道具、账本画面（镜头表已拆走）。原：第6集《下一颗丹从哪来》镜头表。python3 film.py mem | n | grid 文件 起 止 隔 | seg 起帧 止帧 文件"""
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
        w,S=SETS6[m['set']][0](); prep(S); w.flat=True; A,B=m['cam']; st=pack(w.T+SETS6[m['set']][1](w,S,lerp_(A,B,.5))); V.clean=True; V.last=None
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
try: POPS=[T(51,.35)]
except IndexError: POPS=[]
def hudput(V,h,t):
    im,x,y=V.text('hud',h); p=next((t-b for b in POPS if 0<=t-b<.55),None)
    if p is not None: k=1-ease(p/.55); im=im.copy(); im[...,:3]=np.minimum(im[...,3:],im[...,:3].astype(np.float32)*(1+.9*k)).astype(np.uint8)
    V.put(im,x,y)
def HAN(c,**o): c.M('han',0,HTZ+.1,sit=True,**dict(dict(eyes='half',mouth='flat',armL=-.35,armR=-.3),**o))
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
    if t>TOTAL-.6 and not os.path.exists('open.txt'): V.out[:]=cv2.convertScaleAbs(V.out,alpha=ease((TOTAL-t)/.6))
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
