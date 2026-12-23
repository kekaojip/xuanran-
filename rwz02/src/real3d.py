# -*- coding: utf-8 -*-
"""写实场景：跟线画版同一套尺寸和站位，换成真材质、真光。SC[场景]=build → (instances)，LIT[场景,光]→光照"""
import math,ctypes as ct,cv2,numpy as np,time,subprocess
import geo; from geo import lib,fp,ip,tube,curve,gridT
from desert import part,join,add,noise3,xf,mesa
F=np.float32; R_=np.random.default_rng
def H(c): c=c.lstrip('#'); return tuple((int(c[i:i+2],16)/255.)**2.2 for i in (0,2,4))
class B:
    def __init__(s): s.L=[]
    def put(s,m,p=(0,0,0),yaw=0.,k=1.,lean=(0,0),tint=(1,1,1),sy=None): s.L.append((m,xf(p,yaw,k,lean,sy),tint)); return s
_m={}
def M(key,f,mat): # 每种模型只建一次
    if key not in _m: _m[key]=add(f(),mat)
    return _m[key]
def boxm(sx,sy,sz,bev=.012,col=(1,1,1),ax=None): # 倒了边的盒子，原点在中心
    b=min(bev,sx*.3,sy*.3,sz*.3); h=np.array([sx,sy,sz])/2; Vs=[];Ns=[];T=[];o=0
    for a in range(3):
        for s in (-1,1):
            u,v=[(1,2),(2,0),(0,1)][a]; q=np.zeros((4,3)); q[:,a]=s*h[a]; q[:,u]=np.array([-1,1,1,-1])*(h[u]-b); q[:,v]=np.array([-1,-1,1,1])*(h[v]-b); n=np.zeros((4,3)); n[:,a]=s; Vs.append(q);Ns.append(n);T+=[[o,o+1,o+2],[o,o+2,o+3]] if s>0 else [[o,o+2,o+1],[o,o+3,o+2]];o+=4
    for a in range(3): # 十二条边的倒角
        u,v=[(1,2),(2,0),(0,1)][a]
        for su in (-1,1):
            for sv in (-1,1):
                q=np.zeros((4,3)); q[:,a]=np.array([-1,1,1,-1])*(h[a]-b); q[0:2,u]=su*h[u];q[0:2,v]=sv*(h[v]-b);q[2:4,u]=su*(h[u]-b);q[2:4,v]=sv*h[v]; n=np.zeros((4,3)); n[0:2,u]=su*.92;n[0:2,v]=sv*.38;n[2:4,u]=su*.38;n[2:4,v]=sv*.92; Vs.append(q);Ns.append(n);T+=[[o,o+1,o+2],[o,o+2,o+3]];o+=4
    for sx_ in (-1,1):
        for sy_ in (-1,1):
            for sz_ in (-1,1): s=np.array([sx_,sy_,sz_]); q=np.array([s*(h-b*np.array(w)) for w in ((0,1,1),(1,0,1),(1,1,0))]); Vs.append(q);Ns.append(np.tile(s/1.732,(3,1)));T.append([o,o+1,o+2]);o+=3
    V=np.concatenate(Vs); C=np.ones((len(V),4)); C[:,:3]=col; C[:,3]=1. if ax is None else ax/10.; return V,np.concatenate(Ns),C,np.array(T,np.int32)
def box(b,x0,x1,y0,y1,z0,z1,mat,col,bev=.012,yaw=0.,ax=None): s=(round(x1-x0,3),round(y1-y0,3),round(z1-z0,3)); b.put(M(('box',s,mat,bev,ax),lambda:boxm(*s,bev,ax=ax),mat),((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),yaw,1.,(0,0),H(col) if isinstance(col,str) else col)
def cylm(r0,r1,h,n=36,prof=None,cap=True): # 底在原点
    P=[(r0,0.),(r1,h)] if prof is None else prof; a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.array(P,float); V=np.stack([np.outer(P[:,0],np.sin(a)),np.repeat(P[:,1:2],n,1),np.outer(P[:,0],np.cos(a))],-1).reshape(-1,3); T=gridT(len(P),n,True); d=np.gradient(P,axis=0); nn=np.stack([d[:,1],-d[:,0]],1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; N=np.stack([np.outer(nn[:,0],np.sin(a)),np.repeat(nn[:,1:2],n,1),np.outer(nn[:,0],np.cos(a))],-1).reshape(-1,3)
    if cap:
        for y,r,s in ((P[-1,1],P[-1,0],1),(P[0,1],P[0,0],-1)): o=len(V); q=np.stack([r*np.sin(a),0*a+y,r*np.cos(a)],1); V=np.vstack([V,q,[[0,y,0]]]); N=np.vstack([N,np.tile([0,s,0],(n+1,1))]); T=np.vstack([T,[[o+i,o+(i+1)%n,o+n] for i in range(n)]])
    C=np.ones((len(V),4)); return V,N,C,T.astype(np.int32)
def cyl(b,x,z,r,y0,y1,mat,col,r1=None): b.put(M(('cyl',round(r,3),r1,round(y1-y0,3),mat),lambda:cylm(r,r if r1 is None else r1,y1-y0),mat),(x,y0,z),tint=H(col))
def sph(n=20,m=28,dis=0.,seed=0,sc=(1,1,1)):
    a=np.linspace(0,np.pi,n)[:,None];b=np.linspace(0,2*np.pi,m,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3)
    if dis: V=V*(1+dis*noise3(V*1.6,seed,4))[:,None]
    return part(V*np.array(sc),gridT(n,m,True),(1,1,1))
def plane(x0,x1,z0,z1,y=0.): return np.array([[x0,y,z0],[x1,y,z0],[x1,y,z1],[x0,y,z1]],float),np.tile([0,1.,0],(4,1)),np.ones((4,4)),np.array([[0,2,1],[0,3,2]],np.int32)
def rockm(seed): # 削出平面的石头
    a=np.linspace(0,np.pi,44)[:,None];b=np.linspace(0,2*np.pi,60,endpoint=False)[None];V=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3);r=R_(70+seed)
    for _ in range(16): n=r.normal(0,1,3);n/=np.linalg.norm(n);d=V@n;V=V-np.maximum(0,d-r.uniform(.5,.8))[:,None]*n
    return part(V*(1+.05*noise3(V*3,seed,3))[:,None]*[1.15,.78,.9],gridT(44,60,True),(1,1,1))
def textm(txt,w,h,fg,bg,vert=False,size=.62,border=None): # 牌匾上的字：细网格，颜色直接写在点上
    nx,ny=int(260*max(1,w/h)) if w>h else 260,260 if w>h else int(260*h/w); W_,H_=nx*2,ny*2; fs=(H_*size if not vert else W_*size); el=''.join(f'<text x="{W_/2+(i-(len(txt)-1)/2)*fs*1.25 if not vert else W_/2}" y="{H_/2+fs*.36 if not vert else H_/2+(i-(len(txt)-1)/2)*fs*1.15+fs*.36}" font-family="Noto Serif CJK SC" font-weight="900" font-size="{fs}" text-anchor="middle" fill="{fg}">{c}</text>' for i,c in enumerate(txt))
    bd=f'<rect x="{H_*.05}" y="{H_*.05}" width="{W_-H_*.1}" height="{H_*.9}" fill="none" stroke="{border}" stroke-width="{min(W_,H_)*.035}"/>' if border else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}"><rect width="100%" height="100%" fill="{bg}"/>{bd}{el}</svg>'; q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True).stdout,np.uint8),1)[...,::-1]; q=cv2.resize(q,(nx,ny),interpolation=cv2.INTER_AREA)/255.; X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(h/2,-h/2,ny)); V=np.stack([X,Y,0*X],-1).reshape(-1,3); C=np.ones((len(V),4)); C[:,:3]=q.reshape(-1,3)**2.2; return V,np.tile([0,0,-1.],(len(V),1)),C,gridT(ny,nx)
