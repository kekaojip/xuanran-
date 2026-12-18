# -*- coding: utf-8 -*-
"""带关节的小人：肩、肘、腕、胯、膝、脚，衣摆和腰带跟着甩。由 mkrig.py 从 people.py 派生，脸和衣服画法一样"""
from people import *
import people
U1,U2=27.,25. # 大臂、小臂
def ik(hx,hy,fx,fy,a=29.,b=29.): # 胯、脚定了，求膝盖，往前弯
    dx,dy=fx-hx,fy-hy; d=min(a+b-.3,max(6,math.hypot(dx,dy))); th=math.atan2(dy,dx); k=math.acos(max(-1,min(1,(a*a+d*d-b*b)/(2*a*d)))); return hx+a*math.cos(th-k),hy+a*math.sin(th-k)
def bez(p,q,r,n=14): p,q,r=map(np.array,(p,q,r)); t=np.linspace(0,1,n)[:,None]; return p*(1-t)**2+2*q*t*(1-t)+r*t*t
def pd(P,close=False): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+('Z' if close else '')
def legs(P,O,ink,R,o):
    if o.get('sit'): P('M-36 -44Q-12 -30 0 -37Q12 -30 36 -44Q44 -31 32 -23Q0 -15 -32 -23Q-44 -31 -36 -44Z',o.get('pants','#4a4540'),ink,3); O(-31,-29,9,6,ink); O(31,-29,9,6,ink); return
    if o.get('chair'):
        for j in (-1,1): P(f'M{j*7} -60L{34+j*4} -54L{34+j*5} -23',None,ink,7/wk); O(38+j*5,-23,10,5,ink); P(f'M{29+j*5} -19.6h19',None,'#e4d9c0',1.4)
        return
    for s,(fx,fy) in ((-1,R['fA']),(1,R['fB'])):
        hx,hy=9*s+R['hx'],-59+R['hy']; an=R.get('ankle',0)*(fy<-1); ax,ay=fx,fy-5; kx,ky=ik(hx,hy,ax,ay); C=np.vstack([[[hx,hy]],bez((hx+(kx-hx)*.55,hy+(ky-hy)*.55),(kx,ky),(kx+(ax-kx)*.45,ky+(ay-ky)*.45),8),[[ax,ay]]]); P(pd(C),None,ink,8.4/wk)
        q=min(.6,max(-.1,(-fy)*.03)); T=[(math.cos(q),math.sin(q)),(-math.sin(q),math.cos(q))]; E=[(fx+4+10.5*math.cos(t)*T[0][0]+5*math.sin(t)*T[1][0],fy-4+10.5*math.cos(t)*T[0][1]+5*math.sin(t)*T[1][1]) for t in np.linspace(0,6.28,22)]; P(pd(E,True),ink,ink,1); P(f'M{fx-5:.1f} {fy-1.2:.1f}h18',None,'#e4d9c0',1.4)
def hand(sx,sy,s,e,st=1.):
    a=U1*st; b=U2*st; ex,ey=sx-a*math.sin(s),sy+a*math.cos(s); q=s+e; return (ex,ey),(ex-b*math.sin(q),ey+b*math.cos(q)),q
