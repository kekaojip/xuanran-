# -*- coding: utf-8 -*-
"""第7集《买万小山的命》镜头表。python3 film.py mem | n | at 文件 秒… | grid 文件 起 止 隔 | seg 起帧 止帧 文件"""
from sets7 import *
import lib6, kit
from scipy.interpolate import PchipInterpolator
MEM=lib6.MEM; LAT=LATE
_p6=lib6.prep
def prep7(S):
    _p6(S); tian7(S)
    if 'jing' not in S: S['jing']=(bake('jings',120,120,lambda g:mirror(g,60,60,52),4),.22,.22); S['xue']=(bake('xue',80,40,lambda g:[g.fill(El(x,y,r*1.6,r*.7,20),'#8a1f18',1,0) for x,y,r in ((34,22,12),(60,14,5),(14,30,4))],3),.30,.15); S['xiu']=(bake('xiu',220,110,lambda g:(g.shp(cr([[12,78,1],[40,40],[96,26],[150,22],[168,34,1],[158,46,1],[176,52,1],[160,66,1],[172,80,1],[150,90],[90,96],[36,98]],4,True),'#5d6672',4,BR),g.ln(cr([[22,70],[34,84],[40,98]],4),7,'#3f8a80',1,0,0),g.ln(cr([[60,44],[96,52],[130,48]],5),2.6,'#3c434d',.9,.1,.3),g.ln(cr([[56,72],[100,78],[138,70]],5),2.6,'#3c434d',.9,.1,.3),g.shp(cr([[148,22,1],[168,34,1],[158,46,1],[176,52,1],[160,66,1],[172,80,1],[150,90,1],[138,70],[144,48]],4,True),'#1f1b1a',2,BR),[g.ln(np.array([[a_,b_],[a_+7,b_+5]],float),4,'#f08a3c',1,0,0) for a_,b_ in ((150,40),(158,62),(148,80))]),3),.55,.27); S['bx2']=(bake('bx2',300,120,lambda g:[g.ln(np.array([[a,b],[c,d]],float),5,'#8a5a34',1,.1,.2) for a,b,c,d in ((20,90,70,80),(110,100,150,86),(200,84,250,98),(80,60,120,66),(160,50,196,58))],2),.9,.36)
lib6.prep=prep7; lib6.SETS6=SETS7
def prepo(S):
    prep7(S)
    if 'xuan' not in S: S['xuan']=(bake('xuand',420,560,lambda g:xuan(g),2.4),.74,.99); S['sha']=(bake('shad',210,210,lambda g:(g.ln(El(105,105,88,88),11,'#c4332a',1,0,0),g.add(f'<text x="105" y="140" {SF} font-size="96" text-anchor="middle" fill="#c4332a">杀</text>')),2),.46,.46); S['bishou']=(bake('bishou',180,62,lambda g:bishou(g),4),.60,.207)
lib6.prep=prepo
# ---------- 画面上的东西 ----------
def mirror(g,x,y,R,ink_=None): # 巴掌大的铜镜背面：一圈手指，十个位置缺一根
    c=lambda a:ink_ or a; g.shp(El(x,y,R,R,60),g.rg([(0,'#e0b76c'),(.7,'#b07c3a'),(1,'#7d5326')],x-R*.3,y-R*.3,R*1.4) if not ink_ else '#3a3532',max(1.4,R*.035),BR); g.ln(El(x,y,R*.88,R*.88,60),max(1,R*.03),c('#6b4a22') if not ink_ else '#d8cfb8',.9,0,0); g.shp(El(x,y,R*.20,R*.20,30),c('#c9974c'),max(1,R*.025),BR); g.shp(El(x,y,R*.08,R*.08,20),c('#6b4a22'),1,BR)
    for i in range(10):
        if i==7: continue
        a=i*math.pi/5-math.pi/2; d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); P=lambda u,v:(np.array([x,y])+d*R*u+n*R*v).tolist(); g.shp(cr([P(.32,-.075)+[1],P(.60,-.085),P(.78,-.06),P(.82,0),P(.78,.06),P(.60,.085),P(.32,.075)+[1]],5,True),'#f0d79a' if not ink_ else '#e9dfc6',max(1,R*.022),BR if not ink_ else '#e9dfc6'); g.ln(np.array([P(.56,-.05),P(.56,.05)]),max(.8,R*.018),'#8a5a2c' if not ink_ else '#3a3532',.8,0,0)
def figim(who,h,**o): # 小人单独一张图
    p=dict(armR=-.25,armL=.12,eR=-.35,eL=-.35); p.update(o); R=dict(lean=0,tilt=o.get('tilt',0),hx=0,hy=0,stR=1,stL=1,hem=0,fA=(-13,0),fB=(13,0)); aR,aL,eR,eL=[p.pop(k) for k in ('armR','armL','eR','eL')]; p.pop('tilt',None); R.update(sR=aR-eR*.5,eR=eR,sL=aL-eL*.5,eL=eL,iR=aR,iL=aL,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in (-20,-15))); q=dict(people.LOOK.get(who,{}),**p); q['rig']=R; q['contact']=0
    key=('fig',who,h,repr(sorted((k,str(v)) for k,v in o.items())))
    if key not in kit._ic: t=svgimg(420,340,lambda g:person_rig(g,210,328,300,1,who,q),3.); k=h/300; kit._ic[key]=cv2.resize(t,(int(420*k),int(340*k)),interpolation=cv2.INTER_AREA).astype(np.uint8)
    return kit._ic[key]
def poster(V,a,x,y): # 悬赏
    if a<=.01: return
    sheet(V,a,470,640,x,y); txt(V,'悬 赏',x+232,y+78,62,a,'#a8321f'); im=figim('wan',330,eyes='open',mouth='smile'); ov(V,im,x+232-im.shape[1]/2,y+120,a); txt(V,'万小山',x+232,y+508,48,a); txt(V,'灵石三十块',x+232,y+575,44,a,'#a8321f')
def notes3(V,a,u,v): # 三个人带的话；u 一张张出来，v 一行行亮
    for i,n in enumerate(('头一个','第二个','第三个')):
        e=ease(u*3-i)*a
        if e<=.01: continue
        x=470+i*478; sheet(V,e,470,400,x,36+24*(1-e),0); txt(V,n,x+230,92,42,e,'#7a2c20')
        for j,l in enumerate(('储物袋，一个别少','有拿木剑的，换一天','伤他，一块不给')):
            h=ease(v*3-j); y=176+j*80; h>0 and ov(V,pic('hl7',420,62,lambda g:g.fill(R4(6,8,414,56),'#ffd27a',.7,5),1.),x+22,y-34,e*h*.9); txt(V,l,x+230,y,38,e*(.35+.65*h))
def stuff(V,a,u,v,z): # 护身符、铜镜；z 镜子放大
    if a<=.01: return
    soften(V,a*(.35+.65*z),.6); s=pic('hsf',190,330,lambda g:(g.shp(cr([[10,10,1],[180,12,1],[178,320,1],[12,318,1]],3,True),'#f2d98a',5,'#7a5418'),[g.ln(cr(p,6),9,'#c4332a',1,.1,.1) for p in ([[40,60],[95,40],[150,62]],[[95,44],[60,110],[130,140],[60,180],[95,220]],[[44,250],[95,236],[148,254]],[[95,230],[95,296]])]),1.15); ov(V,s,620-160*z,150+30*(1-u),a*u*(1-z))
    if v>0: R=int(150+150*z); m=pic('jingb',640,640,lambda g:mirror(g,320,320,300),1.); m=cv2.resize(m,(2*R,2*R),interpolation=cv2.INTER_AREA); cx=1230-270*z; cy=325+145*z; ov(V,m,cx-R,cy-R+30*(1-v),a*v)
def rub(V,a): # 拓印
    if a<=.01: return
    sheet(V,a,470,500,1330,60); ov(V,pic('tuoyin',380,380,lambda g:(g.fill(El(190,190,176,176),'#3a3532',.35,14),mirror(g,190,190,165,1)),1.),1370,112,a)
def ledger(V,a,u1,u2,u3): # 旧账：第二天花光过谁
    if strip(V,a,330,None,56,1180) is None: return
    txt(V,'第二天花光过的人',1305,112,44,a,'#7a2c20')
    for x,w,n,s,e in ((1010,'zhishi6','执事','第三天又花 · 五十八',u1),(1600,'qing','青纹道人','五十九',u2)):
        if e>0: im=figim(w,230,eyes='half' if w!='qing' else 'angry',mouth='flat'); h=150; ov(V,im[:h],x-300+40,150,a*e); txt(V,n,x+80,212,44,a*e); txt(V,s,x+(95 if w=='qing' else 110),278,34 if w!='qing' else 52,a*e,'#2a5a4c' if w=='qing' else '#8a7a5c')
    u3>0 and ov(V,pic('circ',330,150,lambda g:g.ln(cr([[40,80],[90,24],[200,14],[300,50],[304,104],[200,138],[80,130],[30,86],[60,50]],7),9,'#c4332a',1,.05,.2),1.),1530,204,a*u3)
def split30(V,a,u0,u1,u2,u3,u4): # 三十块怎么分
    if strip(V,a,360,None,50,1430) is None: return
    q=big('stone'); n6=u1
    for i in range(24): # 剩下二十四块分两堆
        r,c_=divmod(i,12); side=0 if c_<6 else 1; x=640+c_*88; x+=(-70 if side==0 else 120)*u2; y=225+r*80; e=ease(u1*26-i)
        e>0 and ov(V,cv2.resize(q,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA),x-43,y-43,a*e)
    if u0>0 and u1<1: [ov(V,q,1000+i*110-60,225,a*min(1,u0*6-i if u0*6>i else 0)*(1-ease(u1*3))) for i in range(6)]; txt(V,'三个散修 · 定金六块',1230,122,46,a*u0*(1-ease(u1*3)),'#7a2c20')
    u1>0 and txt(V,'袋里还剩二十四块',1180,122,46,a*ease(u1*2)*(1-u2),'#7a2c20')
    if u2>0: txt(V,'万小山 · 十二',790,122,44,a*u2,'#7a2c20'); u4>0 and txt(V,'你 · 十二',1480,122,44,a*u4,'#2a5a4c')
    if u3>0:
        for k in range(2): s=pic(('xf',k),80,140,lambda g:(g.shp(R4(5,5,75,135),'#f2d98a',3.5,'#7a5418'),g.ln(cr([[20,30],[40,20],[40,60],[22,80],[58,96],[40,124]],4),5,'#c4332a',1,.1,.1)),1.); ov(V,s,1075+k*52,90-8*k+(-10*u3 if k else 0),a*u3)
def dark(c,a,x=0.,z=5.6): a>.01 and c.post(lambda V:_dk(V,a))
_DV=[None]
def _dk(V,a):
    if _DV[0] is None: yy,xx=np.mgrid[0:270,0:480].astype(np.float32); _DV[0]=cv2.resize(np.clip(((xx-240)/290)**2+((yy-150)/170)**2,0,1),(1920,1080))
    V.out[:]=(V.out*(1-a*(.35+.65*_DV[0]))[...,None]).astype(np.uint8)
def flash(c,a,col=(225,245,255)): a>.01 and c.post(lambda V:V.out.__setitem__(slice(None),cv2.addWeighted(V.out,1-a,np.full_like(V.out,col),a,0)))
def jolt(c,t0,amp,k=8.):
    s=c.T-t0; 0<=s<.6 and c.post(lambda V:shake(V,amp*math.exp(-s*k),c.T))
def shake(V,a,t): n=int(t*25); V.out[:]=cv2.warpAffine(V.out,np.float32([[1,0,a*math.sin(n*2.4)],[0,1,a*.8*math.sin(n*3.1+1)]]),(1920,1080),borderMode=cv2.BORDER_REFLECT)
def duo(c,yo={},wa={}): # 炕上两个人，中间摊着账本
    c.P('ce',-.2,3.22,1.25,y=.46,fl=0,key=-.1); c.M('you',-1.05,3.5,y=.45,sit=True,**dict(dict(eyes='open',mouth='smile',armR=-.7,eR=-.9,armL=-.6,eL=-1.0),**yo)); c.M('wan',.68,3.5,y=.45,sit=True,flip=True,**dict(dict(eyes='open',mouth='smile',armR=-.7,eR=-.9,armL=-.6,eL=-1.0),**wa))
hilt=people.hilt; fing=people.fing
# ---------- 手里的、身上的 ----------
def jingh(P,O,ink,G,E): O(1,52,12,12,'#c08d4c',ink,1.8); O(1,52,9,9,None,'#6b4a22',1); [P(f'M{1+4*math.cos(a):.1f} {52+4*math.sin(a):.1f}L{1+8*math.cos(a):.1f} {52+8*math.sin(a):.1f}',None,'#f0d79a',1.8) for a in [i*.628 for i in range(10) if i!=7]]
def fuh(P,O,ink,G,E): P('M-8 40L12 38L14 66L-6 68Z','#f2d98a',ink,1.6); P('M2 44q6 6 0 11q-5 5 3 9',None,'#c4332a',2)
def wanh(P,O,ink,G,E): O(0,50,9,5.5,'#e8e2cf',ink,1.6); P('M-9 50Q-7 61 0 61Q7 61 9 50Z','#f6f0e0',ink,1.6) # 茶碗
def daih(P,O,ink,G,E): P('M-10 44Q1 38 13 44Q21 60 14 70Q2 76 -11 70Q-18 58 -10 44Z','#56606c',ink,1.9); P('M-9 46Q2 51 12 46',None,'#3f8a80',2.8); P('M-4 58q6 -5 12 0',None,'#3f8a80',2) # 青纹的储物袋
def daoh(ang): # 手里那把飞刀
    a=round(ang/5)*5; return ph(f'daoh{a}',lambda P,O,ink,G,E:(G(f'translate(1 44) rotate({a})'),P('M-3 -6h7v16h-7Z','#2f4a48',ink,1.4),P('M-5 10Q-8 34 1 48Q8 34 6 10Z','#b9ccd0',ink,1.6),P('M1 14L1 40',None,'#5f7f86',1.1),P('M-1 -6q-6 -6 -3 -13M2 -6q2 -7 7 -10',None,'#3f8a80',2),E()))
