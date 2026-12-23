# -*- coding: utf-8 -*-
"""会动的圆头小人。脸型、身形、衣服跟 people.py 一样，换的是底下的动法：
头是真球(五官按经度滑)，身子能弯能压扁，动作全过弹簧，须子、背壳、腰带、衣摆按惯性自己甩。
用法：A=Actor('lai',KEYS,run=...)；A.at(秒)→(状态)；draw(状态)→RGBA"""
import math,re,subprocess,cv2,numpy as np
import people,figs
from ink import Ink,mix
from rig import legs,arm,hand,pd,tails,U1,U2
F=np.float32;INK=people.INK;WH=people.WHITE;wk=people.wk;MPU=figs.MPU
figs.CH=570;figs.FY=554   # 画布加高，跳起来须子不被裁
# ---------- 弹簧：f 快慢(次/秒)，z 软硬(越小越弹)，r 负数先往回收 ----------
TUNE=dict(psi=(3.4,.62,-.35),pitch=(3.2,.6,-.35),tilt=(2.6,.45,-.5),lean=(2.5,.50,-.55),bend=(2.2,.42,-.5),sq=(3.6,.30,-.2),hy=(3.0,.48,-.45),hx=(2.6,.5,-.4),kn=(2.7,.62,-.25),
 aR=(2.7,.50,-.55),aL=(2.45,.50,-.55),eR=(2.2,.42,-.2),eL=(2.0,.42,-.2),eo=(9.,.85,0.),es=(5.,.4,0.),lx=(8.,.9,0.),ly=(8.,.9,0.),mo=(6.5,.6,0.),mw=(5.5,.6,0.),sm=(5.5,.7,0.),br=(5.,.45,0.),ba=(5.,.6,0.),cw=(3.,.5,-.2))
REST=dict(psi=17.5,pitch=0.,tilt=0.,lean=0.,bend=0.,sq=1.,hy=0.,hx=0.,kn=0.,aR=.10,aL=-.05,eR=-.30,eL=-.30,eo=1.,es=1.,lx=0.,ly=0.,mo=0.,mw=1.,sm=.8,br=0.,ba=0.,cw=0.)
LAG=dict(lx=-.09,ly=-.09,psi=0.,pitch=0.,tilt=.04,bend=.03,lean=.07,hy=.05,aR=.06,aL=.10,eR=.11,eL=.15)  # 眼睛先动，头跟上，身子和胳膊最后
def head_xf(s): # 头里的点 → 小人坐标
    l,t=s['lean'],s['tilt'];R=lambda a:np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
    def f(p):
        q=R(t)@np.array([p[0]*s.get('hsx',1),p[1]*s.get('hsy',1)])+[0,-135.];return R(l)@(q-[0,-57.])+[s['hx'],-57.+s['hy']]
    def g(q):p=R(-l)@(np.array(q)-[s['hx'],-57.+s['hy']])+[0,-57.];p=R(-t)@(p-[0,-135.]);return np.array([p[0]/s.get('hsx',1),p[1]/s.get('hsy',1)])
    return f,g
def warp_pt(p,s): # 压扁拉长 + 脊背弯：脚不动，越往上越弯
    v=max(0.,-p[1]);k=s['sq'];return np.array([p[0]*k**-.6+s['bend']*(v/185)**2,p[1]*k])
def ant_rest(i,n,psi,droop): # 两根须子的本来形状，按头的朝向转
    d=math.sin(math.radians(psi))/.30;x0=(-13 if i==0 else 13)+3*d;u=np.linspace(0,1,n);L=70 if i==0 else 58;sgn=-1 if i==0 else (1-.95*max(0,min(1,(d+.2)))*1.25)
    if i==0 and d<0:sgn=-1+.95*min(1,-d)*1.25
    a=np.pi/2+(-sgn)*(.15+1.55*u**1.3+droop*u);dx=np.cumsum(np.cos(a))*L*1.25/n;dy=np.cumsum(np.sin(a))*L*1.25/n;return np.stack([x0+dx-dx[0],-46-dy+dy[0]],1)