def sign(b,txt,x,y,z,w,h,fg,bg,vert=False,border=None,size=.62): b.put(M(('txt',txt,w,h,fg,bg),lambda:textm(txt,w,h,fg,bg,vert,size,border),50),(x,y,z))
# ---------- 树 ----------
def pine_leaf(seed,n=2300): # 一层松针：扁圆的一片，针叶朝外上方炸开
    r=R_(seed);V=[];T=[];N=[];C=[]
    cl=np.stack([r.normal(0,.40,150),r.normal(0,.055,150),r.normal(0,.40,150)],1);cl=cl[np.hypot(cl[:,0],cl[:,2])<.98];cl[:,1]+=.12*(1-np.hypot(cl[:,0],cl[:,2])**2)+.03*r.normal(size=len(cl))
    c=cl[r.integers(0,len(cl),n)];d=r.normal(0,1,(n,3));d[:,1]=np.abs(d[:,1])*.9+.25;d/=np.linalg.norm(d,axis=1,keepdims=True);l=r.uniform(.09,.17,n)[:,None];s=np.cross(d,r.normal(0,1,(n,3)));s/=np.linalg.norm(s,axis=1,keepdims=True);w=.0085
    V=np.stack([c-s*w,c+s*w,c+d*l+s*w*.25],1).reshape(-1,3);nn=np.cross(s,d);nn=nn*np.sign(nn[:,1:2]+1e-9)*.55+np.array([0,.6,0])+c*[.55,1.2,.55];nn/=np.linalg.norm(nn,axis=1,keepdims=True);C=np.ones((3*n,4));k=(.55+.6*r.random(n)+.5*np.clip(c[:,1]*3,-.4,.6))[:,None];g=np.array(H('#4c7a3c'))*(1-r.random((n,1))*.35)+np.array(H('#93a850'))*r.random((n,1))*.35;C[:,:3]=np.repeat(g*k,3,0);return V,np.repeat(nn,3,0),C,np.arange(3*n,dtype=np.int32).reshape(-1,3)
def maple_leaf(seed,col,n=2600):
    r=R_(seed);c=r.normal(0,1,(n,3));c/=np.linalg.norm(c,axis=1,keepdims=True);c*=(r.random((n,1))**.45)*[1,.72,1];d=r.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);s=np.cross(d,r.normal(0,1,(n,3)));s/=np.linalg.norm(s,axis=1,keepdims=True);a=r.uniform(.045,.075,n)[:,None];V=np.stack([c-d*a,c+s*a*.7,c+d*a,c-s*a*.7],1).reshape(-1,3);nn=np.cross(s,d);nn=nn*np.sign((nn*c).sum(1,keepdims=True)+1e-9)+c*1.2+[0,.4,0];nn/=np.linalg.norm(nn,axis=1,keepdims=True);A,B_,D=(np.array(H(q)) for q in col);u=r.random((n,1));g=(A*(1-u)+B_*u)*(1-.5*(r.random((n,1))<.25))+D*(r.random((n,1))<.15)*.5;T=np.arange(4*n).reshape(-1,4);C=np.ones((4*n,4));C[:,:3]=np.repeat(g,4,0);return V,np.repeat(nn,4,0),C,np.concatenate([T[:,[0,1,2]],T[:,[0,2,3]]]).astype(np.int32)
def pine(b,x,z,s=1.,seed=0,y=0.,flip=1):
    r=R_(300+seed);P=[(0,-.3,0),(.12*flip,1.1,0),(-.10*flip,2.6,.1),(.25*flip,4.0,.05),(.10*flip,5.6,0),(.45*flip,7.0,.05)];b.put(M(('ptr',seed%3,flip),lambda:tube(P,[.27,.21,.17,.13,.09,.03],(1,1,1),14,60),48),(x,y,z),0,s,tint=H('#7d5a47'))
    for i,(ya,a,l) in enumerate(((3.1,.3,2.0),(3.9,3.5,2.1),(4.6,5.2,1.7),(5.2,1.7,1.7),(5.9,3.9,1.35),(6.5,.6,1.15),(7.05,2.,.95))):
        a+=r.uniform(-.4,.4);t=np.array([math.cos(a)*l,ya+.28*l*.4,math.sin(a)*l*.8]);c0=curve(P,60);c0=c0[np.argmin(abs(c0[:,1]-ya))];b.put(M(('pbr',seed%3,i,flip),lambda:tube([c0,(c0+t)/2+[0,.12,0],t],[.075,.05,.02],(1,1,1),8,16),48),(x,y,z),0,s,tint=H('#6b4c3c'))
        for q in (.55,1.0): p=c0+(t-c0)*q+[0,.10,0];k=(1.25-.10*i)*(.78 if q<1 else 1.)*s;b.put(M(('pl',(i+int(q*2))%4),lambda i=i,q=q:pine_leaf((i+int(q*2))%4),47),(x+p[0]*s,y+p[1]*s,z+p[2]*s),r.uniform(0,6),k)
MAP=('#d98a2c','#e8b440','#b4481e')
def maple(b,x,z,s=1.,seed=0,y=0.):
    r=R_(500+seed);P=[(0,-.3,0),(.1,1.2,0),(-.1,2.4,.1),(.1,3.4,0)];b.put(M(('mtr',seed%2),lambda:tube(P,[.24,.19,.15,.10],(1,1,1),12,40),48),(x,y,z),0,s,tint=H('#5d4a40'))
    for i in range(11): a=i*2.4+seed;h=3.2+.32*i*.9+r.uniform(-.3,.3);l=1.75*math.sqrt(max(.1,1-((h-4.4)/2.6)**2));p=np.array([math.cos(a)*l*.75,h,math.sin(a)*l*.75]);b.put(M(('mbr',seed%2,i),lambda:tube([(0,2.2,0),(p+[0,2.4,0])/2,p],[.08,.05,.02],(1,1,1),8,16),48),(x,y,z),0,s,tint=H('#5d4a40'));b.put(M(('ml',i%3),lambda i=i:maple_leaf(i%3,MAP),47),(x+p[0]*s,y+p[1]*s,z+p[2]*s),r.uniform(0,6),1.18*s)
def deadtree(b,x,z,s,yaw=0.):
    Q=[([(0,-.2,0),(.05,1.2,0),(-.12,2.4,.1),(.08,3.7,0),(-.02,4.6,.1)],[.20,.16,.13,.08,.03]),([(-.06,2.0,.05),(-.7,2.7,.2),(-1.1,3.0,.1),(-1.5,3.6,.3)],[.09,.06,.04,.012]),([(0,2.7,.05),(.6,3.3,-.1),(1.0,3.5,0),(1.4,4.1,-.1)],[.08,.055,.035,.01]),([(.05,3.5,0),(-.35,4.1,.1),(-.3,4.7,.1)],[.06,.04,.01]),([(-.9,2.85,.15),(-1.3,2.8,.4),(-1.7,2.95,.5)],[.035,.025,.008]),([(.85,3.42,-.03),(1.3,3.3,.2),(1.7,3.45,.3)],[.035,.022,.008]),([(.06,3.6,0),(.45,4.2,.1),(.5,4.8,0)],[.05,.03,.008])];b.put(M('dead',lambda:join([tube(P,r,(1,1,1),10,26) for P,r in Q]),48),(x,-.02,z),yaw,s,tint=H('#8a6a55'))
def tuftm(seed,n=70,h=.24,col=('#6f8040','#a9ab5c')):
    r=R_(seed);b0=r.normal(0,.05,(n,3))*[1,0,1];a=r.uniform(0,6.28,n);le=r.uniform(.1,.5,n);d=np.stack([np.cos(a)*le,np.ones(n),np.sin(a)*le],1);l=h*r.uniform(.5,1,n)[:,None];s=np.stack([-np.sin(a),0*a,np.cos(a)],1)*.006;m=b0+d*l*.55;e=b0+d*l*[1.7,.95,1.7];V=np.stack([b0-s,b0+s,m+s*.8,m-s*.8,e],1).reshape(-1,3);i=np.arange(n)[:,None]*5;T=np.concatenate([i+[0,1,2],i+[0,2,3],i+[3,2,4]]);u=r.random((n,1));g=np.array(H(col[0]))*(1-u)+np.array(H(col[1]))*u;C=np.ones((5*n,4));C[:,:3]=np.repeat(g,5,0);C[0::5,:3]*=.5;C[1::5,:3]*=.5;return V,np.tile([0,1.,0],(len(V),1)),C,T.astype(np.int32)