_ws=people.LOOK['wan']['front']
def hurt(k): return ph(f'hurt{k}',lambda P,O,ink,G,E:(_ws(P,O,ink,G,E),(P('M-26 -90Q-18 -96 -12 -88Q-12 -76 -20 -74Q-28 -78 -26 -90Z','#b23a2c',None),P('M-23 -84l8 -3',None,'#7a1f18',1.8)) if k==1 else (P('M-30 -92Q-20 -100 -9 -90L-10 -74Q-20 -70 -30 -76Z','#efe9da',ink,1.5),P('M-30 -84Q-20 -80 -9 -84M-28 -78Q-20 -74 -10 -78',None,'#b9a888',1.2),P('M-22 -87q4 -2 6 1',None,'#c4685a',3))))
def stain(P,O,ink,G,E): people.patch(P,O,ink,G,E); P('M-30 -66q6 -4 8 2q2 8 -6 8q-6 -4 -2 -10Z','#a8443a',None,1,.85)
# 青纹褪去易容的中间两步
people.CAST['cha1']=dict(people.CAST['cha'],hair='#7d7c76'); people.LOOK['cha1']=dict(front=zfront,faceExtra=lambda P,O,ink,G,E:(P('M-2 22Q12 30 28 21Q28 36 14 50Q2 38 -2 22Z','#a5a39a',ink,1.6),P('M10 13Q2 13 -5 20M18 13Q26 13 33 20',None,'#a5a39a',4.4),P('M-21 -6q5 5 4 11M34 -4q-3 4 -2 8',None,'#b09a7c',1.4,.7)))
people.CAST['cha2']=dict(cloth='#6b665f',light='#8a857d',belt='#3f4a48',hair='#45484a',tie='#3f8a80'); people.LOOK['cha2']=dict(faceExtra=lambda P,O,ink,G,E:(P('M4 24Q14 30 24 24Q24 36 14 46Q5 36 4 24Z','#55575a',ink,1.5),P('M10 13Q3 13 -2 18M18 13Q25 13 30 18',None,'#45484a',3)))
class KP: # 飞行路线：绝对时间的关键点
    def __init__(s,*k): s.t=[a[0] for a in k]; s.f=PchipInterpolator(s.t,np.array([a[1:] for a in k],float),axis=0)
    def __call__(s,t): return s.f(min(s.t[-1],max(s.t[0],t)))
def knife(c,x,y,z,r=0.,flip=True,s=1.15): t,a,b=c.S['dao']; a*=s;b*=s; c.w.bill(t,x,z,a,b,c.cam,y=y-b/2,fl=32,key=-.14,rot=r,piv=(0,b/2),flip=flip,out=c.out,L=(1.05,0))
def gtrail(F,J,f,t,n=18,dt=.014,w=.15,a=.85): P=[J(*f(t-j*dt)[:3])[0] for j in range(n,-1,-1)]; k=J(*f(t)[:3])[1]; F.rib(P,k*w,(84,150,40),.72*a,False,ta=.95,tb=.05); F.rib(P,k*w*.42,(190,245,205),.95*a,False,ta=.95,tb=.05)
def ball(F,J,f,t,r=.16): # 火弹
    P=[J(*f(t-j*.016)[:3])[0] for j in range(18,-1,-1)]; p,k=J(*f(t)[:3]); F.rib(P,k*r*1.9,(40,110,235),.85,False,ta=.95,tb=.05); F.rib(P,k*r*1.1,(60,190,255),.95,False,ta=.95,tb=.05); F.rib(P,k*r*.45,(200,245,255),1.,False,ta=.95,tb=.05); F.dot(*p,k*r*(1+.1*math.sin(t*40)),(60,170,250),.95,False); F.dot(*p,k*r*.62,(190,240,255),.95,False); F.glow(*p,k*r*4.2,GOLD,.75)
def flames(F,J,x,y,z,t,s=1.,n=9,a=1.):
    for i in range(n): u=(t*1.5+i*.37)%1; b=(i*.73%1-.5)*.30*s; p,k=J(x+b*(1-u*.4),y+.55*s*u,z); F.rib([p+np.array([k*.03*s*math.sin(j*.9+t*9+i),k*.07*s*(4-j)]) for j in range(9)],k*.10*s*(1-u),(40,120,240) if i%2 else (80,200,255),a*(1-u)**.6,False,ta=.5,tb=.6)
def TM(c,who,x,z,**o): c.M(who,x,z,y=o.pop('y',0)+TH,**o)
def TB(c,p,x,z,a=1.): c.B(p,x,z,y=2.15+TH,a=a)
def drainfx(c,x,z,t0,v0=59,d=.55,y=2.15): # 条一下子空了
    u=min(1,max(0,(c.T-t0)/d)); n=round(v0*(1-ease(u))); c.B(n,x,z,y=y+TH)
    0<u<1 and c.F(lambda F,J:[F.dot(*(J(x+(i/17-.5)*.7,y+TH+.05,z)[0]+J(0,1,z)[1]*np.array([.25*math.sin(i*2.1)*s_,.75*s_*s_-.22*s_])),J(0,1,z)[1]*.022*(1-s_*.6),AMB if i%2 else CREAM,1-s_,False) for i in range(18) for s_ in [min(1,max(0,u*1.5-i/36))] if 0<s_<1])
def SANS(c,x,z,n='san3',**o): TM(c,n,x,z,**dict(dict(eyes='open',mouth='flat'),**o))
def hudof(t):
    return f'第61天 · 好感61%|炼气一层|灵石 {14 if t>=T(104,.35) else 2} 块'
POPS=[T(104,.35)]; lib6.hudof=hudof; lib6.POPS=POPS
TPD=dict(TPM); HLE=dict(HLD)
# ================= 回忆 =================
LG=lambda f:R_(0,1.5,1.4,0,1.15,6.1,1380)
@mem('mjs','HX',DAY,(R_(-2.4,1.5,3.0,-2.6,1.2,PZ),R_(-2.4,1.5,3.3,-2.6,1.2,PZ)),3.,4.4)
def _(c): c.M('wan',-3.2,PZ+.2,eyes='happy',mouth='grin',armR=-.9,handR=hold('bing') if 0 else None); c.M('you',-2.15,PZ-.1,eyes='open',brow=-.4,armR=-1.5,eR=-.2,handR=jue); SW(c,-1.15,1.35+.07*math.sin(c.t*3),r=.05*math.sin(c.t*2))
@mem('wu9','LN',NIGHT,(R_(.1,1.45,2.4,.35,1.15,6.1),R_(.35,1.2,3.6,.55,.95,6.1)),3.2,3.)
def _(c): c.M('wu9',.5,6.1,flip=True,eyes='angry',mouth='smile',armR=-.4,armL=-.3,eL=-.6); c.P('jing',.42,6.0,1.15,y=.40+.01*math.sin(c.t*3),fl=32,key=-.12,rot=.10*math.sin(c.t*2.4)); c.F(lambda F,J:gl_(F,J,.42,.52,5.95,.22,.35+.25*math.sin(c.t*3),GOLD))
@mem('ln1','LN',NIGHT,(R_(0,1.5,1.2,0,1.0,6.1),R_(-.2,1.45,1.7,-.2,.95,6.1)),3.6,4.6)
def _(c): c.M('wu9',.9,6.3,rot=1.35,y=.06,eyes='closed',mouth='flat'); c.P('jing',.25,5.8,1.2,y=.02,fl=32,key=-.1); c.M('wan',-.95,6.0,sit=True,eyes='wide',mouth='o',armR=-.9,armL=-.8,sweat=1,tilt=.05*math.sin(c.t*14)); c.M('you',-1.8,6.15,eyes='wide',mouth='o')
@mem('han1','LN',NIGHT,(R_(.2,1.5,1.4,.3,1.0,6.1),R_(.4,1.45,1.8,.5,.95,6.1)),3.4,4.4)
def _(c): k=abs(math.sin(c.t*2.4)); c.M('wu9',1.5,6.4,rot=1.35,y=.06,eyes='closed'); c.M('thug',-.6,6.6,rot=-1.35,y=.06,eyes='closed',flip=True); c.M('han0',.45,6.0,eyes='half',mouth='flat',lean=.45*k,hy=14*k,armR=-.9,eR=-.2,armL=-.9,eL=-1.2,handL=dkk,handR=dkk if k<.5 else None)
@mem('huo1','YM',DAY,(R_(.2,1.5,1.6,.4,1.2,7.2,1350),R_(.2,1.5,1.8,.4,1.2,7.2,1350)),3.6,5.4)
def _(c): # 练火弹术：三发两发打歪
    i=int(c.t/1.15); u=(c.t%1.15)/1.15; tx,ty=((2.5,2.5),(2.6,.35),(2.15,1.15))[min(i,2)]; hit=i>=2; c.M('wan',-1.3,7.2,eyes='angry' if u<.4 else ('happy' if hit else 'wide'),mouth='teeth' if u<.4 else ('grin' if hit else 'o'),armR=-1.6 if u>.2 else -.7,eR=-.1 if u>.2 else -1.6,lean=.12*(u>.2),hy=6); c.w.box(2.0,2.3,0,1.5,7.1,7.2,t_wood('tppost',.18,2.9,'#6d4632')) if 0 else c.P('scare',2.15,7.2,.9)
    def f(F,J):
        g=lambda t:np.array([-.8+(tx+.8)*(q:=min(1,max(0,(t-.22)/.40))),1.15+(ty-1.15)*q+.25*math.sin(math.pi*q),7.15]); s=u*1.15
        .22<s<.64 and ball(F,J,g,s,.13); 0<s-.62<.4 and burst(F,J,tx,ty,7.1,(s-.62)/.4,1,.7,3+i,GOLD)
    c.F(f)
@mem('bei','CT',DAY,(R_(.1,1.6,5.4,.3,1.35,9.8),R_(.15,1.55,5.9,.35,1.3,9.8)),3.6,4)
def _(c): k=ease((c.t-.4)/.4); s=c.t>1.5; c.M('you',-.5,9.7,eyes='open',mouth='talk' if .4<c.t<1.4 else 'flat',armR=-.2-1.9*k,eR=-.2,handR=fing(1)); x=1.0+1.6*ease((c.t-1.9)/1.4); c.M('qing',x,9.75,flip=not s,walk=c.t>1.9,eyes='open',mouth='flat',armR=-1.3 if s and c.t<2.2 else -.2); c.B(round(2*(1-ease((c.t-1.1)/.3))),x,9.75)
@mem('bing7','HX',DAY,(R_(-.5,1.5,3.2,-.3,1.4,PZ,1390),R_(-.5,1.5,3.5,-.35,1.4,PZ,1390)),3.2,4.2)
def _(c): k=ease((c.t-.7)/.5); X=.1-.5*k; c.P('bing',X,PZ,1.1,y=1.15,key=-.02); t,b,_=c.S['rope']; c.w.bill(t,(X+.1)/2,PZ,b,1.6,c.cam,y=1.5,out=c.out,fl=0,rot=.15*k,piv=(0,1.6)); c.M('wan',-.95+-.45*k+.3*(1-k),PZ+.15,eyes='happy',mouth='smile',armR=-1.7,eR=-.2); SW(c,.75,1.3,r=0)
@mem('san','TT',DAY,(R_(.2,1.7,.6,.2,1.5,5.4,1330),R_(.2,1.7,.9,.2,1.5,5.4,1330)),3.6,4.8)
def _(c): [SANS(c,x+.5*c.t,5.5+.1*i,n,walk=True,eyes='open',mouth='flat') for i,(n,x) in enumerate((('san1',-1.5),('san2',-.5),('san3',.5)))]
# ================= 一 · 悬赏 =================
def qiao(P,O,ink,G,E): P('M-5 36L8 36L6 74Q1 80 -3 74Z','#6b3f2a',ink,1.8); P('M-5 42L8 42M-4 66L6 66',None,'#c9a661',2.4); O(1.5,36.5,5,2.2,'#241a16',None) # 空刀鞘
def bishou(g): g.shp(cr([[62,20,1],[130,17],[172,31,1],[130,45],[62,42,1]],6,True),g.lg([(0,'#f4f6f5'),(.5,'#c3cccd'),(1,'#8f9a9c')],0,16,0,46),2.4,BR); g.ln(np.array([[68,31.],[158,31]]),1.6,'#7c878a',.9,.1,.3); g.shp(np.array([[54,12.],[63,12],[63,50],[54,50]]),'#b08a4a',2,BR); g.shp(np.array([[16,24.],[54,23],[54,39],[16,38]]),'#6b3f2a',2,BR); [g.ln(np.array([[x_,24.],[x_+5,38]]),1.8,'#3f241a',.9,0,0) for x_ in (22,31,40)]
def dagger(c,x,y,z,r=0.,s=1.): t,a,b=c.S['bishou']; a*=s;b*=s; c.w.bill(t,x,z,a,b,c.cam,y=y-b/2,fl=32,key=-.14,rot=r,piv=(0,b/2),flip=True,out=c.out,L=(1.05,0))
def xuan(g):
    g.shp(cr([[8,10,1],[210,4],[412,12,1],[418,290],[410,552,1],[200,558],[10,548,1],[4,280]],6,True),'#f3e8c8',4,'#6b5a48')
    tx=lambda s,x,y,q,c:g.add(f'<text x="{x}" y="{y}" {SF} font-size="{q}" text-anchor="middle" fill="{c}">{s}</text>'); tx('悬 赏',210,112,56,'#a8321f')
    q=dict(people.LOOK['wan'],eyes='open',mouth='smile',rig=dict(lean=0,tilt=0,hx=0,hy=0,stR=1,stL=1,hem=0,fA=(-13,0),fB=(13,0),sR=-.1,eR=-.35,sL=.2,eL=-.35,iR=-.25,iL=.12,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in (-20,-15))),contact=0,t=0.); person_rig(g,205,410,265,1,'wan',q)
    tx('万小山',210,462,50,'#3a3028'); tx('灵石三十块',210,524,44,'#a8321f')
