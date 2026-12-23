# 沙漠布景、天空、后期。地形在 rt.cpp 的 hfun 里
import numpy as np, ctypes as ct, cv2, sys, math, time
from geo import lib
fp=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_float)); ip=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_int))
F=np.float32
def hgt(x,z):
    x,z=np.broadcast_arrays(np.asarray(x,F),np.asarray(z,F)); s=x.shape; x=x.ravel().copy(); z=z.ravel().copy(); o=np.zeros(x.size,F)
    lib.heights(x.size,fp(x),fp(z),fp(o)); return o.reshape(s)
def H(x,z): return float(hgt([x],[z])[0])
rng=np.random.default_rng(11)
# ---- 网格小工具：每个部件 (V,N,C4,T)
def normals(V,T):
    n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); N=np.zeros_like(V)
    for k in range(3): np.add.at(N,T[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def gridT(a,b,wrap=False):
    i,j=np.meshgrid(np.arange(a-1),np.arange(b if wrap else b-1),indexing='ij'); k=(j+1)%b
    p,q,r,s=i*b+j,i*b+k,(i+1)*b+j,(i+1)*b+k
    return np.concatenate([np.stack([p,r,q],-1).reshape(-1,3),np.stack([q,r,s],-1).reshape(-1,3)]).astype(np.int32)
def part(V,T,col,ao=None,N=None):
    V=np.asarray(V,float).reshape(-1,3); C=np.ones((len(V),4)); C[:,:3]=np.asarray(col).reshape(-1,3) if np.ndim(col)>1 else col
    if ao is not None: C[:,3]=ao
    return V,(normals(V,T) if N is None else N),C,T
def join(ps):
    o=0; R=[[],[],[],[]]
    for V,N,C,T in ps:
        R[0].append(V);R[1].append(N);R[2].append(C);R[3].append(T+o);o+=len(V)
    return tuple(np.concatenate(r) for r in R)
def add(m,mat,id=-1):
    V,N,C,T=m; V=np.ascontiguousarray(V,F);N=np.ascontiguousarray(N,F);C=np.ascontiguousarray(C,F);T=np.ascontiguousarray(T,np.int32)
    return lib.add_mesh(id,len(V),fp(V),fp(N),fp(C),len(T),ip(T),mat)
def tube(P,R,seg=12,col=(1,1,1),ribs=0,amp=0,caps=True):
    P=np.asarray(P,float);R=np.asarray(R,float);n=len(P)
    t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9
    ref=np.array([1.,0,0]) if abs(t[0][0])<.8 else np.array([0,0,1.]); X=[]
    for i in range(n):
        x=ref-t[i]*np.dot(ref,t[i]); x/=np.linalg.norm(x); ref=x; X.append(x)
    X=np.array(X);Y=np.cross(t,X); a=np.linspace(0,2*np.pi,seg,endpoint=False)
    k=1+(amp*(np.abs(np.cos(a*ribs/2))**.8-.6) if ribs else 0*a)
    V=P[:,None]+(X[:,None]*np.cos(a)[None,:,None]+Y[:,None]*np.sin(a)[None,:,None])*(R[:,None]*k[None])[...,None]
    c=np.asarray(col,float)
    if ribs:
        g=(np.abs(np.cos(a*ribs/2))**.8)[None,:,None]; c=(c[None,None]*(.62+.48*g)*np.ones((n,1,1))).reshape(-1,3); 
        return part(V,gridT(n,seg,True),c,np.tile(.55+.45*g[0,:,0],n))
    return part(V,gridT(n,seg,True),col)
def lathe(y,rx,rz,seg,col,fold=None,off=None):
    a=np.linspace(0,2*np.pi,seg,endpoint=False); y=np.asarray(y,float); n=len(y); rx=np.broadcast_to(rx,n).astype(float);rz=np.broadcast_to(rz,n).astype(float)
    k=np.ones((n,seg)) if fold is None else fold(np.linspace(0,1,n)[:,None],a[None])
    V=np.stack([np.sin(a)[None]*rx[:,None]*k,np.repeat(y[:,None],seg,1),np.cos(a)[None]*rz[:,None]*k],-1)
    if off is not None: V=V+off(np.linspace(0,1,n)[:,None],a[None])
    return part(V,gridT(n,seg,True),col)
def blade(base,dir2,ln,w,droop,col0,col1,n=6,up=1.,cup=0.):
    s=np.linspace(0,1,n); d=np.array([dir2[0],0,dir2[1]]); sd=np.array([-dir2[1],0,dir2[0]])
    c=np.array(base)[None]+d[None]*(ln*(s*(1-up*.55)+droop*s**2)[:,None])+np.array([0,1,0])[None]*(ln*(up*s-droop*.9*s**2.2)[:,None])
    ww=w*np.sin(np.pi*np.clip(s*.82+.16,0,1))**.8; ww[-1]=w*.03
    V=np.stack([c-sd*ww[:,None],c-np.array([0,cup,0])*ww[:,None],c+sd*ww[:,None]],1)
    C=np.repeat((np.array(col0)[None]*(1-s[:,None])+np.array(col1)[None]*s[:,None])[:,None],3,1)
    return part(V,gridT(n,3),C.reshape(-1,3),np.repeat(.45+.55*s**.6,3))
# ---- 植物
def cactus(seed,h=4.2,arms=3,seg=72):
    r=np.random.default_rng(seed); g=np.array([.27,.47,.33]); ps=[]
    def dome(P,R,n=9):
        t=P[-1]-P[-2]; t=t/np.linalg.norm(t); a=np.linspace(0,np.pi/2,n)[1:]
        return np.vstack([P,P[-1]+t*(np.sin(a)*R)[:,None]]),np.cos(a)*R+.004
    y=np.linspace(-.3,h,26); P=np.stack([.05*np.sin(y*.8),y,.04*np.cos(y*.7)],1); R0=.23; R=R0*(.86+.16*np.sin(np.pi*np.clip(y/h,0,1)))
    P2,e=dome(P,R[-1]); tops=[P2[-1]]; ps.append(tube(P2,np.r_[R,e],seg,g,14,.22))
    A=r.uniform(0,.6)
    for i in range(arms):
        a=A+i*np.pi*(1 if arms<3 else .94)+r.uniform(-.25,.25); y0=h*r.uniform(.28,.5); out=r.uniform(.6,.85); up=h*r.uniform(.25,.42); rr=.155
        s=np.linspace(0,np.pi/2,12); d=np.array([np.cos(a),0,np.sin(a)*.5]); d/=np.linalg.norm(d)
        C=np.array([0,y0,0])+d*(out*np.sin(s))[:,None]+np.array([0,1,0])*(out*.75*(1-np.cos(s)))[:,None]
        u=np.linspace(0,up,10)[1:,None]; C=np.vstack([C,C[-1]+np.array([0,1,0])*u]); rs=np.r_[np.linspace(rr*.75,rr,12),np.full(9,rr)]
        C2,e=dome(C,rr); tops.append(C2[-1]); ps.append(tube(C2,np.r_[rs,e],40,g*1.03,11,.22))
    for t in tops:
        for k in range(6):
            a=k*1.05; b=t+np.array([np.cos(a)*.09,-.03,np.sin(a)*.09]); ps.append(tube([b,b+[0,.05,0],b+[0,.09,0],b+[0,.115,0]],[.028,.04,.035,.005],7,(.86,.36,.20) if k%2 else (.95,.62,.30)))
    # 刺
    V0,N0,C0,_=ps[0]; sp=[]
    for q in range(arms+1):
        V,N,C,_=ps[q]; hi=np.where(C[:,3]>.97)[0]; hi=r.permutation(hi)[:420 if q==0 else 160]
        n=len(hi); tv=np.cross(N[hi],[0,1,0]); tv/=np.linalg.norm(tv,axis=1,keepdims=True)+1e-9
        for sg in(-1,1):
            b=V[hi]-N[hi]*.004; tip=V[hi]+N[hi]*.055+tv*sg*.035+np.array([0,1,0])*r.uniform(-.03,.03,(n,1)); VV=np.stack([b-[0,.002,0],b+[0,.002,0],tip],1).reshape(-1,3)
            sp.append(part(VV,np.arange(3*n).reshape(-1,3).astype(np.int32),(.93,.86,.68)))
    return join(ps+sp)
def agave(seed,n=34):
    r=np.random.default_rng(seed); ps=[]
    for i in range(n):
        a=i*2.39996; k=i/n; L=.62-.16*k; up=.35+.95*k**1.1
        c0=np.array([.25,.42,.40]); c1=np.array([.40,.60,.56])*r.uniform(.9,1.1)
        ps.append(blade((np.cos(a)*.05,0.02,np.sin(a)*.05),(np.cos(a),np.sin(a)),L*r.uniform(.9,1.1),.062,.10*(1-k),c0,c1,8,min(up,1.15),.55))
    return join(ps)
def tuft(seed,n,L,c0,c1,w=.006,up=1.,spread=.06,droop=.45):
    r=np.random.default_rng(seed); ps=[]
    for i in range(n):
        a=r.uniform(0,6.283); b=r.uniform(0,spread); l=L*r.uniform(.5,1.1); m=r.uniform(.85,1.15)
        ps.append(blade((np.cos(a)*b,-.02,np.sin(a)*b),(np.cos(a+r.normal(0,.4)),np.sin(a+r.normal(0,.4))),l,w,droop*r.uniform(.5,1.4),np.array(c0)*m,np.array(c1)*m,6,up*r.uniform(.7,1.1)))
    return join(ps)
def shrub(seed,col,nc=26,rad=.5,lf=70):
    r=np.random.default_rng(seed); ps=[]; br=np.array([.42,.30,.23])
    for i in range(nc):
        a=r.uniform(0,6.283); e=r.uniform(.15,1.35); d=np.array([np.cos(a)*np.cos(e),np.sin(e)*.85,np.sin(a)*np.cos(e)]); t=d*rad*r.uniform(.7,1.05)
        m=t*.5+r.normal(0,.05,3)*rad; ps.append(tube([[0,-.03,0],m*.6+[0,.02,0],m+[0,.03,0],t],np.array([.020,.013,.009,.004])*rad*2,5,br))
        n=lf; p=r.normal(0,1,(n,3)); p/=np.linalg.norm(p,axis=1,keepdims=True); R=rad*.25*r.uniform(.75,1.2); c=t+p*R*[1,.72,1]*r.uniform(.65,1,(n,1))
        x=r.normal(0,1,(n,3)); x-=p*(x*p).sum(1,keepdims=True)*.6; x/=np.linalg.norm(x,axis=1,keepdims=True); y=np.cross(p,x); s=rad*.062*r.uniform(.7,1.3,(n,1))
        V=np.stack([c-x*s,c-y*s*.45,c+x*s,c+y*s*.45],1).reshape(-1,3); i0=np.arange(n)*4; T=np.concatenate([np.stack([i0,i0+1,i0+2],1),np.stack([i0,i0+2,i0+3],1)]).astype(np.int32)
        N=np.repeat(p*.8+d*.5,4,0); N/=np.linalg.norm(N,axis=1,keepdims=True); hh=np.clip((c[:,1]/rad),0,1)
        ps.append(part(V,T,np.repeat(np.array(col)*(r.uniform(.86,1.12,(n,1))),4,0),np.repeat(.4+.6*np.clip(.35*p[:,1]+.35+hh*.5,0,1),4),N))
    return join(ps)
def poppy(seed,n=7):
    r=np.random.default_rng(seed); ps=[tuft(seed,26,.22,(.34,.42,.28),(.52,.60,.38),.013,.7,.10,.35)]
    for i in range(n):
        a=r.uniform(0,6.283); q=r.uniform(.04,.22); h=r.uniform(.24,.5); b=np.array([np.cos(a)*.05,0,np.sin(a)*.05]); t=np.array([np.cos(a)*q,h,np.sin(a)*q]); ps.append(tube([b,(b+t)/2+[0,.04,0],t],[.006,.005,.005],5,(.45,.52,.32)))
        op=r.uniform(.55,1.1); 
        for k in range(6):
            an=k*1.047+r.uniform(-.1,.1); u=np.linspace(0,1,5)[:,None]; v=np.linspace(-1,1,5)[None]; rr=.085*u; wd=.056*np.sin(np.pi*np.clip(u*.8+.1,0,1))*v
            hh=.05*u**.8/op+.012*v**2+.006*np.sin(v*7+k)*u; X=rr*np.cos(an)-wd*np.sin(an); Z=rr*np.sin(an)+wd*np.cos(an)
            V=np.stack([X,hh*np.ones_like(X),Z],-1)+t; c=np.array([.90,.36,.14])[None]*(1-u.repeat(5,1).reshape(-1,1))+np.array([.99,.60,.27])[None]*u.repeat(5,1).reshape(-1,1)
            ps.append(part(V,gridT(5,5),c))
        ps.append(tube([t,t+[0,.015,0],t+[0,.03,0],t+[0,.034,0]],[.012,.018,.012,.001],7,(.98,.80,.35)))
    return join(ps)
def noise3(P,seed,o=4):
    r=np.random.default_rng(seed); s=0; a=1
    for k in range(o):
        for j in range(3):
            d=r.normal(0,1,3); d/=np.linalg.norm(d); s=s+a*np.sin(P@d*(2.1**k)*2.2+r.uniform(0,6.28))/3
        a*=.55
    return s
def pebble(seed):
    a=np.linspace(0,np.pi,12)[:,None]; b=np.linspace(0,2*np.pi,16,endpoint=False)[None]; V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3)
    V=V*(1+.22*noise3(V,seed,3))[:,None]*[1,.62,.8]; return part(V,gridT(12,16,True),(.66,.50,.42))
def mesa(seed,R,Ht,na=300,ny=170,taper=.16,dome=.09):
    """一根岩柱：层理一层层进出，竖向裂缝，顶上收圆"""
    r=np.random.default_rng(seed); a=np.linspace(0,2*np.pi,na,endpoint=False); y=np.linspace(0,1,ny)
    cs=np.stack([np.cos(a),np.sin(a)],1)
    def ang(k,o=4):
        s=0;am=1
        for i in range(o):
            for j in range(2):
                f=k*2**i; s=s+am*np.sin(cs@r.normal(0,1,2)*f+r.uniform(0,6.28))
            am*=.55
        return s*.5
    base=1+.20*ang(1.6)+.07*ang(5)
    crack=np.clip(np.abs(ang(4.2,3))/.30,0,1)**.6; crack2=np.clip(np.abs(ang(11,2))/.35,0,1)**.7
    yj=np.linspace(0,1,ny); st=np.zeros(ny); ed=np.sort(r.uniform(0,1,15)); lv=r.uniform(-1,1,16); st=lv[np.searchsorted(ed,yj)]; st=cv2.GaussianBlur(st.reshape(-1,1).astype(F),(1,5),0).ravel() if ny>5 else st
    f2=np.interp(yj,np.linspace(0,1,70),r.uniform(-1,1,70))
    A=base[None]*(1+taper*(1-y)[:,None]**1.5+.30*np.exp(-y*14)[:,None])
    A=A*(1-.10*(1-crack)[None]*np.clip(y*5,0,1)[:,None]-.04*(1-crack2)[None]); A=A*(1+.050*st[:,None]+.014*f2[:,None])
    top=np.clip((y-(1-dome))/dome,0,1); A=A*np.sqrt(np.clip(1-top**2.4,0,1))[:,None]
    yy=y[:,None]*Ht*(1+.05*ang(1.3)[None]*y[:,None])
    V=np.stack([A*R*np.cos(a)[None],yy*np.ones_like(A),A*R*np.sin(a)[None]],-1)
    V=V.reshape(-1,3); V+=(normals(V,gridT(ny,na,True))*(noise3(V/(R*.16),seed+5,4)*R*.022)[:,None])
    c=np.array([.83,.65,.545]); band=(.90+.13*st+.06*f2)[:,None,None]; C=(c[None,None]*band*np.ones((1,na,1))); C=C*(.84+.16*crack[None,:,None]); C[...,2]*=1.0-.05*st[:,None]
    return part(V,gridT(ny,na,True),C.reshape(-1,3),(.72+.28*crack)[None].repeat(ny,0).ravel())
# ---- 巨剑（局部：y 向上，剑尖在下）
def sword():
    ps=[]; n=120; y=np.linspace(0,1,n); HB=150.
    w=np.where(y<.16,10*(y/.16)**.75,10.+1.2*(y-.16)); th=2.3; rg=np.random.default_rng(5)
    prof=np.array([[-1,0],[-.82,.55],[-.30,1],[-.17,.55],[0,.48],[.17,.55],[.30,1],[.82,.55],[1,0],[.82,-.55],[.30,-1],[.17,-.55],[0,-.48],[-.17,-.55],[-.30,-1],[-.82,-.55]])
    nick=np.ones((n,16)); 
    for q in range(9):
        c=rg.uniform(.2,.95); s=rg.choice([0,8]); nick[:,s]-=.10*rg.uniform(.5,1.3)*np.exp(-((y-c)/.007)**2)
    V=np.stack([prof[None,:,0]*w[:,None]*nick,(y*HB)[:,None]*np.ones(16),prof[None,:,1]*th*np.clip(w/11,.1,1)[:,None]],-1)
    T=gridT(n,16,True); Vf=V.reshape(-1,3)[T].reshape(-1,3); Tf=np.arange(len(Vf)).reshape(-1,3).astype(np.int32)
    ps.append(part(Vf,Tf,(.62,.645,.66)))
    def box(c,s,col,sh=0):
        u=np.array([[x,yy,z] for x in(-1,1) for yy in(-1,1) for z in(-1,1)],float)*np.array(s)+np.array(c)
        f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; VV=np.concatenate([u[list(q)] for q in f]); TT=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(6)]).astype(np.int32); return part(VV,TT,col)
    br=(.60,.47,.30)
    # 护手：弯角
    x=np.linspace(-1,1,41); gy=HB+3-9*np.abs(x)**2.6; V=[]
    for s in np.linspace(0,2*np.pi,12,endpoint=False): V.append(np.stack([x*19.5,gy+np.cos(s)*(5.2-2.0*np.abs(x)**2),np.sin(s)*(4.0-1.6*np.abs(x))],1))
    ps.append(part(np.array(V).transpose(1,0,2),gridT(41,12,True),br))
    ps.append(tube([[0,HB-5,0],[0,HB-3,0],[0,HB+5,0],[0,HB+8,0]],[6,7.4,7.0,4.2],20,(.52,.40,.27)))
    g=np.linspace(0,1,90); ps.append(tube(np.stack([0*g,HB+6+g*40,0*g],1),2.7+.32*np.abs(np.sin(g*46)),18,(.40,.22,.19)))
    ps.append(tube(np.stack([0*g[:24],HB+45+np.linspace(0,10,24),0*g[:24]],1),5.0*np.sqrt(np.clip(1-np.linspace(-1,1,24)**2,.01,1)),20,br))
    return join(ps)
