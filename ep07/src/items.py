# -*- coding: utf-8 -*-
"""小道具线画：灵石、桃、篮子"""
from ink import *
from build import lerp
CR=('#bfe6ee','#eefcff','#5d9aa8','#2f4d57')
def stone(g,x,y,s,seed_=0,dead=False): # 灵石
    q=np.random.RandomState(seed_); c=('#a9a69a','#c9c6ba','#77746a','#4a4842') if dead else CR; P=np.array([[-.9,.1],[-.5,-.62],[.2,-.8],[.86,-.3],[.8,.35],[.1,.72],[-.6,.6]])*(1+q.uniform(-.12,.12,(7,2)))*[s,s*.82]+[x,y]; m=np.array([x-.08*s+q.uniform(-.1,.1)*s,y-.12*s])
    if not dead: g.fill(np.array([[x+s*1.9*math.cos(t),y+s*1.6*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#c8f4ff',.35,max(2,s*.35))
    g.fill(np.array([[x+s*1.05*math.cos(t)+s*.12,y+s*.66+s*.2*math.sin(t)] for t in np.linspace(0,6.28,20)]),'#1d2a2e',.4,2); g.fill(P,c[0])
    for i in range(7): g.fill(np.array([P[i],P[(i+1)%7],m]),[c[1],c[1],c[0],c[2],c[2],c[0],c[1]][i],[.95,.6,.9,.45,.75,.6,.5][i]); g.ln(lerp(P[i],m,5),max(.7,s*.05),c[2],.8,0,.1)
    g.ln(np.vstack([P,P[:2]]),max(1.1,s*.10),c[3],1,0,0)
    if not dead: a=P[1]+[s*.2,s*.1]; g.ln(np.array([a,a+[s*.35,-s*.1]]),max(1,s*.09),'#fff',1,.1,.3)
def peach(g,x,y,s,cut=False):
    th=np.linspace(0,2*math.pi,40); R=s*(1+.10*np.cos(th*2)); P=np.stack([x+R*np.cos(th),y+R*.95*np.sin(th)],1); P[30]+=[s*.06,-s*.16]
    g.fill(np.array([[x+s*1.0*math.cos(t)+s*.15,y+s*.86+s*.2*math.sin(t)] for t in th]),'#2a2420',.35,2)
    if not cut:
        g.shp(P,g.rg([(0,'#fbe2b4'),(.45,'#f5b98a'),(1,'#dd6f5c')],x-s*.3,y+s*.25,s*1.6),max(1.2,s*.09),'#6d3328'); g.ln(cr([[x+s*.1,y-s*.95],[x-s*.18,y-s*.3],[x-s*.05,y+s*.4]],2),max(1,s*.06),'#a8483c',.8); 
        for a in (-.5,.35): g.shp(cr([[x+s*.1,y-s*.9,1],[x+s*(.1+a*.9),y-s*1.45],[x+s*(.1+a*2),y-s*1.2,1],[x+s*(.1+a),y-s*.9]],2,True),'#7fa565',max(.9,s*.06),'#35513a')
    else: g.shp(P,'#f3b48c',max(1.2,s*.09),'#6d3328'); g.fill(np.stack([x+R*.8*np.cos(th),y+R*.76*np.sin(th)],1),'#fdf0d2'); g.fill(np.stack([x+s*.34*np.cos(th),y+s*.42*np.sin(th)],1),'#8a4a34'); g.fill(np.stack([x+s*.5*np.cos(th),y+s*.58*np.sin(th)],1),'#e88a74',.35); [g.ln(np.array([[x-s*.1+i*s*.1,y-s*.25],[x-s*.12+i*s*.12,y+s*.22]]),max(.8,s*.05),'#5a2c20',.9) for i in range(3)]
def basket(g,x,y,w,n=7,s=None): # 半筐桃；x,y 底部中心
    h=w*.52; q=np.random.RandomState(4); s=s or w*.135
    g.fill(np.array([[x+w*.62*math.cos(t)+w*.08,y+w*.07*math.sin(t)] for t in np.linspace(0,6.28,24)]),'#1f2a2a',.4,4); e=np.linspace(math.pi,2*math.pi,20); g.shp(np.array([[x+w*.5*math.cos(t),y-h+w*.11*math.sin(t)] for t in np.linspace(0,6.283,30)]),'#5f4228',1.4,'#3a2618')
    for i in range(n): peach(g,x+w*(-.36+.72*(i+.5)/n)+q.normal(0,2),y-h-(w*.07 if i%2 else w*.005),s)
    B=[[x-w*.5,y-h,1],[x-w*.44,y-h*.45],[x-w*.36,y,1],[x+w*.36,y,1],[x+w*.44,y-h*.45],[x+w*.5,y-h,1]]; front=cr(B,3); arc=np.array([[x+w*.5*math.cos(t),y-h+w*.11*math.sin(t)] for t in np.linspace(0,math.pi,20)]); P=np.vstack([front,arc])
    def inn():
        for j in range(8):
            Y=y-h*(j+.2)/8; hw=w*(.36+.14*(j/8)); 
            for k in range(14): X=x-hw+2*hw*k/13; g.ln(cr([[X-hw*.09,Y+(2 if (k+j)%2 else -2)],[X,Y+w*.02*(1-((X-x)/hw)**2)+(-3 if (k+j)%2 else 3)],[X+hw*.09,Y+(2 if (k+j)%2 else -2)]],2),w*.035,['#c79a5b','#b0834a','#d9b578'][(k*3+j)%3],1,.05,.05); g.ln(cr([[X-hw*.08,Y+w*.018],[X,Y+w*.03],[X+hw*.08,Y+w*.018]],2),1,'#5f4228',.7)
        g.fill(np.array([[x+w*.15,y-h*1.2],[x+w*.6,y-h*1.2],[x+w*.6,y+4],[x+w*.2,y+4]]),'#3a2418',.3,6)
    g.shp(P,'#a87a44',1.9,'#3a2618',inn); g.ln(arc,w*.05,'#d9b578',1,0,0); g.ln(arc+[0,w*.028],1.2,'#5f4228',.9,0,0)
