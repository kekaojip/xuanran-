# -*- coding: utf-8 -*-
"""软动作小人，接在 kit3 的动作层后面：头是球、能转正脸；身子会弯、会压扁拉长；不描边；跟场景吃同一盏灯。坐、背面、翻滚都能用"""
import math,cv2,subprocess,numpy as np
import people,figs,pup,rig
from ink import Ink,mix
from rig import legs,arm,hand,pd,tails
from pup import bun
F=np.float32;wk=people.wk;WH=people.WHITE;INK=people.INK;CW,CH,FX,FY=460,430,230,366;K=300/185
def person(g,who,o,psi,pitch,sit):
    R=o['rig'];c=people.CAST[who];out=[];ink=INK;deg=math.degrees
    def P(d,f=None,b=None,w=1,op=1):out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b==ink else 1):.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1):out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{max(.1,a):.2f}" ry="{max(.1,b_):.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b else 1):.2f}" opacity="{op}"/>')
    G=lambda s:out.append(f'<g transform="{s}">');E=lambda:out.append('</g>')
    def cl(a,b,x0,y0,x1,y1):i=g.id();g.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>');return f'url(#{i})'
    pt=(P,O,ink,G,E);pR=pt+(R.get('iR',0.),);pL=pt+(R.get('iL',0.),);rear=o.get('rear');G(f'translate(0 {30 if o.get("sit") else 19 if o.get("chair") else 0})');legs(P,O,ink,dict(R,ankle=1),o);TL,_=tails(R);G(f"translate({R['hx']:.2f} {R['hy']:.2f}) rotate({deg(R['lean']):.2f} 0 -57)");TL(P,c,ink,0)
    if o.get('back'):o['back'](*pt)
    L=cl(mix(c['light'],'#fff0c8',.22),mix(c['light'],c['cloth'],.45),-10,-108,14,-40);cuff=mix(c['light'],'#fff6dc',.45);w_=R.get('hem',0.)
    def smear(k,sx):
        Q=R.get(k)
        if not Q:return
        A=[hand(sx,-89,a,b_,st_) for a,b_,st_ in Q];o_=[w for _,w,q in A];n_=len(Q);f_=lambda j:j/(n_-1);i3=[(o_[j][0]+(A[j][0][0]-o_[j][0])*.55*f_(j),o_[j][1]+(A[j][0][1]-o_[j][1])*.55*f_(j)) for j in range(n_)];o2=[(w[0]-13*math.sin(q),w[1]+13*math.cos(q)) for _,w,q in A];o3=[(o_[j][0]+(o2[j][0]-o_[j][0])*f_(j),o_[j][1]+(o2[j][1]-o_[j][1])*f_(j)) for j in range(n_)];P(pd(o_+i3[::-1],True),cuff,None,1,.16);P(pd(o3+o_[::-1],True),WH,None,1,.28)
    smear('smR',16);arm(P,O,ink,mix,16,-89,R['sR'],R['eR'],R.get('stR',1.),L,cuff,o.get('handR'),o.get('fR','open'),pR,1)
    P(f'M-20 -97Q0 -109 17 -96L19 -72L{29+w_:.1f} -40Q{w_*.8:.1f} -32 {-29+w_:.1f} -40L-20 -72Z',c['light'],ink,2.5);P(f'M-17 -92L12 -71L{19+w_:.1f} -41L{-26+w_:.1f} -40L-19 -75Z',cl(mix(c['cloth'],'#fff0c8',.14),mix(c['cloth'],'#2a2026',.18),-10,-90,10,-38))
    [P(f'M{a_} -61Q{a_+w_*.3:.1f} -50 {b_+w_:.1f} -41',None,mix(c['cloth'],'#20161a',.55),1.3,.7) for a_,b_ in((-12,-17),(-4,-5),(5,10),(13,21))];P('M-14 -93Q-6 -80 10 -72M12 -95Q8 -84 0 -78',None,mix(c['light'],'#fff6dc',.5),2.4)
    if o.get('front'):o['front'](*pt)
    P('M-21 -70h43v8h-43Z',c['belt'],ink,1.8);P('M-20 -67.4h41',None,mix(c['belt'],'#fff0c8',.4),.9,.8)
    if o.get('beltItems'):o['beltItems'](*pt)
    TL(P,c,ink,1);smear('smL',-17);top=R['sL']<-1.75;AL=lambda:arm(P,O,ink,mix,-17,-89,R['sL'],R['eL'],R.get('stL',1.),L,cuff,o.get('handL'),o.get('fL','open'),pL,-1)
    if not top:AL()
    G(f'translate(0 -97) rotate({deg(R["tilt"]):.2f} 0 -38) scale({R.get("hx_",1):.3f} {R.get("hy_",1):.3f}) translate(0 -38)');k=max(-1.,min(1.,psi/17.5));hl='#8d938f' if c['hair']<'#8' else '#efeee6';fy=-pitch*11
    if rear:
        bun(P,O,c,ink,.7*k,0);O(0,0,41,40,c['hair'],ink,2.6);P('M-30 -20C-20 4 18 4 30 -18M-34 -4C-20 18 20 18 34 -2M-26 16C-12 28 14 28 26 16',None,hl,1.3,.55);P('M-36 -14C-30 -34 -10 -39 6 -37',None,hl,1.4,.5)
    else:
        bun(P,O,c,ink,k,0);i=g.id();g.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="46" fx="-14" fy="-14"><stop offset="0" stop-color="#fffdf4"/><stop offset=".7" stop-color="#f5f1e4"/><stop offset="1" stop-color="#e2d3b8"/></radialGradient>');O(0,0,41,40,f'url(#{i})',ink,2.6)
        if o.get('red'):O(0,0,41,40,'#d8412f',op=.5*o['red'])
        bun(P,O,c,ink,k,1);sph=lambda la,y:(41*math.sin(math.radians(psi+la))*math.sqrt(max(.05,1-(y/44)**2)),max(.12,math.cos(math.radians(psi+la))));Q=2.6/wk
        for la in(-43,41):
            x,q=sph(la,14);q>.2 and O(x,14+fy*.8,6*q,4,'#f2a58f',op=.45)
        lx,ly=o.get('look',(0,0));e=o.get('eyes','open');b=R.get('brow',0.);eo=R.get('eo',1.)
        if eo<.2 and e not in('none','happy','strain'):e='closed'
        for n,la in((-1,-21.8),(1,21.8)):
            x0,q=sph(la,4);q=.55+.45*q;ex,ey=x0+lx*.8,4+ly*.8+fy;h=eo if e not in('closed','happy','strain') else 1.
            if e=='closed':P(f'M{ex-6.2*q:.1f} {ey:.1f}Q{ex:.1f} {ey+2.2:.1f} {ex+6.2*q:.1f} {ey:.1f}',None,ink,Q)
            elif e=='happy':P(f'M{ex-6.2*q:.1f} {ey+2.4:.1f}Q{ex:.1f} {ey-6.6:.1f} {ex+6.2*q:.1f} {ey+2.4:.1f}',None,ink,Q)
            elif e=='half':P(f'M{ex-7*q:.1f} {ey-3:.1f}h{14*q:.1f}',None,ink,Q);O(ex,ey+.8,3.1*q,3.3*h,ink)
            elif e=='wide':O(ex,ey,6.0*q,9.4*h,'#ffffff','#33282c',1.3);O(ex+lx*.3,ey+ly*.3,2.8*q,3.7*min(1,h),ink)
            elif e=='strain':P(f'M{ex-n*-5*-1:.1f} {ey-5:.1f}L{ex-n*5:.1f} {ey:.1f}L{ex-n*-5*-1:.1f} {ey+5:.1f}' if 0 else f'M{ex+n*5:.1f} {ey-5:.1f}L{ex-n*5:.1f} {ey:.1f}L{ex+n*5:.1f} {ey+5:.1f}',None,ink,Q)
            elif e!='none':O(ex,ey,3.5*q,6.7*h,ink)
            if abs(b)>.06:P(f'M{x0-6.5*q:.1f} {-11+fy+(0 if n<0 else -b*5 if b<0 else 0)+(0 if b>=0 else 0):.1f}l{13*q:.1f} {(-b if n<0 else b)*5:.1f}',None,ink,Q)
        x,q=sph(1,22);m=o.get('mouth','flat');y=21+fy;T=lambda s:(G(f'translate({x-13:.2f} {fy:.2f}) translate(13 0) scale({.6+.4*q:.2f} 1) translate(-13 0)'),s(),E())
        if m=='flat':T(lambda:P('M8 22h10',None,ink,2.2/wk))
        elif m=='o':T(lambda:O(13,22,4.2,5.,'#7a3b32',ink,1.6))
        elif m=='smile':T(lambda:P('M6 19q7 7 14 0',None,ink,2.4/wk))
        elif m=='grin':T(lambda:(P('M2 16Q13 34 26 16Z','#7a3b32',ink,2),P('M7 23Q13 30 20 23Q13 20 7 23Z','#d9705c')))
        elif m=='frown':T(lambda:P('M5 24q8 -6 16 0',None,ink,2.4/wk))
        elif m=='teeth':T(lambda:(P('M2 17h23v9h-23Z',WH,'#4a3836',1.8),P('M2 21.5h23M8 17v9M13.5 17v9M19 17v9',None,'#4a3836',1)))
        elif m=='talk':a=o.get('open',.5);T(lambda:O(13,21,o.get('mw',4)+.4,1+4.6*a,'#7a3b32',ink,1.5))
        if o.get('sweat'):P('M-30 -4Q-38 10 -30 13Q-23 12 -30 -4','#8fc8d1','#6fa8b4',1.4)
        if o.get('faceExtra'):G(f'translate({41*(math.sin(math.radians(psi))-.30):.2f} {fy:.2f})');o['faceExtra'](*pt);E()
    E()
    if o.get('over'):o['over'](*pt)
    if top:AL()
    E();E();return f'<g transform="translate({FX} {FY}) scale({K})">'+figs.bare(''.join(out))+'</g>'
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def relight(q,head,u,Ld,amb,sun,rim): # 平面小人鼓起来，吃场景里的光。q 预乘 BGRA；Ld 光从哪来（右、上、朝镜头）
    h,w=q.shape[:2];s=.5;qs=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);al=qs[...,3];c=qs[...,:3]/np.maximum(al,1e-3)[...,None];us=u*s
    def bump(m,R):d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/us;d=np.minimum(d/R,1);return cv2.GaussianBlur((np.sqrt(1-(1-d)**2)*R).astype(F),(0,0),2.2*us)
    H=bump(al,44)*.75+bump(np.clip(al,0,1),12)*.55;gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)/8*us;gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)/8*us;n=np.stack([-gx,gy,np.full_like(gx,.85)],-1)
    cx,cy,R=[v*s for v in head];yy,xx=np.mgrid[0:al.shape[0],0:al.shape[1]].astype(F);a_,b_=(xx-cx)/(R*1.05),(cy-yy)/(R*1.05);d2=a_*a_+b_*b_;m=cv2.GaussianBlur((d2<.97).astype(F),(0,0),1.5*us)[...,None];n/=np.linalg.norm(n,axis=2,keepdims=True);n=n*(1-m)+np.stack([a_,b_,np.sqrt(np.clip(1-d2,.02,1))],-1)*m;n/=np.linalg.norm(n,axis=2,keepdims=True)
    L=np.array(Ld,F);L/=np.linalg.norm(L);t=sm(-.02,.80,n@L)[...,None];up=(n[...,1]*.5+.5)[...,None];li=np.array(amb,F)*(.80+.24*up)+np.array(sun,F)*t+np.array(rim,F)*(np.clip(1-n[...,2:3],0,1)**2.2*np.clip(.35+n@L,0,1)[...,None])
    li=cv2.resize(li.astype(F),(w,h),interpolation=cv2.INTER_LINEAR);y=np.arange(h,dtype=F)[:,None,None]/h;li=li*(1-.13*sm(.62,.86,y));al=q[...,3:];cy_,R_=head[1],head[2];Y_=np.arange(h,dtype=F)[:,None];X_=np.arange(w,dtype=F)[None];nk=np.clip(1-((X_-head[0])/(R_*1.05))**2,0,1)*sm(cy_+R_*.72,cy_+R_*.98,Y_)*(1-sm(cy_+R_*1.02,cy_+R_*1.55,Y_));li=li*(1-.30*nk[...,None]*(1-.85*(q[...,:3].min(2)>.70*np.maximum(al[...,0],1e-3))[...,None]))
    global GRN
    if GRN is None:r=np.random.default_rng(3);GRN=cv2.GaussianBlur(r.normal(0,1,(1600,1600)).astype(F),(0,0),1.0)*2.+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(200,200)).astype(F),(0,0),1.6),(1600,1600),interpolation=cv2.INTER_CUBIC)*2.2
    wh=(q[...,:3].min(2)>.80*q[...,3]).astype(F);g=1+GRN[:h,:w]*.013*(1-.95*wh);c=q[...,:3]*li*g[...,None]
    return np.dstack([np.minimum(np.maximum(c,0),al),al])