class Actor:
    def __init__(s,who,keys,T,pos,gait=None,fps=25,sub=8):
        """keys=[(秒,{参数:目标})]；pos(t)→(横向米, 离地米)；gait(t)→(走过米数, 0站~1跑)"""
        s.who=who;s.fps=fps;dt=1/(fps*sub);N=int(T*fps*sub)+1;P=list(REST);cur=dict(REST);Y={};
        for p in P:
            ev=sorted((max(0,t+LAG.get(p,0) if t>0 else 0),v[p]) for t,v in keys if p in v);f,z,r=TUNE[p];k1=z/(math.pi*f);k2=1/(2*math.pi*f)**2;k3=r*z/(2*math.pi*f);x=ev[0][1] if ev and ev[0][0]==0 else REST[p];y,yd=x,0.;xp=x;xs=x;o=np.zeros(N);j=0;tg=x
            for i in range(N):
                t=i*dt
                while j<len(ev) and ev[j][0]<=t+1e-9:tg=ev[j][1];j+=1
                xs+=(tg-xs)*min(1,dt*45);xd=(xs-xp)/dt;xp=xs;k2s=max(k2,1.1*(dt*dt/4+dt*k1/2));y+=dt*yd;yd+=dt*(xs+k3*xd-y-k1*yd)/k2s;o[i]=y
            Y[p]=o
        s.S=[];ch=None;vel=None;bt=None;bv=None;sh=shv=hem=hemv=0.;px=None;pv=0.
        for i in range(N):
            t=i*dt;c={p:float(Y[p][i]) for p in P};X,up=pos(t);d,rn=gait(t) if gait else (0.,0.)
            br=math.sin(t*2.3);c['sq']+=.010*br*(1-rn);c['tilt']+=.018*math.sin(t*1.3+.6)*(1-rn);c['aR']+=.03*math.sin(t*2.3-.7)*(1-rn);c['aL']+=.03*math.sin(t*2.3-1.)*(1-rn)
            fA,fB=(-13.,0.),(13.,0.);kn=max(0.,min(1.1,c['kn']));fA=(-13-31*kn,-1.*kn);fB=(13+9*kn,0.);c['hy']+=26*kn;c['ank']=0.
            if rn>0:
                ST=.60;cf=.36;Af=cf*ST/MPU;ph=math.pi*d/ST
                def foot(q):
                    u=(d/(2*ST)+q*.5)%1
                    if u<cf:return Af*(1-2*u/cf),0.
                    h=(u-cf)/(1-cf);e=h*h*(3-2*h);return -Af+2*Af*e+9*math.sin(math.pi*h),-(30*math.sin(math.pi*min(1,h*1.15))**1.2 if h<.87 else 30*math.sin(math.pi*min(1,.87*1.15+(h-.87)*.0))**1.2*(1-h)/.13)
                a,b=foot(0),foot(1);mixf=lambda p,q:(p[0]+(q[0]-p[0])*rn,p[1]+(q[1]-p[1])*rn);fA=mixf(fA,a);fB=mixf(fB,b);sw=math.cos(ph);bo=math.cos(2*(ph-.55))
                c['hy']+=rn*(1.5+4.5*bo);c['sq']+=rn*(-.045*bo);c['tilt']+=rn*.05*math.cos(2*(ph-1.2));c['aR']+=rn*(-.25+.95*sw);c['eR']+=rn*(-1.35-.25*sw);c['aL']+=rn*(-.25-.95*sw);c['eL']+=rn*(-1.35+.25*sw);c['lean']+=rn*(.20+.03*bo)
            if up>.02:q=min(1,up/.12);fA=(fA[0]*(1-.3*q),fA[1]-15*q);fB=(fB[0]*(1-.45*q),fB[1]-7*q)
            c.update(fA=fA,fB=fB,X=X,up=up,hsx=1.,hsy=1.);w=np.array([X/MPU,-up/MPU]);f,g=head_xf(c);W=lambda p:warp_pt(p,c)+w
            rst=[np.array([W(f(p)) for p in ant_rest(j,8,c['psi'],c['cw'])]) for j in (0,1)]
            hp=W(np.array([-18.+c['hx'],-66+c['hy']]))
            if ch is None:ch=[np.array([r[4],r[7]]) for r in rst];vel=[r_*0 for r_ in ch];lastt=[r_.copy() for r_ in ch];bt=[np.array([hp+[-1.5*m,9.*m] for m in range(6)]) for _ in (0,1)];bv=[b_*0 for b_ in bt];px=w.copy();pw=w.copy()
            for j in (0,1): # 须子：中段和梢各一个弹簧，梢更慢，连成一条顺弧
                for m,(fr,zz) in enumerate(((5.6,.26),(2.9,.20))):
                    tg_=rst[j][4 if m==0 else 7];q_=ch[j][m];k=(2*math.pi*fr)**2;vel[j][m]+=dt*(k*(tg_-q_)-2*zz*math.sqrt(k)*(vel[j][m]-.35*(tg_-lastt[j][m])/dt));q_+=dt*vel[j][m];e=q_-tg_;L_=np.linalg.norm(e);mx=(17,46)[m]
                    if L_>mx:q_[:]=tg_+e*mx/L_
                    lastt[j][m]=tg_.copy()
            wv=(w-pw)/dt;pw=w.copy()
            for j in (0,1): # 腰带：一串绳子
                b_,v_=bt[j],bv[j];pr=b_.copy();v_*=1-2.6*dt;v_+=dt*np.array([-26.*math.sin(t*2.1+j)-30,900.])
                b_+=dt*v_;b_[0]=hp+[j*3.,0]
                for _ in range(4):
                    for m in range(1,6):
                        e=b_[m]-b_[m-1];l=np.linalg.norm(e)+1e-6;e*=(l-8.6)/l;b_[m]-=e*(1 if m==1 else .5)
                        if m>1:b_[m-1]+=e*.5
                    b_[0]=hp+[j*3.,0]
                np.minimum(b_[:,1],-2.,out=b_[:,1]);v_[:]=(b_-pr)/dt
            vx,vy=wv[0]/185,wv[1]/185;tb=-.10*vx-.0;ts=.13*vy+.03*vx+.35*(c['sq']-1)*-1
            shv+=dt*((2*math.pi*2.6)**2*(ts-sh)-2*.22*2*math.pi*2.6*shv);sh+=dt*shv;hemv+=dt*((2*math.pi*2.3)**2*(-vx*5.5-hem)-2*.25*2*math.pi*2.3*hemv);hem+=dt*hemv
            if i%sub==0:
                iw=lambda p:unwarp(p-w,c);c['ant']=[np.array([g(iw(p)) for p in _arc(rst[j],ch[j][0]-rst[j][4],ch[j][1]-rst[j][7])]) for j in (0,1)];R_=lambda p:_unhip(iw(p),c);c['tail']=[[tuple(p) for p in _smooth(_sm3(np.array([R_(p) for p in b_])),14)] for b_ in bt];c['shell']=sh;c['hem']=hem+1.4;c['t']=t;s.S.append(c)
        for i,c in enumerate(s.S): # 手甩得快：拖一笔
            for a,e,k in(('aR','eR','smR'),('aL','eL','smL')):
                q=s.S[max(0,i-1)];dv=(c[a]-q[a]);c[k]=[(q[a]+dv*m/3-(q[e])*.5,q[e],1.) for m in range(4)] if abs(dv)>.55 else None
    def at(s,t):return s.S[min(len(s.S)-1,max(0,int(round(t*s.fps))))]
