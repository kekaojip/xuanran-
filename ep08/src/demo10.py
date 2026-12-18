# -*- coding: utf-8 -*-
"""10秒样片：第7集开头重做，一镜到底"""
from film import *
import film
_p=lib6.prep
def xuan(g):
    g.shp(cr([[8,10,1],[210,4],[412,12,1],[418,290],[410,552,1],[200,558],[10,548,1],[4,280]],6,True),'#f3e8c8',4,'#6b5a48')
    tx=lambda s,x,y,q,c:g.add(f'<text x="{x}" y="{y}" {SF} font-size="{q}" text-anchor="middle" fill="{c}">{s}</text>'); tx('悬 赏',210,112,56,'#a8321f')
    q=dict(people.LOOK['wan'],eyes='open',mouth='smile',rig=dict(lean=0,tilt=0,hx=0,hy=0,stR=1,stL=1,hem=0,fA=(-13,0),fB=(13,0),sR=-.1,eR=-.35,sL=.2,eL=-.35,iR=-.25,iL=.12,tail=tuple(tuple((X-8*j*.12,-66+8*j) for j in range(6)) for X in (-20,-15))),contact=0,t=0.); person_rig(g,205,410,265,1,'wan',q)
    tx('万小山',210,462,50,'#3a3028'); tx('灵石三十块',210,524,44,'#a8321f')
def prepd(S):
    _p(S)
    if 'xuan' not in S: S['xuan']=(bake('xuand',420,560,xuan,2.4),.74,.99); S['sha']=(bake('shad',210,210,lambda g:(g.ln(El(105,105,88,88),11,'#c4332a',1,0,0),g.add(f'<text x="105" y="140" {SF} font-size="96" text-anchor="middle" fill="#c4332a">杀</text>')),2),.46,.46)
