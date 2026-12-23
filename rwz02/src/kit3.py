# -*- coding: utf-8 -*-
"""会演戏的动作层。镜头里写法不变（c.M 的 armR、eyes、flip、walk…），这里先把整个镜头的动作读一遍，再自动加：
蓄力、冲过头、回弹；换表情夹眨眼、吃惊头一缩一弹；转身眼睛先动、头跟上、身子最后；按走的路程迈步；嘴跟配音开合；
快动作带一笔残影；重击停两三帧、旁人一缩；有人说话，旁边的人看过去。树、草、灯笼、旗子随风动，茶炉冒热气（wind3.py）。
接着动作切：第二个镜头写 @tk(...,jie=True)。用法：import kit3; kit3.install(lib6, film)"""
import math,subprocess,os,bisect,numpy as np
import kit,kit2,people,world,wind3
from kit2 import norm_,Dry,C2,qz,proj2,Fx
from rig import person_rig
DT=.02; CH=('armR','armL','eR','eL','tilt','lean','hy','hx','stR','stL'); ix={k:i for i,k in enumerate(CH)}
#            大臂      小臂      头   身   重心     伸缩
W_=np.array([24,24,   19,19,    15,  18,  17,17,  22,22.]); Z_=np.array([.44,.44,.36,.36,.40,.50,.40,.48,.7,.7]); ANT=np.array([.28,.28,.20,.20,.40,.38,.46,.38,0,0]); CAP=np.array([.38,.38,.35,.35,.10,.09,5,4,1,1.])
KN=np.sin(np.pi*(np.arange(1,12)-.5)/11) # 提前 0.02~0.22 秒往反方向收
HOLD,HMIN=.09,7. # 重击停多久；震动多大才停
# ---------- 配音 ----------
_v={}
def voice():
    if not _v:
        if os.path.exists('mouth.npz'): z=np.load('mouth.npz'); _v.update(o=z['o'].astype(float)/255,w=z['w'].astype(float)/255); return _v # 只带口型，不带录音
        fn=next((f for f in ('voice.flac','voice.wav') if os.path.exists(f)),None)
        if fn is None: _v.update(o=np.zeros(1),w=np.zeros(1)); return _v
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',fn,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32); h=320; n=len(a)//h; b=a[:n*h].reshape(n,h); e=np.sqrt((b*b).mean(1)); e=np.convolve(e,[.25,.5,.25],'same'); zc=(np.diff(np.sign(b),axis=1)!=0).mean(1); zc=np.convolve(zc,np.ones(5)/5,'same')
        k=100; p=np.pad(e,k,mode='edge'); ref=np.array([np.percentile(p[i:i+2*k:4],92) for i in range(0,n,25)]); ref=np.interp(np.arange(n),np.arange(0,n,25),np.maximum(ref,np.percentile(e,60))); _v['o']=np.clip((e/ref)**.75*1.15-.18,0,1); _v['w']=np.clip((zc-.05)/.2,0,1)
    return _v
def op_(t): # 没有配音时先按固定节奏张嘴
    v=voice()
    if len(v['o'])<2: return abs(math.sin(t*13))*.5+abs(math.sin(t*5.3))*.5,.4
    i=min(len(v['o'])-1,max(0,int((t+.01)/.02))); return float(v['o'][i]),float(v['w'][i])
# ---------- 先把一个镜头读一遍 ----------
PL={}; EV=[]
def jolt_(f0):
    def j(c,t0,amp,k=8.):
        if isinstance(c,Dry): EV.append((t0,amp))
        else: f0(c,t0,amp,k)
    return j
def tau(t,ev):
    for a,_ in ev:
        if a<=t<a+HOLD: return a+(t-a)*.12
        if a+HOLD<=t<a+HOLD+.16: u=(t-a-HOLD)/.16; return a+HOLD*.12+u*(HOLD*.88+.16)
    return t
def shot_of(fn): return next(s for s in kit.SH if s['fn'] is fn)
def spring(U,w,z,y0,v0):
    Y=np.empty_like(U); V=np.empty_like(U); y=y0.copy(); v=v0.copy(); h=DT/4
    for i in range(len(U)):
        Y[i]=y; V[i]=v
        for _ in range(4): v+=h*(w*w*(U[i]-y)-2*z*w*v); y+=h*v
    return Y,V
