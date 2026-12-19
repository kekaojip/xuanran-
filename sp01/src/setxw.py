# -*- coding: utf-8 -*-
"""番外《师弟，你床底下还有谁？》：杂役院你的单间，夜里一盏油灯。python3 setxw.py 尺 | 全
原文没写这间屋子，下面全是我们的设计：
- 屋子 3.6 米宽，灰泥墙，青砖地，跟第6集杂役通铺同一种墙和地。左墙挂一件旧外衫、一顶斗笠。
- 墙高（檐口）2.9 米，人字顶，屋脊 5.0 米（比例表的民居檐口 2.9）。
- 大梁横跨屋子，梁底 2.3、梁面 2.52 米，比人头高出 0.77 米；沈师姐蹲的那根在屋子中间（z=2.15），正对床边的空地。
- 床靠左墙、床头顶着后墙，床面 0.45 米，床单朝屋里垂到地，床底藏得下一个人和一只碗；床边一块草编脚垫。
- 后墙右半一扇纸窗，月光；右墙前半是门；左前方桌子和凳子，桌上一盏油灯是全屋唯一的暖光。
- 万小山搬走以后，他那半边只剩一只木箱。"""
import sys
from sets8 import *
X=1.8; Z0=-3.4; ZB=3.6; HE=2.9; HR=5.0 # 半宽、前沿、后墙、檐口、屋脊
BMZ=(-1.0,2.15); BM0,BM1=2.3,2.52 # 两根大梁：z 位置、梁底、梁面（前一根在镜头身后，平时拍不到）
BD=(-1.75,-.8,1.65,ZB-.05,.45) # 床：x0 x1 z0 z1 床面高。靠左墙，床头顶着后墙，床单朝屋里（+x）
MAT=(-.72,-.12,2.3,2.7) # 脚垫：床边，下面藏着锁的另一头
TX,TZ=-1.15,-.6 # 桌子（左前方）
LX2,LZ2=-.5,3.25 # 床头小几上的油灯
SX,SZ=-1.15,-1.2 # 凳子（会被拖到床边，所以每帧画）
NX,NZ=-.5,3.25 # 床头小几
def roof_y(x): return HE+(HR-HE)*(1-abs(x)/X)
def t_win(): # 纸窗：木框、窗棂、糊纸，月光从外面透进来
    W_,H_=1.0*U,.9*U
    def d(g):
        g.fill(rect(W_,H_),'#5a3a2a'); g.shp(R4(14,14,W_-14,H_-14),g.lg([(0,'#dfe8ee'),(.6,'#c9d6e0'),(1,'#aebfcc')],0,0,0,H_),2,'#2a1c16')
        for i in range(1,5): x=14+(W_-28)*i/5; g.ln(np.array([[x,14.],[x,H_-14]]),5,'#4a3022',1,0,0); g.ln(np.array([[x+2,14.],[x+2,H_-14]]),1.1,'#2a1c16',.7,0,0)
        for i in range(1,5): y=14+(H_-28)*i/5; g.ln(np.array([[14.,y],[W_-14,y]]),5,'#4a3022',1,0,0); g.ln(np.array([[14.,y+2],[W_-14,y+2]]),1.1,'#2a1c16',.7,0,0)
        g.ln(cr([[60,110],[90,60],[140,40]],4),2,'#f4f8fa',.5,.3,.5); g.shp(R4(2,2,W_-2,H_-2),None,4,'#2a1c16')
    return bake('xwwin',W_,H_,d,1.6)
def t_sheet(n,w,h): # 床单：旧白布，几道褶，下摆一圈褪色的蓝边，底边不齐
    W_,H_=w*U,h*U
    def d(g):
        P=[[0,0]]+[[W_,0]]+[[W_-x,H_-4+5*math.sin(x/37)+3*math.sin(x/11)] for x in np.linspace(0,W_,40)]
        g.shp(np.array(P,float),g.lg([(0,'#e6dcc2'),(1,'#cbbf9f')],0,0,0,H_),2.2,'#4a4030')
        for x in np.linspace(20,W_-20,int(w*7)): q=r.uniform(-8,8); g.ln(cr([[x,6],[x+q,H_*.5],[x+q*1.6,H_-10]],4),1.4,'#8f8466',.55,.2,.5)
        g.fill(np.array([[0,H_*.78]]+[[x,H_*.78+2*math.sin(x/40)] for x in np.linspace(0,W_,30)]+[[W_,H_*.88]]+[[W_-x,H_*.88] for x in np.linspace(0,W_,30)],float),'#7f93a8',.75)
        [g.ln(np.array([[x,H_*.74],[x+10,H_*.74]]),1.6,'#6d7f92',.8,0,0) for x in np.arange(8,W_,26)]
    return bake(n,W_,H_,d,1.4)