lib6.prep=prepd
kit.SH[:]=[s for s in kit.SH if s['t0']>=T(5,1)-1e-6]
HIT=.46; PX,PY,PZ_=-2.96,TH+1.36,4.58; ST=T(1,.18); DROP=T(1,.45)
KD=KP((-.02,1.0,TH+1.62,4.5),(.22,-1.1,TH+1.60,4.60),(HIT,PX+.02,PY+.40,PZ_))
K=(('san1',.55),('san2',1.45),('san3',2.35))
@tk(0,0,5,1,'TT',DAY,[(0,0,R_(-1.5,1.62,1.35,-1.9,1.55,5.2,1360),3.8),(0,.18,R_(-1.6,1.62,1.5,-2.1,1.6,5.2,1360),3.7),(0,.75,R_(-2.25,1.66,2.45,-2.5,1.66,5.1,1390),2.6),(1,.9,R_(-2.3,1.66,2.6,-2.5,1.66,5.1,1395),2.5),(2,.45,R_(-1.5,1.64,1.5,-1.75,1.55,5.3,1360),3.8),(3,.9,R_(-1.45,1.62,1.8,-1.65,1.52,5.3,1365),3.5),(4,.75,R_(.1,1.72,.0,.05,1.6,5.6,1340),5.6),(5,1,R_(.25,1.7,.45,.2,1.58,5.6,1350),5.2)])
def _(c):
    f=c.T; s=f-HIT; fly=s<0; p=KD(f); sw=0 if fly else .22*math.exp(-s*3.2)*math.sin(s*15)
    # 悬赏单跟着刀飞，钉住以后荡两下
    t,a,b=c.S['xuan']; tw=1 if not fly else max(.25,abs(math.cos(f*16))); x,y,z=(p[0]+.18,p[1],p[2]+.05) if fly else (PX,PY+.40,PZ_+.04)
    c.w.bill(t,x,z,a*tw,b,c.cam,y=y-b+.07,fl=0,key=-.10,rot=(.5*math.sin(f*13) if fly else sw),piv=(0,b-.07),out=c.out,L=(1.06,0))
    if f>=ST-.12: u=min(1,max(0,(f-ST+.12)/.12)); t,a,b=c.S['sha']; m=1+1.5*(1-u); bx=PX+.25; c.w.bill(t,bx,PZ_-.02,a*m,b*m,c.cam,y=PY-.28-b*m/2+b/2-.0,fl=0,key=-.16,rot=.16+sw,piv=(0,b*m/2),out=c.out,L=(1.06,0),op=u) if 0 else c.P('sha',bx,PZ_-.02,m,y=PY-.40-(m-1)*b/2,fl=0,key=-.16,op=u)
    st=0 if fly else min(1,s/.06); knife(c,p[0]+.16*st,p[1]+.13*st,p[2]-.02,r=.62*st+(0 if fly else .12*math.exp(-s*5)*math.sin(s*60)),s=1.15-.2*st)
    # 万小山：正吃饼 → 刀擦着鼻尖过去，往后一仰 → 看见自己的脸 → 饼掉了
    bk=c.on(0,.08,.10)*(1-c.on(0,.34,.35)); lo=f>T(0,.40); tn=f>T(2,.55); gulp=has(c,1,.5,1); nod=has(c,3,.35,.95)
    TM(c,'wan',-1.78+.16*bk,5.3,flip=not tn,eyes='happy' if f<.2 else 'wide' if f<T(2,.1) else 'half' if tn else 'open',mouth='smile' if f<.2 else 'o' if f<T(1,.95) else say(c,(3,.5,.9),(4,.02,.95),(5,.02,.9),e='flat'),look=(0,0) if f<.6 else (4,-1) if not tn else (0,0),armR=-1.75 if f<DROP else -.35 if f<T(4) else -.5-1.35*c.on(4,.35,.3),eR=-1.35 if f<DROP else -.6 if f<T(4) else -.25,armL=-.2-1.0*bk,eL=-.5,lean=-.30*bk+.08*has(c,0,.5,1),hy=5*bk,hx=-4*bk,tilt=.05*gulp*math.sin(f*16)+.16*abs(math.sin(c.at(3,.35)*6))*nod,sweat=T(0,.2)<f<T(2,.5),snap=0)
    if f<DROP: c.P('bing',-2.27+.16*bk,5.2,.95,y=TH+.76+.30*bk,fl=0,key=-.08)
    if f>=DROP: v=f-DROP; h=.76-4.9*v*v; b2=0 if h>0 else max(0,.9*(v-.404)-4.9*(v-.404)**2) if v>.404 else 0; c.P('bing',-2.27-.10*min(v,.75),5.1,.95,y=TH+.04+max(h,b2,0),fl=0,key=-.05,rot=min(v,.75)*4)
    # 你走过来问
    x,z,_,w,d=way(c,(1,.95,1.6,5.45),(2,.50,-.62,5.4)); f>T(1,.9) and TM(c,'you',x,z,walk=w,flip=f<T(4,.45),eyes='open' if f<T(4,.5) else 'wide',mouth=say(c,(2,.45,.95),e='flat' if f<T(4,.5) else 'o'),armR=-.2-1.2*has(c,2,.5,1),eR=-.3,lean=.06,look=(0,0))
    # 三个杀手一直站在那边，镜头拉开才看见；挨个招手
    for i,(n,X) in enumerate(K):
        t0=T(4,.55)+i*.50; up=c.on(4,.55,.28) if 0 else ease((f-t0)/.26); f>T(3,.9) and SANS(c,X,5.75+.12*(i%2),n,flip=True,eyes='half' if up<.4 else 'happy',mouth='flat' if up<.4 else 'grin',armR=-.2-2.15*up-.30*math.sin((f-t0)*13)*(up>.9),eR=-.5+.35*math.sin((f-t0)*13+.8)*(up>.9),lean=.10*up,hy=4*math.sin(math.pi*min(1,up)),tilt=.05*math.sin((f-t0)*6.5)*(up>.9)); up>.5 and TB(c,61,X,5.75,a=(up-.5)*2)
    def g(F,J):
        fly and gtrail(F,J,KD,f,16,.010,.14); 0<=s<.42 and (burst(F,J,PX+.05,PY+.40,PZ_-.05,s/.42,1,.55,5,GOLD),puff(F,J,PX+.1,4.95,s/.42,.5,6,.8,2)); v=f-.23
        0<v<.30 and [F.rib([J(-2.35+.14*i+.02*q,TH+1.45+.16*math.cos(q),5.0)[0] for q in np.linspace(.2,2.9,9)],J(0,1,5)[1]*.018,CREAM,1-v/.3,False) for i in range(3)]
        v=f-ST; 0<=v<.4 and ring_s(F,J,PX+.25,PY-.17,4.5,v/.4)
    c.F(g); jolt(c,HIT,13); jolt(c,ST,9)
def ring_s(F,J,x,y,z,u):
    for i in range(12): a=i*.5236; r0,r1=.28+.25*u,.28+.25*u+.22*(1-u); F.rib([J(x+math.cos(a)*(r0+(r1-r0)*q),y+math.sin(a)*(r0+(r1-r0)*q),z)[0] for q in np.linspace(0,1,5)],J(0,1,z)[1]*.030,(60,70,215),1-u,False,ta=.3,tb=.5)
kit.SH.sort(key=lambda s:s['t0']); END=round(T(5,1)*25)/25
if __name__=='__main__':
    a=sys.argv[1]
    if a=='at':
        I=[cv2.resize(lib6.frame(float(t)),(640,360),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]
        for q,t in zip(I,sys.argv[3:]): cv2.putText(q,t,(570,30),0,.7,(0,0,255),2)
        while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,86])
    if a=='seg': n0,n1=int(sys.argv[2]),int(sys.argv[3]); film_=world.film if 0 else film.film; film_(sys.argv[4],lambda i:lib6.frame((n0+i)/25),n1-n0)
    if a=='end': print(END,END*25)