def gaze(R,G): # 有人说话，没写 look 的人看过去；站在背后的只斜一眼，远处的动静小
    n=len(G); Z={}
    for k,D in R.items(): Z[k]=[D.get(i) for i in range(n)]
    for k,D in R.items():
        rs=np.random.RandomState(sum(map(ord,k[0]))*3+k[1]); d=int(rs.uniform(.12,.30)/DT); g=np.zeros((n,2)); tl=np.zeros(n)
        for i in D:
            N,o=D[i]; j=i-d
            if j<0 or tuple(o.get('look',(0,0)))!=(0,0) or o.get('mouth')=='talk' or o.get('eyes') in ('closed','strain','happy') or o.get('rear'): continue
            q=[Z[a][j][0] for a in R if a!=k and Z[a][j] is not None and Z[a][j][1].get('mouth')=='talk']
            if not q: continue
            q=min(q,key=lambda b:abs(b['x']-N['x'])+abs(b['z']-N['z'])); dx=q['x']-N['x']; dz=q['z']-N['z']; far=abs(dz)>3
            if math.hypot(dx,dz)>7: continue
            fr=dx*N['fl']>0; a=.5 if far else 1.; g[i]=((3.5 if fr else -5)*a,0 if abs(dz)<1.5 else (-2 if dz>0 else 2)*a); tl[i]=(.05 if fr else -.06)*a
        for i in D: D[i][0]['gz']=g[i]; D[i][0]['gt']=tl[i]
def plan(fn,mk,t0,sh=None):
    s=sh or shot_of(fn); t1=s['t1']; pre={}
    if s.get('jie'): # 上一镜收尾时的姿势和速度
        i=next(i for i,q in enumerate(kit.SH) if q is s); p=kit.SH[i-1]; PP=plan(p['fn'],mk,p['t0'],p); m_=(t0-p['t0'])/DT
        for k,q in PP.items():
            if isinstance(k,tuple) and q[-1]['a']+q[-1]['n']>=m_: e=m_-q[-1]['a']; pre[k]=(at(q[-1]['Y0'],e),at(q[-1]['V'],e),float(at(q[-1]['ph'],e)))
    EV.clear(); n=int((t1-t0)/DT)+20; G=t0+np.arange(n)*DT
    for t in (t0+.001,(t0+t1)/2,t1-.01): d=mk(Dry,t); fn(d)
    ev=sorted({e for e in EV if e[1]>=HMIN and t0<e[0]<t1}); R={}
    for i,t in enumerate(G):
        d=mk(Dry,tau(min(t,t1-1e-3),ev)); fn(d)
        for who,m,x,z,o in d.ms: R.setdefault((who,m),{})[i]=(norm_(x,z,o,d.T),o)
    gaze(R,G); P={'ev':ev,'t0':t0}
    for key,D in R.items():
        I=sorted(D); segs=[]; a=0
        for q in range(1,len(I)+1):
            if q==len(I) or I[q]!=I[q-1]+1: segs.append(I[a:q]); a=q
        P[key]=[seg(key,s_,[D[i] for i in s_],t0,ev,pre.get(key) if s_[0]==0 else None) for s_ in segs]
    return P
def pulse(t,E): # 换表情：头先缩再弹
    r=0.
    for te,a in E:
        u=t-te
        if -.12<u<0: r-=.75*a*math.sin(math.pi*(u+.12)/.12)
        elif 0<=u<.7: r+=a*math.exp(-8*u)*math.cos(17*u-.5)
    return r
def lid(t,B): # 眼皮：五帧合上再睁开
    r=1.
    for tb in B: u=abs(t-tb); r=min(r,0. if u<.035 else (u-.035)/.075 if u<.11 else 1.)
    return r
