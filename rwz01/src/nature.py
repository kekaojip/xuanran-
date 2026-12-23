# -*- coding: utf-8 -*-
"""山石草木云鹤。都在 1920×1080 画面坐标里画，g 是 ink.Ink"""
from ink import *
r=np.random.RandomState(21); SL='#4d5450'; STC=['#b9b7a3','#a6ab9c','#c5bd9f','#9fa7a0','#b3ab93'] # 石头的线色、几种石色
def walk(r,n,s,k): # 平滑随机游走
    m=n//k+3; g=r.normal(0,s,m); t=np.linspace(0,m-1.01,n); i=t.astype(int); f=t-i; f=.45*f+.55*f*f*(3-2*f); return g[i]*(1-f)+g[np.minimum(i+1,m-1)]*f
def peak(g,cx,top,base,w,col,lc,mist,lw=1.6,seed=0,tip=None,sh=True,dens=1.,lean=0,tree=1.,ochre=None,p=.5,sun=-1):
    r=np.random.RandomState(seed); lean=r.uniform(-.45,.45)*w; p=r.uniform(.5,.82); kw=dict(col=col,lc=lc,mist=mist,lw=lw,dens=dens,tree=tree*.5,ochre=ochre,sh=False)
    tp=tip or r.uniform(.07,.17); n=max(60,int((base-top)/3)); t=np.linspace(0,1,n); h=base-top
    pr=tp+(1-tp)*t**p
    def side():
        e=walk(r,n,.05,16)+walk(r,n,.028,5); st=np.zeros(n); y=.06
        while y<.9: # 台阶状的岩棚
            a=r.uniform(.03,.10); st+=a*np.clip((t-y)/.012,0,1)-a*np.clip((t-y)/r.uniform(.1,.2),0,1); y+=r.uniform(.07,.18)
        return pr*(1+e)+st
    xc=cx+lean*(1-t)+walk(r,n,w*.022,20); L=xc-w*side(); R=xc+w*side(); Y=top+t*h
    cap=[]; k=9 # 圆顶
    for i in range(1,k): a=math.pi*(1-i/k); cap.append([(L[0]+R[0])/2+(R[0]-L[0])/2*math.cos(a),top-(R[0]-L[0])*.2*math.sin(a)+r.normal(0,1.2)])
    P=np.vstack([np.stack([L,Y],1)[::-1],cap,np.stack([R,Y],1)])
    oc=ochre or mix(col,mist,.35)
    g.fill(P,g.lg([(0,col),(.3,mix(col,oc,.55)),(.62,mix(oc,mist,.5)),(1,mist,0)],0,top,0,base))
    X=lambda s,i: (L[i]+R[i])/2+(R[i]-L[i])/2*s
    g.clip(P)
    # 受光面 / 背光面
    S=[]; s=-1.
    while s<.95: s+=r.uniform(.16,.42); S.append(s)
    cre=[]
    for s0 in S:
        i0=int(n*max(0,r.uniform(-.06,.22)+abs(s0)*.12)); sv=s0*np.ones(n)+walk(r,n,.05,11)+walk(r,n,.024,4); cre.append((i0,sv))
    for k,(i0,sv) in enumerate(cre):
        nx=cre[k+1][1] if k+1<len(cre) else np.ones(n)*1.3
        ii=np.arange(i0,n); A=np.stack([X(sv[ii],ii),Y[ii]],1); wd=np.clip((nx[ii]-sv[ii])*.6,.03,.3)*np.clip((ii-i0)/18,0,1); B=np.stack([X(sv[ii]+wd,ii),Y[ii]],1)
        g.fill(np.vstack([A,B[::-1]]),g.lg([(0,lc,.34),(.5,lc,.14),(.85,lc,0)],0,top,0,base))          # 折里的暗
        B2=np.stack([X(sv[ii]-wd*.8,ii),Y[ii]],1); g.fill(np.vstack([A,B2[::-1]]),g.lg([(0,'#fff6da',.36),(.5,'#fff6da',.14),(.8,'#fff6da',0)],0,top,0,base))
    g.fill(np.vstack([np.stack([R-(R-L)*.34,Y],1),np.stack([R+9,Y],1)[::-1]]),g.lg([(0,lc,.26),(.6,lc,.08),(.9,lc,0)],0,top,0,base),1,6)
    # 折线（山筋）
    for i0,sv in cre:
        i=i0
        while i<n*.86:
            j=min(n-1,i+int(r.uniform(14,40))); a=(1-i/n)**.9; ii=np.arange(i,j)
            if len(ii)>4: g.ln(np.stack([X(sv[ii],ii),Y[ii]],1),lw*r.uniform(.7,1.15),lc,.85*a,.2,.4)
            i=j+int(r.uniform(-2,7))
    # 皴：披麻 + 短斧劈
    N=int(dens*(R[-1]-L[-1])*h/170)
    for _ in range(N):
        k=r.randint(len(cre)); i0,sv=cre[k]; i=int(i0+(n*.84-i0)*r.rand()**1.35)
        if i>=n-4: continue
        j=min(n-1,i+int(r.uniform(4,15))); ii=np.arange(i,j+1)
        if len(ii)<3: continue
        ds=abs(r.normal(0,.12))+.015; a=(1-i/n)**1.1; bend=np.linspace(0,1,len(ii))**1.4*r.uniform(.0,.07)
        g.ln(np.stack([X(sv[ii]+ds+bend,ii),Y[ii]],1),lw*r.uniform(.3,.62),lc,a*r.uniform(.3,.75),.15,.6,.1)
    # 横向裂
    for _ in range(int(N*.16)):
        i=int(n*r.rand()**1.2*.8); s0=r.uniform(-.9,.9); q=np.linspace(0,1,6); g.ln(np.stack([X(s0,i)+q*r.uniform(5,20)*lw,Y[i]+q*r.uniform(-1,6)+r.normal(0,.5,6)],1),lw*.5,lc,(1-i/n)*.6)
    g.end()
    # 外轮廓：断续
    for Q in (np.stack([L,Y],1),np.stack([R,Y],1)):
        i=0
        while i<n*.82:
            j=min(n-1,i+int(r.uniform(18,50))); g.ln(Q[i:j],lw*r.uniform(1,1.5),lc,(1-i/n)**.8,.08,.25); i=j-int(r.uniform(-3,3))
    g.ln(np.vstack([[[L[0],Y[0]]],cap,[[R[0],Y[0]]]]),lw*1.2,lc,.95,.1,.1)
    # 点苔、小松
    if tree:
        for _ in range(int(tree*22)):
            i=int(n*r.rand()**1.6*.55); e=r.rand(); s0=-1 if e<.35 else 1 if e<.6 else r.uniform(-.8,.8); tuft(g,X(s0,i),Y[i],r.uniform(3,7.5)*lw,lc,col,r,(1-i/n)**.7)
        for _ in range(int(tree*4)): 
            u=r.uniform(-.75,.75); minipine(g,(L[0]+R[0])/2+(R[0]-L[0])/2*u,top-(R[0]-L[0])*.2*math.sqrt(1-u*u)+2,r.uniform(13,25)*lw,lc,r)
