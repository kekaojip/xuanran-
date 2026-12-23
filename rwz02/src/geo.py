# 捏模型的小工具：圆锥椭球融成一张皮、管子、飘带、硬发束。单位米，y 向上，人面朝 +z
import numpy as np,ctypes as ct,math,os,subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
def _so(n):
    s,c=os.path.join(HERE,n+'.so'),os.path.join(HERE,n+'.cpp')
    if not os.path.exists(s) or os.path.getmtime(s)<os.path.getmtime(c): subprocess.run(['g++','-O3','-march=native','-ffast-math','-fopenmp','-shared','-fPIC',c,'-o',s],check=True)
    return ct.CDLL(s)
lib=_so('pt');S=_so('sdf')
F=np.float32; fp=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_float)); ip=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_int))
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.
unit=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def cone(a,b,r1,r2,k=.03,flat=None): # flat=(方向,压扁比)
    u,fl=(flat if flat else ((0,0,0),0)); return [0,k,*a,*b,r1,r2,*(unit(u) if fl else u),fl]
def ell(c,r,rx=0,k=.03): return [1,k,*c,*r,rx,0,0,0,0,0]
def field(pr,Q): pr=np.array(pr,F); Q=np.ascontiguousarray(Q,F); o=np.zeros(len(Q),F); S.sdf(len(pr),fp(pr),len(Q),fp(Q),fp(o)); return o
def grad(pr,V,e=.0015): return (lambda g:g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9))(np.stack([field(pr,V+d)-field(pr,V-d) for d in np.eye(3)*e],1))
def net(pr,h,col,pad=.03,disp=None):
    A=np.array(pr,F); lo=np.full(3,9.);hi=-lo
    for p in A:
        if p[0]<.5:
            for q,r in((p[2:5],p[8]),(p[5:8],p[9])): lo=np.minimum(lo,q-r);hi=np.maximum(hi,q+r)
        else: m=max(p[5:8]); lo=np.minimum(lo,p[2:5]-m);hi=np.maximum(hi,p[2:5]+m)
    lo=(lo-pad).astype(F);hi=(hi+pad).astype(F); nt=ct.c_int(); nv=S.net(len(A),fp(A),fp(lo),fp(hi),ct.c_float(h),ct.byref(nt)); V=np.zeros((nv,3),F);T=np.zeros((nt.value,3),np.int32); S.get(fp(V),ip(T)); V=V.astype(float); N=grad(pr,V)
    if disp is not None: V=V+N*disp(V)[:,None]; N=normals(V,T)
    return mk(V,N,T,col)
def normals(V,T):
    n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); N=np.zeros_like(V); [np.add.at(N,T[:,k],n) for k in range(3)]; return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def mk(V,N,T,col,closed=True):
    C=np.ones((len(V),4)); C[:,:3]=col; return V,N,C,T
def gridT(a,b,wrap=False):
    i,j=np.meshgrid(np.arange(a-1),np.arange(b if wrap else b-1),indexing='ij');k=(j+1)%b;p,q,r,s=i*b+j,i*b+k,(i+1)*b+j,(i+1)*b+k
    return np.concatenate([np.stack([p,r,q],-1).reshape(-1,3),np.stack([q,r,s],-1).reshape(-1,3)]).astype(np.int32)
def closed(V,T,col): # 保证朝外
    q=V-V.mean(0); vol=np.einsum('ij,ij->i',q[T[:,0]],np.cross(q[T[:,1]],q[T[:,2]])).sum(); T=T if vol>0 else T[:,[0,2,1]]; return mk(V,normals(V,T),T,col)
def curve(P,n):
    P=np.asarray(P,float); m=len(P); t=np.linspace(0,m-1,n); i=np.minimum(t.astype(int),m-2); u=(t-i)[:,None]; g=lambda j:P[np.clip(j,0,m-1)]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
def tube(P,r,col,m=12,n=40): P=curve(P,n); r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r); return lock2(P,r,col,m)
def lock2(P,r,col,m):
    T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9; ref=np.array([0,0,1.]) if abs(T_[0][2])<.8 else np.array([1.,0,0]); X=[]
    for t in T_: x=ref-t*(ref@t); x/=np.linalg.norm(x); ref=x; X.append(x)
    X=np.array(X);Y=np.cross(T_,X);a=np.linspace(0,2*np.pi,m,endpoint=False);V=P[:,None]+(X[:,None]*np.cos(a)[None,:,None]+Y[:,None]*np.sin(a)[None,:,None])*r[:,None,None]; return closed(V.reshape(-1,3),gridT(len(P),m,True),col)