def banner(t):
    """剑柄上垂下的破红绸，随风往右飘"""
    ps=[]
    for b,(L,w,ph,y0) in enumerate([(92,7.5,0,196.),(66,5.5,1.9,193.)]):
        s=np.linspace(0,1,70)[:,None]; v=np.linspace(-1,1,9)[None]
        wv=np.sin(s*9-t*2.1+ph)*s**.7; X=3+L*s*(.93-.12*s); Y=y0-b*2-30*s**1.5*(1+.15*np.sin(t*.7+ph))+6*wv+v*w*(1-.35*s)*(1+.12*np.sin(s*31+b)); Z=10*np.sin(s*7-t*1.7+ph+v*.35)*s
        c=np.array([.70,.17,.14])*(1-.12*np.abs(np.sin(s*40+v*3)))[...,None]; ps.append(part(np.stack([X*np.ones_like(v),Y,Z],-1),gridT(70,9),c.reshape(-1,3)))
    return join(ps)
def bird(t,ph):
    f=np.sin(t*7+ph)*.5; V=np.array([[0,0,.5],[0,0,-.5],[-1.6,.9*f+.25,-.1],[1.6,.9*f+.25,-.1],[-.8,.5*f+.25,.3],[.8,.5*f+.25,.3]]); return part(V,np.array([[0,1,4],[4,1,2],[0,5,1],[5,3,1]],np.int32),(.16,.15,.2))
