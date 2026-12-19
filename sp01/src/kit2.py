# -*- coding: utf-8 -*-
"""带关节的整片人物系统：镜头里还是写 armR、walk 这些，肘、膝、衣摆、腰带自动配上；
每帧往前多看几拍，把突然的变化揉成连贯的动作，小臂和头慢半拍"""
from kit import *
import kit, people, world
from rig import person_rig
from fx import *
NUM=('armR','armL','eR','eL','tilt','lean','hy','hx','stR','stL','wk','x','z','y','fl')
def el(a): return -(.30+.22*min(1.5,abs(a))) if a<=.3 else .35 # 没写肘就给个自然的弯
def norm_(x,z,o,t):
    d=dict(armR=o.get('armR',.10),armL=o.get('armL',-.05),tilt=o.get('tilt',0.),lean=o.get('lean',0.),hy=o.get('hy',0.),hx=o.get('hx',0.),stR=o.get('stR',1.),stL=o.get('stL',1.),wk=1. if o.get('walk') else 0.,x=x,z=z,y=o.get('y',0.),fl=-1. if o.get('flip') else 1.)
    d['eR']=o['eR'] if 'eR' in o else el(d['armR']); d['eL']=o['eL'] if 'eL' in o else el(d['armL']); return d
class Dry(C):
    def M(s,who,x,z,**o): n=s.cnt.get(who,0); s.cnt[who]=n+1; s.ms.append((who,n,x,z,o))
    def B(s,*a,**k): pass
    def P(s,*a,**k): pass
    def post(s,*a): pass
    def F(s,f): pass
class C2(C):
    def M(s,who,x,z,**o): n=s.cnt.get(who,0); s.cnt[who]=n+1; s.ms.append((who,n,x,z,o))
    def F(s,f): s.ff.append(f)
LAGS=[0,.04,.08,.12,.16,.20,.24,.28]; KA=np.array([.22,.24,.20,.15,.10,.06,.03,.0]); KB=np.array([.08,.15,.20,.20,.16,.11,.06,.04]); KH=np.array([.12,.19,.20,.18,.14,.09,.05,.03])
def run(fn,mk,t0,t,S,w,cam): # 这一拍和前几拍
    c=mk(C2,t); fn(c); P=[]
    for l in LAGS[1:]:
        d=mk(Dry,max(t0+1e-4,t-l)); fn(d); P.append({(m[0],m[1]):norm_(m[2],m[3],m[4],d.T) for m in d.ms})
    for who,n,x,z,o in c.ms:
        N=norm_(x,z,o,t); H=[N]
        for p in P: H.append(p.get((who,n),H[-1]))
        A={k:np.array([h[k] for h in H]) for k in NUM}; snap=o.pop('snap',0); g=lambda k,K:float(A[k][0]) if snap else float(A[k]@K/K.sum())
        vx=float(A['x'][0]-A['x'][4])/.16; vl=float(A['x'][1]-A['x'][6])/.20; fl=A['fl'][0]; run_=o.pop('run',0)
        draw(c,who,x,z,o,dict(sR_=g('armR',KA),sL_=g('armL',KA),eR=g('eR',KB),eL=g('eL',KB),tilt=g('tilt',KH),lean=g('lean',KA),hy=g('hy',KA),hx=g('hx',KA),stR=g('stR',KA),stL=g('stL',KA),wk=g('wk',KA),v=vx*fl,vl=vl*fl,run=run_),n)
    if c.ff:
        J=lambda x,y,z:proj2(cam,x,y,z); F=Fx(); [f(F,J) for f in c.ff]; c.fx.insert(0,(lambda V:V.out.__setitem__(slice(None),F.done(V.out)),()))
    return c
def proj2(cam,x,y,z):
    X,Y,Z,yw,pt,f=cam; dx,dy,dz=x-X,y-Y,z-Z; a=dx*math.cos(yw)-dz*math.sin(yw); q=dx*math.sin(yw)+dz*math.cos(yw); u=dy*math.cos(pt)-q*math.sin(pt); d=max(.2,q*math.cos(pt)+dy*math.sin(pt)); return np.array([960+f*a/d,540-f*u/d]),f/d