GRN=None
def image(who,o,psi,pitch,sq,bend,light,sc=2.0):
    """返回 BGRA8 预乘。light=(方向,环境,主光,边光)，BGR"""
    g=Ink(1);b=person(g,who,o,psi,pitch,o.get('sit'));svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(CW*sc)}" height="{round(CH*sc)}" viewBox="0 0 {CW} {CH}"><defs>{"".join(g.d)}</defs>{b}</svg>'
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','--unlimited'],input=svg.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(F)/255;q[...,:3]*=q[...,3:];H,W=q.shape[:2]
    if abs(sq-1)>.004 or abs(bend)>.25:
        yy,xx=np.mgrid[0:H,0:W].astype(F);X=(xx/sc-FX)/K;Y=(yy/sc-FY)/K;y=Y/sq;v=np.maximum(0,-y);x=(X-bend*(v/185)**2)*sq**.6;q=cv2.remap(q,((x*K+FX)*sc).astype(F),((y*K+FY)*sc).astype(F),cv2.INTER_LINEAR,borderValue=0)
    R=o['rig'];l,t=R['lean'],R['tilt'];rot=lambda a,p:np.array([math.cos(a)*p[0]-math.sin(a)*p[1],math.sin(a)*p[0]+math.cos(a)*p[1]]);p=np.array([0,-135.]);p=rot(l,p-[0,-57.])+[R['hx'],-57.+R['hy']+(30 if o.get('sit') else 19 if o.get('chair') else 0)];v=max(0,-p[1]);p=np.array([p[0]*sq**-.6+bend*(v/185)**2,p[1]*sq])
    q=relight(q,((FX+p[0]*K)*sc,(FY+p[1]*K)*sc,41*K*sc),CW*sc/520.,*light);return np.ascontiguousarray((np.clip(q,0,1)*255+.5).astype(np.uint8))