def tufts(b,n,seed,ok,x=9.,z=(0,13),k=1.,col=0): 
    r=R_(seed);cs=(('#6f8040','#a9ab5c'),('#8a6a3c','#c2a05c'));c=0
    while c<n:
        X,Z=r.uniform(-x,x),r.uniform(*z);c+=1
        if ok(X,Z): i=r.integers(4);b.put(M(('tf',i,col),lambda:tuftm(i,col=cs[col]),47),(X,-.01,Z),r.uniform(0,6),k*r.uniform(.6,1.25))
def peak(seed): # 石峰：一根柱子，竖着裂，顶上收圆
    r=R_(seed);na,ny=220,200;a=np.linspace(0,2*np.pi,na,endpoint=False);y=np.linspace(0,1,ny);A,Y=np.meshgrid(a,y);cs=np.stack([np.cos(A),np.sin(A),Y*2.2],-1);n1=noise3((cs*[1.6,1.6,.35]).reshape(-1,3),seed,5).reshape(A.shape);n2=noise3((cs*[4.5,4.5,1.6]).reshape(-1,3),seed+9,4).reshape(A.shape);pr=(1.10-.50*Y**1.2)*np.sqrt(np.clip(1-((Y-.72+.10*n1)/.28).clip(0)**2.4,0,1))*(1+.10*np.sin(Y*9+r.uniform(0,6)));n3_=noise3((cs*[9,9,1.1]).reshape(-1,3),seed+21,4).reshape(A.shape);st_=np.round(Y*7+n1*1.2)/7;rad=pr*(1+.30*n1+.13*n2+.07*n3_-.10*(st_-Y)*7*.35);cx=.22*np.sin(Y*2.4+r.uniform(0,6));V=np.stack([rad*np.cos(A)+cx,Y+.015*n2,rad*np.sin(A)],-1).reshape(-1,3);return part(V*[1,5.,1],gridT(ny,na,True),(1,1,1))
def peaks(b,seed=2,y=-16.,n1=7,far=1):
    r=R_(seed);X=[]
    for i in range(400):
        z=r.uniform(26,150);x=r.uniform(-.95,.95)*(z+4);w=r.uniform(2.0,4.6)*(1+z*.011)
        if any(math.hypot(x-a,(z-c)*.8)<(w+d)*1.15 for a,c,d in X) or (abs(x)<5+z*.05 and z<62) or (z<52) or (abs(x)<z*.30 and z<120): continue
        X.append((x,z,w));b.put(M(('pk',i%5),lambda i=i:peak(i%5+3),44),(x,y,z),r.uniform(0,6),w,sy=w*r.uniform(.75,1.15)*(1.25 if r.random()<.22 else .95))
        if len(X)>=(26 if far==1 else 14): break
def roofm(n=8,r=1.,h=.62,up=.16): # 翘角的攒尖顶
    a=np.linspace(0,2*np.pi,160,endpoint=False);u=np.linspace(0,1,24)[:,None];sq=1/np.cos(((a+math.pi/n)%(2*math.pi/n))-math.pi/n);R=(1-u)**1.0*r*(.62*sq*.98+.38);cor=np.abs(np.cos(a*n/2))**10;y=h*u**1.7+up*cor*(1-u)**3;V=np.stack([R*np.sin(a),y+0*a,R*np.cos(a)],-1).reshape(-1,3);return part(V,gridT(24,160,True),(1,1,1))
def pav(b,x,y,z,s,tiers=1,yaw=0.): # 亭子、楼阁：台基、柱子、一层层翘角顶
    RD=H('#a8412c');TL=H('#3f7f78')
    b.put(M('pvb',lambda:cylm(1.18,1.18,.22,8),41),(x,y,z),yaw+.39,s,tint=H('#d9c9a4'));Y=y+.22*s;k=1.
    for i in range(tiers):
        for a in range(8): b.put(M('pvc',lambda:cylm(.055,.055,1.,14),50),(x+math.sin(a*.7854+yaw)*.86*s*k,Y,z+math.cos(a*.7854+yaw)*.86*s*k),0,s*k,tint=RD)
        b.put(M('pvw',lambda:cylm(.62,.62,1.,8),50),(x,Y,z),yaw+.39,s*k,tint=np.array(H('#e8c98a'))*.9 if tiers>1 else (.02,.02,.02),sy=s*k*(1. if tiers>1 else .02));b.put(M('pvr',lambda:roofm(),55),(x,Y+.96*s*k,z),yaw,1.42*s*k,tint=TL);Y+=1.42*s*k;k*=.76
    b.put(M('pvt',lambda:sph(14,20,sc=(1,1.5,1)),53),(x,Y+.18*s*k+.35*s*k,z),0,.12*s,tint=H('#e0a83c'))
def isle_(b,x,y,z,s,seed,kind=1): # 悬空的仙山：底下倒垂的石头，顶上草坡、松树、楼阁、一道瀑布
    r=R_(900+seed);b.put(M(('pk',seed%5),lambda:peak(seed%5+3),44),(x,y,z),seed*1.3,s,sy=-s*.30);b.put(M(('pk',(seed+2)%5),lambda:peak((seed+2)%5+3),44),(x+s*.55,y-.02*s,z+.2*s),seed*2.,s*.62,sy=-s*.17)
    b.put(M(('icap',seed%3),lambda:sph(40,60,.10,seed,(1.18,.16,1.18)),56),(x,y,z),seed,s);b.put(M(('icap2',seed%3),lambda:sph(30,50,.16,seed+3,(1.,.42,.9)),56),(x-.42*s,y,z+.3*s),0,s*.55)
    if kind==2: pav(b,x+.05*s,y+.14*s,z-.05*s,s*.30,3);pav(b,x-.62*s,y+.16*s,z-.25*s,s*.15,2);pav(b,x+.68*s,y+.12*s,z-.25*s,s*.16,2);pav(b,x+.35*s,y+.10*s,z-.72*s,s*.10,1);pav(b,x-.28*s,y+.10*s,z-.75*s,s*.10,1)
    else: pav(b,x+.18*s,y+.13*s,z-.25*s,s*.17,1+seed%2)
    for i in range(6 if kind==2 else 4): a=r.uniform(0,6.28);d=r.uniform(.6,.98);pine(b,x+math.sin(a)*d*s,z+math.cos(a)*d*s*.9-.1*s,s*r.uniform(.045,.07),i,y+.07*s)
# ---------- 场景 ----------
PR,PZC=7.4,6.4
def top_(b,kind): # 山顶石坪
    ph=np.random.RandomState(17).uniform(0,6.28,4);wob=lambda a:1+.06*np.sin(2*a+ph[0])+.05*np.sin(3*a+ph[1])+.03*np.sin(7*a+ph[2])
    a=np.linspace(0,2*np.pi,160,endpoint=False);r=np.linspace(0,1,40)[:,None];V=np.stack([r*PR*1.15*wob(a)*np.sin(a),-.05*r**8*np.ones_like(a),PZC+r*PR*wob(a)*np.cos(a)],-1);b.put(M('ptop',lambda:part(V.reshape(-1,3),gridT(40,160,True),(1,1,1),N=np.tile([0,1.,0],(6400,1))),40),tint=(.488,.488,.488))
    y=np.linspace(0,1,60)[:,None];A=np.broadcast_to(a,(60,160));cs=np.stack([np.cos(A)*3,np.sin(A)*3,np.broadcast_to(y,A.shape)*4],-1);n=noise3(cs.reshape(-1,3),5,5).reshape(A.shape);k=1+.12*y+.09*n*np.minimum(1,y*6);W=np.stack([k*PR*1.15*wob(a)*np.sin(a),-.05-14*y*np.ones_like(a),PZC+k*PR*wob(a)*np.cos(a)],-1);b.put(M('pside',lambda:part(W.reshape(-1,3),gridT(60,160,True)[:,[0,2,1]],(1,1,1)),44))
    for i,(x,z,s) in enumerate(((-5.4,6.8,.45),(5.6,7.4,.42),(4.2,11.2,.38),(-6.4,4.2,.5),(6.6,4.6,.36),(-3.6,12.2,.34),(-5.9,7.5,.22),(5.1,6.9,.18))): b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,s*.25,z),i*1.7,s,tint=H('#8f8b7c'))
    tufts(b,300,8,lambda x,z:.5<(x/8)**2+((z-PZC)/7)**2<.96 or ((x/8)**2+((z-PZC)/7)**2<.5 and R_(int(x*1e4)%99999).random()<.10 and abs(x)>1.7))