def t_quilt(n,w,h,c): # 被面：两道绗线
    W_,H_=w*U,h*U
    def d(g): g.fill(rect(W_,H_),c); [g.ln(cr([[0,y],[W_*.3,y+4],[W_*.7,y-2],[W_,y+2]],4),2.2,'#2f2a2e',.6,0,0) for y in (H_*.34,H_*.67)]; [g.ln(cr([[x,4],[x+6,H_*.5],[x-3,H_-4]],3),1.1,mix(c,'#2a2026',.4),.6,.3,.5) for x in np.linspace(14,W_-14,int(w*8))]; g.shp(R4(2,2,W_-2,H_-2),None,2.6,'#33282b')
    return bake(n,W_,H_,d,1.4)
def t_mat(): # 草编脚垫
    W_,H_=.7*U,.43*U
    def d(g):
        g.shp(cr([[6,10,1],[W_-6,6,1],[W_-4,H_-8,1],[8,H_-6,1]],3,True),'#c9ad6e',2.4,'#5a4428')
        [g.ln(np.array([[14.,y],[W_-14,y]]),1.5,'#8a7444',.7,0,0) for y in np.arange(16,H_-12,7)]; [g.ln(np.array([[x,14.],[x,H_-14]]),2.4,'#9c8450',.6,0,0) for x in np.arange(26,W_-14,22)]
        g.shp(cr([[16,18,1],[W_-16,15,1],[W_-14,H_-16,1],[18,H_-14,1]],3,True),None,3,'#8a5a34')
    return bake('xwmat',W_,H_,d,1.8)