def ring_s(F,J,x,y,z,u):
    for i in range(12): a=i*.5236; r0,r1=.28+.25*u,.28+.25*u+.22*(1-u); F.rib([J(x+math.cos(a)*(r0+(r1-r0)*q),y+math.sin(a)*(r0+(r1-r0)*q),z)[0] for q in np.linspace(0,1,5)],J(0,1,z)[1]*.030,(60,70,215),1-u,False,ta=.3,tb=.5)
HIT=.46; PX,PY,PZ_=-2.96,TH+1.36,4.58; ST=T(1,.18); DROP=T(1,.45)
KD=KP((-.02,1.0,TH+1.62,4.5),(.22,-1.1,TH+1.60,4.60),(HIT,PX+.02,PY+.40,PZ_))
K=(('san1',.55),('san2',1.45),('san3',2.35))
@tk(0,0,5,1,'TT',DAY,[(0,0,R_(-1.5,1.62,1.35,-1.9,1.55,5.2,1360),3.8),(0,.18,R_(-1.6,1.62,1.5,-2.1,1.6,5.2,1360),3.7),(0,.75,R_(-2.25,1.66,2.45,-2.5,1.66,5.1,1390),2.6),(1,.70,R_(-2.3,1.66,2.6,-2.5,1.66,5.1,1395),2.5),(2,.80,R_(-1.5,1.64,1.5,-1.75,1.55,5.3,1360),3.8),(3,.45,R_(-1.45,1.62,1.8,-1.65,1.52,5.3,1365),3.5),(4,.95,R_(.1,1.72,.0,.05,1.6,5.6,1340),5.6),(5,1,R_(.25,1.7,.45,.2,1.58,5.6,1350),5.2)])
def _(c): # 匕首带着悬赏单钉到万小山跟前；镜头拉开，三个杀手在招手
    f=c.T; s=f-HIT; fly=s<0; p=KD(f); sw=0 if fly else .22*math.exp(-s*3.2)*math.sin(s*15)
    # 悬赏单跟着刀飞，钉住以后荡两下
    t,a,b=c.S['xuan']; tw=1 if not fly else max(.25,abs(math.cos(f*16))); x,y,z=(p[0]+.18,p[1],p[2]+.05) if fly else (PX,PY+.40,PZ_+.04)
    c.w.bill(t,x,z,a*tw,b,c.cam,y=y-b+.07,fl=0,key=-.10,rot=(.5*math.sin(f*13) if fly else sw),piv=(0,b-.07),out=c.out,L=(1.06,0))
    if f>=ST-.12: u=min(1,max(0,(f-ST+.12)/.12)); t,a,b=c.S['sha']; m=1+1.5*(1-u); bx=PX+.25; c.w.bill(t,bx,PZ_-.02,a*m,b*m,c.cam,y=PY-.28-b*m/2+b/2-.0,fl=0,key=-.16,rot=.16+sw,piv=(0,b*m/2),out=c.out,L=(1.06,0),op=u) if 0 else c.P('sha',bx,PZ_-.02,m,y=PY-.40-(m-1)*b/2,fl=0,key=-.16,op=u)
    st=0 if fly else min(1,s/.06); dagger(c,p[0]+.16*st,p[1]+.13*st,p[2]-.02,r=.62*st+(0 if fly else .12*math.exp(-s*5)*math.sin(s*60)),s=1.15-.2*st)
    # 万小山：正吃饼 → 刀擦着鼻尖过去，往后一仰 → 看见自己的脸 → 饼掉了
    bk=c.on(0,.08,.10)*(1-c.on(0,.34,.35)); lo=f>T(0,.40); tn=f>T(2,.55); gulp=has(c,1,.5,1); nod=has(c,3,.35,.95)
    TM(c,'wan',-1.78+.16*bk,5.3,flip=not tn,eyes='happy' if f<.2 else 'wide' if f<T(2,.1) else 'half' if tn else 'open',mouth='smile' if f<.2 else 'o' if f<T(1,.95) else say(c,(3,.5,.9),(4,.02,.95),(5,.02,.9),e='flat'),look=(0,0) if f<.6 else (4,-1) if not tn else (0,0),armR=-1.75 if f<DROP else -.35 if f<T(4) else -.5-1.35*c.on(4,.35,.3),eR=-1.35 if f<DROP else -.6 if f<T(4) else -.25,armL=-.2-1.0*bk,eL=-.5,lean=-.30*bk+.08*has(c,0,.5,1),hy=5*bk,hx=-4*bk,tilt=.05*gulp*math.sin(f*16)+.16*abs(math.sin(c.at(3,.35)*6))*nod,sweat=T(0,.2)<f<T(2,.5),snap=0)
    if f<DROP: c.P('bing',-2.27+.16*bk,5.2,.95,y=TH+.76+.30*bk,fl=0,key=-.08)
    if f>=DROP: v=f-DROP; h=.76-4.9*v*v; b2=0 if h>0 else max(0,.9*(v-.404)-4.9*(v-.404)**2) if v>.404 else 0; c.P('bing',-2.27-.10*min(v,.75),5.1,.95,y=TH+.04+max(h,b2,0),fl=0,key=-.05,rot=min(v,.75)*4)
    # 你走过来问
    x,z,_,w,d=way(c,(1,.95,1.6,5.45),(2,.50,-.62,5.4)); f>T(1,.9) and TM(c,'you',x,z,walk=w,flip=f<T(4,.45),eyes='open' if f<T(4,.5) else 'wide',mouth=say(c,(2,.45,.95),e='flat' if f<T(4,.5) else 'o'),armR=-.2-1.2*has(c,2,.5,1),eR=-.3,lean=.06,look=(0,0))
    # 三个杀手一直站在那边，镜头拉开才看见；挨个招手
    for i,(n,X) in enumerate(K):
        t0=T(4,.55)+i*.50; up=c.on(4,.55,.28) if 0 else ease((f-t0)/.26); f>T(3,.9) and SANS(c,X,5.75+.12*(i%2),n,flip=True,eyes='half' if up<.4 else 'happy',mouth='flat' if up<.4 else 'grin',armR=-.2-2.15*up-.30*math.sin((f-t0)*13)*(up>.9),eR=-.5+.35*math.sin((f-t0)*13+.8)*(up>.9),**(dict(armL=2.0*up-.1,eL=.35,handL=qiao) if i==2 else {}),lean=.10*up,hy=4*math.sin(math.pi*min(1,up)),tilt=.05*math.sin((f-t0)*6.5)*(up>.9)); up>.5 and TB(c,61,X,5.75,a=(up-.5)*2)
    def g(F,J):
        fly and [F.rib([J(*(KD(f-j*.012)+np.array([.25,h_,0])))[0] for j in range(14,-1,-1)],J(0,1,4.7)[1]*.020,CREAM,.8,False,ta=.9,tb=.05) for h_ in (-.05,.05)]; 0<=s<.42 and (burst(F,J,PX+.05,PY+.40,PZ_-.05,s/.42,1,.55,5,GOLD),puff(F,J,PX+.1,4.95,s/.42,.5,6,.8,2)); v=f-.23
        0<v<.30 and [F.rib([J(-2.35+.14*i+.02*q,TH+1.45+.16*math.cos(q),5.0)[0] for q in np.linspace(.2,2.9,9)],J(0,1,5)[1]*.018,CREAM,1-v/.3,False) for i in range(3)]
        v=f-ST; 0<=v<.4 and ring_s(F,J,PX+.25,PY-.17,4.5,v/.4)
    c.F(g); jolt(c,HIT,13); jolt(c,ST,9)
@tk(6,0,9,1,'TT',DAY,[(6,0,R_(-.35,1.68,.9,-.45,1.62,5.4,1350),4.4),(7,.1,R_(-.45,1.66,1.35,-.55,1.60,5.4,1360),4.0),(9,1,R_(-.5,1.64,1.75,-.6,1.56,5.4,1370),3.6)])
def _(c): # 第三个凑上来：亮定金，让万小山带话，自己不好意思开口
    f=c.T; x,z,_,w,d=way(c,(6,-.10,1.9,5.35),(6,.16,.52,5.15)); bag=c.on(6,.20,.25)*(1-c.on(7,.0,.3)); shy=has(c,7,.05,1) or has(c,8,0,1); ask=f>T(9); pk=c.on(7,.05,.3)
    for X,n,i in ((-.04,'san1',4),(1.62,'san2',1)): SANS(c,X,5.95+.1*i,n,flip=True,eyes='happy' if f>T(9,.3) else 'open',mouth='smile',armR=-.25,tilt=.04*math.sin(c.t*2+i))
    TM(c,'wan',-1.78,5.3,eyes='half' if f<T(7) else 'open',look=(5,1) if f<T(7) else (0,0),mouth=say(c,(7,.02,.95),(9,.02,.95),e='flat'),armR=-.25-1.05*has(c,9,.1,.9)-.6*has(c,7,.1,.8),eR=-.5,armL=-.2,tilt=.04*math.sin(c.t*3))
    TM(c,'you',-.62,5.42,flip=f<T(6,.0) or f>T(7,.15),eyes='open' if f<T(9,.45) else 'wide',look=(0,0),mouth=say(c,(8,.02,.95),e='flat' if f<T(9,.5) else 'o'),armR=-.25-.8*has(c,8,0,1),eR=-.6,tilt=.05*has(c,8,0,1))
    TM(c,'san3',x,z,walk=w,flip=True,eyes='open' if f<T(7) else 'half' if shy else 'happy',look=(0,0) if not shy else (3,5),mouth='smile' if f<T(7) else 'flat' if shy else 'grin',armR=-.2-1.0*bag-1.9*shy*pk-(1.0+.25*math.sin(c.t*8))*ask,eR=-.8 if bag>.3 else -1.5 if shy else -.4,handR=dkk if bag>.3 else None,armL=-.25,handL=qiao,lean=.08*shy,tilt=.06*math.sin(c.t*6)*shy)
    a=bag; c.post(lambda V:strip(V,a,200,'定金',70,900) and row(V,'stone',6,960,200,118,a,lambda i:(ease(c.at(6,.35+.07*i)/.15),0)))
@tk(10,0,15,1,'TP',TPD,[(10,0,R_(-.1,1.5,-.7,-.1,1.66,3.4,1350),4.2),(13,.0,R_(-.2,1.5,-.5,-.2,1.66,3.4,1350),4),(15,1,R_(-.25,1.5,-.4,-.25,1.65,3.4,1360),3.9)],fade=.4)
def _(c):
    f=c.T; duo(c,dict(eyes='open' if f<T(13) else 'wide',look=(2,-5),mouth='flat' if f<T(13) else 'o',armR=-.7,tilt=.06*(f>T(13))),dict(eyes='half' if f<T(12) else 'open',look=(0,4) if f<T(11) else (-2,-5) if f<T(13) else (-5,0),mouth=say(c,(12,.02,.9),(13,.02,.9),(15,.02,.95)),armR=-1.0+.14*math.sin(c.t*12)*(f<T(11)),eR=-.8,handR=bih if f<T(11,.5) else None)); a=c.on(10,.10,.3); u=(f-T(10,.1))/(T(10,1)-T(10,.1)); v=(c.on(12,.05,.35)+c.on(13,.1,.35)+c.on(15,.05,.35))/3; c.post(lambda V:notes3(V,a,u,v))
@tk(16,0,18,1,'TT',DAY,[(16,0,R_(.1,1.75,-.2,.1,1.65,5.5,1330),5.6),(18,1,R_(.1,1.65,.9,.1,1.55,5.5,1360),4.6)],fade=.4)
def _(c):
    f=c.T
    for i,(n,x) in enumerate((('san1',-1.35),('san2',.05),('san3',1.45))):
        e=c.on(16,.15+.12*i,.3); drop=c.on(18,.12+.10*i,.22); TB(c,61,x,5.55,a=e); SANS(c,x,5.55+.08*(i==1),n,eyes='open' if f<T(17) else 'happy',mouth='smile' if f>T(17) else 'flat',armR=-1.2*(1-drop)-.2+(-1.6-.2*math.sin(c.t*8+i))*has(c,17,.1,.95)*(i!=1),eR=-.7,handR=zhih if drop<.4 else None,tilt=.05*math.sin(c.t*2+i)); drop>.35 and c.P('dan2',x+.45,5.4,1.1,y=TH+.02+max(0,.75*(1-(drop-.35)/.5)),fl=0,key=-.06,rot=1.2*(1-drop))