def _sm3(q):
    for _ in range(2):q[1:-1]=.5*q[1:-1]+.25*(q[:-2]+q[2:])
    return q
def _arc(r,dm,dt_): # 位移按 a*u+b*u*u 过中段和梢，再把每节长度拉回原长
    u=np.linspace(0,1,8)[:,None];um=4/7;b=(dt_-dm/um)/(1-um);a=dt_-b;q=r+a*u+b*u*u;o=[r[0]]
    for i in range(1,8):e=q[i]-q[i-1];o.append(o[-1]+e/(np.linalg.norm(e)+1e-6)*np.linalg.norm(r[i]-r[i-1]))
    return np.array(o)
def unwarp(p,s):k=s['sq'];y=p[1]/k;v=max(0.,-y);return np.array([(p[0]-s['bend']*(v/185)**2)*k**.6,y])
def _unhip(q,s):l=-s['lean'];p=np.array(q)-[s['hx'],-57.+s['hy']];return np.array([math.cos(l)*p[0]-math.sin(l)*p[1],math.sin(l)*p[0]+math.cos(l)*p[1]])+[0,-57.]
# ---------- 普通小人的头发：正侧脸原样，转头时左右两个样子之间连着变 ----------
def _hair():
    from ink import cr
    B=lambda p,q,r,z,n:[tuple((1-t)**3*np.array(p)+3*t*(1-t)**2*np.array(q)+3*t*t*(1-t)*np.array(r)+t**3*np.array(z)) for t in np.linspace(0,1,n)]
    Qd=lambda p,q,r,n:[tuple((1-t)**2*np.array(p)+2*t*(1-t)*np.array(q)+t*t*np.array(r)) for t in np.linspace(0,1,n)]
    def rs(P,n):P=np.array(P);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return np.stack([np.interp(u,L,P[:,i]) for i in (0,1)],1)
    out=rs(B((-40,8),(-53,-44),(9,-60),(36,-22),40),40);inn=rs(Qd((36,-22),(18,-21),(13,-32),12)+Qd((13,-32),(-6,-17),(-27,-20),14)+[(-34,6)],40);return out,inn
