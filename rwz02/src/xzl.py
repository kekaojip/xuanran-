# 向之礼 样图：谷口黄昏，明面一个小老头，山后坐着他真正的样子
import scene_gukou as gk
from scene_gukou import *
import people,world
people.CAST['xzl']=dict(cloth='#b8994c',light='#d2b56c',belt='#5a4426',hair='#b5ad9b',tie='#8a6a35')
people.CAST['xzlz']=dict(cloth='#e0a63c',light='#ffe39a',belt='#b8782a',hair='#fff3cf',tie='#c98a2e')
BD='#9c937f'
def beardw(P,O,ink,G,E): # 白眉、白胡子、两撇，边上一圈灰，才跟脸分得开
    P('M-4 27Q12 34 32 26Q36 46 26 60Q20 72 13 80Q8 68 1 58Q-6 44 -4 27Z','#ece6d6',BD,2.); P('M6 36Q8 52 12 68M15 36Q16 50 14 66M24 34Q24 48 18 60',None,'#b3aa96',1.5)
    P('M13 15Q4 13 -6 22Q4 24 13 18Q24 24 34 21Q26 13 16 15Z','#ece6d6',BD,1.7)
    P('M-12 -9Q-4 -16 5 -9Q-3 -8 -12 -9ZM18 -9Q27 -16 36 -8Q27 -8 18 -9Z','#d9d1bd',BD,1.5)
def nopatch(P,O,ink,G,E): P('M-10 -58h10v9h-10Z','#8f7436',ink,1.2); P('M-8 -56l6 5',None,'#e7c9a0',1)
people.LOOK['xzl']=dict(faceExtra=beardw,front=nopatch); people.LOOK['xzlz']=dict(faceExtra=beardw)
def br(P,O,ink,G,E): # 竖着拄的扫帚，扫帚头落在地上
    G('translate(1 42) rotate(6)'); P('M-2 -58h4.4v74h-4.4Z','#b08a54',ink,1.4); P('M-9 13H10L17 43H-16Z','#c9ad6e',ink,1.6); [P(f'M{-6+i*3.4} 17L{-12+i*6.2} 42',None,'#7a5a34',1) for i in range(5)]; P('M-9 18h20',None,'#7a3f2c',2.4); E()
def ghost():
    q=svgimg(420,340,lambda g:people.person(g,210,300,290,1,'xzlz',dict(people.LOOK['xzlz'],sit=True,eyes='closed',mouth='none',armR=.35,armL=-.35,contact=0,pants='#c98a2e',blush=0)),6).copy()
    h,w=q.shape[:2]; a=q[...,3:].astype(np.float32)/255; c=q[...,:3].astype(np.float32)
    l=(c@np.array([.114,.587,.299],np.float32))[...,None]/np.maximum(a*255,1); l=np.clip(l,0,1)
    l=np.clip((l-.25)/.75,0,1)**1.5; lo,hi=np.array([18,70,150],np.float32),np.array([120,205,250],np.float32); c=(lo*(1-l)+hi*l)
    y=np.linspace(0,1,h,dtype=np.float32)[:,None,None]; al=a*np.clip((.93-y)/.40,0,1)*.86
    return np.dstack([(c*al).clip(0,255).astype(np.uint8),(al*255).astype(np.uint8)])
def halo(n=900): # 身后一圈光轮
    y,x=np.mgrid[0:n,0:n].astype(np.float32); r=np.hypot(x-n/2,y-n/2)/(n/2); th=np.arctan2(y-n/2,x-n/2)
    a=.55*np.exp(-(r/.55)**2)+.75*np.exp(-((r-.80)/.012)**2)+.45*np.exp(-((r-.72)/.006)**2)+.40*np.exp(-((r-.76)/.022)**2)*(np.cos(th*36)>.3)
    a=np.clip(a*np.clip((1-r)/.08,0,1),0,.9); c=np.array([150,222,255],np.float32); return np.dstack([(c*a[...,None]).astype(np.uint8),(a*255).astype(np.uint8)])
if __name__=='__main__':
    w,S=gk.build(); w.flat=True; V=View(); mode=sys.argv[1]
    cam=look_at(3.35,1.55,.15,-3.3,2.58,11,1190); out=[]
    li=dict(NIGHT,amb=(.60,.55,.51),lamps=[(-1.75,2.9,GZ-1.7,.2,.48,.85,5.5),(1.75,2.9,GZ-1.7,.2,.48,.85,5.5),(-.3,2.4,3.4,.30,.52,.74,4.2)])
    _t=gk.tree
    gk.tree=lambda w,k,x,z,cam,out,s=1.:None if (x,z) in ((-8.2,17.5),(-5.4,27),(-18,15)) else _t(w,k,x,z,cam,out,s)
    P=props(w,S,cam); gk.tree=_t; f=np.array([math.sin(cam[3]),math.cos(cam[3])]); rt=np.array([f[1],-f[0]]); at=lambda d,l:np.array([3.35,.15])+f*d+rt*l
    D=54.; lat=-372/1190*D; g1=at(D,lat); g2=at(D+1.5,lat*(D+1.5)/D)
    w.bill(world.reg('halo',halo()),*g2,31,31,cam,y=6.2,fl=36,L=(1,0),out=P,op=.9)
    w.bill(world.reg('ghost',ghost()),*g1,46,46*340/420,cam,y=-4.6,fl=36,L=(1,0),out=P,op=1.)
    w.man('xzl',-1.0,5.2,cam,out,eyes='happy',mouth='none',brow=0,armR=-1.05,armL=.12,handL=br,tilt=.10,lean=.06,look=(2,0),L=(1.34,0))
    w.man('han',.75,5.75,cam,out,flip=True,eyes='open',brow=.7,mouth='flat',armR=-.35,armL=.25,look=(3,0),L=(1.34,0),tilt=-.06,lean=-.05)
    leaves(w,S,4.9,cam,out)
    im=V.draw(w,pack(w.T+P),out,cam,li=li,foc=5.5,dof=.6,hud='人物志 · 向之礼|炼气期|杂务弟子',cue='韩师弟，禁地里头，咱俩搭个伙')
    cv2.imwrite(mode,im,[1,93])