qz=lambda v,s:round(v/s)*s
def draw(c,who,x,z,o,r,n):
    t=c.T; ph0=sum(map(ord,who))%7+n*1.3; wk=r['wk']; sit=o.get('sit') or o.get('chair'); o=dict(people.LOOK.get(who,{}),**o)
    for k in ('armR','armL','eR','eL','hy','hx','stR','stL','walk','lean'): o.pop(k,None)
    y=o.pop('y',0.); flip=o.pop('flip',False); L=o.pop('L',(1.04,0)); rot=o.pop('rot',.008*math.sin(t*1.7+ph0)); dy=o.pop('dy',0.); size=o.pop('size',1.); bl=o.pop('blink',(x*1.37+n)%3); fR=o.get('fR'); fL=o.get('fL')
    br=math.sin(t*2.0+ph0); p=(t*(13.5 if r['run'] else 9.6)+ph0)%6.28319; st=26 if r['run'] else 19; c1,s1=math.cos(p),math.sin(p)
    R=dict(lean=qz(r['lean']+(.16 if r['run'] else .05)*wk*(not sit),.02),tilt=qz(r['tilt']+.03*math.sin(2*p+.6)*wk+.012*br,.02),hy=qz(r['hy']+.7*br*(1-wk)+(1.6+2.2*abs(s1))*wk,.5),hx=qz(r['hx'],.5),stR=qz(r['stR'],.03),stL=qz(r['stL'],.03))
    aR,aL=r['sR_'],r['sL_']; fr=lambda a:max(0.,1-max(0.,abs(a)-.35)/.5); sw=.62 if r['run'] else .42; aR+=-sw*c1*wk*fr(aR)*-1; aL+=-sw*c1*wk*fr(aL); eR=r['eR']-(.9 if r['run'] else .22)*wk*fr(aR); eL=r['eL']-(.9 if r['run'] else .22)*wk*fr(aL); aR+=.015*br*(1-wk); aL-=.015*br*(1-wk)
    R.update(sR=qz(aR-eR*.5,.04),eR=qz(eR,.04),sL=qz(aL-eL*.5,.04),eL=qz(eL,.04),iR=qz(aR,.06),iL=qz(aL,.06))
    f=lambda q:(13*(1-wk)*(1 if q else -1)*(1+min(1,max(0,r['hy'])/14)*.7)+wk*st*math.cos(p+math.pi*q),-wk*(13 if r['run'] else 9)*max(0,-math.sin(p+math.pi*q))); R['fA']=tuple(qz(v,1.) for v in f(0)); R['fB']=tuple(qz(v,1.) for v in f(1))
    v=r['vl']; h=float(np.clip(-v*6,-13,13))+1.6*math.sin(2*p)*wk; R['hem']=qz(h,1.); a0=float(np.clip(v*.85,-1.25,1.25))
    T_=[]
    for k in (0,1):
        P_=[]; X,Y=(-20,-66) if k==0 else (-15,-66)
        for j in range(6): a=a0*(.5+.12*j)+(.10+.22*min(1,abs(v)))*math.sin(t*(2.2+2.6*min(1,abs(v)))-j*.8+k*1.3+ph0)*(j/5); P_.append((X,Y)); X-=8*math.sin(a)+.8; Y+=8*math.cos(a) if not sit else 5.2*math.cos(a)
        T_.append(P_)
    R['tail']=tuple(tuple((qz(a,1.),qz(b,1.)) for a,b in q) for q in T_)
    if o.get('mouth')=='talk' and 'open' not in o: o['open']=round(abs(math.sin(t*15))*2)/2
    if o.get('eyes','open')=='open' and abs((t+bl)%3.3-1.6)<.07: o['eyes']='closed'
    if o.get('rot') is None: o.pop('rot',None)
    o['t']=0.; o['rig']=R; key=(who,world.key_({k:v_ for k,v_ in o.items() if k!='rig'}),repr(R)); tx=world.live(key,lambda:svgimg(420,340,lambda g:person_rig(g,210,328,300,1,who,o),2.4)); k=1.75/300*size
    c.w.bill(tx,x,z,420*k,340*k,c.cam,y=y-12*k+dy,ground=y,fl=1,L=L,flip=flip,rot=rot,piv=(0,12*k),out=c.out)