def mass(g,cx,top,base,w,col,lc,mist,lw,**k):
    s=k.pop('seed',0); r=np.random.RandomState(s+77); h=base-top; sd=r.choice([-1,1])
    peak(g,cx+sd*w*.62,top+h*r.uniform(.16,.26),base,w*.5,col,lc,mist,lw,seed=s+1,**k); peak(g,cx,top,base,w*.8,col,lc,mist,lw,seed=s,**k); peak(g,cx-sd*w*.58,top+h*r.uniform(.3,.42),base,w*.46,col,lc,mist,lw,seed=s+2,**k)
    if r.rand()<.6: peak(g,cx+sd*w*.35,top+h*r.uniform(.42,.55),base+10,w*.4,col,lc,mist,lw,seed=s+3,**k)
def tuft(g,x,y,s,lc,col,r,a=1):
    for _ in range(int(5+s*.9)): q=r.normal(0,1,2)*[s*.8,s*.36]; e=r.uniform(.22,.42)*s; th=np.linspace(0,6.28,9)[:-1]; g.fill(np.stack([x+q[0]+e*1.35*np.cos(th),y+q[1]-s*.15+e*.8*np.sin(th)],1),mix(lc,col,r.uniform(0,.55)),a*.85)
def minipine(g,x,y,h,lc,r,a=1):
    ln=r.uniform(-.25,.25)*h; g.ln([[x,y+2],[x+ln*.2,y-h*.4],[x+ln*.45,y-h*.75],[x+ln,y-h]],h*.07,lc,a,0,.5)
    for k in range(5):
        q=.36+k*.15; yy=y-h*q; xx=x+ln*q**2; sg=(-1)**k; wd=h*(.48-.07*k)
        for m in range(9): u=m/8-.5; g.ln([[xx+sg*wd*.28+u*wd,yy+abs(u)*h*.06],[xx+sg*wd*.28+u*wd*1.25,yy-h*.07*(1-abs(u))-1.2]],max(.8,h*.035),lc,a*.9,.1,.3)
        th=np.linspace(0,math.pi,9); g.fill(np.vstack([np.stack([xx+sg*wd*.28+wd*.58*np.cos(th),yy-h*.085*np.sin(th)],1)]),lc,a*.55)