@tk(19,0,25,1,'TP',TPD,[(19,0,R_(-.7,1.42,.3,-.75,1.2,3.4,1400),3.2),(20,1,R_(-.7,1.4,.6,-.75,1.18,3.4,1400),2.9),(21,.8,R_(-.5,1.42,.1,-.5,1.22,3.4,1390),3.4),(25,1,R_(-.6,1.42,.2,-.6,1.2,3.4,1390),3.3)],fade=.4)
def _(c):
    f=c.T; gd=f>=T(21,.1); duo(c,dict(eyes='half' if f<T(21) else 'open' if f<T(24) else 'wide',look=(3,-4) if f<T(20) else (-3,-4) if f<T(21) else (2,5) if f<T(24) else (0,0),mouth='flat' if f<T(24,.3) else 'o',armR=-1.9 if f<T(21) else -1.1,eR=-1.7 if f<T(21) else -.9,handR=zhes if gd and f<T(21,.5) else zhih if gd else None,armL=-.6,tilt=.07*math.sin(c.t*1.6)),dict(eyes='open',look=(-4,2),mouth='flat'))
    a=c.on(22,.05,.3)*(1-c.on(25,.0,.25)); z=c.on(24,.02,.45); c.post(lambda V:stuff(V,a,c.on(22,.1,.3),c.on(23,.1,.35),z)); z>0 and a>0 and c.post(lambda V:None); bub(c,1190,70,T(25,.02),T(25,1)+.05,'wu9','林子那晚',(-1.05,3.5,2.0))
# ================= 二 · 借镜子 =================
@tk(26,0,29,1,'HL',HLD,[(26,0,R_(.1,1.4,-.9,.1,1.05,2.9,1330),3.8),(27,1,R_(.0,1.3,-.2,.0,1.0,2.9,1380),3.1),(29,1,R_(.1,1.3,-.1,.15,1.0,2.9,1380),3.0)],fade=.45)
def _(c):
    f=c.T; gv=c.on(28,.55,.3); tk_=f>T(29,.10); hl=has(c,27,0,1) or has(c,28,0,.5); c.M('han',-.62,HTZ+.15,sit=True,eyes='half',look=(5,0) if f>T(27) else (2,3),mouth=say(c,(28,.05,.85),(29,.05,.95)),armR=-.75-.65*gv*(1-c.on(29,.2,.3)),eR=-.8+.5*gv,handR=jingh if not tk_ else None,tilt=.05*hl)
    c.M('you',.78,HTZ+.2,sit=True,flip=True,eyes='open' if f<T(27,.3) else 'wide' if f<T(28,.6) else 'happy',mouth=say(c,(26,.1,.9),e='flat' if f<T(28,.6) else 'smile'),armR=-1.1-.15*math.sin(c.t*6)*has(c,26,0,1)-.2*gv,eR=-.6,handR=jingh if tk_ else None,tilt=.16*abs(math.sin(c.at(28,.6)*8))*has(c,28,.6,1))
@tk(30,0,32,1,'CT',DUSK,[(30,0,R_(.2,1.7,4.0,.4,1.55,10,1330),5.8),(31,1,R_(.2,1.6,5.2,.2,1.4,9.8,1370),4.6),(32,1,R_(-.1,1.55,5.8,-.1,1.35,9.8,1390),4)],fade=.45)
def _(c): # 青纹在镇上找了两个月
    f=c.T; x,z,_,w,d=way(c,(30,-.1,2.6,10.4),(31,.4,.6,9.8),(31,.95,.55,9.8),(32,1,-.7,9.8)); c.M('qing',x,z,walk=w,flip=True,eyes='angry' if f<T(32) else 'half',mouth='flat',look=(-5,0) if int(c.t*1.1)%2 else (4,0),armR=-.3,armL=-.75,eL=-.5,handL=hilt); c.M('cun',-1.9,10.2,eyes='wide',mouth='o',armR=-1.0,armL=-1.0,tilt=.1*math.sin(c.t*5)) if f>T(31,.2) else None; bub(c,1180,60,T(30,.06),T(31,.96),'ln1','第一天夜里',(x,z,2.0))
@tk(33,0,34,1,'TT',DAY,[(33,0,R_(.1,1.65,1.4,.2,1.5,5.5,1360),4.1),(34,1,R_(.1,1.6,1.9,.25,1.45,5.5,1380),3.6)],fade=.4)
def _(c):
    f=c.T; g=c.on(33,.45,.3); a=c.on(33,.12,.3)*(1-c.on(34,.75,.25)); got=f>T(33,.72); TM(c,'you',-.6,5.5,eyes='open',mouth=say(c,(34,.02,.95),e='smile'),armR=-.3-1.1*g*(1-c.on(34,.1,.3)),eR=-.4,handR=zhih if not got else None); SANS(c,.78,5.55,'san3',flip=True,eyes='open',mouth='flat' if f<T(34,.6) else 'smile',armR=-1.2*c.on(33,.5,.3)-.1,eR=-.5,handR=zhih if got else None,tilt=.16*abs(math.sin(c.at(34,.4)*8))*has(c,34,.4,.9)); c.post(lambda V:rub(V,a))
@tk(35,0,35,1,'CT',dict(NIGHT,amb=(.86,.80,.80),lamps=[(1.0,2.4,10.4,.2,.48,.85,4.5),(.3,1.4,8.6,.14,.36,.55,3.)]),[(35,0,R_(.3,1.5,6.2,.3,1.3,9.8,1390),3.7),(35,1,R_(.35,1.45,6.6,.4,1.25,9.8,1400),3.3)],fade=.35)
def _(c): f=c.T; SANS(c,-.35,9.85,'san3',y=-TH,eyes='half',mouth='talk' if int(f*9)%2 else 'flat',armR=-1.3,eR=-.4,handR=zhih,lean=.08); c.M('qing',.95,9.8,flip=True,eyes='half' if f<T(35,.55) else 'wide',mouth='flat' if f<T(35,.6) else 'smile',armR=-1.0*c.on(35,.5,.3)-.1,armL=-.75,handL=hilt,look=(4,0))
@tk(36,0,39,1,'YM',AFT,[(36,0,R_(-.3,1.6,2.4,-.2,1.35,7.2,1370),4.9),(37,.5,R_(-.4,1.55,2.8,-.2,1.4,7.2,1380),4.5),(39,.0,R_(-.3,1.55,2.5,-.2,1.3,7.2,1370),4.8),(39,1,R_(-.1,1.6,1.8,.1,1.3,7.2,1360),5.5)],fade=.45)
def _(c):
    f=c.T; k=c.on(36,.25,.35); x,z,_,w,d=way(c,(39,.1,.45,7.2),(39,1.3,1.75,7.2)); c.M('wan',-.75,7.2,eyes='open' if f<T(37) else 'half' if f<T(38) else 'wide' if f<T(39) else 'happy',mouth=say(c,(38,.02,.3),(38,.4,.95),e='flat' if f<T(39) else 'smile'),armR=-1.2+.5*k if f<T(37) else (-1.3-.2*math.sin(c.t*7) if has(c,38,.3,1) else -.2),eR=-.9-.9*k if f<T(37) else -.6,handR=jingh if k<.75 else None,lean=.06*has(c,38,0,1)); c.M('you',x,z,walk=w,flip=f<T(39) ,eyes='open' if f<T(39) else 'happy',mouth=say(c,(39,0,.6),e='flat' if f<T(39) else 'smile'),armR=-1.2*has(c,39,0,.9)-.1,eR=-.4,handR=fing(3) if f>T(39) else None)
    bub(c,1170,60,T(37,.02),T(37,.99),'huo1','练功',(-.75,7.2,1.95)); n=f-T(39,.15); n>0 and c.F(lambda F,J:[F.rib([J(.30+.55*i+.18*math.cos(v),.02,6.75+.16*math.sin(v))[0] for v in np.linspace(0,5.6,20)],J(0,0,6.8)[1]*.035,CREAM,.9*min(1,max(0,n*4-i)),False,ta=.2,tb=.2) for i in range(3)])
# ================= 三 · 歇脚亭 =================
def GUA(c,on=True): # 亭外两个黄衫
    for i,(n,x) in enumerate((('xun',4.9),('shou',5.9))): c.M(n,x,8.7+i*.5,flip=True,eyes='open',mouth='flat',armR=-.3,look=(-3,0))
def SIT(c,w={},y={}): TM(c,'wan',-1.65,6.5,chair=True,**dict(dict(eyes='open',mouth='flat',armR=-.9,eR=-.9),**w)); TM(c,'you',.55,6.5,chair=True,flip=True,**dict(dict(eyes='open',mouth='flat',armR=-.9,eR=-.8),**y))
@tk(40,0,43,1,'TT',LAT,[(40,0,R_(.6,2.3,-2.6,.3,2.0,8,1260),9),(40,.95,R_(.3,1.85,-.6,.2,1.8,7.5,1320),7.2),(42,.3,R_(.0,1.75,.4,-.1,1.65,6.8,1340),6.3),(43,1,R_(-.3,1.65,1.9,-.4,1.45,6.8,1370),4.9)],fade=.5)
def _(c):
    f=c.T; GUA(c); SIT(c,dict(look=(3,0) if f<T(42,.4) else (3,-4),armR=-.5 if f<T(41) else -.9),dict(look=(4,0) if f<T(42,.5) else (0,-4),armR=-1.0)); x,z,_,w,d=way(c,(41,.35,-2.5,8.0),(42,.95,-.55,7.15)); TM(c,'cha',x,z,walk=w,eyes='happy',mouth=say(c,(43,.05,.9),e='smile'),armR=-1.05-.15*has(c,43,.2,1),eR=-.4,handR=cbot,armL=-.5,eL=-1.1,lean=.08); TM(c,'huo',1.5,8.4,chair=True,eyes='half',mouth='flat',armR=-.8); TM(c,'pu',3.0,8.4,chair=True,flip=True,eyes='open',mouth='talk' if int(f*2)%3 else 'flat',armR=-1.1,eR=-.8)
    c.F(lambda F,J:[F.rib([J(-2.5+.05*math.sin(v*6+f*2+i),TH+.95+.7*v,8.5)[0] for v in np.linspace(0,1,12)],J(0,1,8.5)[1]*.04,PALE,.30,False,ta=.4,tb=.6) for i in (0,2)])
@tk(44,0,51,1,'TT',LAT,[(44,0,R_(-.2,1.65,2.4,-.35,1.75,6.9,1380),4.5),(45,1,R_(-.3,1.65,3.4,-.5,1.95,7,1390),3.6),(46,.8,R_(-.15,1.65,2.8,-.2,1.85,6.9,1370),4.2),(49,1,R_(-.15,1.65,2.9,-.2,1.85,6.9,1370),4.1),(51,1,R_(-.35,1.62,3.9,-.5,1.55,7,1400),3.2)])
def _(c):
    f=c.T; e=c.on(44,.25,.4); TB(c,59,-.55,7.15,a=e*(1+.07*math.sin(c.t*9)*has(c,45,0,1))); SIT(c,dict(look=(3,-4),eyes='open' if f<T(50) else 'wide'),dict(look=(0,-5),eyes='open' if f<T(45) else 'wide' if f<T(46) else 'half' if f<T(50) else 'open')); TM(c,'cha',-.55,7.15,eyes='happy' if f<T(50) else 'half',look=(5,3) if f>T(50) else (0,0),mouth='smile',armR=-1.05,eR=-.4,handR=cbot,armL=-.5,eL=-1.1,lean=.05)
    a=c.on(47,.0,.3)*(1-c.on(50,.0,.3)) if not has(c,49,.42,1) else c.on(47,0,.3)*(1-c.on(49,.42,.25)); c.post(lambda V:ledger(V,a,c.on(48,.05,.35),c.on(49,.02,.3),c.on(49,.15,.3))); bub(c,1190,60,T(49,.50),T(50,.0)+.15,'bei','第二天',(-.55,7.15,2.0)); dark(c,.35*c.on(50,.1,.6))
# 倒茶 → 飞刀
NK=KP((T(56,0),-.75,TH+1.22,6.9),(T(56,.10),-1.05,TH+1.20,6.7),(T(56,.62),-1.95,TH+1.27,6.35),(T(56,.80),-3.6,TH+1.45,6.1),(T(56,1),-4.6,TH+2.2,7.6),(T(57,.25),-2.6,TH+2.25,8.4),(T(57,.6),-.9,TH+2.0,7.7))
@tk(52,0,56,1,'TT',LAT,[(52,0,R_(.0,1.6,3.2,.0,1.45,6.7,1390),3.6),(53,1,R_(-.1,1.58,3.5,-.1,1.4,6.7,1400),3.3),(54,.6,R_(-.2,1.55,3.8,-.25,1.35,6.8,1400),3.1),(55,.5,R_(-.9,1.6,2.9,-1.0,1.5,6.6,1380),3.8),(56,1,R_(-1.1,1.6,2.7,-1.15,1.55,6.6,1380),4)])
def _(c):
    f=c.T; tl=c.on(54,.05,.15); bk=c.on(55,.06,.22); atk=f>T(55,.1); SIT(c,dict(eyes='open' if f<T(54,.5) else 'wide',mouth='flat' if f<T(55) else 'teeth',lean=-.62*bk,hx=-6*bk,armR=-.9-1.2*bk,armL=-.1-1.4*bk,eR=-.5,look=(3,-3)),dict(eyes='open' if f<T(54) else 'wide' if f<T(55) else 'angry',look=(0,3) if f<T(54) else (0,-4),mouth=say(c,(53,.02,.95),e='flat' if f<T(55) else 'teeth'),armR=-1.25 if f<T(55) else -.8,eR=-.5,handR=wanh if f<T(55,.4) else None))
    TM(c,'cha',-.55,7.15,eyes='happy' if f<T(53,.7) else 'wide' if f<T(54,.7) else 'angry',mouth='smile' if f<T(53,.7) else 'flat' if f<T(55) else 'teeth',armR=-1.05-.25*tl if not atk else -1.9+.6*c.on(56,.05,.2),eR=-.4,handR=cbot if not atk else None,armL=-.5 if not atk else -1.3,eL=-.9,tilt=.06*tl,fR='jue' if atk else 'open')
    def g(F,J): # 茶水歪出去
        if has(c,52,.4,1) or has(c,53,0,1) or has(c,54,0,1):
            s=tl; x0,y0=-.02,TH+1.02; P=[J(x0+.10*v+.42*s*v,y0-(.30+.12*s)*v*v,6.95)[0] for v in np.linspace(0,1,12)]; F.rib(P,J(0,1,7)[1]*.030,(120,170,190),.85,False,ta=.1,tb=.1)
        s=(f-T(54,.5)); 0<s<.5 and [F.dot(*J(.42+.3*math.sin(i*2.2)*s*2,TH+.66+.5*s-2.2*s*s+.1*(i%3),6.6)[0],J(0,1,7)[1]*.014,(120,170,190),.9,False) for i in range(10)]
        if atk and f>T(56): gtrail(F,J,NK,f,a=1.)
    c.F(g)
    if f>T(56): p=NK(f); q=NK(f+.02)-p; knife(c,*p,r=-math.atan2(q[1],-q[0])*.6 if q[0]<0 else 0,flip=q[0]<0)
    dark(c,.28*c.on(56,.05,.15)); lp=f-T(56,.12); 0<lp<.12 and c.post(lambda V:None); jolt(c,T(56,.10),7)
    u=(f-T(56,.45)); 0<u<.4 and c.F(lambda F,J:burst(F,J,-1.0,TH+.75,6.3,u/.4,-1,.45,6,PALE) if 0 else [F.rib([J(-1.0+.5*math.cos(b)*(u*1.5+q*.05),TH+.72+.5*math.sin(b)*(u*1.5+q*.05),6.3)[0] for q in range(8)],J(0,1,6.3)[1]*.03*(1-u*2.4),(225,232,236),1-u*2.4,False) for b in (.4,1.1,2.0,2.7)])