def xw_build(under=False,door=False):
    w=World(sun=(-.35,.85,-.4)); S=things()
    w.quad([(-X,0,ZB),(X,0,ZB),(X,0,Z0),(-X,0,Z0)],t_slabs('xwbrick',3.6,7.0,.32,['#a3937a','#93856e','#b0a086','#8b7e69'],.05,1.,(.3,.6)),fl=2)
    w.quad([(-X,HE,ZB),(X,HE,ZB),(X,0,ZB),(-X,0,ZB)],plaster('xwback',3.6,2.9),fl=2) # 后墙
    w.quad([(-X,HE,ZB-.002),(0,HR,ZB-.002),(X,HE,ZB-.002),(-X,HE,ZB-.002)],plaster('xwgable',3.6,2.1),fl=2,L=w.lt((0,0,-1))) # 山墙三角
    ps=plaster('xwside2',7.0,2.9); frame_wall(w,-X,Z0,ZB,HE,ps); frame_wall(w,X,Z0,ZB,HE,ps)
    rf=t_raft(7.0,35)
    for s in (-1,1): w.quad([(0,HR,Z0),(0,HR,ZB),(s*X,HE,ZB),(s*X,HE,Z0)] if s<0 else [(0,HR,ZB),(0,HR,Z0),(s*X,HE,Z0),(s*X,HE,ZB)],rf,fl=2,L=(.5,0))
    pt=t_wood('tppost',.18,2.9,'#6d4632'); bm=t_wood('xwbeam',3.6,.24,'#6d4632',False); pl=t_wood('xwpurl',7.0,.18,'#5f3e2c',False)
    for z in BMZ+(ZB-.12,):
        w.box(-X,X,BM0,BM1,z-.12,z+.12,bm,fl=2) # 大梁
        z>0 and w.box(-.08,.08,BM1,HR-.18,z-.08,z+.08,pt,fl=2) # 梁上的短柱，顶着脊檩（前梁上不放，免得挡镜头）
        for s in (-1,1): w.box(s*X-.06*s-.09,s*X-.06*s+.09,0,BM0,z-.09,z+.09,pt,fl=2) # 半嵌在墙里的柱子
    w.box(-.1,.1,HR-.22,HR-.02,Z0,ZB,pl,fl=2) # 脊檩
    for s in (-1,1): x=s*.95; y=roof_y(x); w.box(x-.08,x+.08,y-.2,y-.04,Z0,ZB,pl,fl=2) # 两根腰檩
    # 门（右墙前半）
    dz0,dz1,dh=.1,1.1,2.25
    if not door: w.quad([(X-.015,dh,dz1),(X-.015,dh,dz0),(X-.015,0,dz0),(X-.015,0,dz1)],t_door(1.0,2.25),fl=2,key=-.03)
    else: # 门开着：外面是月光下的院子，门扇推到墙边
        w.quad([(X+.02,dh,dz1),(X+.02,dh,dz0),(X+.02,0,dz0),(X+.02,0,dz1)],bake('xwyard',190,430,lambda g:(g.fill(rect(190,430),g.lg([(0,'#2a3a58'),(.7,'#4a5f7e'),(1,'#6f7f8f')],0,0,0,430)),g.fill(np.array([[0,330],[190,310],[190,430],[0,430]],float),'#8a93a0')),1.),fl=36,L=(.8,0),key=-.03)
        w.quad([(X-.02,dh,dz0),(X-.02-.95,dh,dz0+.3),(X-.02-.95,0,dz0+.3),(X-.02,0,dz0)],t_door(1.0,2.25),fl=2)
    fr=t_wood('xwdfr',.12,2.4,'#5a3a2a'); [w.box(X-.06,X,0,dh+.1,z-.06,z+.06,fr,fl=2) for z in (dz0-.06,dz1+.06)]; w.box(X-.06,X,dh,dh+.12,dz0-.12,dz1+.12,fr,fl=2)
    # 窗（后墙右半）
    wx0,wx1,wy0,wy1=.5,1.4,1.05,1.95; w.quad([(wx0,wy1,ZB-.015),(wx1,wy1,ZB-.015),(wx1,wy0,ZB-.015),(wx0,wy0,ZB-.015)],t_win(),fl=38,L=(1.0,0),key=-.03)
    w.box(wx0-.05,wx1+.05,wy0-.07,wy0,ZB-.12,ZB,fr,fl=2) # 窗台
    # 床：靠左墙，床头在后墙
    x0,x1,z0,z1,h=BD; wd=t_wood('xwbed',2.,.12,'#7d5038',False)
    w.box(x0,x1,h-.17,h-.07,z0,z1,wd,fl=2) # 床板
    w.box(x0,x1-.02,h-.07,h+.05,z0,z1,t_quilt('xwmatt2',1.05,1.9,'#a3936f'),fl=2) # 褥子
    w.box(x0+.15,x1-.15,h+.05,h+.16,z1-.48,z1-.08,t_quilt('xwpill',.6,.4,'#7c8468'),fl=2) # 枕头
    w.box(x0+.08,x1-.1,h+.05,h+.17,z0+.06,z0+.56,t_quilt('xwqu3',.8,.5,'#8d9aa2'),fl=2) # 叠好的被子
    w.box(x0,x1,0,h+.42,z1,ZB,wd,fl=2) # 床头板
    if not under:
        w.box(x0,x1+.02,.0,h,z0+.04,z1,t_wood('xwdark',2,.5,'#1e1a1c',False),fl=2) # 床底的黑
        w.quad([(x1+.03,h+.06,z0-.02),(x1+.03,h+.06,z1),(x1+.03,.0,z1),(x1+.03,.0,z0-.02)],t_sheet('xwsheet',1.95,.51),fl=2,key=-.02) # 床单（朝屋里那面）
    else: # 床单被剑尖挑起来：床底露出来，床板底面、四条腿
        w.quad([(x0,h-.17,z1),(x1,h-.17,z1),(x1,h-.17,z0),(x0,h-.17,z0)],t_wood('xwunder',1.,2.,'#4a3428',False),fl=2)
        lg=t_wood('leg',.1,.8,'#5a3a2a'); [w.box(a-.04,a+.04,0,h-.17,b-.04,b+.04,lg,fl=2) for a in (x0+.06,x1-.06) for b in (z0+.06,z1-.06)]
        w.quad([(x1+.03,h+.06,z1),(x1+.03,h+.06,z0-.02),(x1+.03+.36,h-.12,z0-.02),(x1+.03+.36,h-.12,z1)],t_sheet('xwsheet',1.95,.51),(0,0,1,.6),fl=2) # 挑起来的那片
        def shoe(g): [ (g.shp(cr([[10+d,40,1],[16+d,18],[50+d,14],[62+d,28],[64+d,44,1]],3,True),'#3a3330',2,'#1a1614'),g.shp(np.array([[10.+d,40],[64+d,40],[64+d,46],[10+d,46]]),'#d9cfb4',1.4,'#1a1614')) for d in (0,58)]
        S['shoe']=(bake('xwshoe',130,50,shoe,3),.36,.14)
        S['sock']=(bake('xwsock',80,60,lambda g:g.shp(cr([[10,10,1],[34,8],[40,34],[70,40],[72,54,1],[30,54,1],[16,40]],3,True),'#e6ddc6',2,'#4a4030'),3),.2,.15)
    w.quad([(x0,h+.06,z0-.02),(x1+.03,h+.06,z0-.02),(x1+.03,.0,z0-.02),(x0,.0,z0-.02)],t_sheet('xwsheet2',1.0,.51),fl=2,key=-.02) # 床尾
    w.quad([(MAT[0],.012,MAT[3]),(MAT[1],.012,MAT[3]),(MAT[1],.012,MAT[2]),(MAT[0],.012,MAT[2])],t_mat(),fl=2,key=-.04) # 脚垫
    # 左墙上：墙钉挂一件旧外衫、一顶斗笠
    def robe(g): W_,H_=.75*U,1.1*U; g.ln(np.array([[W_/2,4.],[W_/2,22]]),6,'#3a2a20',1,0,0); g.shp(cr([[W_/2-40,20,1],[W_/2+40,20,1],[W_-30,60],[W_-8,150],[W_-30,170],[W_-40,H_-8,1],[40,H_-8,1],[30,170],[8,150],[30,60]],4,True),g.lg([(0,'#8f8676'),(1,'#6f6658')],0,0,0,H_),2.4,'#2f2820'); [g.ln(cr([[W_/2+q,40],[W_/2+q*1.4,H_*.5],[W_/2+q*1.8,H_-14]],4),1.6,'#4a4236',.7,.2,.5) for q in (-30,-8,14,34)]; g.ln(np.array([[40.,H_*.42],[W_-40,H_*.42]]),5,'#5a4a3c',.9,0,0)
    w.quad([(-X+.02,2.05,.55),(-X+.02,2.05,1.3),(-X+.02,.95,1.3),(-X+.02,.95,.55)],bake('xwrobe',.75*U,1.1*U,robe,1.6),fl=2,key=-.03)
    def hat(g): W_=.5*U; g.shp(El(W_/2,W_/2,W_/2-6,W_/2-6),'#c9ad6e',2.4,'#5a4428'); [g.ln(El(W_/2,W_/2,k,k),1.4,'#8a7444',.8,0,0) for k in (14,30,46,62,78)]; [g.ln(np.array([[W_/2,W_/2],[W_/2+80*math.cos(a),W_/2+80*math.sin(a)]]),1.2,'#9c8450',.7,0,0) for a in np.linspace(0,6.28,17)]; g.shp(El(W_/2,W_/2,12,12),'#a88a50',1.6,'#5a4428')
    w.quad([(-X+.02,2.0,-.35),(-X+.02,2.0,.15),(-X+.02,1.5,.15),(-X+.02,1.5,-.35)],bake('xwhat',.5*U,.5*U,hat,1.8),fl=2,key=-.03)
    # 桌、凳，万小山那半边剩一只木箱
    table(w,TX,TZ,.9,.6,.6,n='xwtab'); table(w,NX,NZ,.34,.34,.5,n='xwnight') # 桌子、床头小几
    ch=t_wood('xwchest',.6,.5,'#7d5038',False); w.box(X-.55,X-.08,0,.5,1.6,2.2,ch,ch,t_wood('xwchtop',.47,.6,'#8a5a3c',False),fl=2)
    return w,S