def seg(key,I,D,t0,ev=(),pre=None):
    who,m=key; n=len(I); ta=t0+I[0]*DT; N=[d[0] for d in D]; O=[d[1] for d in D]; U=np.array([[q[c] for c in CH] for q in N],float); dU=np.diff(U,axis=0,prepend=U[:1]); A=np.zeros_like(U)
    for j,k in enumerate(KN,1): A[:-j]+=k*dU[j:]
    U2=U-np.clip(ANT*A,-CAP,CAP); X=np.array([[q['x'],q['z']] for q in N]); wk=np.array([q['wk'] for q in N])
    # 走路：路线揉顺，按路程迈步
    g=np.exp(-.5*(np.arange(-12,13)*DT/.07)**2); g/=g.sum(); XS=np.stack([np.convolve(np.pad(X[:,i],12,mode='edge'),g,'valid') for i in (0,1)],1); V=np.hypot(*np.gradient(XS,axis=0).T)/DT if n>1 else np.zeros(n); wk=np.convolve(np.pad(wk,12,mode='edge'),g,'valid')
    st=np.clip(19+(V-1.1)*9,17,31); rate=np.minimum(V*math.pi/(2*st*1.75/185),17.5); ph0=sum(map(ord,who))%7+m*1.3; ph=(pre[2] if pre else ph0)+np.cumsum(rate)*DT
    # 说话重音
    talk=np.array([o.get('mouth')=='talk' for o in O]); T_=ta+np.arange(n)*DT; op=np.array([op_(t)[0] if q else 0. for t,q in zip(T_,talk)]); es=np.convolve(op,np.ones(7)/7,'same'); acc=[]
    for i in range(3,n-3):
        if es[i]>.5 and es[i]==es[i-3:i+4].max() and (not acc or T_[i]-acc[-1]>.38): acc.append(T_[i])
    nod=np.zeros(n)
    for a in acc: u=T_-a+.05; nod+=np.where((u>0)&(u<.34),np.sin(np.pi*np.clip(u/.34,0,1))**2,0)
    U2[:,ix['tilt']]+=.065*nod; U2[:,ix['hy']]+=1.3*nod; U2[:,ix['lean']]+=.018*nod
    for c_ in ('armR',): U2[:,ix[c_]]-=.10*nod*(U[:,ix[c_]]>-1.6)
    for j,(a,amp) in enumerate(ev): u=T_-a-.05; h=np.where(u>0,np.exp(-5*np.maximum(u,0)),0)*min(1.3,amp/11); U2[:,ix['lean']]-=.15*h; U2[:,ix['hy']]+=7*h; U2[:,ix['tilt']]-=.08*h # 重击：在场的人都一缩
    U2[:,ix['tilt']]+=np.array([q.get('gt',0.) for q in N]); Y,Vv=spring(U2,W_,Z_,*((pre[0].copy(),pre[1].copy()) if pre else (U2[0],np.zeros(len(CH))))); Y0=Y.copy()
    vR,vL,vl=Vv[:,0],Vv[:,1],Vv[:,ix['lean']]
    Y[:,2]+=np.clip(-.030*vR,-.45,.45); Y[:,3]+=np.clip(-.030*vL,-.45,.45); Y[:,ix['lean']]+=np.clip(-.006*(vR+vL),-.06,.06); Y[:,ix['tilt']]+=np.clip(-.05*vl,-.10,.10)
    ex=[(o.get('eyes','open'),o.get('mouth','flat')) for o in O]; E=[]; B=[]; last=-9
    for i in range(1,n):
        a,b=ex[i-1],ex[i]
        if a[0]!=b[0] or (a[1]!=b[1] and 'talk' not in (a[1],b[1]) and {a[1],b[1]}!={'flat','o'}):
            t=T_[i]
            if t-last<.22: continue
            big=b[0] in ('wide','strain') or b[1] in ('teeth','o'); E.append((t,.085 if big else .035)); last=t
            if a[0]!=b[0] and 'closed' not in (a[0],b[0]): B.append(t)
    B+=[a+.09 for a,_ in ev if all(abs(a-q)>.3 for q in B)]
    F=np.array([q['fl'] for q in N]); flips=[T_[i] for i in range(1,n) if F[i]!=F[i-1] and not abs(O[i].get('rot') or 0)>.3]
    r=np.random.RandomState(sum(map(ord,who))*7+m); t=r.uniform(.5,3); idle=[]
    while t<T_[-1]+.2:
        if t>T_[0]-.2 and all(abs(t-q)>.9 for q in B+flips): idle.append(t)
        t+=r.uniform(1.9,4.6) if r.uniform()>.15 else .28
    L=np.array([np.array(o.get('look',(0,0)),float)+q.get('gz',0.) for o,q in zip(O,N)],float); L,_=spring(L,np.array([42.,42.]),np.array([.85,.85]),L[0],np.zeros(2)); br=np.array([[-1. if o.get('eyes')=='angry' else o.get('brow',0)] for o in O],float); br,_=spring(br,np.array([26.]),np.array([.5]),br[0],np.zeros(1))
    return dict(a=I[0],n=n,Y=Y,Y0=Y0,V=Vv,XS=XS,wk=wk,ph=ph,st=st,E=E,B=B+idle+[a for a in flips if all(abs(a-q)>.4 for q in B)],fl=F,flips=flips,L=L,br=br[:,0],vx=np.gradient(XS[:,0])/DT if n>1 else np.zeros(n),r=r.uniform(1.6,2.4),ph0=ph0)