def fall(g,x,y0,y1,w,r): # 飞瀑
    n=30; t=np.linspace(0,1,n); off=walk(r,n,w*.16,7)
    g.fill(np.vstack([np.stack([x-w*(.32+.3*t)+off,y0+(y1-y0)*t],1),np.stack([x+w*(.32+.3*t)+off,y0+(y1-y0)*t],1)[::-1]]),g.lg([(0,'#fdfdf6',.97),(.7,'#fbfaf0',.85),(1,'#f7f5ea',0)],0,y0,0,y1))
    for _ in range(26): s=r.uniform(-1,1); a=r.uniform(0,.6); b=min(1,a+r.uniform(.12,.4)); q=np.linspace(a,b,10); g.ln(np.stack([x+s*w*(.3+.3*q)+np.interp(q,t,off),y0+(y1-y0)*q],1),r.uniform(.6,1.2),'#6f9a9c',.55*(1-a),.3,.5,.1)
def cloud(g,x,y,w,n,lc='#7fa6a4',s=1.,fl=1,op=.95): # 勾线的云：一团团云头，底下化开
    xs=np.linspace(-.5,.5,n+1)*w; top=[]; hs=[]
    for i in range(n):
        a,b=xs[i],xs[i+1]; R=(b-a)/2*r.uniform(1.05,1.35); e=1-abs((a+b)/w)**1.5; yb=-e*w*.10; h=R*r.uniform(.75,1.1); th=np.linspace(math.pi,0,16); P=np.stack([x+(a+b)/2+R*np.cos(th),y+yb-h*np.sin(th)],1); top.append(P); hs.append((x+(a+b)/2,y+yb,R,h))
    O=np.vstack(top+[[[x+w*.62,y+w*.03],[x+w*.3,y+w*.085],[x-w*.3,y+w*.085],[x-w*.62,y+w*.03]]]); g.fill(O,g.lg([(0,'#fffdf2',op),(.55,'#faf6e6',op*.8),(1,'#f6f1dc',0)],0,y-w*.2,0,y+w*.085))
    for P,(cx,cy,R,h) in zip(top,hs):
        g.ln(P[1:-1],1.5*s,lc,.85,.15,.3); a=r.uniform(-.2,.5)
        sp=np.array([[cx+fl*R*.62*(1-t*.8)*math.cos(2.6-t*7.2),cy-h*.32-h*.52*(1-t*.8)*math.sin(2.6-t*7.2)] for t in np.linspace(0,.95,26)]); g.ln(sp,1.1*s,lc,.75,.2,.3)
        g.ln(P[2:10]*[1,1]+[R*.14,h*.16],.8*s,lc,.5,.3,.5)
    for k in range(3): q=r.uniform(-.5,.2)*w; L=w*r.uniform(.25,.5); yy=y+w*(.012+.018*k); g.ln(cr([[x+q,yy],[x+q+L*.4,yy-w*.008],[x+q+L,yy+w*.006]],4),1.1*s,lc,.6,.3,.5)