_HR=_hair()
def bun(P,O,c,ink,k,front):
    w=(1+k)/2;mir=lambda A:(A*[-1,1])[::-1];hl='#8d938f' if c['hair']<'#8' else '#efeee6'
    if not front:
        x=-12*k;O(x,-43,16,14,c['hair'],ink,2);P(f'M{x-10:.1f} -46Q{x-2:.1f} -56 {x+8:.1f} -50M{x-11:.1f} -41Q{x:.1f} -50 {x+12:.1f} -44',None,hl,1,.7);P(f'M{x-15:.1f} -38h30v7h-30Z',c['tie'],ink,2);return
    o_,i_=(A*w+mir(A)*(1-w) for A in _HR);P(pd(np.vstack([o_,i_]),True),c['hair'],ink,2);m=o_[6:30]*[.90,.90];P(pd(m),None,hl,1.1,.6)
    for e in(-1,1): # 耳朵：朝镜头那只看得见，转过去就藏到头后面
        v=max(0.,min(1.,.75-e*k*.75+.0));x=e*(41-5*abs(k))
        if v>.05:O(x,8,6*v,7,WH,ink,1.8);v>.6 and P(f'M{x+e*-3*-1:.1f} 5q{-e*4} -3 {-e*5} 1t{e*2} 5',None,ink,.9,.6)