QX=KP((T(57),-.55,0,7.15),(T(60),-.55,0,7.15),(T(61),-.55,0,7.15))
@tk(57,0,60,1,'TT',LAT,[(57,0,R_(-.3,1.62,4.1,-.5,1.5,7.1,1400),3.1),(58,.0,R_(-.3,1.62,4.0,-.5,1.5,7.1,1400),3.2),(58,1,R_(-.1,1.7,2.4,-.1,1.6,7.1,1370),4.7),(59,.7,R_(.1,1.8,-.2,.1,1.95,7.3,1310),7.3),(60,1,R_(.3,1.8,.5,.4,2.05,7.4,1330),6.8)])
def _(c):
    f=c.T; u=(f-T(57))/(T(58)-T(57)); who='cha' if u<.28 else 'cha1' if u<.52 else 'cha2' if u<.74 else 'qing'; pt=c.on(58,.05,.25)*(1-c.on(59,.0,.15)); up_=c.on(59,.08,.18)*(1-c.on(59,.8,.3)); wl=c.on(59,.30,.5)
    TM(c,who,-.55,7.15,eyes='half' if u<.9 else 'angry' if f>T(59) else 'half',mouth='flat' if u<.5 else say(c,(58,.02,.95),e='smile'),armR=-.3-1.2*pt-2.2*up_,eR=-.25,armL=-.2-2.2*up_,eL=-.3,handR=fing(1) if pt>.4 else None,tilt=.05)
    TM(c,'wan',-2.35+.1*math.sin(c.t),6.0,eyes='wide',mouth='teeth' if f>T(59) else 'o',lean=-.10,hy=7,armR=-1.0,eR=-1.2,armL=-.9,eL=-1.2,sweat=1); TM(c,'you',1.25,6.1,flip=True,eyes='wide' if u<1 else 'open',brow=-.5,look=(0,0) if f<T(60,.3) else (1,-6),mouth='o' if u<1 else 'flat',hy=5,armR=-.9,eR=-.9)
    if f<T(58): p=NK(f); knife(c,*p,flip=False,r=.2*math.sin(f*3))
    else: knife(c,-1.35+.05*math.sin(f*2),TH+1.75+.06*math.sin(f*2.7),7.0,r=.12*math.sin(f*3))
    h=[T(60,.16),T(60,.58)]; hit=max([0]+[math.exp(-(f-a)*6) for a in h if f>=a]); lwall(c,(.50+.35*hit)*wl) if wl>.02 else None
    wl>.02 and c.P('fuz',.95,7.33,1.,y=2.50,fl=32,key=-.12,L=(1+.8*hit,0))
    for n,x,i in (('xun',1.9,0),('shou',3.6,1)): s=min([abs(f-a) for a in h]); r_=f>T(59,.4); X=x if r_ else x+2.2; c.M(n,X,11.6,flip=True,eyes='angry',mouth='teeth',armR=(-2.5 if min([a-f for a in h if a>f] or [9])<.35 else -1.3) if i==0 and f>T(60,-.1) else -1.2,eR=-.2,handR=jian(-60),lean=.10,hy=6,walk=False)
    def g(F,J):
        k=J(0,1,7)[1]
        if 0<u<1: [F.rib([J(-.55+(.50+.06*math.sin(i))*math.cos(v+f*3+i*2.1),TH+.25+1.6*((i/5+f*.4)%1),7.0+.2*math.sin(v+f*3+i*2.1))[0] for v in np.linspace(0,1.8,16)],k*.06,(84,150,40) if i%2 else (190,245,205),.7*math.sin(math.pi*u),False,ta=.4,tb=.4) for i in range(6)]
        o,_=J(.95,2.87,7.3); wl>.02 and (F.glow(*o,k*(.35+.25*hit),GOLD,.5+.6*hit)); hit>.05 and [F.rib([o+k*np.array([r_*math.cos(v),r_*1.2*math.sin(v)]) for v in np.linspace(a,a+1.5,16)],k*.04*hit,AMB,hit,False,ta=.4,tb=.4) for r_,a in ((.5,.4),(.5,2.5),(.5,4.6))]
        0<f-T(59,.25)<.6 and ring(F,J,0,7,(f-T(59,.25))/.6,3.,GOLD,.9)
        for i,a in enumerate(h): s=f-a; 0<=s<.45 and burst(F,J,1.5,TH+1.5,9.5,s/.45,1,.9,4+i,GOLD)
    c.F(g); [jolt(c,a,6) for a in h]
def WALL(c,a=.5): lwall(c,a); c.P('fuz',.95,7.33,1.,y=2.50,fl=32,key=-.12); c.F(lambda F,J:gl_(F,J,.95,2.87,7.3,.35,.5,GOLD))
def OUTS(c): [c.M(n,x,11.6,flip=True,eyes='angry',mouth='teeth',armR=-1.3-.9*(math.sin(c.T*5+i)>.4),eR=-.2,handR=jian(-60),lean=.1,hy=6) for i,(n,x) in enumerate((('xun',1.9),('shou',3.6)))]
WX7,QX7,YX7,ZF=-2.25,.25,1.45,5.55
@tk(61,0,64,1,'TT',LAT,[(61,0,R_(.3,1.75,.8,.2,1.6,5.8,1350),5),(62,1,R_(.4,1.65,1.6,.4,1.5,5.7,1380),4.1),(63,1,R_(.5,1.7,1.2,.5,1.6,5.8,1360),4.5),(64,1,R_(.2,1.8,.4,.2,1.8,6.2,1340),5.7)])
def _(c):
    f=c.T; WALL(c); OUTS(c); bk=-1.5-.35*math.sin(c.t*8)*has(c,61,.1,1); x,z,_,w,d=way(c,(63,.0,1.75,5.2),(63,.5,1.1,6.0),(64,.05,YX7,5.75)); TM(c,'you',x,z,walk=w,flip=f<T(63,.5) or f>T(64,.0),eyes='open' if f<T(64) else 'angry',brow=-.4,mouth='flat',look=(0,0) if f<T(64) else (-1,-5),armR=-.2-2.3*c.on(64,.12,.25),eR=-.2,handR=fing(1) if f>T(64,.15) else None); TM(c,'qing',QX7,ZF,flip=f>T(63,.2),eyes='half' if f<T(63) else 'angry',mouth=say(c,(62,.02,.95),e='smile' if f<T(64) else 'flat'),armR=bk if f<T(63) else -1.0,eR=-.5-.5*abs(math.sin(c.t*4))*has(c,61,0,1),armL=-.3,tilt=.05)
    TM(c,'wan',WX7,ZF,eyes='wide' if f<T(64,.4) else 'open',mouth='teeth' if f<T(64,.4) else 'o',look=(0,0) if f<T(64,.35) else (3,-6),lean=-.08,hy=6,armR=-1.0,eR=-1.1,armL=-.9,eL=-1.2,sweat=1); knife(c,-.65+.12*math.sin(f*1.7),TH+1.85+.07*math.sin(f*2.6),5.6,r=.15*math.sin(f*2)); c.F(lambda F,J:gtrail(F,J,lambda t:np.array([-.65+.12*math.sin(t*1.7)+.3,TH+1.85+.07*math.sin(t*2.6),5.6]),f,10,.02,.06,.3))
    f>T(64,.3) and c.F(lambda F,J:[F.rib([J(.95+.42*math.cos(v),2.87+.50*math.sin(v),7.2)[0] for v in np.linspace(a,a+2.2,18)],J(0,1,7.2)[1]*.04,CREAM,.9,False,ta=.3,tb=.3) for a in (f*3,f*3+3.14)])
# 飞刀、木剑：慢动作
KF=KP((T(65),-.35,TH+1.75,5.6),(T(65,.22),-.30,TH+1.30,5.5),(T(65,.40),-.55,TH+1.02,5.45),(T(66),-.80,TH+.98,5.45),(T(67,.15),-1.18,TH+.96,5.45),(T(67,.55),-1.36,TH+1.04,5.42),(T(68,.1),-1.50,TH+1.14,5.38),(T(69,.0),-1.66,TH+1.20,5.35),(T(69,.22),-2.35,TH+1.24,5.25),(T(69,.38),-3.02,TH+1.28,5.02),(T(71),-3.02,TH+1.28,5.02))
KW=KP((T(65,.5),1.75,TH+.75,5.6),(T(66,.10),1.65,TH+1.35,5.5),(T(66,.40),.35,TH+2.15,5.45),(T(66,.85),-.75,TH+1.45,5.40),(T(67,.2),-1.0,TH+1.12,5.40),(T(67,.6),-1.12,TH+1.08,5.40),(T(68,.15),-1.20,TH+1.10,5.40))
@tk(65,0,70,1,'TT',LAT,[(65,0,R_(-.3,1.7,.8,-.3,1.55,5.6,1350),4.8),(65,.8,R_(-.5,1.6,1.9,-.6,1.45,5.5,1380),3.6),(66,.5,R_(-.4,1.65,1.6,-.4,1.6,5.5,1370),3.9),(67,.3,R_(-.9,1.55,2.5,-1.0,1.4,5.4,1400),2.9),(68,.9,R_(-1.0,1.55,2.4,-1.15,1.4,5.4,1400),3),(69,.5,R_(-1.7,1.6,1.7,-1.95,1.5,5.4,1380),3.8),(70,1,R_(-2.0,1.6,2.3,-2.35,1.5,5.2,1390),3.1)])
def _(c):
    f=c.T; WALL(c,.42); OUTS(c); brk=f>=T(68,.15); gz=c.on(69,.08,.12); p=KF(f); st=f>=T(69,.38); sl=c.on(65,.4,.3)*(1-c.on(69,.0,.1))
    TM(c,'wan',WX7-.12*gz,ZF+.1,eyes='wide' if f<T(70,.5) else 'strain',mouth='o' if f<T(69) else 'teeth',lean=-.10-.22*gz*(1-.6*c.on(70,.2,.4)),hy=7,hx=-5*gz,armR=-1.1,eR=-.8,armL=-.9 if f<T(69,.2) else -1.5,eL=-1.2 if f<T(69,.2) else -2.2,sweat=1,front=hurt(1) if f>T(69,.22) else people.LOOK['wan']['front'],look=(3,0) if f<T(69) else (-4,0) if f>T(70) else (0,0))
    TM(c,'qing',QX7+.2,ZF,flip=True,eyes='angry' if f<T(66,.5) else 'wide' if f<T(69) else 'angry',mouth='teeth',armR=(-2.2 if f<T(65,.15) else -1.6) if f<T(70) else -1.35-.12*math.sin(f*22),eR=-.1,fR='jue',armL=.6,eL=-.4,lean=.12,hy=7,look=(0,0)); cs=f>T(65,.55); TM(c,'you',YX7+.15,5.85,flip=True,eyes='angry',mouth='teeth' if cs else 'flat',armR=-1.7 if cs else -.6,eR=-.1 if cs else -1.6,fR='jue',lean=.14*cs,hy=8*cs,armL=-.3)
    knife(c,*p,r=(0 if not st else .06*math.sin(f*46)*has(c,70,.05,1)+.05)+(-.35 if f<T(65,.25) else 0)-.10*has(c,67,.3,1)-.10*has(c,68,0,1))
    if T(65,.5)<f<T(68,.15): q=KW(f); v=KW(f+.02)-KW(f-.02); ang=math.atan2(v[1],-v[0]) if f<T(66,.9) and math.hypot(v[0],v[1])>.004 else 0.; t_,a_,b_=c.S['sword']; c.w.bill(t_,q[0],q[2],a_*1.3,b_*1.3,c.cam,y=q[1]-b_*.65,fl=32,key=-.16,rot=ang if f<T(66) else -ang,piv=(0,b_*.65),flip=True,out=c.out,L=(1.1,0))
    def g(F,J):
        k=J(0,1,5.5)[1]; f<T(69,.5) and gtrail(F,J,KF,f,20,.02 if sl>.5 else .012,.15)
        if T(65,.55)<f<T(68,.15): trail(F,[J(*KW(max(T(65,.5),f-j*.022)))[0] for j in range(20,-1,-1)],k,a=.9,w=.13); gl_(F,J,*KW(f),.30,.4)
        s=f-T(67,.22); 0<s<.5 and burst(F,J,-1.18,TH+1.03,5.35,s/.5,1,.55,7)
        if has(c,67,.2,1): [F.rib([J(-1.16+q*.05*math.cos(b),TH+1.03+q*.05*math.sin(b),5.35)[0] for q in range(1,9)],k*.018,CREAM,.8*abs(math.sin(f*17+i)),False) for i,b in enumerate((.5,1.4,2.3,-.6))]
        s=f-T(68,.15) # 木剑碎
        if 0<=s<1.6:
            v=s*.75
            for i in range(22): r=np.random.RandomState(i); d=r.uniform(-1.6,1.9); h=r.uniform(.2,1.9); x,y=-1.18+(i/22-.5)*.5+d*v,max(TH+.02,TH+1.1+h*v-2.4*v*v); o,kk=J(x,y,5.3); b=r.uniform(0,6)+9*v; l=kk*r.uniform(.03,.085); n=np.array([math.cos(b),math.sin(b)]); m=np.array([-n[1],n[0]]); F.poly([o-n*l,o+m*l*.32,o+n*l,o-m*l*.22],(58,104,158) if i%3 else (110,170,214),min(1,(1.6-s)*2),False)
        0<=s<.45 and burst(F,J,-1.2,TH+1.1,5.35,s/.45,-1,1.0,9)
        s=f-T(69,.38); 0<=s<.45 and (burst(F,J,-2.98,TH+1.3,4.95,s/.45,1,.45,5,GOLD),puff(F,J,-2.9,5.0,s/.45,.4,5,.7,2))
        if has(c,70,0,1): [F.rib([J(-2.72+.12*i+.02*math.sin(f*40+i),TH+1.28+.16*math.cos(v),5.0)[0] for v in np.linspace(.3,2.8,10)],k*.018,(190,245,205),.8*abs(math.sin(f*12-i)),False) for i in range(3)]
    c.F(g); dark(c,.42*sl); jolt(c,T(68,.15),13); jolt(c,T(69,.38),8)