# ---- 布景
def xf(p,yaw=0,s=1.,lean=(0,0),sy=None,shear=(0,0)):
    c,n=np.cos(yaw),np.sin(yaw); sy=s if sy is None else sy
    M=np.array([[c*s,0,n*s],[0,sy,0],[-n*s,0,c*s]]); M[0,1]+=shear[0]*sy; M[2,1]+=shear[1]*sy
    if lean!=(0,0):
        ax,az=lean; Rz=np.array([[np.cos(az),-np.sin(az),0],[np.sin(az),np.cos(az),0],[0,0,1]]); Rx=np.array([[1,0,0],[0,np.cos(ax),-np.sin(ax)],[0,np.sin(ax),np.cos(ax)]]); M=Rz@Rx@M
    return np.c_[M,np.array(p,float)].astype(F)
class Scene: pass
def build():
    S=Scene(); t0=time.time()
    # 地面：扇形极坐标网格
    cx,cz=.3,4.; na=2300; r=np.r_[0.,.35*np.exp(np.linspace(0,math.log(1900/.35),950))]; a=np.linspace(0,2*np.pi,na,endpoint=False)   # 整圈地面，镜头能转
    X=cx+r[:,None]*np.sin(a)[None]; Z=cz+r[:,None]*np.cos(a)[None]; Y=hgt(X,Z); V=np.stack([X,Y,Z],-1).reshape(-1,3); T=gridT(len(r),na,True)
    S.terr=add(part(V,T,(1,1,1)),1)
    st=[(S.terr,xf((0,0,0)),(1,1,1),0)]
    put=lambda m,x,z,yaw,s,tint=(1,1,1),sway=0,dy=0: st.append((m,xf((x,H(x,z)+dy,z),yaw,s),tint,sway))
    cac=[add(cactus(3,4.4,3),0),add(cactus(8,3.4,2,48),0),add(cactus(9,2.6,1,48),0)]
    ag=[add(agave(i),0) for i in(1,2)]
    dry=[add(tuft(i,60,.42,(.58,.44,.28),(.90,.74,.48),.005,1.,.07,.5),2) for i in(1,2,3)]
    grn=[add(tuft(i+9,46,.26,(.36,.36,.24),(.62,.60,.40),.007,.9,.09,.6),2) for i in(1,2)]
    plume=[add(tuft(20,70,.75,(.66,.55,.38),(.97,.90,.74),.006,1.15,.07,.35),2)]
    shr=[add(shrub(1,(.60,.67,.58)),2),add(shrub(2,(.55,.62,.50),20),2),add(shrub(3,(.66,.52,.36),16,.5,40),2)]
    pop=[add(poppy(i),2) for i in(4,5,6)]; peb=[add(pebble(i),3) for i in range(5)]
    # 前景主角植物
    put(cac[0],-5.6,1.2,.3,1.0); put(ag[0],-4.1,-.9,0,1.25); put(plume[0],-4.75,-.2,1,1.25,sway=1); put(pop[0],-2.9,-2.3,0,1.05,sway=.6); put(pop[1],-3.5,-1.7,2,.9,sway=.6); put(shr[0],-6.9,-.8,0,1.5,sway=.35); put(ag[1],-3.4,.6,1,.8); put(dry[0],-2.6,-.9,0,1.0,sway=1); put(dry[1],-4.6,2.2,0,1.1,sway=1)
    put(pop[2],4.9,-2.2,1,1.0,sway=.6); put(pop[0],5.6,-1.4,2.2,.8,sway=.6); put(shr[1],6.6,-.2,1,1.25,sway=.35); put(dry[2],5.2,-.4,0,1.2,sway=1); put(ag[0],7.6,1.4,2,1.0); put(plume[0],7.2,.4,2,1.,sway=1)
    put(cac[1],13.5,21,1.2,1.15); put(cac[2],-17,30,.4,1.2); put(cac[1],31,58,2,1.2); put(cac[0],-36,74,1.,1.1); put(cac[2],52,96,0,1.4); put(cac[1],-9,118,0,1.3)
    R=np.random.default_rng(7)
    for i in range(120):   # 一丛一丛，中间留空
        z=R.uniform(-9,150) if i>45 else R.uniform(-8,26); x=R.uniform(-.55,.55)*(z+26)
        if abs(x-.2)<2.2 and z<24: continue
        if -8<x<9 and -8<z<6 : continue
        k=R.random()
        if k<.5: put(shr[R.integers(3)],x,z,R.uniform(0,6),R.uniform(.6,1.4),sway=.35)
        elif k<.65: put(ag[R.integers(2)],x,z,R.uniform(0,6),R.uniform(.6,1.1))
        for j in range(R.integers(2,6)):
            dx,dz=R.normal(0,.9,2); m=R.random(); s=R.uniform(.6,1.25)
            if m<.45: put(dry[R.integers(3)],x+dx,z+dz,R.uniform(0,6),s,sway=1)
            elif m<.7: put(grn[R.integers(2)],x+dx,z+dz,R.uniform(0,6),s,sway=.8)
            elif m<.78 and z<60: put(pop[R.integers(3)],x+dx,z+dz,R.uniform(0,6),s*.9,sway=.6)
            else:
                g=R.uniform(.05,.24); put(peb[R.integers(5)],x+dx,z+dz,R.uniform(0,6),g,dy=g*.2)
    for i in range(70):
        x,z=R.uniform(-14,14),R.uniform(-8,24)
        if abs(x-.2)<1: continue
        g=R.uniform(.02,.07); put(peb[R.integers(5)],x,z,R.uniform(0,6),g,dy=g*.2)
    for i in range(95):   # 南边也要有东西
        z=R.uniform(-75,-9); x=R.uniform(-1.1,1.1)*(14-z)
        if R.random()<.55: put(shr[R.integers(3)],x,z,R.uniform(0,6),R.uniform(.7,1.5),sway=.35)
        for j in range(R.integers(2,5)):
            dx,dz=R.normal(0,.9,2); s=R.uniform(.7,1.3)
            if R.random()<.6: put(dry[R.integers(3)],x+dx,z+dz,R.uniform(0,6),s,sway=1)
            else: g=R.uniform(.06,.24); put(peb[R.integers(5)],x+dx,z+dz,R.uniform(0,6),g,dy=g*.2)
    for c,x,z,q in((0,-11,-17,1.1),(1,9,-30,1.2),(1,-30,-44,1.2),(2,24,-22,1.2),(2,3,-62,1.4),(0,40,-70,1.3)): put(cac[c],x,z,x,q)
    # 岩石：近处一组，中景、远景
    S.bk=[0]
    def rock(seed,x,z,Rr,Hh,tint=(1,1,1),taper=.16,dome=.09,na=300,ny=170):
        m=add(mesa(seed,Rr,Hh,na,ny,taper,dome),3); S.bk.append(len(st)); st.append((m,xf((x,H(x,z)-Hh*.05,z),0,1),tint,0))
    rock(1,-47,78,8,9,(.95,.9,.9),.3,.25); rock(2,-59,84,10,15,(.95,.9,.9),.25,.2); rock(3,-39,73,3.6,3.8,(.95,.9,.9),.3,.4)
    rock(4,62,150,14,27,taper=.22); rock(5,82,158,17,20,taper=.25,dome=.16); rock(6,45,146,7,14,taper=.3)
    rock(10,190,430,46,118,na=420,ny=240); rock(11,262,452,60,92,na=420,ny=240); rock(12,140,470,27,74); rock(13,335,480,55,130,na=420)
    rock(14,-330,520,70,120,na=420,ny=240); rock(15,-420,560,80,160,na=420,ny=240); rock(16,-255,540,32,82); rock(17,-190,640,60,56)
    for i,(x,z,r_,h_) in enumerate([(60,900,95,120),(-60,980,120,90),(330,950,130,190),(520,900,120,240),(-560,900,140,230),(-330,1050,120,150),(170,1100,90,175),(-170,1150,80,200)]): rock(30+i,x,z,r_,h_)
    for i,(x,z,r_,h_) in enumerate([(-90,-420,60,96),(-190,-470,80,130),(40,-520,60,80),(150,-430,52,118),(270,-480,90,100),(-350,-380,90,150),(400,-300,90,130),(-20,-900,130,170),(420,120,70,120),(-430,60,80,130),(-400,250,70,100),(250,-900,140,210),(-300,-900,140,200)]): rock(50+i,x,z,r_,h_)
    rock(70,-30,-70,8,11,(.95,.9,.9),.3,.25); rock(71,-40,-64,5,6,(.95,.9,.9),.3,.3)
    S.sw=add(sword(),4); S.swM=xf((-82,H(-82,470)-34,470),-.34,1.,(.05,-.12)); st.append((S.sw,S.swM,(1,1,1),0))
    # 剑根周围翻起的岩块
    for i in range(16):
        an=i/16*6.283+R.uniform(-.2,.2); q=R.uniform(17,34); x,z=-82-3+np.cos(an)*q,470+np.sin(an)*q; m=add(mesa(60+i,R.uniform(4,8),R.uniform(12,30),90,60,.5,.3),3); st.append((m,xf((x,H(x,z)-4,z),R.uniform(0,6),1.,(np.sin(an)*.45,-np.cos(an)*.45)),(.95,.92,.92),0))
    S.st=st; S.ban=S.man=S.b=-1; S.birds=[add(bird(0,0),0) for _ in range(7)]
    S.ban=add(banner(0),2)
    inst(S,[(i,M,t,0) for i,M,t,_ in st])
    for q in S.bk[1:]: lib.bake(q,28,ct.c_float(16. if q>S.bk[6] else 4.),ct.c_float(0),ct.c_float(0),ct.c_float(0))
    lib.bake(0,20,ct.c_float(.8),ct.c_float(1),ct.c_float(2),ct.c_float(22))
    print('搭景 %.0fs'%(time.time()-t0),len(st),flush=True); return S
def inst(S,L):
    m=np.array([l[0] for l in L],np.int32); M=np.array([l[1] for l in L],F).reshape(-1).copy(); t=np.array([l[2] for l in L],F).copy(); lib.set_inst(len(L),ip(m),fp(M),fp(t))
def post(o):
    h,w=o.shape[:2]; im=(np.clip(o[...,::-1],0,1)*255+.5).astype(np.uint8)
    # 轻微的笔触感 + 柔光
    b=cv2.bilateralFilter(im,5,16,2.2); im=cv2.addWeighted(im,.45,b,.55,0)
    q=cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),w/110); im=cv2.addWeighted(im,.86,cv2.resize(q,(w,h)),.17,-1)
    return cv2.LUT(im,LUT)
_x=np.arange(256)/255.; _c=_x+.055*np.sin(2*np.pi*(_x-.5))*1.0; LUT=np.stack([np.clip(_c*k+o,0,1)*255 for k,o in((.985,.012),(1.,0),(1.01,0))],-1).astype(np.uint8).reshape(1,256,3)