# ---------- 画 ----------
import cast as CS
SHC=dict(lai='#c26f35',en='#6d3f58',bu='#4f7f6d',ye='#c79b3f',min='#8d7862')
def draw(s,who='lai',holdR=None,holdL=None,fR='open',fL='open',sc=3.2):
    g=Ink(1);out=[];ink=INK;c=people.CAST[who];sx=who in SHC;col=SHC.get(who,c['cloth']);LK=people.LOOK.get(who,{});dk,lt=mix(col,'#22141a',.35),mix(col,'#ffe2b0',.42);deg=math.degrees
    def P(d,f=None,b=None,w=1,op=1):out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b==ink else 1):.2f}" opacity="{op:.3f}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1):out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{max(.1,a):.2f}" ry="{max(.1,b_):.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b else 1):.2f}" opacity="{op:.3f}"/>')
    G=lambda q:out.append(f'<g transform="{q}">');E=lambda:out.append('</g>')
    def cl(a,b,x0,y0,x1,y1):i=g.id();g.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>');return f'url(#{i})'
    pt=(P,O,ink,G,E);hx,hy=s['hx'],s['hy'];w_=s['hem']
    legs(P,O,ink,dict(fA=s['fA'],fB=s['fB'],hx=hx,hy=hy,ankle=1),{})
    G(f'translate({hx:.2f} {hy:.2f}) rotate({deg(s["lean"]):.2f} 0 -57)');TL,_=tails(dict(tail=s['tail']));TL(P,c,ink,0)
    sh=s['shell'] # 背壳：一节节张开合上
    if not sx and LK.get('back'):G(f'rotate({max(-12,min(12,deg(sh)*.5)):.2f} 0 -90)');LK['back'](*pt);E()
    for i in range(6 if sx else 0):
        y=-98+i*11.5;w=1-abs(i-2)*.09;x=-16-6*math.sin((i+1)/7*math.pi);a=max(-14,min(26,deg(sh)*(.35+.16*i)));G(f'rotate({a:.2f} {x+12:.1f} {y+4:.1f})');P(f'M{x+12} {y-3}Q{x-20*w:.1f} {y-8} {x-32*w:.1f} {y+9}Q{x-37*w:.1f} {y+17} {x-43*w:.1f} {y+17}Q{x-26*w:.1f} {y+22} {x+12} {y+13}Z',col if i%2 else mix(col,mix(col,'#ffe2b0',.35),.35));P(f'M{x+8} {y}Q{x-18*w:.1f} {y-4} {x-28*w:.1f} {y+9}',None,mix(col,'#ffe2b0',.35),1.8,.8);P(f'M{x+10} {y+12.5}Q{x-16*w:.1f} {y+17} {x-36*w:.1f} {y+17.5}',None,dk,1.6,.6);E()
    L=cl(mix(c['light'],'#fff0c8',.22),mix(c['light'],c['cloth'],.45),-10,-108,14,-40);cuff=mix(c['light'],'#fff6dc',.45)
    def smear(Q,sx):
        if not Q:return
        A=[hand(sx,-89,a,b_,st) for a,b_,st in Q];o_=[w for _,w,q in A];n_=len(Q);f_=lambda j:j/(n_-1);i3=[(o_[j][0]+(A[j][0][0]-o_[j][0])*.5*f_(j),o_[j][1]+(A[j][0][1]-o_[j][1])*.5*f_(j)) for j in range(n_)];o2=[(w[0]-12*math.sin(q),w[1]+12*math.cos(q)) for _,w,q in A];o3=[(o_[j][0]+(o2[j][0]-o_[j][0])*f_(j),o_[j][1]+(o2[j][1]-o_[j][1])*f_(j)) for j in range(n_)];P(pd(o_+i3[::-1],True),cuff,None,1,.55);P(pd(o3+o_[::-1],True),WH,None,1,.7)
    smear(s['smR'],16);arm(P,O,ink,mix,16,-89,s['aR']-s['eR']*.5,s['eR'],1.,L,cuff,holdR,fR,pt+(s['aR']*.5,),1)
    P(f'M-20 -97Q0 -109 17 -96L19 -72L{29+w_:.1f} -40Q{w_*.8:.1f} -32 {-29+w_:.1f} -40L-20 -72Z',c['light'],ink,2.5);P(f'M-17 -92L12 -71L{19+w_:.1f} -41L{-26+w_:.1f} -40L-19 -75Z',cl(mix(c['cloth'],'#fff0c8',.14),mix(c['cloth'],'#2a2026',.14),-10,-90,10,-38))
    [P(f'M{a_} -61Q{a_+w_*.3:.1f} -50 {b_+w_:.1f} -41',None,ink,1.1,.6) for a_,b_ in((-12,-17),(-4,-5),(5,10),(13,21))];P('M-14 -93Q-6 -80 10 -72M12 -95Q8 -84 0 -78',None,mix(c['light'],'#fff6dc',.5),2.4);(not sx and LK.get('front')) and LK['front'](*pt);P('M-21 -70h43v8h-43Z',c['belt'],ink,1.8);P('M-20 -67.4h41',None,mix(c['belt'],'#fff0c8',.4),.9,.8)
    (not sx and LK.get('beltItems')) and LK['beltItems'](*pt)
    TL(P,c,ink,1);smear(s['smL'],-17)
    def armL():arm(P,O,ink,mix,-17,-89,s['aL']-s['eL']*.5,s['eL'],1.,L,cuff,holdL,fL,pt+(s['aL']*.5,),-1)
    top=s['aL']<-1.9
    if not top:armL()
    # ---- 头：一个球 ----
    ps,pi=s['psi'],s['pitch'];G(f'translate(0 -97) rotate({deg(s["tilt"]):.2f} 0 -38) translate(0 -38)');sph=lambda la,y:(41*math.sin(math.radians(ps+la))*math.sqrt(max(.05,1-(y/44)**2)),max(.12,math.cos(math.radians(ps+la))))
    k=max(-1.,min(1.,ps/17.5))
    if not sx:bun(P,O,c,ink,k,0)
    for j in (0,1) if sx else (): # 须子在帽子后面起根
        C=s['ant'][j];P(pd(_smooth(C)),None,dk,4.4);P(pd(_smooth(C)[:-4]),None,lt,1.3,.8)
    i=g.id();g.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="46" fx="-14" fy="-14"><stop offset="0" stop-color="#fffdf4"/><stop offset=".7" stop-color="#f5f1e4"/><stop offset="1" stop-color="#e2d3b8"/></radialGradient>');O(0,0,41,40,f'url(#{i})',ink,2.6)
    fy=-pi*11 # 抬头，五官往上走
    if sx:
        # 头发和帽子，帽檐跟着转
        k=max(-1.,min(1.,ps/17.5));yL,yR=(14+(18 if k>0 else 26)*k,14-(26 if k>0 else 18)*k);cx=-2.*k;top_=lambda q:cx+47*q
        def brim(up,rx,ry,cy):
            th=np.linspace(0,np.pi,30);X=-np.cos(th);x=cx*up+rx*X+(5*k*np.sin(th))*(1-up);y=cy-ry*np.sin(th)**(.9);e=np.abs(X)**3;return np.stack([x,y+e*np.where(X<0,yL,yR)*(1 if up else .92)],1)
        A_=brim(1,47,46,-14.);B_=brim(0,37.5,13.+4*pi,-11.+fy*.45);H_=brim(0,39,8.+4*pi,-9.+fy*.45)
        P(pd(np.vstack([A_[2:-2],H_[::-1]]),True),c['hair']);P(pd(np.vstack([A_,B_[::-1]]),True),col,ink,2);B2=B_*[1.06,1]-[0,5.5];P(pd(np.vstack([B_,B2[::-1]]),True),lt)
        ytop=lambda x:-14-46*math.sqrt(max(0,1-((x-cx)/47)**2))
        for la in (-75,-46,-16,16,46,75): # 壳上的横纹按经度转
            a=math.radians(ps+la)
            if abs(a)>1.25:continue
            q=math.sin(a);Q_=[(cx+47*q*math.sin(u),-14-46*math.cos(u)) for u in np.linspace(.12,1.5,12)];bx=lambda x:np.interp(x,B2[:,0],B2[:,1]);Q_=[p for p in Q_ if p[1]<bx(p[0])-1]
            if len(Q_)>2:P(pd(Q_),None,dk,2.4,.85)
        P(pd([(cx+47*.72*math.sin(u),-14-46*.80*math.cos(u)) for u in np.linspace(-1.0,-.25,9)]),None,'#fff3d6',2.6,.55)
        if who=='lai':
            a=math.radians(ps);x=47*math.sin(a)*.86+cx;y=float(np.interp(x,B2[:,0],B2[:,1]))-3;q=math.cos(a);G(f'translate({x:.1f} {y:.1f}) scale({q:.3f} 1)');P('M-7 0L-10 -13L-4 -8L0 -19L4 -8L10 -13L7 0Z','#f2cf6a');O(0,-5,3.2,3.2,'#4fb0a8');E()
    else:bun(P,O,c,ink,k,1)
    # 五官：按经度贴在球面上
    lx,ly=s['lx'],s['ly'];eo=s['eo'];Q=2.6/wk
    for la in (-43,41):
        x,q=sph(la,14);q>.2 and O(x,14+fy*.8,6*q,4,'#f2a58f',op=.45)
    for n,la in ((-1,-21.8),(1,21.8)):
        x,q=sph(la,4);x+=lx;y=4+ly+fy;q=.55+.45*q;es=s['es']
        if eo<.22:h=max(0.,-eo);P(f'M{x-6.2*q:.1f} {y+2.4*h:.1f}Q{x:.1f} {y-9*h+1.5*(1-h):.1f} {x+6.2*q:.1f} {y+2.4*h:.1f}',None,ink,Q)
        else:
            if es>1.12:O(x,y,(3.4*es+1.4)*q,(6.6*es+1.2)*eo,'#ffffff','#33282c',1.3);O(x+lx*.2,y+ly*.2,2.7*q,3.6*min(1,eo),ink)
            else:O(x,y,3.4*es*q,6.6*es*eo,ink)
        ab=abs(s['br'])+abs(s['ba']);ab>.12 and P(f'M{x-6.5*q:.1f} {y-14-5*s["br"]+(-n)*s["ba"]*-3.2:.1f}Q{x:.1f} {y-16-6*s["br"]:.1f} {x+6.5*q:.1f} {y-14-5*s["br"]+n*s["ba"]*-3.2:.1f}',None,ink,Q,min(1,ab*2.5))
    x,q=sph(1,22);y=21+fy;mo,sm,mw=max(0,s['mo']),s['sm'],7*s['mw']*(.6+.4*q)
    if mo<.07:P(f'M{x-mw:.1f} {y-2*sm:.1f}Q{x:.1f} {y+6*sm:.1f} {x+mw:.1f} {y-2*sm:.1f}',None,ink,2.4/wk)
    else:h=15*mo;P(f'M{x-mw:.1f} {y-2.5*sm:.1f}Q{x:.1f} {y-2.5*sm+3*sm-(1-sm)*h*.9:.1f} {x+mw:.1f} {y-2.5*sm:.1f}Q{x+mw*.8:.1f} {y+h:.1f} {x:.1f} {y+h:.1f}Q{x-mw*.8:.1f} {y+h:.1f} {x-mw:.1f} {y-2.5*sm:.1f}Z','#7a3b32',ink,1.8);mo>.4 and O(x,y+h*.72,mw*.5,h*.22,'#d9705c')
    if not sx and LK.get('faceExtra'):G(f'translate({41*(math.sin(math.radians(ps))-.30):.2f} {fy:.2f})');LK['faceExtra'](*pt);E()
    E()
    if not sx and LK.get('over'):LK['over'](*pt)
    if top:armL()
    E();k=300/185;body=f'<g transform="translate({figs.FX} {figs.FY}) scale({k})">'+''.join(out)+'</g>';b=figs.bare(body)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(figs.CW*sc)}" height="{round(figs.CH*sc)}" viewBox="0 0 {figs.CW} {figs.CH}"><defs>{"".join(g.d)}</defs>{b}</svg>'
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','--unlimited'],input=svg.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(F)/255;q=q[...,[2,1,0,3]];q[...,:3]*=q[...,3:]
    H,W=q.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(F);X=(xx/sc-figs.FX)/k;Y=(yy/sc-figs.FY)/k;y=Y/s['sq'];v=np.maximum(0,-y);x=(X-s['bend']*(v/185)**2)*s['sq']**.6 # 压扁、拉长、弯
    q=cv2.remap(q,((x*k+figs.FX)*sc).astype(F),((y*k+figs.FY)*sc).astype(F),cv2.INTER_LINEAR,borderValue=0);return np.ascontiguousarray(q)
def head_px(s,sc=3.2): # 头在画布上的圆，给打光用
    f,_=head_xf(s);c=warp_pt(f((0,0)),s);k=300/185;return (figs.FX+c[0]*k)*sc,(figs.FY+c[1]*k)*sc,41*k*sc*(s['sq']**-.6+s['sq'])/2
def _smooth(C,n=26):
    t=np.linspace(0,len(C)-1,n);i=np.minimum(t.astype(int),len(C)-2);u=(t-i)[:,None];C=np.asarray(C);p=lambda k:C[np.clip(i+k,0,len(C)-1)];return .5*((2*p(0))+(p(1)-p(-1))*u+(2*p(-1)-5*p(0)+4*p(1)-p(2))*u**2+(3*p(0)-p(-1)-3*p(1)+p(2))*u**3)