def xw_props(w,S,cam):
    S['lamp']=(bake('oillamp',80,96,lampdraw,3),.30,.36); o=[]
    put(w,S,'bowl',TX-.25,TZ-.05,cam,o,y=.6,fl=0,key=-.1)
    if 'shoe' in S and getattr(w,'under',0): put(w,S,'shoe',-1.05,2.1,cam,o,fl=0,key=-.05); put(w,S,'shoe',-1.4,2.75,cam,o,fl=0,key=-.05,flip=True); put(w,S,'sock',-1.25,2.45,cam,o,fl=0,key=-.05)
    if 'broomw' not in S: S['broomw']=(bake('broomw',70,300,lambda g:(g.shp(np.array([[31,4],[38,4],[38,190],[31,190]]),'#b08a54',1.8,'#33282b'),g.shp(cr('20,186! 50,186! 66,292! 4,292!',2,True),'#c9ad6e',2,'#33282b',lambda:[g.ln(np.array([[35+(i-4)*3,190.],[35+(i-4)*7,290]]),1.2,'#7a5a34',.9,0,0) for i in range(9)]),g.ln(np.array([[19,198.],[51,198]]),4,'#7a3f2c',1,0,0)),1.6),.36,1.5)
    put(w,S,'broomw',X-.18,1.4,cam,o); return o