def fireh(c,F,J,x,y,z,s=1.): p,k=J(x,y,z); F.glow(*p,k*.45*s,GOLD,.7+.15*math.sin(c.T*19)); flames(F,J,x,y-.12,z,c.T,.55*s,8); F.dot(*p,k*.085*s,(80,195,255),.95,False); F.dot(*p,k*.05*s,(205,245,255),1,False)
def stuck(c,r=0.): knife(c,-3.02,TH+1.28,5.02,r=.05+r)
@tk(71,0,76,1,'TT',LAT,[(71,0,R_(-1.6,1.6,1.9,-1.75,1.45,5.5,1380),3.7),(71,1,R_(-1.4,1.65,1.3,-1.4,1.5,5.5,1360),4.3),(72,.8,R_(-.5,1.75,.1,-.45,1.75,5.8,1340),5.6),(74,1,R_(.2,1.65,1.3,.3,1.6,5.8,1370),4.5),(76,1,R_(-.2,1.75,.1,-.3,1.8,5.9,1340),5.7)])
def _(c):
    f=c.T; WALL(c,.42); OUTS(c); stuck(c,.05*math.sin(f*46)*has(c,71,0,1)); up2=c.on(71,.10,.3); hes=has(c,72,.4,1) or has(c,73,0,1); TM(c,'wan',WX7,ZF+.1,eyes='angry' if not hes else 'wide',mouth='teeth' if not hes else 'frown',armR=-1.5*up2-.1,eR=-.2,armL=-1.35,eL=-1.6,lean=.06,hy=8,sweat=hes,front=hurt(1),fR='palm',look=(0,0) if f<T(76,.2) else (3,-5),tilt=.03*math.sin(f*20)*hes)
    x=QX7+.45-.45*c.on(72,.05,.3); TM(c,'qing',x,ZF,flip=True,eyes='angry' if f<T(73) else 'half',mouth=say(c,(73,.02,.95),e='teeth' if f<T(73) else 'smile'),armR=-1.35,eR=-.2 if f<T(73) else -.6,armL=1.1 if f>T(73,.3) and f<T(74) else .4,eL=-.3,hy=6,fR='jue'); TM(c,'you',YX7,5.8,flip=True,eyes='open' if f<T(74) else 'angry',brow=-.5,look=(1,-5) if f<T(74) else (0,0),mouth='talk' if has(c,74,.72,1) else 'flat',armR=-.4 if f<T(76) else -1.1,eR=-.8,lean=.08*has(c,74,.65,1),tilt=-.05*has(c,74,.7,1))
    c.F(lambda F,J:up2>.3 and fireh(c,F,J,WX7+.80,TH+.90,5.35,up2)); s=f-T(74,.72); 0<s<.5 and c.F(lambda F,J:[F.rib([J(YX7-.55-.35*s*2*(1+.3*i)+0*v,TH+1.28+.22*(1+i*.4)*math.sin(v),5.7)[0]-np.array([J(0,1,5.7)[1]*.10*math.cos(v),0]) for v in np.linspace(-1.1,1.1,12)],J(0,1,5.7)[1]*.035,CREAM,1-s*2,False,ta=.4,tb=.4) for i in range(3)])
    bub(c,1190,50,T(75,.02),T(76,.12),'bing7','第五十天',(YX7,5.8,2.2)); f>T(76,.35) and c.F(lambda F,J:[F.rib([J(*(np.array([WX7+.7,TH+1.1,5.4])*(1-v)+np.array([.95,2.8,7.2])*v))[0] for v in np.linspace(a,a+.05,5)],J(0,1,6)[1]*.03,CREAM,.85,False,ta=.2,tb=.2) for a in np.arange((f*.6)%.1,.95,.1)])
# ================= 四 · 让半步 =================
F1=KP((T(80,.75),WX7+.84,TH+.94,5.35),(T(81,.10),-1.2,TH+1.12,5.3),(T(81,.55),.05,TH+1.40,5.5),(T(81,.80),.55,TH+1.9,6.4),(T(82,.02),.95,2.85,7.3))
@tk(77,0,82,1,'TT',LAT,[(77,0,R_(.7,1.65,2.2,.75,1.85,5.8,1390),3.7),(78,1,R_(.6,1.62,2.5,.65,1.75,5.7,1400),3.2),(79,.5,R_(.4,1.65,2.3,.4,1.9,5.6,1390),3.4),(80,.6,R_(.1,1.75,.5,.1,1.5,5.7,1350),5.2),(81,.7,R_(-.1,1.7,.9,.1,1.6,5.7,1360),4.8),(82,.8,R_(.6,1.75,2.2,.8,2.2,7,1380),4.8)])
def _(c):
    f=c.T; brn=c.on(82,.08,1.1); lwall(c,.42*(1-c.on(82,.45,.5))); c.P('fuz',.95,7.33,1.,y=2.50,fl=32,key=-.12,op=1-brn) if brn<.98 else None; OUTS(c); stuck(c)
    sd=c.on(79,.55,.3); dn=c.on(80,.05,.22); z0=T(79,.12); TM(c,'wan',WX7,ZF+.1,eyes='angry',mouth='teeth',armR=-1.5 if f<T(80,.72) else -1.6,eR=-.2 if f>T(80,.72) else -.7,armL=-1.35,eL=-1.6,lean=.06+.12*has(c,80,.72,1),hy=8,front=hurt(1),fR='palm'); qx,qz_=QX7+.08*sd,ZF-.62*sd
    TM(c,'qing',qx,qz_,flip=f<T(81,.5) or f>T(82,.3),eyes='half' if f<T(79,.1) else 'wide' if f<T(81) else 'wide' if f<T(82) else 'angry',mouth='smile' if f<T(78,.5) else 'flat' if f<T(81) else 'o',armR=-1.2 if f<T(81) else -.5,eR=-.4,tilt=-.12*has(c,81,.2,1),look=(0,0) if f<T(81,.7) else (2,-6)); f<T(79,.9) and (TB(c,59,qx,qz_,a=c.on(77,.05,.3)) if f<z0 else drainfx(c,qx,qz_,z0))
    TM(c,'you',YX7-.15-.1*dn,5.8-.45*dn,flip=True,eyes='angry' if f<T(80) else 'strain',brow=0,mouth=say(c,(78,.02,.95),e='flat' if f<T(80) else 'teeth'),look=(0,-5) if has(c,77,0,1) else (0,0),armR=-1.35*c.on(77,.6,.3)*(1-dn)-2.4*dn,eR=-.2,armL=-2.2*dn,eL=-.4,rot=-1.32*dn if dn>.02 else .0,y=.05*dn,snap=0)
    def g(F,J):
        f<T(80,.75) and fireh(c,F,J,WX7+.82,TH+.92,5.35)
        if T(80,.75)<=f<T(82,.02): ball(F,J,F1,f,.15)
        s=f-T(80,.75); 0<s<.4 and wave(F,J,WX7+.5,TH+1.05,5.3,s/.4,1,.9,(AMB,CREAM)); s=f-T(81,.5); 0<s<.35 and [F.rib([J(.0+.07*i*1.0,TH+1.35+.12*math.cos(v),5.2)[0] for v in np.linspace(0,3,8)],J(0,1,5.2)[1]*.02,AMB,1-s*2.8,False) for i in range(4)]
        s=f-T(82,.02); 0<=s<.5 and burst(F,J,.95,2.85,7.2,s/.5,1,1.0,11,GOLD)
        if f>T(82,.04): gl_(F,J,.95,2.9,7.2,.8,.7,GOLD); flames(F,J,.95,2.50+.0,7.2,f,1.15,12,1-.5*c.on(82,.8,.4)); [F.dot(*J(.95+.5*math.sin(i*2.3)*((f*.5+i*.17)%1),2.5-1.4*((f*.5+i*.17)%1),7.1)[0],J(0,1,7)[1]*.013,AMB if i%2 else (50,50,60),1-((f*.5+i*.17)%1),False) for i in range(16)]
    c.F(g); jolt(c,T(82,.02),11); dark(c,.30*c.on(77,.1,.4)*(1-c.on(80,.7,.2)))