def arm(P,O,ink,mix,sx,sy,s,e,st,fill,cuff,item,fist,pt,side):
    (ex,ey),(wx,wy),q=hand(sx,sy,s,e,st); C=np.vstack([bez((sx,sy),(sx+(ex-sx)*.5,sy+(ey-sy)*.5),(sx+(ex-sx)*.55,sy+(ey-sy)*.55),5)[:-1],bez((sx+(ex-sx)*.55,sy+(ey-sy)*.55),(ex,ey),(ex+(wx-ex)*.45,ey+(wy-ey)*.45),9),[[wx,wy]]]); D=np.gradient(C,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-6; N=np.stack([-D[:,1],D[:,0]],1); u=np.linspace(0,1,len(C)); W=(7.4+1.8*u+3.2*np.clip((u-.6)/.4,0,1)**1.5)/math.sqrt(max(1,st)); A,B=C+N*W[:,None],C-N*W[:,None]
    P(pd(np.vstack([A,B[::-1]]),True),fill,ink,2); k=len(C)-3; P(pd([A[k],A[-1],B[-1],B[k]],True),cuff,ink,1.2)
    if abs(e)>.5: m=len(C)//2; I=A if e>0 else B; i_=I[m]; P(f'M{i_[0]:.1f} {i_[1]:.1f}L{C[m][0]:.1f} {C[m][1]:.1f}M{i_[0]+D[m][0]*4:.1f} {i_[1]+D[m][1]*4:.1f}L{C[m+1][0]:.1f} {C[m+1][1]:.1f}',None,ink,1.1,.6) # 肘弯的褶子
    P(pd([A[3]*.65+C[3]*.35,A[k-2]*.6+C[k-2]*.4]),None,ink,1,.45); hx,hy=wx-6.5*math.sin(q),wy+6.5*math.cos(q); d=np.array([-math.sin(q),math.cos(q)]); n=np.array([-d[1],d[0]]); H=np.array([hx,hy])
    if fist=='jue': # 剑指：并起两指往前
        for o_,l in ((-2.6,17),(2.4,18)): a,b=H+n*o_,H+n*o_+d*l; P(pd([a,b]),None,ink,7.4/wk*.82); P(pd([a,b]),None,WHITE,4.4)
        O(hx,hy,7.4,7.6,WHITE,ink,2); P(pd([H-n*5+d*3,H+d*5.5,H+n*4+d*2]),None,ink,1.1,.7)
    elif fist=='fist':
        Q=[H+d*a+n*b for a,b in ((-6,-7),(5,-8.4),(9,-5),(9.6,3),(6,8),(-6,7))]; R_=[]; m=len(Q)
        for i in range(m): p,r=Q[i],Q[(i+1)%m]; R_+=[p*.75+r*.25,p*.25+r*.75]
        P(pd(R_,True),WHITE,ink,2); [P(pd([H+d*8.6+n*b,H+d*3.5+n*b]),None,ink,1.1,.8) for b in (-3.8,0,3.8)]
    elif fist=='palm': P(pd([H-d*4,H+d*11]),None,ink,15/wk*.82+2); P(pd([H-d*4,H+d*10]),None,WHITE,12); P(pd([H+n*5-d*1,H+n*10+d*5]),None,ink,6.5); P(pd([H+n*5-d*1,H+n*9.6+d*4.6]),None,WHITE,3.8); [P(pd([H+n*b+d*6,H+n*b+d*13]),None,ink,1,.7) for b in (-2.4,2)]
    else: O(hx,hy,7.6,8,WHITE,ink,2); P(pd([H-n*4+d*2,H+d*4]),None,ink,1,.6)
    if item: pt[3](f'translate({hx:.1f} {hy:.1f}) rotate({pt[5]*57.29578:.1f}) translate(-1 -43)'); item(*pt[:5]); pt[4]()
def tails(R): # 腰带两根飘头，节点由外面的弹簧算好
    def f(P,c,ink,layer):
        for k,N_ in enumerate(R.get('tail',())):
            if k%2!=layer: continue
            C=np.array(N_,float); D=np.gradient(C,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-6; N=np.stack([-D[:,1],D[:,0]],1)*np.linspace(2.2,4.2,len(C))[:,None]; P(pd(np.vstack([C+N,(C-N)[::-1]]),True),mix(c['belt'],'#fff0c8',.10*k),ink,1.3)
    return f,None
def person_rig(g,x,y,h,fl,c,o):
    """x,y 脚底；h 身高（格子单位）；fl 朝右 1 朝左 -1"""
    c=CAST[c] if isinstance(c,str) else c; k=h/185; out=[]; ink=INK; t=o.get('t',0)
    def P(d,f=None,b=None,w=1,op=1): out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b==ink else 1):.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1): out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{max(.1,a):.2f}" ry="{max(.1,b_):.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b else 1):.2f}" opacity="{op}"/>')
    G=lambda s:out.append(f'<g transform="{s}">'); E=lambda:out.append('</g>'); deg=lambda a:a*57.29578
    def cl(a,b,x0,y0,x1,y1): i=g.id(); g.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'); return f'url(#{i})'
    pt=(P,O,ink,G,E); pR=pt+(o['rig'].get('iR',0.),); pL=pt+(o['rig'].get('iL',0.),)
    if o.get('contact',1) and not o.get('rot'): i=g.id(); g.d.append(f'<filter id="{i}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="5 1.4"/></filter>'); out.append(f'<ellipse cx="3" cy="0" rx="{42 if not o.get("sit") else 48}" ry="5" fill="#2b3a3c" opacity=".5" filter="url(#{i})"/>')
    R=o['rig']; G(f'translate({o.get("dx",0)} {o.get("dy",0)}) rotate({deg(o.get("rot",0)):.2f})'); G(f'translate(0 {30 if o.get("sit") else 19 if o.get("chair") else 0})'); legs(P,O,ink,R,o); TL,HD=tails(R); G(f"translate({R['hx']:.2f} {R['hy']:.2f}) rotate({deg(R['lean']):.2f} 0 -57)"); TL(P,c,ink,0)
    if o.get('back'): o['back'](*pt)
    L=cl(mix(c['light'],'#fff0c8',.22),mix(c['light'],c['cloth'],.45),-10,-108,14,-40); cuff=mix(c['light'],'#fff6dc',.45)
    na=o.get('rear') and o.get('over'); P0,O0=P,O
    if na: P=lambda *a,**k:None; O=lambda *a,**k:None
    def smear(k,sx): # 快动作：手臂扫过的地方留一笔
        Q=R.get(k)
        if not Q: return
        A=[hand(sx,-89,a,b_,st_) for a,b_,st_ in Q]; o_=[w for _,w,q in A]; i_=[(e[0]*.45+w[0]*.55,e[1]*.45+w[1]*.55) for e,w,q in A]; o2=[(w[0]-13*math.sin(q),w[1]+13*math.cos(q)) for _,w,q in A]
        n_=len(Q); f_=lambda j:j/(n_-1); i3=[(o_[j][0]+(i_[j][0]-o_[j][0])*f_(j),o_[j][1]+(i_[j][1]-o_[j][1])*f_(j)) for j in range(n_)]; o3=[(o_[j][0]+(o2[j][0]-o_[j][0])*f_(j),o_[j][1]+(o2[j][1]-o_[j][1])*f_(j)) for j in range(n_)]
        P(pd(o_+i3[::-1],True),cuff,None,1,.62); P(pd(o3+o_[::-1],True),WHITE,None,1,.8)
    def finger(): P('M3 39q4 1 4 3M2 43q4 1 5 2',None,ink,.9,.6)
    smear('smR',16); arm(P,O,ink,mix,16,-89,R['sR'],R['eR'],R.get('stR',1.),L,cuff,o.get('handR'),o.get('fR','open'),pR,1)
    P,O=P0,O0
    w_=R.get('hem',0.); P(f'M-20 -97Q0 -109 17 -96L19 -72L{29+w_:.1f} -40Q{w_*.8:.1f} -32 {-29+w_:.1f} -40L-20 -72Z',c['light'],ink,2.5); P(f'M-17 -92L12 -71L{19+w_:.1f} -41L{-26+w_:.1f} -40L-19 -75Z',cl(mix(c['cloth'],'#fff0c8',.14),mix(c['cloth'],'#2a2026',.14),-10,-90,10,-38)); P('M-20 -97Q-24 -82 -22 -68L-18 -68Q-19 -82 -15 -95Z','#fff0cd',None,1,.45)
    [P(f'M{a_} -61Q{a_+w_*.3:.1f} -50 {b_+w_:.1f} -41',None,ink,1.1,.6) for a_,b_ in ((-12,-17),(-4,-5),(5,10),(13,21))]; P('M-14 -93Q-6 -80 10 -72M12 -95Q8 -84 0 -78',None,mix(c['light'],'#fff6dc',.5),2.4)
    if o.get('front'): o['front'](*pt)
    P('M-21 -70h43v8h-43Z',c['belt'],ink,1.8); P('M-20 -67.4h41',None,mix(c['belt'],'#fff0c8',.4),.9,.8)
    if o.get('beltItems'): o['beltItems'](*pt)
    if na: P=lambda *a,**k:None; O=lambda *a,**k:None
    TL(P,c,ink,1); smear('smL',-17); arm(P,O,ink,mix,-17,-89,R['sL'],R['eL'],R.get('stL',1.),L,cuff,o.get('handL'),o.get('fL','open'),pL,-1)
    P,O=P0,O0
    G(f'translate(0 -97) rotate({deg(R["tilt"]):.2f} 0 -38) scale({R.get("hx_",1)*R.get("hf",1):.3f} {R.get("hy_",1):.3f}) translate(0 -38)'); O(-12,-43,16,14,c['hair'],ink,2); hl='#8d938f' if c['hair']<'#8' else '#efeee6'; P('M-22 -46Q-14 -56 -4 -50M-23 -41Q-12 -50 0 -44',None,hl,1,.7); P('M-27 -38h30v7h-30Z',c['tie'],ink,2)
    i=g.id(); g.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="46" fx="-14" fy="-14"><stop offset="0" stop-color="#fffdf4"/><stop offset=".7" stop-color="#f5f1e4"/><stop offset="1" stop-color="#e2d3b8"/></radialGradient>'); O(0,0,41,40,f'url(#{i})',ink,2.6)
    if o.get('red'): O(0,0,40,39,'#d8412f',op=.42*o['red'])
    P('M-40 8C-53 -44 9 -60 36 -22Q18 -21 13 -32Q-6 -17 -27 -20L-34 6Z',c['hair'],ink,2); P('M-37 -8C-34 -30 -12 -42 12 -38M-36 0C-35 -22 -18 -34 4 -33M24 -29C20 -33 14 -36 8 -37',None,hl,1.1,.65); O(-36,8,6,7,WHITE,ink,1.8); P('M-39 5q4 -3 5 1t-2 5',None,ink,.9,.6)
    if o.get('rear'): O(0,0,41,40,c['hair'],ink,2.6); P('M-30 -20C-20 4 18 4 30 -18M-34 -4C-20 18 20 18 34 -2M-26 16C-12 28 14 28 26 16',None,hl,1.2,.6)
    G(f'translate({R.get("face",0):.2f} 0)'); eo=R.get('eo',1.)
    lx,ly=o.get('look',(0,0)); e='none' if o.get('rear') else o.get('eyes','open'); b=R['brow'] if 'brow' in R else -1 if e=='angry' else o.get('brow',0); e='closed' if eo<.2 and e not in ('none','happy','strain') else e; Q=2.6/wk
    if o.get('blush',1) and not o.get('rear'): O(-18,14,6,4,'#f2a58f',op=.45); O(34,14,5,4,'#f2a58f',op=.45)
    for u in () if o.get('rear') else (-3,26):
        ex,ey=u+lx,4+ly; eo<.97 and G(f'translate(0 {ey*(1-eo):.2f}) scale(1 {eo:.2f})') if e!='closed' else None
        if e=='closed': P(f'M{ex-6} {ey}h12',None,ink,Q)
        elif e=='happy': P(f'M{ex-6} {ey+2}q6 -8 12 0',None,ink,Q)
        elif e=='half': P(f'M{ex-7} {ey-3}h14',None,ink,Q); O(ex,ey+1,3,2.6,ink)
        elif e=='wide': O(ex,ey,5,8,'#fff',ink,1.6); O(ex+lx*.3,ey+ly*.3,2.6,3.4,ink)
        elif e=='strain': P(f'M{ex-5} {ey-5}L{ex+5} {ey}L{ex-5} {ey+5}' if u<0 else f'M{ex+5} {ey-5}L{ex-5} {ey}L{ex+5} {ey+5}',None,ink,Q)
        else: O(ex,ey,3.4,6.6,ink)
        eo<.97 and E() if e!='closed' else None
        if abs(b)>.06: P(f'M{u-7} -11l13 {(-b if u<0 else b)*5}',None,ink,Q)
    m='none' if o.get('rear') else o.get('mouth','flat')
    if m=='flat': P('M8 22h10',None,ink,2.2/wk)
    elif m=='o': O(13,22,4,4.5,ink)
    elif m=='smile': P('M6 19q7 7 14 0',None,ink,2.4/wk)
    elif m=='grin': P('M2 16Q13 34 26 16Z','#7a3b32',ink,2)
    elif m=='frown': P('M5 24q8 -6 16 0',None,ink,2.4/wk)
    elif m=='teeth': P('M2 17h23v9h-23Z',WHITE,ink,1.8); P('M2 21.5h23M8 17v9M13.5 17v9M19 17v9',None,ink,1)
    elif m=='talk': O(13,21,o.get('mw',4),1+4*o.get('open',abs(math.sin(t*15))),ink)
    if o.get('sweat'): P('M-30 -4Q-38 10 -30 13Q-23 12 -30 -4','#8fc8d1',ink,1.4)
    if o.get('faceExtra'): o['faceExtra'](*pt)
    E(); E()
    if o.get('over'): o['over'](*pt)
    E(); E(); E(); g.add(f'<g transform="translate({x} {y}) scale({k*fl} {k})">'+''.join(out)+'</g>')