def crane(g,x,y,s,fl=1,up=.9):
    T=lambda a,b:(x+fl*a*s,y+b*s); lc='#3b4a4e'
    g.shp(cr('-.35,.02! -.05,-.1 .2,-.07 .34,0 .1,.08 -.15,.08',1.5,True,T),'#fffdf4',1.2,lc); g.ln(cr('.3,-.02 .55,-.08 .72,-.04 .86,-.08',2,T=T),2.2,lc,1,.1,.1); g.ln(cr('.3,-.04 .5,-.09 .62,-.07',2,T=T),1.6,'#fffdf4',1); g.ln(cr('.86,-.08 .93,-.07 1.06,-.04',2,T=T),1.1,lc); e=T(.87,-.12); g.fill(np.array([[e[0]+1.4*math.cos(t),e[1]+1*math.sin(t)] for t in np.linspace(0,6.28,8)]),'#c8412f')
    g.ln(cr('-.3,.02 -.6,.06 -.85,.04',2,T=T),1.1,lc,.9,0,.3)
    for a in (f'.12,-.05! -.02,{-.5*up} -.3,{-.95*up}! -.42,{-.7*up} -.4,{-.4*up} -.2,-.04!',f'.2,-.05! .3,{-.42*up} .22,{-.82*up}! .05,{-.6*up} .02,{-.3*up} .02,-.05!'): g.shp(cr(a,1.5,True,T),'#fffdf4',1.2,lc)
    for a in (f'-.3,{-.95*up} -.44,{-.7*up} -.42,{-.42*up}',f'.22,{-.82*up} .05,{-.62*up} .0,{-.36*up}'): g.ln(cr(a,1.5,T=T),s*.085,'#35403f',.95,.2,.3)
    for k in range(4): g.ln(cr(f'{.06-.06*k},{-.12} {-.1-.05*k},{-.4*up} {-.28-.03*k},{-.72*up+.08*k}',2,T=T),.8,'#8fa3a4',.8)
def grass(g,x,y,s,n=7,c=('#4f7a5c','#8aa566','#c2bd78')):
    for _ in range(n):
        a=r.normal(0,.42); h=s*r.uniform(.55,1.15); x0=x+r.normal(0,s*.22); cc=c[r.randint(len(c))]; g.ln(cr([[x0,y],[x0+h*.35*a,y-h*.55],[x0+h*a,y-h*(1-.35*abs(a))]],2),max(1,s*.085),cc,.95,.05,.75,0)
def rock(g,x,y,w,h,c='#a9ab98',seed=None):
    q=np.random.RandomState(seed if seed is not None else r.randint(9999)); n=11; a=np.linspace(math.pi,2*math.pi,n); R=[[x+w*math.cos(t)*q.uniform(.85,1.1),y+h*math.sin(t)*q.uniform(.8,1.15),int(i%3==0)] for i,t in enumerate(a)]+[[x+w*.6,y+h*.12],[x-w*.5,y+h*.13]]
    P=cr(R,2,True); 
    def inn():
        g.fill(np.array([[x+w*.1,y-h*1.3],[x+w*1.3,y-h],[x+w*1.3,y+h*.3],[x-w*.1,y+h*.3],[x+w*.25,y-h*.5]]),'#4c5a5a',.34); g.fill(np.array([[x-w*1.2,y-h*.5],[x-w*.2,y-h*1.3],[x+w*.15,y-h*1.1],[x-w*.1,y-h*.7],[x-w*.6,y-h*.4]]),'#fff0c8',.4)
        for _ in range(int(6+w*.35)): a=q.uniform(-.9,.9); b=q.uniform(-.95,-.1); L=h*q.uniform(.15,.5); g.ln(cr([[x+w*a,y+h*b],[x+w*a+L*.12,y+h*b+L*.5],[x+w*a+L*.4,y+h*b+L]],2),q.uniform(.6,1.1),SL,q.uniform(.35,.8))
        for _ in range(int(w*.2)): g.fill(np.array([[x+w*q.uniform(-.8,.8)+3*math.cos(t),y-h*q.uniform(.5,.95)+2.2*math.sin(t)] for t in np.linspace(0,6.28,8)]),'#6f9460',.4)
        for _ in range(int(w*1.6)): a=q.uniform(-.95,.95); b=q.uniform(0,.34)**1.3; g.fill(np.array([[x+w*a+2.4*math.cos(t),y-h*(math.sqrt(1-a*a)*1.02-b)+1.5*math.sin(t)] for t in np.linspace(0,6.28,7)]),['#5f8f55','#86a862','#a9b66e','#4a7550'][q.randint(4)],.85)
    g.shp(P,g.lg([(0,mix(c,'#fff3d0',.3)),(1,mix(c,'#4d5a58',.35))],0,y-h,0,y+h*.1),1.7,SL,inn); grass(g,x-w*.8,y+3,10+h*.12,6); grass(g,x+w*.75,y+3,10+h*.1,5)