# ================= 五 · 开阵 =================
F2=KP((T(88,-.05),WX7+.84,TH+.94,5.35),(T(88,.16),-.9,TH+1.15,5.3),(T(88,.34),.30,TH+1.0,5.1))
@tk(83,0,89,1,'TT',LAT,[(83,0,R_(.5,1.85,-.2,.6,1.8,6.5,1330),6),(83,.7,R_(.7,1.7,1.0,.8,1.5,5.8,1360),4.6),(84,.5,R_(.5,1.65,1.4,.6,1.45,5.4,1380),3.9),(86,.2,R_(.5,1.6,1.9,.6,1.35,5.4,1390),3.4),(87,.5,R_(.4,1.6,1.8,.6,1.35,5.4,1380),3.5),(88,.0,R_(-.4,1.75,.1,-.4,1.55,5.6,1340),5.4),(88,.8,R_(-.2,1.72,.6,-.1,1.5,5.6,1350),4.9),(89,.8,R_(.1,1.65,1.5,.2,1.45,5.4,1370),3.9)])
def _(c):
    f=c.T; t0=T(83,.30); stuck(c,.10*c.on(84,.3,.5) if f<T(87) else 0); bo=T(88,.34); dead=f>=bo; sh0,sh1=T(84,.14),T(84,.62); fu=f>T(85,.55); gone=T(89,.74); fend=T(89,1)-bo
    x,z,_,w,d=way(c,(83,.28,2.1,9.4),(83,.62,1.75,6.2)); ins=f>T(83,.28); bkx=.35*c.on(86,.0,.4); rl=c.on(87,.72,.35)
    for n,X,Z_ in (('xun',x if ins else 1.9,z if ins else 11.6),('shou',3.0 if f>T(84) else 3.6,8.2 if f>T(84) else 11.6)): ii=n=='xun'; Y=TH if Z_<10 else 0; c.M(n,X+((bkx+.9*rl) if ii else .5*rl),Z_,y=Y,walk=ii and w,run=1,flip=True,eyes='angry',mouth='teeth',armR=(-2.5 if f<T(83,.55) else -1.35) if ii else -1.2,eR=-.15,handR=jian(-95) if ii and f>T(83,.55) else jian(-60),lean=.18 if ii else .08,hy=9 if ii else 4)
    grab=c.on(86,.08,.3)*(1-c.on(87,.66,.12)); rl=c.on(87,.72,.35); yx,yz=1.2-.22*c.on(86,.02,.3),5.35-.45*grab; pr=c.on(84,.05,.12); qx=.30-.10*c.on(86,.05,.4)
    if not dead: TM(c,'qing',qx,4.95+.1,flip=f<T(83,.4),eyes='angry' if f<T(86,.2) else 'wide',mouth='teeth' if f<T(87,.5) else 'o',armR=-.6-.9*pr,eR=-1.2,handR=None,armL=-1.2-.15*math.sin(f*18)*grab if f<T(85) or f>T(85,.6) else -.45,eL=-.7 if f<T(85) or f>T(85,.6) else -1.9,fL=None if fu else 'jue',handL=fuh if fu else None,look=(3,5) if has(c,85,0,.6) else (0,0),lean=-.10*pr,hy=7,tilt=.05*math.sin(f*14)*grab,sweat=grab>.5)
    if dead and f<gone: TM(c,'qing',qx+.10*min(1,(f-bo)*4),5.05,eyes='strain',mouth='teeth',armR=-2.1,eR=-.5,armL=-1.75,eL=-.4,handL=fuh,lean=-.16,hy=8,tilt=-.08,sweat=1)
    f<T(86,.05) and TM(c,'you',1.2,5.35,flip=True,rot=-1.32,y=.05,eyes='open',mouth='teeth',armR=-2.4,armL=-2.2,look=(0,0))
    f>=T(86,.05) and (TM(c,'you',yx+.95*rl,yz+.1,flip=True,eyes='strain' if f<T(87) else 'angry',mouth='teeth' if f<T(87) else say(c,(88,.02,.22),e='teeth'),armR=-1.45*(1-rl)-.2,eR=-.1,armL=-1.35*(1-rl),eL=-.1,handR=daih if f>T(87,.52) else None,lean=.22*(1-rl),hy=10,rot=(-6.283*rl if 0<rl<1 else .0),y=.25*math.sin(math.pi*rl),snap=0))
    th=T(88,-.05); TM(c,'wan',WX7,ZF+.1,eyes='angry',mouth='teeth',armR=-1.5 if f<th else -1.65,eR=-.9 if f<th else -.1,armL=-1.35,eL=-1.6,lean=.05+.15*(f>th),hy=8,front=hurt(1),fR='palm')
    def g(F,J):
        k=J(0,1,6)[1]; f<T(84) and flames(F,J,.95,2.6,7.2,f,.8,8,1-c.on(83,.3,.5)); s=f-t0
        if 0<=s<1.1: # 光壁碎成一片片
            for i in range(46): r=np.random.RandomState(i); X=r.uniform(-3,3); Y=r.uniform(.6,3.); Zz=9.4 if i%3 else r.uniform(5,9.4); X=X if i%3 else math.copysign(3.1,X); v=s; o,kk=J(X+r.normal(0,.5)*v,Y+r.uniform(-.3,.6)*v-1.6*v*v,Zz-r.uniform(0,2.2)*v); b=r.uniform(0,6)+r.normal(0,4)*v; l=kk*r.uniform(.10,.28); F.poly([o+l*np.array([math.cos(b+q),math.sin(b+q)])*m for q,m in ((0,1),(2.0,.7),(3.6,.9))],(110,215,255) if i%2 else (190,240,255),.75*max(0,1-s/1.1),False)
            s<.5 and (burst(F,J,1.6,TH+1.5,8.5,s/.5,-1,1.4,12,GOLD),ring(F,J,1.5,7.,s/.5,3.2,GOLD,.9))
        s=f-T(83,.52); 0<=s<.35 and F.rib([J(1.1+1.0*math.cos(v),TH+1.2+1.0*math.sin(v),5.6)[0] for v in np.linspace(2.0,3.9,20)],k*.16*(1-s*2.6),CREAM,1-s*2.6,False,ta=.8,tb=.1)
        s=f-T(84,.16); 0<=s<.45 and burst(F,J,.85,TH+1.25,5.0,s/.45,-1,.6,14)
        if sh0<f<sh1: # 护体灵光：一层罩子，裂纹越来越多
            u=min(1,(f-sh0)*6); q=(f-sh0)/(sh1-sh0); [F.rib([J(qx+(.92-.05*i)*math.cos(v),TH+.95+(1.12-.05*i)*math.sin(v),4.9)[0] for v in np.linspace(-.9+i*.3,4.1+i*.3,40)],k*(.05-.02*i),(AMB,CREAM)[i],u*(.75+.2*math.sin(f*23+i)),False,ta=.2,tb=.2) for i in (0,1)]; F.glow(*J(qx,TH+.95,4.9)[0],k*1.0,GOLD,.28*u)
            for i in range(int(2+9*q)): r=np.random.RandomState(60+i); b=r.uniform(-.9,.9); F.rib([J(qx+.86-w_*.75+.05*math.sin(w_*9+i),TH+1.2+b*w_*.9,4.85)[0] for w_ in np.linspace(0,r.uniform(.3,.9),8)],k*.022,CREAM,.9,False,ta=.1,tb=.6)
        s=f-sh1
        if 0<=s<1.0: # 罩子碎了
            for i in range(34): r=np.random.RandomState(200+i); a0=r.uniform(0,6.28); v=s; o,kk=J(qx+math.cos(a0)*(.9+1.5*v*r.uniform(.4,1.2)),TH+.95+math.sin(a0)*(1.1+1.2*v*r.uniform(.4,1.2))-1.9*v*v,4.9); b=r.uniform(0,6)+r.normal(0,5)*v; l=kk*r.uniform(.05,.15); F.poly([o+l*np.array([math.cos(b+q),math.sin(b+q)])*m for q,m in ((0,1),(2.0,.7),(3.6,.9))],(90,190,250) if i%2 else (190,240,255),.9*(1-s),False)
            s<.45 and burst(F,J,qx+.6,TH+1.2,4.85,s/.45,-1,1.1,31,GOLD)
        if fu and f<bo: F.glow(*J(qx+.45,TH+.95,4.9)[0],k*.22,GOLD,.4+.2*math.sin(f*20))
        grab>.5 and [F.rib([J(.62+.16*(1+.3*i)*math.cos(v+f*5),TH+.52+.16*(1+.3*i)*math.sin(v+f*5),4.9)[0] for v in np.linspace(0,1.6,10)],k*.02,(84,150,40),.8,False,ta=.4,tb=.4) for i in range(3)]
        rl>0 and puff(F,J,yx+.8*rl,5.2,min(.99,rl*.9),.8,9,1.1,5)
        f<th and fireh(c,F,J,WX7+.82,TH+.92,5.35,.6+.6*c.on(86,.0,1.5)); th<=f<bo and ball(F,J,F2,f,.22); s=f-bo
        if s>=0: s<.7 and (burst(F,J,.3,TH+1.0,4.95,s/.7,1,2.1,21,GOLD),ring(F,J,.3,5.,s/.7,3.4,GOLD,1.)); flames(F,J,.3,TH+.05,4.85,f,max(1.1,2.2-s*1.4),18,min(1,max(0,(fend-s)*1.4))); [puff(F,J,.3,4.95,(s-.1*i)/1.3,d_,12,2.4,30+i) for i,d_ in enumerate((-1,1,-.5,.6))]
        hb=f-bo-.25
        if hb>0 and f<gone: # 护身符：罩子只撑起半边，闪几下就灭
            u=min(1,hb*5); e=u*(.95 if f<T(89,.35) else max(0,.5+.5*math.sin(f*38))*max(0,1-(f-T(89,.35))/(gone-T(89,.35)))); [F.rib([J(qx+(1.02-.06*i)*math.cos(v),TH+.95+(1.18-.06*i)*math.sin(v),4.8)[0] for v in np.linspace(1.62,1.62+2.6*u,36)],k*(.085-.035*i),(AMB,CREAM)[i],e,False,ta=.15,tb=.05) for i in (0,1)]; F.glow(*J(qx-.5,TH+1.1,4.8)[0],k*.9,GOLD,.45*e)
        s=f-T(89,.42); s>0 and [puff(F,J,.3+.25*d_,4.7,min(.97,s/(T(89,1)-T(89,.42))*.62+.02*i),d_,16,3.6,50+i) for i,d_ in enumerate((-1,1,-.6,.7,.15,-.2))]
        s=(f-T(89,.40))/(T(89,1)-T(89,.40)) # 烟往上涌，把人整个吞掉
        if s>0:
            for i in range(90): r=np.random.RandomState(400+i); u=min(1,max(0,s*2.8-r.uniform(0,.7))); h=r.uniform(.0,2.3); X=qx+.1+r.normal(0,.5)*(1.2-.2*h); p,kk=J(X+.15*math.sin(f*1.5+i),TH+h*(.45+.55*u),4.65); q_=kk*r.uniform(.24,.46)*u; t_=r.uniform(-14,14); u>0 and [F.dot(*p,q_*m,(176+t_,194+t_,204+t_),.15*u,False) for m in (1.,.82,.64,.46,.28)]
        s=f-bo; 0<=s<.10 and lines(F,1.,int(f*25),J(.3,TH+1,5)[0])
    c.F(g); jolt(c,t0,12); jolt(c,T(84,.16),6); jolt(c,sh1,11); jolt(c,bo,20,5.); flash(c,.75*math.exp(-(f-bo)*14) if f>=bo else 0)
# ================= 六 · 收场 =================
EVT=dict(EVE)
def SLV(c): c.P('xiu',.35,5.0,1.,y=TH-.02,fl=0,key=-.03)
def fate(V,a,u1,u2,u3): # 青纹的好感：今天花光，明天一格
    if strip(V,a,330,None,56,1180) is None: return
    im=figim('qing',270,eyes='angry',mouth='teeth'); ov(V,im[:185],775,98,a); txt(V,'青纹道人',964,330,38,a,'#7a2c20')
    for y,n,p,u in ((150,'今天',0,u1),(240,'明天',1,u2)):
        if u<=0: continue
        txt(V,n,1180,y+14,44,a*u); ov(V,pic(('fb',p),430,56,lambda g:(g.shp(R4(5,8,425,48),'#fbf6e8',4,'#6b5a48'),p and g.fill(R4(9,12,20,44),'#e0704a',1,0)),1.),1250,y-28,a*u); txt(V,f'{p}%',1755,y+16,50,a*u,'#8a7a5c' if not p else '#c4332a')
    u3>0 and txt(V,'下回，只愣一秒',1465,338,46,a*u3,'#a8321f')
@tk(90,0,95,1,'TT',EVT,[(90,0,R_(.3,1.8,-.3,.4,1.4,6,1330),6.2),(90,.6,R_(.35,1.75,.5,.4,1.2,5.6,1350),5),(91,.25,R_(.45,1.7,2.1,.5,.75,5.2,1390),3.3),(91,.95,R_(.45,1.7,2.2,.5,.78,5.2,1390),3.2),(92,.45,R_(.9,1.75,.4,1.4,1.5,7,1350),6),(92,1,R_(.9,1.75,.6,1.3,1.55,7,1350),5.8),(93,.4,R_(.75,1.65,1.6,.75,1.78,5.5,1370),3.9),(95,1,R_(.85,1.62,2.0,.85,1.76,5.5,1390),3.5)],fade=.5)
def _(c):
    f=c.T; SLV(c); stuck(c); [c.P('xue',x,z,s,y=TH-.03 if z<9.8 else -.02,fl=0,key=-.02) for x,z,s in ((.85,5.5,.8),(1.15,6.2,1.1),(1.45,7.0,.8),(1.7,7.9,1.),(1.95,8.8,.8),(2.4,10.2,1.1),(3.1,11.1,.9))]
    for i,n in enumerate(('xun','shou')):
        go=way(c,(90,.30+.1*i,2.7+.5*i,6.4+1.4*i),(91,.0+.1*i,2.15,9.6),(91,.35+.1*i,4.4,12.4)); bk=way(c,(92,.50+.06*i,4.4+.6*i,12.4),(93,.15+.06*i,2.2+.9*i,9.1 if not i else 10.6)); B_=f>T(91,.6); x,z,_,w,d=bk if B_ else go
        (f<T(91,.5+.1*i) or f>T(92,.46)) and c.M(n,x,z,y=TH if z<9.9 else 0,walk=w,run=not B_,rear=not B_ and w and z<9.7,flip=B_ and bool(w),eyes='angry' if not B_ else 'half',mouth='teeth' if not B_ else 'frown',armR=-1.2 if not B_ else -.25,eR=-.3,handR=jian(-60) if not B_ else jian(-10),lean=.14 if not B_ else .04,tilt=.10*math.sin(f*7)*has(c,93,.15,.8)*(not i))
    TM(c,'wan',-1.55,5.5,sit=True,eyes='wide' if f<T(91,.5) else 'half',mouth='frown',armR=-1.3,eR=-1.6,armL=-.4,front=hurt(1),look=(4,3) if f<T(92) else (3,-1),sweat=1)
    x,z,_,w,d=way(c,(90,.35,1.75,5.5),(90,.95,1.25,5.45)); TM(c,'you',x,z,walk=w,flip=f<T(92) or f>T(93),eyes='wide' if f<T(91,.5) else 'open' if f<T(95) else 'wide',brow=0 if f<T(93) else -.4,mouth='o' if has(c,91,.0,.6) else 'flat' if f<T(95) else 'frown',look=(3,6) if f<T(92) else (3,-2) if f<T(93) else (0,-5) if f<T(95) else (0,0),hy=5*has(c,91,0,1),armR=-1.1 if f>T(92) else -.5,eR=-.8,handR=daih,armL=-.2,front=people.LOOK['you']['front'],sweat=f>T(95,.2))
    c.P('bx2',.9,5.6,1.,y=TH-.14,fl=0,key=-.02); gl=1-c.on(91,.0,2.5); c.F(lambda F,J:([F.rib([J(X+.10*math.sin(v*5+f*1.3+i),TH+.1+1.9*v,6.2)[0] for v in np.linspace(0,1,16)],J(0,1,6)[1]*.12,(200,205,210),.18+.30*gl,False,ta=.4,tb=.6) for i,X in enumerate((-.1,.3,.8,1.3))],gl>.02 and [puff(F,J,.3,5.2,min(.96,.55+.45*(1-gl)),d_,12,2.8,70+i) for i,d_ in enumerate((-1,1))],has(c,90,0,1)*1 and [F.dot(*J(.2+.07*i,TH+.06+.5*((f*.5+i*.21)%1),5.0)[0],J(0,1,5)[1]*.012,AMB,.9*(1-((f*.5+i*.21)%1)),False) for i in range(6)]))
    a=c.on(93,.0,.35)*(1-c.on(95,.92,.2)); c.post(lambda V:fate(V,a,c.on(93,.35,.3),c.on(94,.05,.3),c.on(95,.3,.3)))
