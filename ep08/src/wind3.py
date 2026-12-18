# -*- coding: utf-8 -*-
"""背景会动：摆场景时把树、草、灯笼、旗子从不动的底图里拎出来，每帧按风吹歪一点，投在地上的影子不动；茶炉冒热气。
风的大小调 WIND（0 停，1 平常，1.8 起风打斗）"""
import math,numpy as np
import world,parts
WIND=1.; KIND={'lantern':'deng','flag':'qi','tuft':'cao','tuft2':'cao','bush':'guan','flower':'cao'}
class Lx(list): extra=None
CAP=None; A={}; _pack=world.pack; _bill=world.World.bill
def pack(L):
    a=_pack(L) if len(L) else np.zeros(0,world.DT); e=getattr(L,'extra',None); return a if e is None else np.concatenate([a,e])
def bill(s,t,x,z,w,h,cam,**o): # 摆场景时拦一下
    k=CAP['id'].get(t) if CAP is not None else None
    if k is None: return _bill(s,t,x,z,w,h,cam,**o)
    if k=='zao': CAP['q'].append((x+.10,z-.05,o.get('y',0.)+h*.98)); return _bill(s,t,x,z,w,h,cam,**o)
    out=o.pop('out',None); tmp=[]; _bill(s,t,x,z,w,h,cam,out=tmp,**o); vis=tmp[-2:]; (s.T if out is None else out).extend(tmp[:-2]) # 影子留在底图里
    nu,nv={'shu':(5,8),'qi':(5,9),'guan':(2,3)}.get(k,(1,1)); V=np.array(vis,float).reshape(2,25); g=lambda i,j:V[i,7*j:7*j+7]; TL,TR,BR,BL=g(0,0),g(0,1),g(0,2),g(1,2); r=V[0,21:]; sd=(x*1.7+z*.9)%6.28
    P=lambda a,b:(TL*(1-a)+TR*a)*(1-b)+(BL*(1-a)+BR*a)*b
    for i in range(nu):
        for j in range(nv):
            q=[(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)]
            for c in ((0,1,2),(0,2,3)): CAP['T'].append(np.concatenate([*(P(*q[m]) for m in c),r])); CAP['m'].append([(q[m][0],1-q[m][1],h,w,sd,('shu','cao','guan','deng','qi').index(k)) for m in c])
def grab(f): # 包住每个场景的 props
    def g(w,S,cam):
        global CAP
        ids={S[k][0]:v for k,v in KIND.items() if k in S}; ids.update({parts.t_tree(k):'shu' for k in parts.TREE}); 'zao' in S and ids.update({S['zao'][0]:'zao'}); CAP=dict(id=ids,T=[],m=[],q=[]); world.World.bill=bill
        try: o=f(w,S,cam)
        finally: world.World.bill=_bill; c=CAP; CAP=None
        A.clear(); A['q']=c['q']; A['X']=np.array([math.cos(cam[3]),0,-math.sin(cam[3])])
        if c['T']: A['p']=_pack([tuple(t) for t in c['T']]); A['m']=np.array(c['m'],np.float32)
        return o
    g.w3=1; return g
def gust(t): return WIND*(.75+.35*math.sin(t*.55)+.22*math.sin(t*1.27+1))
def blow(w,S,out,t,cam):
    if 'p' in A:
        a,b,h,W,s,k=np.moveaxis(A['m'],-1,0); G=gust(t); dx=np.zeros_like(a); dy=np.zeros_like(a)
        m=k==0; dx+=m*G*(.085*b**1.8*(1+.8*np.sin(t*1.15+s))+.030*b*np.sin(t*2.9+s*2+a*5+b*4)); dy+=m*G*.018*b*np.sin(t*3.4+s+a*7) # 树：根不动，梢头晃，叶子细抖
        m=k==1; dx+=m*G*h*.13*b*np.sin(t*2.3+s*3); m=k==2; dx+=m*G*h*.06*b*np.sin(t*1.9+s)
        m=k==3; an=G*.07*np.sin(t*1.7+s); dx+=m*an*(1-b)*h; dy+=m*(a-.5)*W*an # 灯笼：吊着摆
        m=k==4; c=np.clip((a-.18)/.82,0,1)*(b>.48); dx+=m*c*G*W*(.07*np.sin(t*4.2+s-(1-b)*9)-.05); dy+=m*c*G*.05*np.sin(t*4.2+s-a*4) # 旗子：杆不动，布飘
        p=A['p'].copy(); p['v']['p']+=(dx[...,None]*A['X']+dy[...,None]*np.array([0,1,0])).astype(np.float32); out.extra=p
    if A.get('q'):
        tx=parts.soft if 0 else steam()
        for x,z,y in A['q']:
            for i in range(5):
                u=(t*.42+i*.2)%1; w.bill(tx,x+.10*math.sin(t*1.3+i*2.1+u*3)*u+.12*gust(t)*u*u,z-.01*i,.16+.34*u,.22+.42*u,cam,y=y+.62*u,fl=36,op=.50*math.sin(math.pi*min(1,u*1.05))**1.2,L=(1.1,0),out=out,rot=.3*math.sin(i+t*.8))
_s=[None]
def steam():
    if _s[0] is None:
        y,x=np.mgrid[0:128,0:96].astype(np.float32); d=((x-48)/40)**2+((y-64)/56)**2; a=np.clip(1-d,0,1)**1.8; _s[0]=world.reg('wind3_steam',np.dstack([a*246,a*250,a*250,a*255]).astype(np.uint8))
    return _s[0]
def install(lib6):
    world.pack=pack
    for k,(b,p) in list(lib6.SETS6.items()):
        if not hasattr(p,'w3'): lib6.SETS6[k]=(b,grab(p))