def at(A,u): i=min(len(A)-1,max(0,int(u))); j=min(len(A)-1,i+1); f=min(1,max(0,u-i)); return A[i]*(1-f)+A[j]*f
def turn(t,q,lag,d): # 转身：返回 -1~1，lag 比剧本晚多少，d 用多久
    f=q['fl'][0]
    for a in q['flips']:
        u=(t-a-lag)/d+.5
        if u>=1: f=-f
        elif u>0: return f*(1-2*u*u*(3-2*u))
        else: break
    return f
def run(fn,mk,t0,t,S,w,cam):
    if not any(q['fn'] is fn for q in kit.SH): return kit2.run(fn,mk,t0,t,S,w,cam) # 回忆小画面照旧
    if PL.get('k')!=(id(fn),t0): PL.clear(); PL['k']=(id(fn),t0); PL['p']=plan(fn,mk,t0)
    P=PL['p']; c=mk(C2,tau(t,P['ev'])); fn(c); __import__('real').mood(c); c.out=wind3.Lx(c.out); wind3.blow(c.w,c.S,c.out,t,cam)
    for who,m,x,z,o in c.ms:
        i=(t-t0)/DT; q=next((q for q in P.get((who,m),()) if q['a']-1<=i<=q['a']+q['n']),None)
        assert q is not None,(who,m,t); draw2(c,who,x,z,o,q,i-q['a'],t,m)
    if c.ff:
        J=lambda x,y,z:proj2(cam,x,y,z); F=Fx(); [f(F,J) for f in c.ff]; c.fx.insert(0,(lambda V:V.out.__setitem__(slice(None),F.done(V.out)),()))
    return c