def pk(kind):
    b=B();top_(b,kind);peaks(b)
    if kind=='stairs': isle_(b,3.5,33,92,11.,1,2);isle_(b,-30,14,78,5.,2);isle_(b,37,18,96,6.5,3);isle_(b,-52,30,150,9.,4)
    if kind=='plain': isle_(b,-25,17,84,7.,3);isle_(b,24,13,74,5.,1);isle_(b,6,25,130,10.,2,2)
    if kind=='table': isle_(b,16,24,96,9.,2,2);isle_(b,-26,15,80,5.5,1);isle_(b,48,16,100,6.,4)
    q_=R_(21)
    for i in range(240): # 碎石
        x,z=q_.uniform(-8,8),q_.uniform(-.5,13);sz=q_.uniform(.012,.05)*(1 if q_.random()<.9 else 2.6)
        if (x/8.3)**2+((z-PZC)/7.2)**2<.95 and not(abs(x)<2.6 and 8.6<z<11): b.put(M(('rk',i%6),lambda i=i:rockm(i%6),41),(x,sz*.12,z),q_.uniform(0,6),sz,tint=np.array(H('#c49a6c'))*q_.uniform(.7,1.1))
    if kind in ('stairs','table'):
        pine(b,-6.6,8.8,.85,0);pine(b,6.9,9.4,.9,1,flip=-1)
        if kind=='table': pine(b,-4.7,12.4,.72,2)
        else: maple(b,-7.7,5.2,.62,1);maple(b,7.8,5.0,.62,0)
    st='#c9ab7e'
    if kind=='stairs':
        q=np.random.RandomState(17);q.uniform(0,6.28,4)
        for k in range(24):
            if k==21: continue
            j=q.normal(0,.05)*(k>16);x0,x1=-1.7+(.5*q.rand() if k>18 else 0),1.7-(.9*q.rand() if k>18 else 0);xs=np.linspace(x0+j,x1+j,4)+np.r_[0,q.uniform(-.2,.2,2),0]
            for i in range(3): box(b,xs[i]+.006,xs[i+1]-.006,.36*k-.02,.36*k+.36,9.4+.60*k,10.10+.60*k,41,np.array(H(st))*q.uniform(.82,1.12),.028)
        for k in range(20): box(b,-1.45,1.45,.36*k-1.4 if k>3 else -.1,.36*k+.02,9.5+.60*k,10.0+.60*k,41,'#b59a72',.02)
        for x,y,z,s in ((-1.0,9.4,24.6,.7),(.9,10.1,25.6,.55),(-.3,11.3,27.2,.6),(1.6,12.2,29,.4),(-1.5,13.4,31,.45),(.4,15.,34,.4)): b.put(M(('fl',s),lambda s=s:boxm(2*s,.34,.7,.03),41),(x,y+.15,z+.3),q.uniform(-.2,.2),1.,(q.uniform(-.08,.08),q.uniform(-.1,.1)),H(st)); b.put(M(('rk',int(s*10)%6),lambda s=s:rockm(int(s*10)%6),41),(x+.05,y-.12,z+.3),1.,s*.62,tint=H('#8f8570'),sy=s*.55)
        for x in (-2.15,2.15): box(b,x-.25,x+.25,0,1.7,9.0,9.5,41,'#c4a77c',.03);box(b,x-.34,x+.34,1.7,1.9,8.9,9.6,41,st,.03)
    if kind=='table': cyl(b,2.7,8.4,.62,.50,.60,41,st);cyl(b,2.7,8.4,.30,0,.52,41,'#b59a72',.22)
    if kind=='sea': b.L=[l for l in b.L if l[0] not in [_m.get(('pk',i)) for i in range(5)]];b.put(M('sea',lambda:plane(-900,900,-900,900),54),(0,-1.9,0));[b.put(M(('pk',i%5),lambda i=i:peak(i%5+3),44),(x,-12,z),i,w,sy=w*k) for i,(x,z,w,k) in enumerate(((-70,120,9,.75),(-52,135,6,.6),(88,150,11,.7),(140,170,8,.9),(-150,200,16,.6)))]
    return b
def red(cave):
    b=B();b.put(M('redg',lambda:plane(-400,400,-60,700),46),tint=H('#c08457'));C1,C2=H('#c98258'),H('#b8704a')
    ms=lambda i,x,z,R,h,yaw=0.:b.put(M(('ms',i,round(R,2),round(h,2)),lambda:mesa(20+i,R,h,240,150,.26,.10),45),(x,-.15,z),yaw,1.,tint=C1 if i%2 else C2)
    if cave: ms(0,0,18.6,6.6,7.4);ms(1,-8.7,12.2,2.5,3.0,1.);ms(2,8.6,11.8,2.4,2.5,2.);ms(3,-15,19,4.5,7.);ms(4,15.5,20,4.6,6.)
    else: ms(1,4.75,9.3,1.75,1.45,1.);ms(2,-8.6,13.6,3.,3.6);ms(3,9.8,15.5,3.4,5.);ms(4,-1.4,18,2.2,1.6);ms(5,-13.5,19,4.,6.6);deadtree(b,6.4,8.7,1.02);deadtree(b,-9.2,14.,1.,1.)
    r=R_(3)
    for i in range(16): z=r.uniform(45,190);x=r.uniform(-1,1)*(z*.9+10);h=r.uniform(7,20)*(1+z*.004);b.put(M(('mf',i%4),lambda i=i:mesa(50+i%4,1.,1.5,220,150,.22,.08),45),(x,-.6,z),r.uniform(0,6),h*.75,tint=C1,sy=h*.8)
    q=np.random.RandomState(6)
    for i in range(420):
        x,z=q.uniform(-12,12),q.uniform(.6,24);s=q.uniform(.02,.16)*(1 if q.rand()<.93 else 2.4)
        if abs(x)<4.4 and z<9.6: s=min(s*.5,.07)
        b.put(M(('rk',i%6),lambda i=i:rockm(i%6),45),(x,s*.15,z),q.uniform(0,6),s,tint=C1)
    tufts(b,130,5,lambda x,z:abs(x)>1. or z>8,10,(1,16),1.1,1)
    if not cave:
        for a in range(5): b.put(M('log',lambda:tube([(0,0,-.34),(0,.02,0),(0,0,.34)],[.05,.055,.045],(1,1,1),10,12),48),(-2.55+.05*a-.1,.05+.045*(a%3),6.5),a*1.27,1.,tint=H('#4a3024'))
        for a in range(9): b.put(M(('rk',a%6),lambda a=a:rockm(a%6),41),(-2.55+.52*math.sin(a*.7),.05,6.5+.52*math.cos(a*.7)),a,.12,tint=H('#8a7468'))
    return b
def tiles(b,x0,x1,yf,z0,z1,col='#6f7f7c',n=None): # 一垄一垄的瓦：yf(u) 给屋面高度，u 从檐口 0 到脊 1
    n=int((x1-x0)/.24);us=np.linspace(0,1,26);P=np.stack([0*us,[yf(u) for u in us],z0+(z1-z0)*us],1);key=('tl',round(z1-z0,2),round(P[-1,1]-P[0,1],2),round(P[8,1]-P[0,1],2));m1=M(key+(1,),lambda:tube(P-[0,P[0,1],z0],[.062]*2,(1,1,1),12,60),55);w=(x1-x0)/n
    for i in range(n+1): b.put(m1,(x0+i*w,P[0,1],z0),tint=H(col));b.put(M('dang',lambda:sph(10,16,sc=(1,1,.4)),55),(x0+i*w,P[0,1],z0-.01*np.sign(z1-z0)),0,.075,tint=np.array(H(col))*1.1)
    V=np.array([[x,P[j,1]-.035,P[j,2]] for j in range(26) for x in (x0,x1)],float);b.put(M(key+(2,x0,x1),lambda:part(V,gridT(26,2),(1,1,1)),55),tint=np.array(H(col))*.7)