def lathe(y,rx,rz,col,seg=96,f=None,z0=0):
    a=np.linspace(0,2*np.pi,seg,endpoint=False); y=np.asarray(y,float); n=len(y); k=1 if f is None else f(np.linspace(0,1,n)[:,None],a[None]); V=np.stack([np.sin(a)[None]*np.asarray(rx)[:,None]*k,np.repeat(y[:,None],seg,1),z0+np.cos(a)[None]*np.asarray(rz)[:,None]*k],-1); return closed(V.reshape(-1,3),gridT(n,seg,True),col)
def ring(d,n): x=unit(np.cross(d,(0,0,1)) if abs(d[2])<.9 else np.cross(d,(1,0,0)));y=np.cross(d,x);return [x*math.cos(q)+y*math.sin(q) for q in np.linspace(0,6.2832,n+1)]
def strip(P,w,col,n=26,tw=0.,n0=(0,0,1.)):
    P=curve(P,n); s=np.linspace(0,1,n); t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True); B=np.cross(t,np.array(n0,float)+tw*np.stack([np.sin(s*5),0*s,0*s],1)); B/=np.linalg.norm(B,axis=1,keepdims=True); N=np.cross(B,t); g=np.linspace(-1,1,9); W=w*(1+.10*np.sin(s*7))
    A=P[:,None]+B[:,None]*(W[:,None]*g)[...,None]+N[:,None]*(.004*np.sin(g*5+s[:,None]*4))[...,None]; V=np.concatenate([A+N[:,None]*.0015,(A-N[:,None]*.0015)[:,::-1]],1); return closed(V.reshape(-1,3),gridT(n,18,True),col)
def join(ps):
    o=0;R=[[],[],[],[]]
    for V,N,C,T in ps: R[0].append(V);R[1].append(N);R[2].append(C);R[3].append(T+o);o+=len(V)
    return [np.concatenate(r) for r in R]
def add(m,mat,id=-1): V,N,C,T=m; V,N,C=[np.ascontiguousarray(a,F) for a in(V,N,C)];T=np.ascontiguousarray(T,np.int32); return lib.add_mesh(id,len(V),fp(V),fp(N),fp(C),len(T),ip(T),mat)
unit_=lambda q:q/np.maximum(np.linalg.norm(q,axis=1,keepdims=True),1e-9)
def surf(pr,c,d,r=.5): # 从 c 朝 d 打到表面
    c=np.array(c,float);d=unit(d);t=r
    for _ in range(80): t-=field(pr,(c+d*t)[None])[0]*.7
    p=c+d*t; return p,grad(pr,p[None])[0]
D=lambda az,el:np.array([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)])
def frame_(n,up=(0,1,0)): x=unit(np.cross(up,n)); return np.stack([x,np.cross(n,x),n],1)
def ball(c,r,col,R=None,n=26,m=36):
    a=np.linspace(0,np.pi,n)[:,None];b=np.linspace(0,2*np.pi,m,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3)*r
    V=V if R is None else V@R.T; return closed(V+np.array(c),gridT(n,m,True),col)
def shard(P,w,th,O,col,root=.6,n=18,tw=0.):
    """一束有棱角的硬发：截面五个点，棱的两边明暗分开"""
    P=curve(P,n);s=np.linspace(0,1,n);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;N=P-np.asarray(O);N-=t*(N*t).sum(1,keepdims=True);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;B=np.cross(t,N)
    W=w*np.interp(s,[0,.32,.62,.84,1],[root,1,.74,.36,0])+.0003;H=th*np.interp(s,[0,.3,.7,1],[.8,1,.7,0])+.0002
    S=np.array([[-1,0],[-.50,.72],[.22,1],[1,0],[0,-.6]]); R=P[:,None]+B[:,None]*(W[:,None]*S[:,0])[...,None]+N[:,None]*(H[:,None]*S[:,1])[...,None]; V=[];T=[]
    for i in range(5): V.append(np.stack([R[:,i],R[:,(i+1)%5]],1).reshape(-1,3));T.append(gridT(n,2)+i*2*n)
    c=np.concatenate([np.tile(col*k,(2*n,1)) for k in(1.10,1.16,.92,.80,.80)]); return closed(np.concatenate(V),np.concatenate(T),c)
def weld(V,N):
    _,i=np.unique(np.round(V*2e4).astype(np.int64),axis=0,return_inverse=True);i=i.ravel();M=np.zeros((i.max()+1,3));np.add.at(M,i,N);return unit_(M[i])