def draw(c,who,x,z,o,q,i,t,m):
    snap=o.pop('snap',0); run_=o.pop('run',0); raw=norm_(x,z,o,t); y_=at(q['Y'],i); g=lambda k:raw[k] if snap else float(y_[ix[k]]); v_=at(q['V'],i); wk=float(at(q['wk'],i)); ph0=q['ph0']; p=float(at(q['ph'],i)); st=float(at(q['st'],i)); vx=float(at(q['vx'],i-5))
    o=dict(people.LOOK.get(who,{}),**o); sit=o.get('sit') or o.get('chair')
    for k in ('armR','armL','eR','eL','hy','hx','stR','stL','walk','lean','tilt','blink'): o.pop(k,None)
    y=o.pop('y',0.); flip=o.pop('flip',False); L=o.pop('L',(1.04,0)); hasrot='rot' in o; rot=o.pop('rot',.006*math.sin(t*1.1*q['r']+ph0)); dy=o.pop('dy',0.); size=o.pop('size',1.); wk=wk if not sit else 0.
    if abs(rot)<.3: x,z=map(float,at(q['XS'],i))
    br=math.sin(t*q['r']+ph0); c1,s1=math.cos(p),math.sin(p); R={}
    # 转身：头先，身子后
    hq,bq=turn(t,q,-.03,.20),turn(t,q,.05,.18); fb=-1 if bq<0 else 1; fh=-1 if hq<0 else 1
    if not q['flips'] or abs(rot)>.3: fb=fh=-1 if flip else 1; hq=bq=float(fb)
    tn=1-abs(hq); R['hf']=fb*fh; R['face']=qz(-11.5*tn,.5)
    pu=pulse(t,q['E'])-.05*tn; R['hy_']=qz(1+pu,.01); R['hx_']=qz(1-.7*pu-.04*tn,.01)
    sd=1 if fb>0 else -1; vf=vx*sd
    bob=abs(s1) # 脚最开的时候身子最低
    R.update(lean=qz(g('lean')+(.15 if run_ else .05)*wk,.01),tilt=qz(g('tilt')+.04*math.sin(2*p+.9)*wk+.012*br,.01),hy=qz(g('hy')+.7*br*(1-wk)+(4.2-5.2*bob)*wk+2.5*tn,.25),hx=qz(g('hx'),.25),stR=qz(g('stR')+min(.30,max(0,abs(v_[0])-7)*.022),.03),stL=qz(g('stL')+min(.30,max(0,abs(v_[1])-7)*.022),.03))
    aR,aL=g('armR'),g('armL'); fr=lambda a:max(0.,1-max(0.,abs(a)-.35)/.5); sw=.62 if run_ else .42; aR+=sw*c1*wk*fr(aR); aL-=sw*c1*wk*fr(aL); lag=.22*math.sin(p-.5)*wk; eR=g('eR')-(.9 if run_ else .22)*wk*fr(aR)+lag*fr(aR); eL=g('eL')-(.9 if run_ else .22)*wk*fr(aL)-lag*fr(aL); aR+=.02*br*(1-wk); aL-=.02*br*(1-wk)
    R.update(sR=qz(aR-eR*.5,.02),eR=qz(eR,.02),sL=qz(aL-eL*.5,.02),eL=qz(eL,.02),iR=qz(aR,.03),iL=qz(aL,.03))
    if not snap: # 残影
        for k,a_,e_,s_,j in (('smR','armR','eR','stR',0),('smL','armL','eL','stL',1)):
            if abs(v_[j])>13:
                Q=[]
                for h in np.linspace(3.2,0,7): w_=at(q['Y'],i-h); a0,e0=w_[ix[a_]],w_[ix[e_]]; Q.append((a0-e0*.5,e0,R[s_]))
                R[k]=Q
    def foot(b): # 踩地那半步匀速往后，抬脚那半步画弧
        u=((p+math.pi*b)%6.28319)/6.28319
        if u<.5: fx,fy=st*(1-4*u),0.
        else: h=(u-.5)*2; fx,fy=-st*math.cos(math.pi*h),-(15 if run_ else 10)*math.sin(math.pi*h)
        return 13*(1-wk)*(-1 if b else 1)*-1*(1+min(1,max(0,R['hy'])/14)*.7)+wk*fx,wk*fy
    R['fA']=tuple(qz(a,.5) for a in foot(0)); R['fB']=tuple(qz(a,.5) for a in foot(1))
    vl=float(v_[ix['lean']]); R['hem']=qz(float(np.clip(-vf*6-vl*5,-14,14))+1.8*math.sin(2*p)*wk,.5); a0=float(np.clip(vf*.85+vl*.35,-1.25,1.25)); T_=[]
    for k in (0,1):
        P_=[]; X,Y=(-20,-66) if k==0 else (-15,-66)
        for j in range(6): a=a0*(.5+.12*j)+(.10+.22*min(1,abs(vf)))*math.sin(t*(2.2+2.6*min(1,abs(vf)))-j*.8+k*1.3+ph0)*(j/5); P_.append((X,Y)); X-=8*math.sin(a)+.8; Y+=8*math.cos(a) if not sit else 5.2*math.cos(a)
        T_.append(P_)
    R['tail']=tuple(tuple((qz(a,1.),qz(b,1.)) for a,b in w_) for w_ in T_)
    lk=at(q['L'],i); gz=0. # 转身前眼睛先瞟过去
    for a in q['flips']:
        u=t-a
        if -.20<u<-.05: gz=-5.*min(1,(u+.20)/.06)
    o['look']=(qz(float(lk[0])+gz,.5),qz(float(lk[1]),.5)); R['brow']=qz(float(at(q['br'],i)),.1); R['eo']=qz(lid(t,q['B']),.25) if not o.get('rear') else 1.
    if o.get('mouth')=='talk' and 'open' not in o:
        a,b=op_(t)
        if a<.10: o['mouth']='flat'
        else: o['open']=qz(a*1.25,.2); o['mw']=qz(3.6+1.8*b,.6)
    vy=0. if snap else float(v_[ix['hy']]); sq=float(np.clip(.0011*vy,-.05,.05))*(abs(rot)<.3); wq=(1+.7*sq)*(1-.16*(1-abs(bq))); hq_=1-sq
    o['t']=0.; o['rig']=R; key=('k3',who,world.key_({k:a for k,a in o.items() if k!='rig'}),repr(R)); tx=world.live(key,lambda:world.svgimg(420,340,lambda g_:person_rig(g_,210,328,300,1,who,o),2.4)); k=1.75/300*size
    c.w.bill(tx,x,z,420*k*wq,340*k*hq_,c.cam,y=y-12*k*hq_+dy,ground=y,fl=1,L=L,flip=fb<0,rot=rot,piv=(0,12*k*hq_),out=c.out)