def slab(g,Q,c,lw=1.3,lc=SL,mossy=.4):
    """一块石板：四角略圆、边有缺口、里面有纹"""
    Q=np.asarray(Q,float); m=Q.mean(0); E=[]
    for i in range(4):
        a,b=Q[i],Q[(i+1)%4]; E+= [a+(b-a)*t for t in (.09,.36,.64,.91)]
    sz=math.sqrt(abs((Q[2]-Q[0])[0]*(Q[3]-Q[1])[1]-(Q[2]-Q[0])[1]*(Q[3]-Q[1])[0])/2+1); E=np.array(E)+r.normal(0,sz*.012+.25,(16,2)); P=cr([list(e) for e in E],3,True)
    y0,y1=P[:,1].min(),P[:,1].max()
    g.fill(P+[0,max(1.6,sz*.05)],'#3f4a48',.8)
    def inn():
        g.fill(np.vstack([P[:len(P)//2],P[:len(P)//2][::-1]*.94+m*.06]),'#fff6d8',.5)
        for _ in range(r.randint(1,4)):
            a=Q[0]+(Q[1]-Q[0])*r.rand()+(Q[3]-Q[0])*r.rand(); d=np.array([r.normal(0,1)*sz*.25,r.normal(0,1)*sz*.06]); g.ln(cr([a,a+d*.5+r.normal(0,1.2,2),a+d],2),r.uniform(.6,1.1),lc,r.uniform(.3,.65))
        for _ in range(int(sz*.12)): a=Q[0]+(Q[1]-Q[0])*r.rand()+(Q[3]-Q[0])*r.rand(); g.fill(np.array([[a[0]+1.1*math.cos(t),a[1]+.7*math.sin(t)] for t in np.linspace(0,6.28,6)]),lc,.45)
        if r.rand()<mossy: e=Q[r.randint(4)]; g.fill(np.array([[e[0]+sz*.34*math.cos(t),e[1]+sz*.14*math.sin(t)] for t in np.linspace(0,6.28,14)]),'#86a06a',.5,4)
    g.shp(P,g.lg([(0,mix(c,'#fff3d0',.28)),(1,c)],0,y0,0,y1),lw,lc,inn,.95)
# ---------- 树 ----------
def limb(g,C,w0,w1,c,lc,kind='pine',lw=2):
    C=np.asarray(C); n=len(C); d=np.gradient(C,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; nn=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,n); w=(w0+(w1-w0)*t**.8)*(1+.07*np.sin(t*23+w0)+.05*np.sin(t*51)); A=C+nn*(w/2)[:,None];B=C-nn*(w/2)[:,None]; P=np.vstack([A,B[::-1]]); L=w0*n
    # 亮在左上
    side=A if (A.mean(0)-B.mean(0))@np.array([-.8,-.6])>0 else B; oth=B if side is A else A; Z=lambda s:side+(oth-side)*s
    def inn():
        g.fill(np.vstack([Z(.55),oth[::-1]]),'#2a1c24',.32); g.fill(np.vstack([side,Z(.22)[::-1]]),'#ffe3ac',.45)
        LEN=np.linalg.norm(np.diff(C,axis=0),axis=1).sum()
        if kind=='pine': # 鳞片
            for _ in range(int(LEN*w0/150)):
                i=r.randint(1,n-2); s=r.rand(); p=Z(s)[i]; q=(3+w[i]*.10)*r.uniform(.7,1.2); u=d[i];v=nn[i]; a=r.uniform(0,.8); g.ln(np.array([p+u*q*1.3*math.cos(th)+v*q*math.sin(th) for th in np.linspace(a,a+r.uniform(3,5),10)]),r.uniform(.7,1.3),lc,r.uniform(.4,.85),.2,.3)
        else:
            for _ in range(int(LEN*w0/170)): i=r.randint(0,n-6); m=min(n-i,r.randint(5,22)); s=r.rand(); g.ln(Z(s)[i:i+m]+smoothnoise(r,m,.8),r.uniform(.6,1.2),lc,r.uniform(.35,.8),.3,.5)
    g.shp(P,c,0,lc,inn); g.ln(side,lw,lc,.95,.02,.1,.4); g.ln(oth,lw*1.35,lc,.95,.02,.1,.4)
def fan(g,x,y,s,a0,c,op=1,n=13):
    for k in range(n): a=a0+(k/(n-1)-.5)*2.5+r.normal(0,.05); L=s*(1-.22*abs(k/(n-1)-.5)*2)*r.uniform(.85,1.08); b=np.array([math.cos(a),math.sin(a)]); m=np.array([x,y])+b*L*.5+[0,-L*.03]; g.ln(np.array([[x,y],m,[x+b[0]*L,y+b[1]*L]]),1.25,c,op,.02,.75,0)
def pad(g,x,y,w,h,dk='#1f4a47',md='#33705f',lt='#7fa565',s=23): # 一簇松针
    a=np.linspace(0,6.283,60); e=1+.12*np.sin(a*7+x)+.08*np.sin(a*13); g.fill(np.stack([x+w*.82*e*np.cos(a),y+h*.12+h*.5*e*np.sin(a)],1),mix(dk,'#11302f',.35),.9,1.6)
    N=int(w*h/17); L=[]
    for _ in range(N*2):
        u=r.uniform(-1,1); v=r.uniform(-1,1)
        if u*u+v*v<1 and v<.75-.5*abs(u)*0: L.append((v+r.normal(0,.12),u,v))
    L.sort(reverse=True)
    for _,u,v in L:
        t=np.clip(.42-v*.52-u*.14+r.normal(0,.10),0,1); c=mix(dk,md,t*2) if t<.5 else mix(md,lt,t*2-1)
        if t>.86: c=mix(lt,'#d6d08a',r.rand()*.8)
        fan(g,x+u*w,y+v*h,s*r.uniform(.72,1.1),-math.pi/2+u*.6+r.normal(0,.14),c,1,9)
def mleaf(g,x,y,s,a,c,lc,lw=.8): # 枫叶
    R=[(0,1.0),(.32,.42),(.62,.86),(.95,.36),(1.28,.62),(1.75,.26),(2.3,.34),(3.14,.2)]; A=[(t,q) for t,q in R]+[(-t,q) for t,q in R[-2:0:-1]]; P=np.array([[x+s*q*math.cos(a+t),y+s*q*math.sin(a+t)*.86] for t,q in A]); g.fill(P,c); g.ln(np.vstack([P,P[:1]]),lw,lc,.85,0,0,0); g.ln(np.array([[x-s*.55*math.cos(a),y-s*.5*math.sin(a)],[x+s*.75*math.cos(a),y+s*.66*math.sin(a)]]),lw*.8,lc,.7,0,.3,0)
YL=['#e9b84a','#f2cf68','#d99a3a','#f7e08f','#c97f34','#e3a640']
def clump(g,x,y,w,h,n,s=10): 
    a=np.linspace(0,6.283,50); e=1+.16*np.sin(a*5+x)+.12*np.sin(a*11); g.fill(np.stack([x+w*.6*e*np.cos(a),y+h*.1+h*.55*e*np.sin(a)],1),'#a8662c',.5,3)
    L=[]
    for _ in range(int(n*1.8)):
        u,v=r.normal(0,.46,2); 
        if u*u+v*v<1.2: L.append((v,u))
    L.sort(key=lambda q:r.normal(0,.35)-q[0]*.6)
    for k,(v,u) in enumerate(L): t=k/len(L); sh=np.clip(.5+v*.5+u*.2-t*.45,0,1); c=mix(YL[r.randint(6)],'#8f5226',sh*.75); c=mix(c,'#fff0b0',max(0,.35*t-.25*v-.1)); mleaf(g,x+u*w,y+v*h,s*r.uniform(.75,1.25),math.pi/2+r.normal(0,.8),c,'#7a4420')