@tk(96,0,99,1,'TT',EVT,[(96,0,R_(-.8,1.55,1.4,-.9,1.15,5.5,1370),4.1),(96,1,R_(-1.0,1.5,1.9,-1.1,1.12,5.5,1390),3.6),(97,.6,R_(-.95,1.5,1.7,-1.0,1.15,5.5,1380),3.8),(98,.6,R_(-.6,1.5,1.8,-.7,1.15,5.5,1380),3.7),(99,.5,R_(.0,1.5,1.7,.0,1.2,5.5,1370),3.8),(99,1,R_(.0,1.5,1.7,.0,1.2,5.5,1370),3.8)])
def _(c):
    f=c.T; SLV(c); stuck(c); bd=f>T(96,.75); tie=has(c,96,.3,1); s1=f>T(97,.0)
    [c.M(n,x,7.6+.6*i,y=TH,flip=i==0,eyes='open' if f<T(96) else 'half',mouth='flat',armR=-.3,look=(0,5)) for i,(n,x) in enumerate((('xun',2.9),('shou',1.1)))]; TM(c,'wan',-1.55,5.5,sit=True,eyes='half' if f<T(96,.7) else 'open',mouth='frown' if f<T(96,.8) else say(c,(97,.25,.95),e='flat' if f<T(98) else 'smile'),armR=-.6,armL=-.4,front=hurt(2 if bd else 1),tilt=.05,look=(4,2) if f>T(97) else (0,0))
    x,z,_,w,d=way(c,(96,-.05,.75,5.35),(96,.30,-.62,5.45)); gr=0; up3=f>=T(98); TM(c,'you',x,z,walk=w,flip=f<T(98),eyes='open' if not up3 else 'happy',mouth='flat' if not up3 else say(c,(98,.05,.9),e='smile'),look=(0,5) if gr else (0,0),hy=15*(tie or gr),lean=.22*tie+.34*gr,armR=-1.15-.2*math.sin(c.t*9)*tie if tie else (-.9-.35*math.sin(c.t*6) if gr else -1.6*up3-.1),eR=-.5,armL=-1.0 if tie else (-.8+.3*math.sin(c.t*6) if gr else -.1),eL=-.7,handL=None if up3 else daih,handR=daih if up3 else (lambda P,O,ink,G,E:P('M-4 42Q8 50 -2 60Q-10 68 4 74',None,'#a99d86',5)) if tie and not bd else None,front=stain if bd else people.LOOK['you']['front'])
    c.P('bx2',.5,5.2,1.,y=TH-.14,fl=0,key=-.02); c.F(lambda F,J:[F.rib([J(X+.10*math.sin(v*5+f*1.3+i),TH+.1+1.9*v,6.2)[0] for v in np.linspace(0,1,16)],J(0,1,6)[1]*.10,(200,205,210),.38*(1-c.on(96,.5,3.)*.8),False,ta=.4,tb=.6) for i,X in enumerate((.1,.5,1.0,1.5))]); bub(c,1180,60,T(99,.03),T(99,1)+.1,'han1','第一天夜里',(x,z,2.2))
@tk(100,0,104,1,'TT',EVT,[(100,0,R_(-.6,1.55,1.2,-.6,1.5,5.5,1360),4.3),(103,1,R_(-.6,1.55,1.5,-.6,1.48,5.5,1370),4),(104,.5,R_(-1.1,1.6,1.1,-1.2,1.5,5.4,1360),4.4),(104,1,R_(-1.3,1.6,1.5,-1.5,1.5,5.4,1370),3.9)])
def _(c):
    f=c.T; SLV(c); g=c.on(104,.55,.2); pull=c.on(104,.66,.15); pull<.5 and stuck(c,.08*math.sin(f*40)*(g>.5)); TM(c,'wan',-.2,5.6,flip=f>T(104,.4),eyes='happy' if f>T(102) and f<T(104) else 'open',mouth='smile',armR=-1.1*c.on(102,.2,.3)-.1,eR=-.9,handR=fuh if f>T(102,.4) else None,armL=-.3,front=hurt(2)); x,z,_,w,d=way(c,(104,.28,-1.15,5.5),(104,.56,-2.15,5.4)); TM(c,'you',x,z,walk=w,flip=f>T(104,.28) and pull<.6,eyes='open' if f<T(104,.66) else 'happy',mouth='flat' if f<T(101) else 'smile',armL=-1.0 if f<T(104) else -.2,eL=-1.0,handL=daih if f<T(104,.2) else None,armR=-.9 if f<T(104,.2) else -1.6*g-.1,eR=-.8 if f<T(104) else -.15 if pull<.5 else -.9,handR=daoh(150) if pull>.5 else None,front=stain)
    a=c.on(100,.05,.3)*(1-c.on(104,.42,.2)); c.post(lambda V:split30(V,a,c.on(100,.15,.5),c.on(101,.05,.9),c.on(102,.10,.4),c.on(102,.45,.3),c.on(104,.02,.2))); s=f-T(104,.68); 0<s<.4 and c.F(lambda F,J:burst(F,J,-2.75,TH+1.28,4.95,s/.4,1,.45,5)); u=c.on(103,.1,.3)*(1-c.on(104,0,.2)); u>0 and c.post(lambda V:txt(V,'护身符',1133,268,38,u,'#a8321f'))
@tk(105,0,106,1,'HL',HLN,[(105,0,R_(.1,1.35,-.5,.1,1.02,2.9,1350),3.4),(106,1,R_(.0,1.3,.0,.0,1.0,2.9,1390),2.9)],fade=.45)
def _(c):
    f=c.T; c.P('lamp',-.72,HTZ-.55,y=.40,fl=0,key=-.1,L=(1.5,0)); g1=c.on(105,.1,.25); t1=f>T(105,.62); g2=c.on(106,.0,.2); t2=f>T(106,.5); c.M('you',.78,HTZ+.2,sit=True,flip=True,eyes='open' if f<T(106) else 'happy',mouth='flat' if f<T(106) else 'smile',armR=-.4-.95*max(g1*(1-t1),g2*(1-t2)),eR=-.4,handR=jingh if not t1 else fuh if f>T(106) and not t2 else None,front=stain); c.M('han',-.62,HTZ+.15,sit=True,eyes='half' if f<T(106,.15) else 'open' if f<T(106,.8) else 'half',look=(4,2),mouth='flat' if f<T(106,.75) else 'smile',armR=-.5-.8*max(c.on(105,.4,.2)*(1-c.on(105,.8,.2)),c.on(106,.25,.2)),eR=-.5,handR=fuh if t2 else jingh if t1 and f<T(106,.2) else None,armL=-.6,eL=-1.0,handL=jingh if f>=T(106,.2) else None)
# ================= 七 · 沈师姐 =================
@tk(107,0,110,1,'YM',EVE,[(107,0,R_(.4,1.75,.6,.6,1.5,7.4,1330),6.8),(107,.9,R_(.5,1.6,2.2,.7,1.4,7.2,1370),5),(108,.5,R_(.6,1.55,3.2,.75,1.3,7.2,1390),4),(110,1,R_(.4,1.5,3.6,.45,1.25,7.2,1400),3.6)],fade=.5)
def _(c):
    f=c.T; x,z,_,w,d=way(c,(107,-.1,4.6,7.1),(107,.75,1.15,7.25)); X,Z_,_,W_,_=way(c,(107,.50,-1.0,7.8),(107,.92,.12,7.2)); tn=has(c,108,0,1); pt=has(c,109,0,1); c.M('shen',X,Z_,walk=W_,run=1,eyes='open' if f<T(107,.6) else 'wide' if f<T(108,.9) else 'open' if f<T(110) else 'happy',mouth='flat' if f<T(107,.6) else 'frown' if f<T(109,.8) else 'smile',armR=-1.15-.35*math.sin(c.t*9) if tn else -.4,eR=-.4,armL=-1.1+.35*math.sin(c.t*9) if tn else -.3,eL=-.5,lean=.12*tn,tilt=.05*(f>T(110)))
    c.M('you',x,z,walk=w,flip=True,eyes='open' if f<T(108) else 'wide' if tn else 'open',mouth='flat' if f<T(108) else 'o' if tn else say(c,(109,.02,.95),e='smile'),armR=-1.4+.3*math.sin(c.t*9) if tn else (1.2 if pt else -.2),eR=-.2,armL=-1.3-.3*math.sin(c.t*9) if tn else (.9 if pt else -.2),eL=-.2,tilt=.06*math.sin(c.t*9)*tn,front=stain); xx,zz,_,ww,_=way(c,(107,.05,5.9,7.5),(107,.92,2.35,7.5)); c.M('wan',xx,zz,walk=ww,flip=True,eyes='half' if not pt else 'open',mouth='flat',armL=-.8,eL=-1.4,front=hurt(2),armR=-1.6*has(c,109,.3,1)-.1,eR=-.6); b=c.on(107,.3,.3)*(1-c.on(108,.2,.3)); b>0 and c.B(61,X,Z_,a=b)
NS=dict(NIGHT,amb=(.80,.66,.58),lamps=[(GX-1.75,2.2,10.3,.2,.48,.85,4.5),(GX+1.75,2.2,10.3,.2,.48,.85,4.5),(.5,1.2,6.6,.10,.34,.50,2.2)])
@tk(111,0,117,1,'YM',NS,[(111,0,R_(.5,1.65,1.6,.6,1.45,7.4,1360),5.8),(111,.9,R_(.1,1.5,3.5,.1,1.28,7.2,1400),3.8),(113,1,R_(.1,1.5,3.7,.15,1.3,7.2,1400),3.6),(115,1,R_(.0,1.48,4.0,.0,1.32,7.2,1400),3.3),(117,1,R_(-.05,1.48,4.35,-.1,1.40,7.2,1400),2.95)],fade=.5)
def _(c):
    f=c.T; x,z,_,w,d=way(c,(111,-.1,.75,7.8),(111,.38,GX,10.4)); f<T(111,.40) and c.M('you',x,z,walk=w,rear=True,armR=-.2); hd=c.on(111,.50,.3); burnt=c.on(117,.45,.8); wv=has(c,114,0,1); c.M('shen',-.2,7.2,eyes='happy' if f<T(111,.45) else 'half' if f<T(116) else 'half' if f<T(117,.75) else 'happy',look=(4,0) if f<T(111,.45) else (4,3) if f<T(117,.1) else (5,-2),mouth='smile' if f<T(111,.45) else say(c,(112,.03,.95),(113,.03,.95),(115,.1,.9),(116,.03,.95),(117,.02,.92),e='flat' if f<T(117,.9) else 'smile'),armR=-.2-1.15*hd+(.9*has(c,111,0,.35)*0),eR=-.9,handR=fuh if hd>.4 and f<T(116,.6) else zhih if f>=T(116,.6) and burnt<.9 else None,armL=.1,tilt=.14*abs(math.sin(c.at(115,.1)*6))*has(c,115,.1,.9)-.05*(f>T(117)))
    def g(F,J):
        k=J(0,1,7.1)[1]; hx,hy=.42,.92
        if hd>.5 and f<T(116,.6): gl_(F,J,hx,hy,7.05,.42,.35+.30*(has(c,112,0,1) or has(c,113,0,1))+.5*wv*abs(math.sin(f*8)),GOLD); [F.rib([J(hx+.05*math.sin(v*7+i+f*2)+.5*v*v*(1 if not wv else -0.),hy+.1+.75*v,7.05)[0] for v in np.linspace(0,1,14)],k*.020,CREAM if not wv else AMB,.8,False,ta=.4,tb=.6) for i in (0,2)]
        if wv: [F.rib([J(hx+.14*(1+i)*math.cos(v),hy+.12+.14*(1+i)*math.sin(v),7.0)[0] for v in np.linspace(-.8,.8,10)],k*.022,CREAM,abs(math.sin(f*7-i*.8)),False,ta=.4,tb=.4) for i in range(3)]
        if burnt>0: flames(F,J,hx+.02,hy-.05,7.0,f,.55*math.sin(math.pi*min(1,burnt)),9); gl_(F,J,hx,hy,7.0,.5,.6*math.sin(math.pi*min(1,burnt)),GOLD)
    c.F(g); bub(c,1200,70,T(113,.10),T(114,.98),'san','接单的三个人',None); b=c.on(117,.15,.4); b>0 and c.B(61,-.62,7.2,y=1.98,a=b)
kit.SH.sort(key=lambda s:s['t0']); bad=[(a['b'],a['t1'],b['t0']) for a,b in zip(SH,SH[1:]) if abs(a['t1']-b['t0'])>1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL)<1e-6,(bad,SH[-1]['t1'],TOTAL)
frame=lib6.frame
if __name__=='__main__':
    a=sys.argv[1]
    if a=='mem': lib6.render_mem()
    if a=='n': print(len(SH),TOTAL/len(SH),[(s['b'],round(s['t1']-s['t0'],1)) for s in SH])
    if a in('grid','at'):
        I=[]; ts=[float(x) for x in sys.argv[3:]] if a=='at' else list(np.arange(*map(float,sys.argv[3:6])))
        for t in ts: q=cv2.resize(frame(min(t,TOTAL-.65)),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{t:.1f}",(560,30),0,.7,(0,0,255),2); I.append(q)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='one': cv2.imwrite(sys.argv[2],frame(float(sys.argv[3])),[1,93])
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]; lib6.TWIN[0]=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p {o}_clean.mp4'.split(),stdin=subprocess.PIPE); film(o+'.mp4',lambda i:frame((n0+i)/25),n1-n0); lib6.TWIN[0].stdin.close(); lib6.TWIN[0].wait()