def gate():
    b=B();b.put(M('gr',lambda:plane(-300,300,-40,400),56),(0,-.012,0));b.put(M('path',lambda:(lambda m:(m[0],m[1],m[2]*[1,1,1,.4],m[3]))(plane(-1.75,1.75,-6,40)),40),(0,.004,0),tint=(.488,.488,.488));G=13.;EL=.48;peaks(b,5,-10);isle_(b,-27,20,74,7.,1,2);isle_(b,30,24,92,6.5,3);isle_(b,2,14,120,6.,2)
    for s in (-1,1):
        for z in np.arange(-5,10.4,.95): box(b,s*1.80-.1,s*1.80+.1,-.05,.07,z,z+.9,41,'#aca48e',.02)
    for i in range(3): box(b,-4.2-.3*(2-i),4.2+.3*(2-i),.16*i-.1,.16*i+.16,G-2.4+.32*i,G+2.4-.32*i,41,'#b7ae98',.02)
    RD='#8e3324'
    for x in (-3.1,-1.75,1.75,3.1):
        for z in (G-1.1,G+1.1): cyl(b,x,z,.19 if abs(x)<2 else .16,EL,4.2,50,RD);cyl(b,x,z,.30,EL-.02,EL+.18,41,'#a59d88',.24)
    TE='#2f5f5a'
    for z in (G-1.1,G+1.1): box(b,-3.6,3.6,3.62,3.98,z-.13,z+.13,42,RD);box(b,-3.5,3.5,3.18,3.42,z-.08,z+.08,42,TE);[box(b,x-.16,x+.16,3.98,4.24,z-.28,z+.28,42,TE if i%2 else RD) for i,x in enumerate(np.linspace(-3.3,3.3,13))];box(b,-3.8,3.8,4.24,4.42,z-.2,z+.2,42,RD)
    for x in np.linspace(-4.5,4.5,38): box(b,x-.045,x+.045,4.44,4.54,G-2.5,G+2.5,42,'#7a4a34')
    f=lambda u:4.62+2.0*(u**1.55);tiles(b,-4.9,4.9,f,G-2.7,G,'#5f7371');tiles(b,-4.9,4.9,f,G+2.7,G,'#5f7371')
    b.put(M('ridge',lambda:tube([(-5.15,7.05,0),(-4.4,6.72,0),(0,6.66,0),(4.4,6.72,0),(5.15,7.05,0)],[.17,.15,.15,.15,.17],(1,1,1),14,80),55),(0,0,G),tint=H('#56696a'))
    for s in (-1,1):
        b.put(M(('hip',s),lambda:tube([(s*4.75,6.75,0),(s*4.95,5.6,-1.2),(s*5.15,4.85,-2.3),(s*5.45,4.98,-3.0)],[.13,.12,.11,.07],(1,1,1),12,50),55),(0,0,G),tint=H('#56696a'))
        b.put(M(('hpb',s),lambda:tube([(s*4.75,6.75,0),(s*4.95,5.6,1.2),(s*5.15,4.85,2.3),(s*5.45,4.98,3.0)],[.13,.12,.11,.07],(1,1,1),12,50),55),(0,0,G),tint=H('#56696a'))
        box(b,s*4.88-.06,s*4.88+.06,4.5,5.6,G-1.3,G+1.3,42,RD)
        x0,x1=sorted((s*3.55,s*13));r=R_(8+s);y=-.1
        while y<2.36: # 院墙
            h=.27;x=x0-r.uniform(0,.4)
            while x<x1: w=r.uniform(.34,.78);a,c=max(x,x0),min(x+w,x1);c-a>.08 and box(b,round(a+.006,2),round(c-.006,2),y,y+h-.01,G-.20+round(r.uniform(-.015,.015),2),G+.2,41,np.array(H('#a39c8b'))*r.uniform(.72,1.12),.022);x+=w
            y+=h
        tiles(b,x0,x1,lambda u:2.42+.38*u,G-.5,G,'#66787a');tiles(b,x0,x1,lambda u:2.42+.38*u,G+.5,G,'#66787a');b.put(M(('wr',s),lambda:tube([(x0,2.86,0),(x1,2.86,0)],[.10,.10],(1,1,1),12,20),55),(0,0,G),tint=H('#56696a'))
        x=s*1.75;b.put(M('lan',lambda:cylm(0,0,0,64,[(.085+.175*math.sin(math.pi*u)**.62+.0035*math.cos(u*88),.44*u) for u in np.linspace(0,1,60)]),51),(x,2.62,G-1.62),tint=np.array([1.,.30,.07])*.030);cyl(b,x,G-1.62,.11,2.57,2.63,50,'#b8863a');cyl(b,x,G-1.62,.11,3.06,3.12,50,'#b8863a');cyl(b,x,G-1.62,.008,3.1,3.7,50,'#2a1c16')
    sign(b,'黄枫谷',0,3.86,G-1.36,1.9,.56,'#e9c25a','#16332f',border='#c9973c');box(b,-1.02,1.02,3.55,4.17,G-1.34,G-1.26,42,'#6d3a26')
    for k in range(20): box(b,-3,3,.16*k-.4,.16*k+.16,32+k*.36,32.5+k*.36,41,'#b7ae98',.015)
    for i,(k,x,z,s) in enumerate((('p',-8.2,17.5,1.),('m',8.0,16.8,1.1),('m',-13.5,20,1.2),('m',13.6,15.5,1.),('p',-5.4,27,1.),('p',6.2,27,1.05),('p',17,24,1.1),('p',-18,15.8,1.1),('m',-8,36,1.2),('m',10.5,38,1.2),('m',-6.6,16.2,.8))): (pine if k=='p' else maple)(b,x,z,s,i)
    q=np.random.RandomState(12)
    for i in range(1500):
        x,z=q.uniform(-13,13),q.uniform(-1,16)
        if abs(x)<1.95 or (abs(x)<4.9 and z>G-2.7) or abs(z-G)<.5: continue
        j=i%4;b.put(M(('tf',j,0),lambda:tuftm(j),47),(x,-.01,z),q.uniform(0,6),q.uniform(.55,1.15))
    for i in range(260): x,z=q.normal(1.6,3.4),q.uniform(-1,11);b.put(M('fall',lambda:maple_leaf(9,MAP,1),47),(x,.02,z),q.uniform(0,6),1.1)
    for i,(x,z,s) in enumerate(((-4.7,10.4,.45),(4.9,10.2,.5),(-8.6,9.4,.6),(8.4,8.2,.65),(-4.4,2.4,.36))): b.put(M(('rk',i),lambda i=i:rockm(i),41),(x,s*.2,z),i,s,tint=H('#8f8b7c'))
    return b
def shell_(b,X,z0,Z,Hh,fl,wall,ceil='#4a3226',matw=43,rafter=True): # 屋子：地、三面墙、顶上的椽子
    n=int(2*X/.28)
    for i in range(n): w=2*X/n;box(b,round(-X+i*w+.002,3),round(-X+(i+1)*w-.002,3),-.05,0,z0,Z,42,np.array(H(fl))*R_(i).uniform(.78,1.15),.004) if matw==43 else None
    if matw!=43: b.put(M(('sfl',X),lambda:plane(-X,X,z0,Z),40),tint=H(fl))
    box(b,-X-.2,X+.2,-.1,Hh+.2,Z,Z+.2,matw,wall);b.put(M(('und',X),lambda:plane(-X-.3,X+.3,z0,Z+.2),42),(0,-.03,0),tint=(.03,.02,.015));box(b,-X-.2,-X,-.1,Hh+.1,z0,Z,matw,wall);box(b,X,X+.2,-.1,Hh+.1,z0,Z,matw,wall);box(b,-X-.2,X+.2,Hh+.10,Hh+.2,z0,Z+.2,42,ceil)
    if rafter: [box(b,x-.05,x+.05,Hh-.02,Hh+.12,z0,Z,42,ceil) for x in np.arange(-X+.2,X,.42)]