def _u():
    w,S=xw_build(under=True); w.under=1; return w,S
SETS8['XW']=(xw_build,xw_props); SETS8['XWU']=(_u,xw_props); SETS8['XWO']=(lambda:xw_build(door=True),xw_props)
# ---------- 每帧画的东西 ----------
def dynbox(c,x0,x1,y0,y1,z0,z1,t):
    for Q in (([(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)]),([(x1,y1,z1),(x0,y1,z1),(x0,y0,z1),(x1,y0,z1)]),([(x0,y1,z1),(x0,y1,z0),(x0,y0,z0),(x0,y0,z1)]),([(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),(x1,y0,z0)]),([(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)])): c.w.quad(Q,t,fl=2,out=c.out)
def stool(c,x,z): # 凳子：凳面 0.42，四条腿
    t=t_wood('xwstool2',.4,.4,'#9a6a48',False); l=t_wood('leg',.1,.8,'#6d4632'); dynbox(c,x-.2,x+.2,.36,.42,z-.2,z+.2,t)
    for a in (-1,1):
        for b in (-1,1): dynbox(c,x+a*.15-.03,x+a*.15+.03,0,.36,z+b*.15-.03,z+b*.15+.03,l)
def lamp(c,on=True):
    if 'lampo' not in c.S: c.S['lampo']=(bake('oillampoff',80,96,lambda g:g.shp(cr('22,92! 58,92! 52,84 44,80 44,60 36,60 36,80 28,84',2,True),'#8a6a4c',1.8,'#33231e') or g.shp(cr('14,48! 66,48! 60,60 50,64 30,64 20,60',2,True),'#b08a5c',1.8,'#33231e') or g.ln(cr([[40,46],[44,30],[38,14],[46,0]],4),3,'#cfcfcf',.6,.2,.6),3),.30,.36)
    c.P('lamp' if on else 'lampo',LX2,LZ2,y=.5,fl=0,key=-.1,L=(1.6,0))
def quiltover(c,z0=1.72,z1=3.0,y=.72): # 盖在你身上的被子：朝屋里那面和顶面
    t=t_quilt('xwqu4',1.3,.25,'#6f7f86'); x0,x1=BD[0]+.05,BD[1]+.04
    c.w.quad([(x1,y,z0),(x1,y,z1),(x1,.42,z1),(x1,.42,z0)],t,fl=2,out=c.out); c.w.quad([(x0,y,z1),(x0,y,z0),(x1,y,z0),(x1,y,z1)],t,fl=2,out=c.out); c.w.quad([(x0,y,z0),(x1,y,z0),(x1,.42,z0),(x0,.42,z0)],t,fl=2,out=c.out)
def chain(c,p0,p1,sag=.25,n=16,a=1.): # 同心锁的链子：p0 p1 两头（米），中间往下垂
    def f(F,J):
        P=[];k=J(*p0)[1]
        for i in range(n+1):
            u=i/n; x=p0[0]+(p1[0]-p0[0])*u; z=p0[2]+(p1[2]-p0[2])*u; y=p0[1]+(p1[1]-p0[1])*u-sag*4*u*(1-u); y=max(y,.015); P.append(J(x,y,z)[0])
        F.rib(P,k*.028,(48,52,60),.95*a,False,ta=.02,tb=.02); F.rib(P,k*.01,(170,178,190),.7*a,True,ta=.02,tb=.02)
        for q in P[::2]: F.dot(q[0],q[1],k*.012,(120,128,140),.8*a,False)
    c.F(f)
def cuff(c,x,y,z,a=1.,open_=0.): # 锁扣：一个铜环
    def f(F,J):
        p,k=J(x,y,z); r=k*.055; Q=[(p[0]+r*math.cos(t),p[1]+r*.55*math.sin(t)) for t in np.linspace(0,6.28*(1-.3*open_),18)]
        F.rib(Q,k*.026,(40,110,170),a,False,ta=.01,tb=.01); F.rib(Q,k*.01,(150,220,245),.8*a,True,ta=.01,tb=.01)
    c.F(f)
