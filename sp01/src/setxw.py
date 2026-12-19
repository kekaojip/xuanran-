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
MAT=(-.72,-.12,2.95,3.35) # 脚垫：床边
TX,TZ=-1.15,-.6 # 桌子（左前方）
LX2,LZ2=-.98,-.55 # 油灯
SX,SZ=-1.15,-1.2 # 凳子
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
def xw_build():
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
    dz0,dz1,dh=.1,1.1,2.25; w.quad([(X-.015,dh,dz1),(X-.015,dh,dz0),(X-.015,0,dz0),(X-.015,0,dz1)],t_door(1.0,2.25),fl=2,key=-.03)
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
    w.box(x0,x1+.02,.0,h,z0+.04,z1,t_wood('xwdark',2,.5,'#1e1a1c',False),fl=2) # 床底的黑
    w.quad([(x1+.03,h+.06,z0-.02),(x1+.03,h+.06,z1),(x1+.03,.0,z1),(x1+.03,.0,z0-.02)],t_sheet('xwsheet',1.95,.51),fl=2,key=-.02) # 床单（朝屋里那面）
    w.quad([(x0,h+.06,z0-.02),(x1+.03,h+.06,z0-.02),(x1+.03,.0,z0-.02),(x0,.0,z0-.02)],t_sheet('xwsheet2',1.0,.51),fl=2,key=-.02) # 床尾
    w.quad([(MAT[0],.012,MAT[3]),(MAT[1],.012,MAT[3]),(MAT[1],.012,MAT[2]),(MAT[0],.012,MAT[2])],t_mat(),fl=2,key=-.04) # 脚垫
    # 左墙上：墙钉挂一件旧外衫、一顶斗笠
    def robe(g): W_,H_=.75*U,1.1*U; g.ln(np.array([[W_/2,4.],[W_/2,22]]),6,'#3a2a20',1,0,0); g.shp(cr([[W_/2-40,20,1],[W_/2+40,20,1],[W_-30,60],[W_-8,150],[W_-30,170],[W_-40,H_-8,1],[40,H_-8,1],[30,170],[8,150],[30,60]],4,True),g.lg([(0,'#8f8676'),(1,'#6f6658')],0,0,0,H_),2.4,'#2f2820'); [g.ln(cr([[W_/2+q,40],[W_/2+q*1.4,H_*.5],[W_/2+q*1.8,H_-14]],4),1.6,'#4a4236',.7,.2,.5) for q in (-30,-8,14,34)]; g.ln(np.array([[40.,H_*.42],[W_-40,H_*.42]]),5,'#5a4a3c',.9,0,0)
    w.quad([(-X+.02,2.05,.55),(-X+.02,2.05,1.3),(-X+.02,.95,1.3),(-X+.02,.95,.55)],bake('xwrobe',.75*U,1.1*U,robe,1.6),fl=2,key=-.03)
    def hat(g): W_=.5*U; g.shp(El(W_/2,W_/2,W_/2-6,W_/2-6),'#c9ad6e',2.4,'#5a4428'); [g.ln(El(W_/2,W_/2,k,k),1.4,'#8a7444',.8,0,0) for k in (14,30,46,62,78)]; [g.ln(np.array([[W_/2,W_/2],[W_/2+80*math.cos(a),W_/2+80*math.sin(a)]]),1.2,'#9c8450',.7,0,0) for a in np.linspace(0,6.28,17)]; g.shp(El(W_/2,W_/2,12,12),'#a88a50',1.6,'#5a4428')
    w.quad([(-X+.02,2.0,-.35),(-X+.02,2.0,.15),(-X+.02,1.5,.15),(-X+.02,1.5,-.35)],bake('xwhat',.5*U,.5*U,hat,1.8),fl=2,key=-.03)
    # 桌、凳，万小山那半边剩一只木箱
    table(w,TX,TZ,.9,.6,.6,n='xwtab'); table(w,SX,SZ,.36,.36,.42,n='xwstool')
    ch=t_wood('xwchest',.6,.5,'#7d5038',False); w.box(X-.55,X-.08,0,.5,1.6,2.2,ch,ch,t_wood('xwchtop',.47,.6,'#8a5a3c',False),fl=2)
    return w,S
def xw_props(w,S,cam):
    S['lamp']=(bake('oillamp',80,96,lampdraw,3),.30,.36); o=[]
    put(w,S,'lamp',LX2,LZ2,cam,o,y=.6,fl=0,key=-.1,L=(1.6,0)); put(w,S,'bowl',TX-.25,TZ-.05,cam,o,y=.6,fl=0,key=-.1)
    if 'broomw' not in S: S['broomw']=(bake('broomw',70,300,lambda g:(g.shp(np.array([[31,4],[38,4],[38,190],[31,190]]),'#b08a54',1.8,'#33282b'),g.shp(cr('20,186! 50,186! 66,292! 4,292!',2,True),'#c9ad6e',2,'#33282b',lambda:[g.ln(np.array([[35+(i-4)*3,190.],[35+(i-4)*7,290]]),1.2,'#7a5a34',.9,0,0) for i in range(9)]),g.ln(np.array([[19,198.],[51,198]]),4,'#7a3f2c',1,0,0)),1.6),.36,1.5)
    put(w,S,'broomw',X-.18,1.4,cam,o); return o
SETS8['XW']=(xw_build,xw_props)
XWL=dict(IN,amb=(.60,.56,.60),lamps=[(LX2,.98,LZ2,.24,.48,.80,6.4),(.95,1.5,ZB-.4,.22,.17,.12,3.0)],bright=1.04) # 油灯暖光 + 窗口一点冷月光
if __name__=='__main__':
    a=sys.argv[1]; V=View(); V.clean=True
    w,S=xw_build(); w.flat=False
    if a=='尺': # 标尺图：同一个人站门口、床边、窗下、桌旁，梁上再坐一个
        cam=look_at(.2,2.4,-3.0,-.2,1.6,2.0,760); out=list(xw_props(w,S,cam))
        for x,z,y,o in ((1.35,.6,0,dict(flip=True)),(-.45,2.6,0,dict(flip=True)),(.95,3.15,0,{}),(-.45,-.45,0,{}),(-.3,2.05,BM1,dict(sit=True,flip=True))): w.man('dizi',x,z,cam,out,y=y,**o)
        cv2.imwrite('标尺图.jpg',V.draw(w,pack(w.T),out,cam,XWL,foc=5,dof=0))
    if a=='全': cam=look_at(1.0,1.5,-1.4,-.5,1.9,2.4,760); cv2.imwrite('全景.jpg',V.draw(w,pack(w.T),list(xw_props(w,S,cam)),cam,XWL,foc=5,dof=0))