def lattice(b,x0,x1,y0,y1,z,frame,glow,k): # 窗棂和后面透光的窗纸
    b.put(M(('win',x1-x0,y1-y0),lambda:(lambda q:(q[0],np.tile([0,0,-1.],(4,1)),q[2],q[3]))(tuple(np.array([[0,0,0],[x1-x0,0,0],[x1-x0,y1-y0,0],[0,y1-y0,0]],float) if i==0 else a for i,a in enumerate(plane(0,1,0,1)))),51),(x0,y0,z+.012),tint=np.array(H(glow))*k/40)
    nx=int((x1-x0)/.155);ny=int((y1-y0)/.155)
    for i in range(nx+1): x=x0+(x1-x0)*i/nx;t=.028 if i%(nx//3 or 1)==0 else .009;box(b,x-t,x+t,y0,y1,z-.03,z+.02,42,frame,.003)
    for i in range(ny+1): y=y0+(y1-y0)*i/ny;t=.028 if i in (0,ny) else .009;box(b,x0,x1,y-t,y+t,z-.03,z+.02,42,frame,.003)
CX,CH,CZ=4.6,3.5,7.4
cur_fl=[]
def books(b,seed,x0,x1,y,z,face): # 一格书：竖着的册子、卷轴、玉简。face 'z' 朝镜头，否则顺着 z 摆
    r=R_(seed);x=x0;cs=('#4f7387','#9a7440','#84402f','#4d6b4a','#8d8a7a','#5a4a6a')
    while x<x1-.05:
        u=r.random();w=r.uniform(.025,.055);h=r.uniform(.24,.33)
        def bx(a,c,y0,y1,d0,d1,mat,col,bev=.003): box(b,*( (round(a,3),round(c,3),y0,y1,z+d0,z+d1) if face=='z' else (z+min(d0*face,d1*face),z+max(d0*face,d1*face),y0,y1,round(a,3),round(c,3))),mat,col,bev)
        if u<.62:
            for _ in range(r.integers(3,8)):
                if x+w>x1: break
                w=round(r.uniform(.022,.05),3);h=round(r.uniform(.24,.33),2);bx(x,x+w,y,y+h,.05,.30,57,np.array(H(cs[r.integers(6)]))*r.uniform(.6,1.1));x+=w+.003
        elif u<.84:
            for m in range(3):
                for n in range(3-m): X_=x+.055+n*.095+m*.047;p=(X_,y+.047+m*.08,z+.04) if face=='z' else (z+.04*face,y+.047+m*.08,X_);X_<x1-.05 and b.put(M('scr',lambda:cylm(.045,.045,.30,18),57),p,0 if face=='z' else (1.5708 if face>0 else -1.5708),1.,(1.5708,0),H('#d9c79a'))
            x+=.31
        else: # 躺着的一摞
            for m in range(r.integers(2,6)): bx(x+.01,x+.25,round(y+m*.036,3),round(y+m*.036+.033,3),.05,.29,57,np.array(H(cs[r.integers(6)]))*r.uniform(.6,1.1))
            x+=.28
def shelf(b,x0,x1,z,seed,face='z',h=2.6,n=5):
    W='#6a432c';bx=lambda a,c,y0,y1,d0,d1,col=W:box(b,*((a,c,y0,y1,z+d0,z+d1) if face=='z' else (z+min(d0*face,d1*face),z+max(d0*face,d1*face),y0,y1,a,c)),42,col,.006)
    for x in (x0,x1-.05): bx(x,x+.05,0,h,0,.46)
    bx(x0,x1,0,h,.42,.45,'#33211a');gap=(h-.12)/n
    for j in range(n+1): bx(x0,x1,round(.04+j*gap,3),round(.08+j*gap,3),0,.45)
    [books(b,seed*10+j,x0+.06,x1-.06,.08+j*gap,z,face) for j in range(n)]
def lampm(b,x,y,z,k=1.): b.put(M('bowl',lambda:cylm(0,0,0,32,[(.05,0),(.055,.01),(.018,.03),(.018,.09),(.05,.105),(.085,.14),(.08,.142),(.045,.115),(0.001,.11)],False),53),(x,y,z),0,k,tint=H('#b98545'));b.put(M('flm',lambda:cylm(0,0,0,16,[(.001,0),(.012,.012),(.010,.03),(.001,.06)],False),51),(x,y+.12*k,z),0,k,tint=np.array([1.,.55,.16])*.9)
def tabl(b,x,z,w,d,h,col='#7d5033'):
    box(b,x-w/2,x+w/2,h-.05,h,z-d/2,z+d/2,42,col,.01);[box(b,x+i*(w/2-.09)-.035,x+i*(w/2-.09)+.035,0,h-.05,z+j*(d/2-.08)-.035,z+j*(d/2-.08)+.035,42,col,.008) for i in (-1,1) for j in (-1,1)];[box(b,x-w/2+.08,x+w/2-.08,h-.12,h-.06,z+j*(d/2-.08)-.015,z+j*(d/2-.08)+.015,42,col,.005) for j in (-1,1)]
def lib_(night):
    b=B();shell_(b,CX,-4,CZ,CH,'#8f6240','#b9aa8c')
    shelf(b,-4.35,-2.42,CZ-.5,1);shelf(b,2.42,4.35,CZ-.5,2)
    for i,z in enumerate((.25,2.45,4.65)):
        for s in (-1,1): shelf(b,z,z+2.05,s*(CX-.5),10+i+5*(s>0),s)
    lattice(b,-2.,2.,.85,2.75,CZ-.03,'#5d3826','#b4e6d6' if not night else '#2f5f66',1.25 if not night else .30)
    for y in ((2.75,2.95),(.68,.85)): box(b,-2.16,2.16,*y,CZ-.18,CZ,42,'#6b3f2a')
    [cyl(b,x,CZ-.8,.17,0,CH,50,'#7a2f20') for x in (-2.3,2.3)];[box(b,-CX,CX,CH-.34,CH-.04,z-.15,z+.15,42,'#5d3826',.02,ax=0) for z in (2.,CZ-.8)]
    sign(b,'藏经阁',0,3.18,CZ-.20,1.7,.42,'#e6c05c','#14302c',border='#b98a38');box(b,-.92,.92,2.95,3.41,CZ-.18,CZ-.05,42,'#4a2a1c')
    tabl(b,1.95,5.1,1.25,.62,.42);lampm(b,2.35,.42,4.95);box(b,1.55,1.85,.42,.45,4.8,5.02,57,'#d9cba4',.004,.2);box(b,1.72,1.98,.45,.475,4.86,5.06,57,'#4f7387',.004,-.1);b.put(M('cu',lambda:cylm(0,0,0,48,[(.001,0),(.42,0),(.47,.035),(.47,.075),(.42,.11),(.001,.12)],False),57),(.55 if not night else 1.0,0,4.97 if not night else 4.52),tint=H('#a8874e'));return b
LX3=(-1.55,0.,1.55);LZ3=5.2
def lamps_():
    b=B();b.put(M('dgf',lambda:(lambda m:(m[0],m[1],m[2]*[1,1,1,.4],m[3]))(plane(-5,5,-4,7.2)),40),tint=(.40,.40,.42));r=R_(4)
    def wall_(f,L0,L1):
        y=-.05
        while y<3.9:
            h=round(r.uniform(.34,.5),2);x=L0-r.uniform(0,.5)
            while x<L1: w=r.uniform(.5,1.05);a,c=max(x,L0),min(x+w,L1);c-a>.1 and f(round(a+.005,2),round(c-.005,2),y,y+h-.01,round(r.uniform(-.02,.03),2),np.array(H('#8d8778'))*r.uniform(.66,1.1));x+=w
            y+=h
    wall_(lambda a,c,y0,y1,d,k:box(b,a,c,y0,y1,7.0-d,7.2,41,k,.025),-4.6,4.6);[wall_(lambda a,c,y0,y1,d,k,s=s:box(b,*sorted((s*(4.4-d),s*4.6)),y0,y1,a,c,41,k,.025),-4,7) for s in (-1,1)]
    box(b,-4.6,4.6,3.9,4.,-4,7.2,42,'#3a271e');[box(b,x-.06,x+.06,3.74,3.9,-4,7.,42,'#4a3226') for x in np.arange(-4.2,4.4,.5)]
    [cyl(b,x,6.4,.2,0,3.8,50,'#7a2a1c') for x in (-3.1,3.1)];[cyl(b,x,6.4,.3,0,.2,41,'#8d8778',.25) for x in (-3.1,3.1)];[box(b,-4.4,4.4,3.42,3.76,z-.15,z+.15,42,'#5d3021',.02,ax=0) for z in (2.,6.4)]
    box(b,-2.6,2.6,.70,.78,LZ3-.12,LZ3+.72,42,'#5a3423',.012);nx=220;X=np.linspace(-2.62,2.62,nx);Y=np.linspace(.785,.03,30);XX,YY=np.meshgrid(X,Y);k=(.785-YY)/.75;V=np.stack([XX,YY,LZ3-.14-.018*k-.028*k*np.sin(XX*17+np.sin(XX*5)*1.5)-.012*k*np.sin(XX*41)],-1);C=np.ones((V.size//3,4));C[:,:3]=H('#8a1f1a');q=((np.abs((XX+2.62)%0.65-.325)/.20+np.abs(YY-.42)/.27)<1)&((np.abs((XX+2.62)%0.65-.325)/.17+np.abs(YY-.42)/.235)>1);C[q.ravel()|(YY.ravel()<.09),:3]=H('#c9983c');b.put(M('cloth',lambda:part(V.reshape(-1,3),gridT(30,nx),C[:,:3]),57));box(b,-2.62,2.62,.782,.79,LZ3-.13,LZ3+.5,57,'#8a1f1a',.003)
    for x,n in zip(LX3,'向风呼'):
        box(b,x-.30,x+.30,.78,.92,LZ3+.36,LZ3+.62,42,'#4a2618',.012);box(b,x-.25,x+.25,.92,2.30,LZ3+.45,LZ3+.52,42,'#6b3320',.015);b.put(M('ptp',lambda:cylm(.25,.25,.07,40),42),(x,2.30,LZ3+.52),0,1.,(-1.5708,0),H('#6b3320'));sign(b,n,x,1.78,LZ3+.445,.36,.78,'#2a1812','#d9c391',vert=True,size=.66)
        b.put(M('bz',lambda:cylm(0,0,0,48,[(.12,0),(.125,.02),(.045,.06),(.035,.16),(.07,.19),(.20,.27),(.225,.32),(.215,.325),(.17,.28),(.001,.25)],False),53),(x,.785,LZ3+.12),tint=H('#c08a45'))
    return b
KTZ=4.3
def inn():
    b=B();X,Hh,Z=4.4,3.3,6.8;shell_(b,X,-4,Z,Hh,'#7d5236','#bfa07a')
    W='#744a30';box(b,-.6,2.6,0,.88,Z-.5,Z-.04,42,'#5d3826',.012);[box(b,-.55+i*1.05,.42+i*1.05,.08,.80,Z-.52,Z-.49,42,W,.012) for i in range(3)];box(b,-.6,2.6,.88,2.62,Z-.07,Z-.03,42,'#33211a')
    for x in (-.6,2.54): box(b,x,x+.06,.88,2.66,Z-.45,Z-.04,42,W,.008)
    for y in (.88,1.44,2.0,2.60): box(b,-.6,2.6,y,y+.05,Z-.46,Z-.04,42,W,.008)
    r=R_(6);jar=lambda i:M(('jar',i),lambda:cylm(0,0,0,32,[(.05,0),(.075+.01*i,.05),(.105+.01*i,.14),(.10,.22),(.06,.27),(.055,.29),(.068,.31),(.001,.31)],False),50)
    for j,y in enumerate((.93,1.49)):
        x=-.44
        while x<2.48: i=int(r.integers(3));k=r.uniform(.95,1.25);b.put(jar(i),(x,y,Z-.25),r.uniform(0,6),k,tint=np.array(H(('#7c4a30','#46504a','#8f6a3c','#3b2f33','#5a6d70')[r.integers(5)]))*r.uniform(.8,1.1));b.put(M('cap',lambda:sph(12,18,sc=(1,.55,1)),57),(x,y+.315*k,Z-.25),0,.078*k,tint=H('#9c2f20'));x+=.27*r.uniform(.95,1.2)
    for i in range(14): x=-.42+i*.215;c=('#c9a05a','#8fae9a','#b06a48')[r.integers(3)];box(b,x-.05,x+.05,2.22,2.44,Z-.40,Z-.385,42,c,.004);cyl(b,x,Z-.392,.004,2.44,2.60,50,'#c9a05a')
    fz=(KTZ-.3,KTZ+.32);box(b,-.5,2.9,0,.80,*fz,42,'#6d4430',.012);[box(b,-.44+i*.83,.31+i*.83,.10,.72,fz[0]-.018,fz[0]+.01,42,'#82543a',.016) for i in range(4)];box(b,-.60,3.0,.80,.865,fz[0]-.09,fz[1]+.09,42,'#8d5c3c',.018)
    [cyl(b,x,6.15,.16,0,Hh,50,'#7a2f20') for x in (-1.1,3.6)];[box(b,-X,X,Hh-.34,Hh-.04,z-.14,z+.14,42,'#5d3826',.02,ax=0) for z in (1.6,6.15)]
    lattice(b,-3.7,-1.7,1.0,2.6,Z-.03,'#4f3022','#8f8ad0',.85);[box(b,-3.86,-1.54,*y,Z-.14,Z,42,'#5d3826') for y in ((2.6,2.76),(.84,1.0))]
    tabl(b,-2.9,4.9,1.2,.8,.60);[(box(b,x-.19,x+.19,.36,.42,z-.19,z+.19,42,'#7d5033',.01),[box(b,x+i*.14-.025,x+i*.14+.025,0,.36,z+j*.14-.025,z+j*.14+.025,42,'#6b432c',.006) for i in (-1,1) for j in (-1,1)]) for x,z in ((-3.8,4.9),(-2.0,4.9),(-2.9,5.7))]
    cup=lambda x,y,z,k=1.:b.put(M('cup',lambda:cylm(0,0,0,30,[(.028,0),(.03,.01),(.055,.035),(.062,.062),(.057,.062),(.05,.038),(.001,.018)],False),50),(x,y,z),0,k,tint=H('#d9d4c2'));cup(-3.1,.6,4.8);cup(-2.6,.6,4.95);b.put(M('pot',lambda:join([sph(20,30,sc=(1,.8,1)),tube([(.85,-.1,0),(1.25,.1,0),(1.5,.55,0)],[.16,.11,.08],(1,1,1),10,16),tube([(-.7,.45,0),(-1.35,.4,0),(-1.3,-.25,0),(-.8,-.4,0)],[.08]*2,(1,1,1),10,24),tube([(0,.72,0),(0,.95,0)],[.14,.10],(1,1,1),10,8)]),50),(-2.86,.68,4.98),.6,.095,tint=H('#4a5c58'));cup(2.55,.865,4.25)
    box(b,2.0,2.34,.865,.89,4.12,4.36,57,'#d9cba4',.004,.12);cyl(b,2.62,4.42,.03,.865,.95,50,'#3b2f33');
    sign(b,'客栈',1.1,2.93,Z-.16,1.9,.42,'#e6c05c','#3d1712',border='#b98a38');box(b,.12,2.08,2.70,3.16,Z-.14,Z-.04,42,'#4a2a1c')
    for x,y,z in ((-1.1,2.0,5.75),(3.3,2.1,4.4)): b.put(M('lan',lambda:cylm(0,0,0,64,[(.085+.175*math.sin(math.pi*u)**.62+.0035*math.cos(u*88),.44*u) for u in np.linspace(0,1,60)]),51),(x,y,z),tint=np.array([1.,.34,.09])*.036);cyl(b,x,z,.11,y-.05,y+.01,50,'#b8863a');cyl(b,x,z,.11,y+.43,y+.49,50,'#b8863a');cyl(b,x,z,.006,y+.48,Hh,50,'#2a1c16');cyl(b,x,z,.018,y-.26,y-.05,57,'#a8301c')
    return b
SC=dict(TJ=lambda:pk('stairs'),PK=lambda:pk('plain'),QJ=lambda:pk('table'),HAI=lambda:pk('sea'),HSH=lambda:red(0),CKD=lambda:red(1),GK=gate,CJG=lambda:lib_(0),CJY=lambda:lib_(1),DG=lamps_,KZ=inn)
# ---------- 光 ----------
def E(sun=(.6,.5,-.45),sc=(3.,2.7,2.2),zen='#4f86ad',mid='#8fb6c9',hor='#d9e2dc',glow='#ffe9bd',fog='#dfe6e2',srad=.02,fogd=.006,ctop=-6.,cden=0.,star=0.,cl=.8,gk=.5,expo=1.,amb=1.,lamps=(),sk=1.):
    k=lambda c:np.array(H(c))*sk;v=np.concatenate([np.array(sun,float),sc,k(zen),k(mid),k(hor),k(glow),k(fog)]);return np.r_[v,[srad,fogd,ctop,cden,star,cl,0,gk,expo,amb]].astype(F),np.array(lamps,F).reshape(-1,7)
FIRE=lambda x,y,z,k,r=.12:(x,y,z,1.0*k,.56*k,.25*k,r)
LITS=dict(
 TJ=E((.80,.50,-.42),(4.3,3.65,2.75),'#3f78b0','#7fb0d2','#c9dbe0','#fff0cf','#d5e0e2',fogd=.0026,ctop=-3.6,cden=1.,expo=.96,sk=.92,gk=.45,cl=1.),
 PK=E((.80,.50,-.40),(4.2,3.65,2.85),'#3a77b0','#78aed3','#c6dbe3','#fff1d4','#d3e0e4',fogd=.0026,ctop=-3.4,cden=1.,expo=.96,sk=.92,gk=.4,cl=1.),
 QJ=E((-.80,.38,-.42),(4.5,3.3,2.1),'#4a76ab','#93aecb','#ecd3b2','#ffd290','#e6d2bd',fogd=.0028,ctop=-3.6,cden=1.,expo=.98,sk=.86,gk=.8,cl=1.),
 QJN=E((-.80,.12,.35),(1.1,.50,.24),'#28365f','#6f6590','#e08a5c','#ff9a50','#a88296',fogd=.006,ctop=-3.2,cden=1.,expo=1.12,sk=.62,gk=1.1,cl=1.,lamps=[FIRE(.5,.75,5.45,3.4,.2)]),
 TJN=E((.5,.6,-.45),(.42,.52,.72),'#0f1c38','#2c4468','#6f8bab','#b9cfe6','#5d7896',fogd=.006,ctop=-3.2,cden=1.,star=1.,expo=1.35,sk=.55,cl=.6),
 SEA=E((-.4,.55,-.5),(.16,.22,.34),'#0a1530','#1c3354','#4b6d8c','#8fb0cc','#3a5672',fogd=.004,star=1.,expo=1.45,sk=.42,cl=.7,lamps=[(0,1.9,9.35,2.2,9.5,6.8,.8)]),
 HSN=E((-.80,.20,.12),(3.0,1.35,.60),'#41508a','#9a80a0','#f2a868','#ffb868','#c4866c',fogd=.0032,expo=1.10,sk=.62,gk=1.1,cl=1.,lamps=[FIRE(-2.55,.55,6.35,7.5,.2)]),
 CKD=E((-.78,.48,-.45),(4.4,3.55,2.5),'#3f78b0','#86b3d0','#e2d6bb','#ffe6b4','#dfcfb2',fogd=.0034,expo=.94,sk=.88,cl=1.,lamps=[(0,1.9,9.0,1.0,4.4,3.0,.8)]),
 DAY=E((-.78,.52,-.42),(4.3,3.75,2.9),'#3a77b0','#78aed3','#cfe0e2','#fff1d4','#d8e2e0',fogd=.0026,expo=.94,sk=.92,cl=1.),
 CJL=E((0,1,0),(0,0,0),'#9fb8b8','#9fb8b8','#b8c4bc','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.15,sk=1.5,lamps=[FIRE(2.35,.62,4.93,.5,.03),(-1.3,1.9,6.75,3.2,3.9,3.5,.35),(0,1.9,6.75,3.2,3.9,3.5,.35),(1.3,1.9,6.75,3.2,3.9,3.5,.35),(-.5,2.9,-.8,5.5,5.2,4.6,.8)]),
 CJN=E((0,1,0),(0,0,0),'#3a4a58','#3a4a58','#4a5560','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.35,sk=.55,lamps=[FIRE(2.35,.62,4.93,.8,.03),FIRE(-.05,2.0,5.9,3.2,.5),(-.4,2.8,-.5,3.2,2.7,2.2,.6)]),
 KZL=E((0,1,0),(0,0,0),'#8a7a70','#8a7a70','#a08a78','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.2,sk=1.0,lamps=[FIRE(-1.1,1.9,5.45,2.6,.2),FIRE(3.05,2.0,4.1,2.6,.2),(.0,2.9,-.4,7.0,5.4,4.0,.7)]),
 DGL=E((0,1,0),(0,0,0),'#4a4440','#4a4440','#584e48','#ffffff','#000000',fogd=0.,cl=0,gk=0,expo=1.3,sk=.55,lamps=[FIRE(x,1.32,LZ3-.02,2.0,.08) for x in LX3]+[(0,2.8,0,1.5,1.5,1.7,.5)]))
_sc={};cur=[None]
def use(k):
    if cur[0]==k: return
    if k not in _sc: t=time.time();_sc[k]=SC[k]();print('搭',k,len(_sc[k].L),'%.0fs'%(time.time()-t),flush=True)
    A=_sc[k].L;m=np.array([l[0] for l in A],np.int32);M_=np.ascontiguousarray(np.array([l[1] for l in A],F).reshape(-1));t=np.ascontiguousarray(np.array([l[2] for l in A],F));lib.set_inst(len(A),ip(m),fp(M_),fp(t));cur[0]=k
def tone(c): # 电影感的压高光，保住颜色
    c=np.maximum(c,0);l=(c@np.array([.3,.59,.11],F))[...,None];c=np.maximum(l+(c-l)*1.10,0);y=1-np.exp(-c*1.18);y=np.clip(y/.96,0,1)**(1/2.2);return np.clip(y+(y*y*(3-2*y)-y)*.20,0,1)
def render(k,lit,cam,W,Hh,T=0.,spp=24,its=5,lampk=None):
    use(k);e,l=LITS[lit];l=l.copy()
    if lampk is not None: l[:len(lampk),3:6]*=np.array(lampk,F)[:,None]
    lib.pt_env(fp(e),len(l),fp(np.ascontiguousarray(l)) if len(l) else fp(e));c=np.array(cam[:5],F);o=np.zeros((Hh,W,3),F);z=np.zeros((Hh,W),F);lib.pt_render(W,Hh,fp(c),ct.c_float(cam[5]*W/1920),ct.c_float(T),spp,its,fp(o),fp(z));return (tone(o)[...,::-1]*255+.5).astype(np.uint8),z
if __name__=='__main__':
    import sys;from world import look_at
    V=dict(TJ=('TJ',look_at(1.8,1.35,-1.0,.5,2.7,10,1120)),PK=('PK',look_at(.1,1.55,-.2,-.1,1.55,7,1300)),QJ=('QJ',look_at(-.7,1.65,-.6,.2,1.6,7,1230)),QJN=('QJ',look_at(-.3,1.5,-.6,.4,2.3,8,1180)),TJN=('TJ',look_at(-.8,1.55,-2.6,.1,3.3,11,1080)),SEA=('HAI',look_at(.5,1.7,-1.2,.1,2.25,9,1200)),HSN=('HSH',look_at(.9,1.15,-1.2,.3,2.4,8,1050)),CKD=('CKD',look_at(.6,1.5,-.2,0,1.6,8,1360)),DAY=('GK',look_at(1.5,1.55,1.0,-.1,2.0,9,1220)),CJL=('CJG',look_at(-.6,1.55,-.5,-.15,1.42,5.6,1330)),CJN=('CJY',look_at(-.3,1.35,-.35,-.2,1.6,5,1360)),KZL=('KZ',look_at(-.9,1.55,-.2,.2,1.35,5,1290)),DGL=('DG',look_at(.3,1.5,.6,0,1.45,5,1290)))
    s=float(sys.argv[1]);sp=int(sys.argv[2]);W=int(1920*s);Hh=int(1080*s)
    for a in sys.argv[3:]: k,c=V[a];use(k);t=time.time();im,z=render(k,a,c,W,Hh,3.,sp);cv2.imwrite(f'r_{a}.jpg',im,[1,93]);print(a,'%.1fs'%(time.time()-t),flush=True)