def draw2(c,who,x,z,o,q,i,t,m):
    snap=o.pop('snap',0); run_=o.pop('run',0); raw=norm_(x,z,o,t); y_=at(q['Y'],i); g=lambda k:raw[k] if snap else float(y_[ix[k]]); v_=at(q['V'],i); wk=float(at(q['wk'],i)); ph0=q['ph0']; p=float(at(q['ph'],i)); st=float(at(q['st'],i)); vx=float(at(q['vx'],i-5))
    o=dict(people.LOOK.get(who,{}),**o); sit=o.get('sit') or o.get('chair')
    for k in ('armR','armL','eR','eL','hy','hx','stR','stL','walk','lean','tilt','blink'): o.pop(k,None)
    y=o.pop('y',0.); flip=o.pop('flip',False); L=o.pop('L',(1.04,0)); hasrot='rot' in o; rot=o.pop('rot',.006*math.sin(t*1.1*q['r']+ph0)); dy=o.pop('dy',0.); size=o.pop('size',1.); wk=wk if not sit else 0.
    if abs(rot)<.3: x,z=map(float,at(q['XS'],i))
    br=math.sin(t*q['r']+ph0); c1,s1=math.cos(p),math.sin(p); R={}
    # 转身：头先，身子后
    hq,bq=turn(t,q,-.03,.20),turn(t,q,.05,.18); fb=-1 if bq<0 else 1; fh=-1 if hq<0 else 1
    if not q['flips'] or abs(rot)>.3: fb=fh=-1 if flip else 1; hq=bq=float(fb)
    tn=1-abs(hq); R['hf']=fb*fh; R['face']=qz(-11.5*tn,.5)
    pu=pulse(t,q['E'])-.05*tn; R['hy_']=qz(1+pu,.01); R['hx_']=qz(1-.7*pu-.04*tn,.01)
    sd=1 if fb>0 else -1; vf=vx*sd
    bob=abs(s1) # 脚最开的时候身子最低
    R.update(lean=qz(g('lean')+(.15 if run_ else .05)*wk,.01),tilt=qz(g('tilt')+.04*math.sin(2*p+.9)*wk+.012*br,.01),hy=qz(g('hy')+.7*br*(1-wk)+(4.2-5.2*bob)*wk+2.5*tn,.25),hx=qz(g('hx'),.25),stR=qz(g('stR')+min(.30,max(0,abs(v_[0])-7)*.022),.03),stL=qz(g('stL')+min(.30,max(0,abs(v_[1])-7)*.022),.03))
    aR,aL=g('armR'),g('armL'); fr=lambda a:max(0.,1-max(0.,abs(a)-.35)/.5); sw=.62 if run_ else .42; aR+=sw*c1*wk*fr(aR); aL-=sw*c1*wk*fr(aL); lag=.22*math.sin(p-.5)*wk; eR=g('eR')-(.9 if run_ else .22)*wk*fr(aR)+lag*fr(aR); eL=g('eL')-(.9 if run_ else .22)*wk*fr(aL)-lag*fr(aL); aR+=.02*br*(1-wk); aL-=.02*br*(1-wk)
    R.update(sR=qz(aR-eR*.5,.02),eR=qz(eR,.02),sL=qz(aL-eL*.5,.02),eL=qz(eL,.02),iR=qz(aR,.03),iL=qz(aL,.03))
    if not snap: # 残影
        for k,a_,e_,s_,j in (('smR','armR','eR','stR',0),('smL','armL','eL','stL',1)):
            if abs(v_[j])>13:
                Q=[]
                for h in np.linspace(3.2,0,7): w_=at(q['Y'],i-h); a0,e0=w_[ix[a_]],w_[ix[e_]]; Q.append((a0-e0*.5,e0,R[s_]))
                R[k]=Q
    def foot(b): # 踩地那半步匀速往后，抬脚那半步画弧
        u=((p+math.pi*b)%6.28319)/6.28319
        if u<.5: fx,fy=st*(1-4*u),0.
        else: h=(u-.5)*2; fx,fy=-st*math.cos(math.pi*h),-(15 if run_ else 10)*math.sin(math.pi*h)
        return 13*(1-wk)*(-1 if b else 1)*-1*(1+min(1,max(0,R['hy'])/14)*.7)+wk*fx,wk*fy
    R['fA']=tuple(qz(a,.5) for a in foot(0)); R['fB']=tuple(qz(a,.5) for a in foot(1))
    vl=float(v_[ix['lean']]); R['hem']=qz(float(np.clip(-vf*6-vl*5,-14,14))+1.8*math.sin(2*p)*wk,.5); a0=float(np.clip(vf*.85+vl*.35,-1.25,1.25)); T_=[]
    for k in (0,1):
        P_=[]; X,Y=(-20,-66) if k==0 else (-15,-66)
        for j in range(6): a=a0*(.5+.12*j)+(.10+.22*min(1,abs(vf)))*math.sin(t*(2.2+2.6*min(1,abs(vf)))-j*.8+k*1.3+ph0)*(j/5); P_.append((X,Y)); X-=8*math.sin(a)+.8; Y+=8*math.cos(a) if not sit else 5.2*math.cos(a)
        T_.append(P_)
    R['tail']=tuple(tuple((qz(a,1.),qz(b,1.)) for a,b in w_) for w_ in T_)
    lk=at(q['L'],i); gz=0. # 转身前眼睛先瞟过去
    for a in q['flips']:
        u=t-a
        if -.20<u<-.05: gz=-5.*min(1,(u+.20)/.06)
    o['look']=(qz(float(lk[0])+gz,.5),qz(float(lk[1]),.5)); R['brow']=qz(float(at(q['br'],i)),.1); R['eo']=qz(lid(t,q['B']),.25) if not o.get('rear') else 1.
    if o.get('mouth')=='talk' and 'open' not in o:
        a,b=op_(t)
        if a<.10: o['mouth']='flat'
        else: o['open']=qz(a*1.25,.2); o['mw']=qz(3.6+1.8*b,.6)
    import soft,real
    vy=0. if snap else float(v_[ix['hy']]); air=abs(rot)>.3
    psi=17.5 if o.get('rear') else max(-34,min(34,17.5*hq*fb+float(lk[0])*1.5*(1-tn)+gz*1.4)); pitch=max(-.8,min(.8,-float(lk[1])*.075+pu*.9))
    sq=qz(float(np.clip(1-.0021*vy+.55*pu+.010*br*(1-wk)-.030*(bob-.5)*wk,.86,1.14)),.01); vb=float(np.clip(vf*2.0+vl*3.2,-6,6)); bend=0. if snap else qz(float(np.clip(-vb*1.9+R['lean']*9+1.2*math.sin(t*.8*q['r']+ph0)*(1-wk),-14,14)),.5)
    if air: sq,bend=1.,0.
    R['hx']=qz(R['hx']+2.2*math.sin(t*.55*q['r']+ph0*2)*(1-wk)*(not sit),.25)
    o['t']=0.; o['rig']=R; lt,lk_=real.light(c,x,y,z,fb); key=('s',who,world.key_({k:a for k,a in o.items() if k not in('rig','blink')}),repr(R),round(psi,1),round(pitch,2),sq,bend,lk_); sc=real.scale(c,x,z,size)
    tx=world.live(key+(sc,),lambda:soft.image(who,o,round(psi,1),round(pitch,2),sq,bend,lt,sc)); k=1.75/300*size; w2=1-.13*(1-abs(bq)); fy=(soft.CH-soft.FY)*k
    fly=(snap or air) and y>.12
    if o.get('contact',1) and not air and not fly and y<2: real.blob(c,x,y,z,size*(1.15 if sit else 1.))
    c.w.bill(tx,x,z,soft.CW*k*w2,soft.CH*k,c.cam,y=y-fy+dy+(.085 if o.get('sit') else 0),ground=(0. if fly else y)+(.085 if o.get('sit') else 0),fl=0 if fly and y>3 else 1,L=(1,0),flip=fb<0,rot=rot,piv=(0,fy),out=c.out); c.out[-1][-3]=c.out[-2][-3]=36
def install(lib6,film): wind3.install(lib6); lib6.run=run; film.jolt=jolt_(film.jolt)