def memfx(V,a=1.): # 回忆：褪色、偏暖、四角发白
    g=cv2.cvtColor(V.out,cv2.COLOR_BGR2GRAY); s=cv2.merge([g*.86+30,g*.95+22,g*1.0+18]).clip(0,255).astype(np.uint8); cv2.addWeighted(s,.62*a,V.out,1-.62*a,0,V.out)
# ================= 穿越前的卧室：床头柜上一个小音箱（回忆） =================
def xd_build():
    w=World(sun=(-.35,.85,-.4)); S=things()
    w.quad([(-2,0,3),(2,0,3),(2,0,-1),(-2,0,-1)],t_wood('xdfloor',4,4,'#b89a78',False,planks=12),fl=2)
    w.quad([(-2,2.7,3),(2,2.7,3),(2,0,3),(-2,0,3)],bake('xdwall',4*U,2.7*U,lambda g:(g.fill(rect(4*U,2.7*U),'#d9dbe0'),g.fill(np.array([[0,2.55*U],[4*U,2.55*U],[4*U,2.7*U],[0,2.7*U]]),'#bfc2c8')),1.),fl=2)
    w.box(-2,-.2,0,.45,1.0,3.0,t_quilt('xdbed',1.8,2.,'#c9d3dc'),fl=2) # 床
    w.box(-.1,.45,0,.55,2.3,2.85,t_wood('xdstand',.55,.55,'#e6e0d4',False),fl=2) # 床头柜
    def spk(g): W_,H_=.16*U,.2*U; g.shp(cr([[6,10,1],[W_-6,10,1],[W_-4,H_-6,1],[4,H_-6,1]],5,True),g.lg([(0,'#5a5f66'),(1,'#2f3237')],0,0,W_,0),2,'#1a1c20'); g.shp(El(W_/2,10,W_/2-6,5),'#3a3e44',1.5,'#1a1c20'); g.ln(El(W_/2,10,W_/2-9,3.4),2.6,'#7fd6ff',1,0,0); [g.ln(np.array([[8.,y],[W_-8,y]]),1,'#4a4e55',.6,0,0) for y in range(18,int(H_)-8,4)]
    S['spk']=(bake('xdspk',.16*U,.2*U,spk,3),.16,.2)
    return w,S
def xd_props(w,S,cam): o=[]; put(w,S,'spk',.15,2.55,cam,o,y=.55,fl=0,key=-.05); return o
SETS8['XD']=(xd_build,xd_props)
XDL=dict(IN,amb=(.62,.50,.42),lamps=[(.15,.8,2.55,.42,.30,.12,1.6)],bright=1.0)
XWL=dict(IN,amb=(.48,.36,.30),lamps=[(LX2,.95,LZ2,.30,.56,.92,3.6),(.95,1.5,ZB-.4,.26,.18,.12,2.6)],bright=1.02) # 夜里：蓝的暗底，床头一盏油灯的暖光，窗口一点冷月光
XWD=dict(IN,amb=(.30,.22,.20),lamps=[(.95,1.5,ZB-.4,.34,.22,.14,3.4)],bright=1.0) # 灯吹了：只剩窗口的月光
XWDAWN=dict(IN,amb=(.74,.70,.72),lamps=[(.95,1.6,ZB-.3,.36,.52,.74,4.6)],bright=1.03) # 天刚亮
XWU_L=dict(IN,amb=(.34,.26,.24),lamps=[(LX2,.95,LZ2,.24,.44,.74,3.0)],bright=1.0) # 床底
if __name__=='__main__':
    a=sys.argv[1]; V=View(); V.clean=True
    w,S=xw_build(); w.flat=False
    if a=='尺': # 标尺图：同一个人站门口、床边、窗下、桌旁，梁上再坐一个
        cam=look_at(.2,2.4,-3.0,-.2,1.6,2.0,760); out=list(xw_props(w,S,cam))
        for x,z,y,o in ((1.35,.6,0,dict(flip=True)),(-.45,2.6,0,dict(flip=True)),(.95,3.15,0,{}),(-.45,-.45,0,{}),(-.3,2.05,BM1,dict(sit=True,flip=True))): w.man('dizi',x,z,cam,out,y=y,**o)
        cv2.imwrite('标尺图.jpg',V.draw(w,pack(w.T),out,cam,dict(XWL,amb=(.8,.78,.8)),foc=5,dof=0))
    if a=='全': cam=look_at(1.0,1.5,-1.4,-.5,1.9,2.4,760); cv2.imwrite('全景.jpg',V.draw(w,pack(w.T),list(xw_props(w,S,cam)),cam,XWL,foc=5,dof=0))
