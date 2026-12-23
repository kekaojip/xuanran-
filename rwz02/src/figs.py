# -*- coding: utf-8 -*-
"""圆头小人和灵宠，全是平面线画，不描黑边。脚底中心是原点，往上是负，身高 185 格 = 1.62 米，脸朝右"""
import re,math,subprocess,cv2,numpy as np
import people,rig
from ink import Ink,mix
F=np.float32;NL=True          # True 去描边（定稿）；False 带黑边
MPU=1.62/185                  # 一格多少米
people.CAST['yu']=dict(cloth='#4d6f88',light='#7d9db2',belt='#b4472f',hair='#30383e',tie='#d98a35')   # 主角
people.CAST['hong']=dict(cloth='#a83c36',light='#cf6a58',belt='#2f3a55',hair='#2b2a33',tie='#d9b25a')  # 对手，红衣少年
# ---------- 主角的绿围巾 ----------
GR,GR2='#5f9a80','#467a66'
SC=dict(a=0.,b=0.)   # 围巾两条尾巴的飘动，body() 每帧会改
def yu_back(P,O,ink,G,E):
    a,b=SC['a'],SC['b']
    P(f'M-14 -104Q-40 {-112+a*.4:.1f} -58 {-100+a:.1f}Q-76 {-90+b:.1f} -98 {-98+b*1.6:.1f}L-92 {-84+b*1.5:.1f}L-104 {-74+b*1.7:.1f}Q-80 {-70+b:.1f} -62 {-80+a:.1f}Q-42 {-92+a*.4:.1f} -16 -90Z',GR,ink,1.8)
    P(f'M-14 -98Q-34 -96 -46 {-82+b*.5:.1f}Q-58 {-66+a:.1f} -78 {-64+a*1.5:.1f}L-70 {-54+a*1.4:.1f}L-76 {-44+a*1.6:.1f}Q-54 {-48+a:.1f} -40 {-64+b*.5:.1f}Q-30 -78 -14 -86Z',GR2,ink,1.8)
    P(f'M-24 -102Q-44 {-104+a*.5:.1f} -60 {-92+a:.1f}Q-74 {-84+b:.1f} -90 {-86+b*1.4:.1f}M-26 -90Q-42 {-80+b*.4:.1f} -52 {-66+a:.1f}',None,'#a9d0b4',1.2,.8)
def yu_over(P,O,ink,G,E): P('M-24 -103Q0 -92 24 -103Q30 -97 26 -90Q2 -78 -24 -89Q-31 -96 -24 -103Z',GR,ink,2); P('M-18 -96Q2 -86 20 -95M-14 -91Q0 -84 12 -88',None,'#a9d0b4',1.2,.8)
def gourd(P,O,ink,G,E): P('M19 -64q3 4 0 8q-5 3 -5 9q0 8 8 8t8 -8q0 -6 -5 -9q-3 -4 0 -8Z','#d99a45',ink,1.5); P('M16 -54q6 3 12 0',None,'#b4472f',2.2)
people.LOOK['yu']=dict(back=yu_back,over=yu_over,beltItems=gourd)
# ---------- 剑鞘貂：跟小人一样的线、一样的眼睛 ----------
FUR='#fffdf4'; SOCK='#3d363c'
def ferret(g,x,y,h,o):
    """脸朝右。o：eyes open/happy/closed/angry，mouth smile/flat/o，tilt 歪头(弧度)，up 抬头，tail 尾剑角度，legs 四条腿前后，bob"""
    k=h/185; out=[]; ink=people.INK; wk_=people.wk
    def P(d,f=None,b=None,w=1,op=1): out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk_ if b==ink else 1):.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1): out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b_:.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk_ if b else 1):.2f}" opacity="{op}"/>')
    G=lambda s:out.append(f'<g transform="{s}">'); E=lambda:out.append('</g>')
    i=g.id(); g.d.append(f'<filter id="{i}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="5 1.4"/></filter>'); out.append(f'<ellipse cx="-2" cy="0" rx="58" ry="5" fill="#4a3428" opacity=".45" filter="url(#{i})"/>')
    bd=g.id(); g.d.append(f'<linearGradient id="{bd}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf4"/><stop offset=".6" stop-color="#f7f1e2"/><stop offset="1" stop-color="#dccbb0"/></linearGradient>'); BD=f'url(#{bd})'
    lg=o.get('legs',(0,0,0,0)); bob=o.get('bob',0)
    def leg(x0,dx,far): c='#2f292f' if far else SOCK; q=x0+dx; L_=f'M{x0+7} -28L{q+7} -5Q{q+13} -4 {q+13} 0H{q-7}Q{q-9} -4 {q-7} -8L{x0-7} -28'; P(L_+f'Q{x0} -36 {x0+7} -28Z','#e6dac4' if far else '#f0e6d2'); P(L_,None,'#cbb08e' if NL else ink,1.1 if NL else 2); P(f'M{(x0+q)/2-7.2:.1f} -17l4.6 3.5l4.4 -4l4.6 4l1.6 -1.6L{q+7} -5Q{q+13} -4 {q+13} 0H{q-7}Q{q-9} -4 {q-7} -8Z',c,ink,1.4)
    leg(-30,lg[3],1); leg(36,lg[1],1); G(f'translate(0 {bob})')
    # 尾巴：一把带鞘的剑
    G(f'translate(-50 -46) rotate({math.degrees(o.get("tail",0)):.1f})'); C='M0 4C-16 -22 -20 -52 -12 -88'; NL or P(C,None,ink,17.5/wk_); P(C,None,'#3f7d74',14); P('M-4 2C-19 -24 -23 -52 -15.6 -87',None,'#8fc0b0',2.2,.8)
    for a,b,c_,d in ((-19.5,-31,-6,-35),(-22.5,-56,-8.5,-57)): NL or P(f'M{a} {b}L{c_} {d}',None,ink,6.6); P(f'M{a+.8} {b}L{c_-.8} {d}',None,'#dcb35f',4)
    G('translate(-12 -88) rotate(9)'); P('M-9 4h18v-8h-18Z','#dcb35f',ink,1.6); P('M-17 -4Q0 -9 17 -4Q18 -10 13 -11H-13Q-18 -10 -17 -4Z','#dcb35f',ink,1.8); P('M-4.6 -11h9.2v-25h-9.2Z','#b4472f',ink,1.7); P('M-4.6 -15l9.2 -4M-4.6 -22l9.2 -4M-4.6 -29l9.2 -4',None,ink,1.1,.7); O(0,-39,6,5.4,'#dcb35f',ink,1.7); P('M-4 -42Q-16 -46 -18 -32',None,'#b4472f',1.8); P('M-20.5 -33h5.4l1.6 17h-8.6Z','#b4472f',ink,1.2); P('M-18.6 -30v12M-16.4 -30v12',None,'#7a2a1e',.9); E(); E()
    P('M-48 -58Q-58 -74 -70 -74Q-64 -64 -66 -56Q-74 -56 -80 -50Q-66 -48 -60 -40Q-62 -34 -66 -30Q-54 -30 -46 -36Z',BD,ink,2)      # 尾根的毛
    P('M-52 -32C-58 -60 -34 -64 -10 -59C8 -57 16 -66 24 -84L58 -74C56 -50 54 -38 44 -26C24 -15 -34 -14 -46 -22Q-51 -26 -52 -32Z',BD,ink,2.5); P('M-44 -24Q-10 -15 30 -22Q42 -26 46 -34',None,'#cdb894',2.6,.55); P('M-34 -56Q-14 -60 2 -55M-40 -50Q-30 -55 -20 -54',None,'#fff',2.4,.9); P('M-30 -44q4 5 9 4M-12 -40q4 5 9 4M6 -46q3 5 8 4',None,ink,1,.45)
    leg(-42,lg[2],0); leg(22,lg[0],0)
    P('M26 -62L22 -47L31 -50L32 -36L42 -46L49 -38L52 -52L60 -50L56 -66Z',FUR,ink,1.7); P('M34 -56l1 8M44 -57l1 9',None,ink,.9,.5)   # 胸毛
    G(f'translate(42 -78) rotate({math.degrees(o.get("tilt",0)):.1f})'); P('M-20 8Q0 20 20 9Q23 13 20 17Q0 28 -20 16Q-24 12 -20 8Z','#b4472f',ink,1.7); O(12,21,6,6,'#dcb35f',ink,1.6); P('M7 21.5h10M12 22v4',None,ink,1.1)
    u=o.get('up',0)
    def ear(x0,r_,far): G(f'translate({x0} -25) rotate({r_})'); P('M-11 3Q-12 -8 -5 -17Q0 -22 5 -17Q12 -8 11 3Q0 8 -11 3Z','#fcf8ec' if not far else '#eadfca'); P('M-11 3Q-12 -8 -5 -17Q0 -22 5 -17Q12 -8 11 3',None,'#cbb08e' if NL else ink,1.1 if NL else 2.3); P('M-5.5 0Q-6 -7 0 -12Q6 -7 5.5 0Q0 2.5 -5.5 0Z','#f0b3a0',None,1,.85); P('M-8.6 -12Q-5 -20 0 -20Q5 -20 8.6 -12Q0 -8.5 -8.6 -12Z',SOCK,ink,1); E()
    ear(17,16,1); P('M-29 -4C-31 -29 -10 -37 7 -34C24 -32 31 -20 33 -9C38 -5 38 5 31 8C21 17 -8 19 -22 11Q-28 6 -29 -4Z',BD,ink,2.5); ear(-12,-16,0)
    P('M-27 -6L-39 -6L-31 3L-41 9L-28 11L-33 20L-17 14',BD,ink,1.9); P('M-27 -5Q-23 4 -18 13',None,BD if 0 else '#f9f4e6',5)
    P('M12 -25q4.6 4.6 0 10.5q-4.6 -5.9 0 -10.5Z','#c8412f',ink,.9)
    O(34,-3.-u,3.5,2.8,ink); O(-9,7,6,3.8,'#f2a58f',op=.55); O(24,8,4.2,3.2,'#f2a58f',op=.5); e=o.get('eyes','open'); Q=2.6/wk_
    for ex in (0,19):
        ey=-6
        if e=='happy': P(f'M{ex-6} {ey+2}q6 -8 12 0',None,ink,Q)
        elif e=='closed': P(f'M{ex-6} {ey}h12',None,ink,Q)
        else: O(ex,ey,3.6,6.4,ink)
        if e=='angry': P(f'M{ex-7} {ey-11+(0 if ex<10 else 5)}l13 {5 if ex<10 else -5}',None,ink,Q)
    m=o.get('mouth','smile'); P('M11 4q5 6 10 1q4 4 8 -1' if m=='smile' else 'M18 6h10',None,ink,1.9/wk_) if m!='o' else O(23,7,3.6,4,ink)
    E(); E(); g.add(f'<g transform="translate({x} {y}) scale({k} {k})">'+''.join(out)+'</g>')
# ---------- 葫芦獾：圆胖、背大葫芦 ----------
def badger(g,x,y,h,o):
    """脸朝右。参数同 ferret，另有 gourd 葫芦晃(弧度)、puff 鼓肚子 0~1、mouth 可用 smile flat open"""
    k=h/185;out=[];ink=people.INK;wk_=people.wk;CR='#f6ecd6';FU='#94806f';DK='#463a36'
    def P(d,f=None,b=None,w=1,op=1): out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk_ if b==ink else 1):.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1): out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a:.2f}" ry="{b_:.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk_ if b else 1):.2f}" opacity="{op}"/>')
    G=lambda s:out.append(f'<g transform="{s}">');E=lambda:out.append('</g>');deg=math.degrees
    i=g.id();g.d.append(f'<filter id="{i}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="5 1.4"/></filter>');out.append(f'<ellipse cx="-4" cy="0" rx="66" ry="5" fill="#4a3428" opacity=".45" filter="url(#{i})"/>')
    def lin(a,b,c): q=g.id();g.d.append(f'<linearGradient id="{q}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>');return f'url(#{q})'
    BD=lin(mix(FU,'#fff0d0',.20),FU,mix(FU,'#3a2a28',.35));HD=lin('#fffaf0',CR,'#dfcdae');GD=lin('#f0bd62','#dd9a3e','#b9742c');lg=o.get('legs',(0,)*4);pf=o.get('puff',0)
    def leg(x0,dx,far):
        q=x0+dx;P(f'M{x0-11} -34H{x0+11}L{q+10} -6Q{q+17} -5 {q+17} 0H{q-11}Q{q-13} -5 {q-10} -9Z','#352b29' if far else DK);[P(f'M{q+4+j*5} -3.4l3.6 3.4h-5Z','#efe2c6') for j in range(3)]
    leg(-40,lg[3],1);leg(34,lg[1],1);G(f'translate(0 {o.get("bob",0)})')
    G(f'translate(-16 -84) rotate({deg(o.get("gourd",0)):.1f})')   # 葫芦
    P('M-5 -103Q-4 -112 -6 -116H6Q4 -112 5 -103Q26 -96 25 -76Q24 -64 13 -57Q42 -47 42 -18Q41 10 0 11Q-41 10 -42 -18Q-42 -47 -13 -57Q-24 -64 -25 -76Q-26 -96 -5 -103Z',GD);P('M-14 -92Q-20 -84 -18 -74M-30 -34Q-35 -22 -31 -8',None,'#ffe3a0',4,.75);P('M-6 -124h12l-1 9h-10Z','#6b4630');P('M-15 -60Q0 -53 15 -60L14 -53Q0 -47 -14 -53Z','#b4472f');P('M-12 -54Q-24 -24 -12 10M12 -54Q24 -24 12 10',None,'#b4472f',3.4);P('M-9 -42h18v32h-18Z','#f5d973');P('M-3 -36q6 3 1 7q-5 4 2 8M-3 -16h6',None,'#b4472f',2);E()
    P('M-58 -44Q-74 -48 -84 -40Q-74 -38 -78 -30Q-66 -30 -56 -32Z',FU)
    G(f'translate(0 -50) scale({1+.06*pf:.3f} {1+.12*pf:.3f}) translate(0 50)');P('M-62 -40C-66 -76 -36 -88 -4 -86C20 -86 42 -80 52 -62C60 -44 50 -24 34 -20C10 -12 -34 -12 -50 -20Q-60 -26 -62 -40Z',BD);P('M-60 -34C-58 -22 -44 -14 -20 -13.5C10 -12 34 -16 44 -26Q30 -24 26 -30L18 -22L8 -30L-2 -22L-12 -30L-22 -22L-32 -31L-42 -24L-52 -34Z',DK);P('M-30 -82Q-40 -50 -24 -14',None,'#b4472f',6);P('M-50 -62Q-46 -72 -36 -77',None,'#c9b7a2',2.6,.8);[P(f'M{a} {b}q5 5 11 3',None,mix(FU,'#2a1c1c',.5),1.3,.8) for a,b in((-8,-62),(-14,-44),(8,-50))];E()
    leg(-50,lg[2],0);leg(18,lg[0],0);P('M26 -64L20 -46L31 -50L34 -34L44 -46L54 -36L56 -54L66 -54L58 -70Z',CR)
    G(f'translate(46 -80) rotate({deg(o.get("tilt",0)):.1f})')
    for x0 in(20,-18):O(x0,-30,9.5,10,DK);O(x0,-28.5,5,5.4,'#c98f7c')
    P('M-36 -2C-38 -27 -15 -37 5 -35C24 -33 34 -20 37 -8C43 -4 43 7 35 10C22 20 -12 21 -28 12Q-35 8 -36 -2Z',HD);P('M-34 -4L-48 -2L-38 6L-48 14L-32 14L-34 24L-18 16Z',CR)
    P('M-24 -27Q-12 -35 -8 -34Q-5 -20 2 -6Q6 6 -4 9Q-16 8 -20 -6Q-25 -18 -24 -27Z',DK);P('M14 -33.6Q24 -30 29 -22Q30 -10 27 -2Q22 6 16 0Q11 -10 11 -22Q11 -30 14 -33.6Z',DK)   # 脸上两道黑
    u=o.get('up',0);O(38,-3-u,4.4,3.4,ink);O(-18,13,6,3.6,'#f2a58f',op=.5);e=o.get('eyes','open');W='#fff6e2'
    for ex in(-7,20):
        ey=-8
        if e=='happy':P(f'M{ex-5.5} {ey+2}q5.5 -8 11 0',None,W,3)
        elif e=='closed':P(f'M{ex-5.5} {ey}h11',None,W,3)
        elif e=='dizzy':P(f'M{ex-4.5} {ey-4.5}l9 9M{ex+4.5} {ey-4.5}l-9 9',None,W,3)
        elif e=='strain':P(f'M{ex-4} {ey-5}L{ex+4} {ey}L{ex-4} {ey+5}' if ex<0 else f'M{ex+4} {ey-5}L{ex-4} {ey}L{ex+4} {ey+5}',None,W,3)
        else:O(ex,ey,5.4,6.8,'#f5bb3a');O(ex+1,ey,2.8,4.4,'#1d1516');O(ex+2,ey-2,1.1,1.4,'#fff')
        if e=='angry':P('M-14.5 -17.5L-1.6 -11.6L-5 -19H-14Z' if ex<0 else f'M{ex-8} {ey-3}L{ex+8} {ey-8}V{ey-10}H{ex-8}Z',DK)
    m=o.get('mouth','flat')
    if m=='open':P('M14 8Q26 4 37 8Q38 22 27 24Q15 23 14 8Z','#6b2420');P('M18 17Q26 13 34 17Q32 23 26 23Q20 22 18 17Z','#e0684e')
    elif m=='smile':P('M14 7q6 6 11 1q4 4 9 -1',None,ink,1.9/wk_)
    else:P('M17 10q8 -4 15 0',None,ink,1.9/wk_)
    E();E();g.add(f'<g transform="translate({x} {y}) scale({k} {k})">'+''.join(out)+'</g>')
# ---------- 去描边、出图 ----------
def bare(t,soft=False):
    """填色的块不要黑边；soft：白毛叠白毛留一道很淡的米褐色"""
    def f(k):
        e=k.group(0);fl=re.search(r'fill="([^"]*)"',e)[1]
        if fl=='none' or people.INK not in e or fl==people.INK:return e
        s=soft and(fl.startswith('url') or fl.lower()>'#e');return re.sub(r'stroke="%s" stroke-width="[^"]*"'%people.INK,'stroke="#cbb08e" stroke-width="1.1"' if s else 'stroke="none"',e)
    return re.sub(r'<(?:path|ellipse)[^>]*>',f,t)
CW,CH,FX,FY=520,460,260,444     # 画布和脚底的位置
DRAW=dict(ferret=ferret,badger=badger);SIZE=dict(ferret=.86,badger=.98);_c={}   # 新宠物在这两张表里登记
def image(kind,o,sc=3.2):
    """kind：DRAW 里的宠物名，或 people.CAST 里的人名。返回 RGBA 预乘"""
    key=(kind,repr(sorted((k,getattr(v,'__name__',v)) for k,v in o.items() if k!='t')),sc)
    if key in _c:return _c[key]
    g=Ink(1)
    if kind in DRAW:DRAW[kind](g,FX,FY,300,o)
    else:o=dict(people.LOOK.get(kind,{}),**o);(rig.person_rig if 'rig' in o else people.person)(g,FX,FY,300,1,kind,o)
    b=[bare(x,kind=='ferret') for x in g.o] if NL else g.o
    if o.get('air'):b=[re.sub(r'<ellipse[^>]*filter="[^>]*>','',x,count=1) for x in b]   # 离了地，脚底那团影子不要
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(CW*sc)}" height="{round(CH*sc)}" viewBox="0 0 {CW} {CH}"><defs>{"".join(g.d)}</defs>{"".join(b)}</svg>'
    q=cv2.imdecode(np.frombuffer(subprocess.run(['rsvg-convert','--unlimited'],input=s.encode(),capture_output=True,check=True).stdout,np.uint8),-1).astype(F)/255;q=np.ascontiguousarray(q[...,[2,1,0,3]]);q[...,:3]*=q[...,3:]
    if len(_c)>40:_c.clear()
    _c[key]=q;return q
# ---------- 动作 ----------
def body(t,d=0.,wk=0.,armR=.10,armL=-.05,eR=None,eL=None,lean=0.,tilt=0.,hy=0.,hx=0.,wind=.5,fR='open',fL='open',**o):
    """小人的一帧。d 走过的米数，wk 0~1 走没走；手臂用弧度，负的往前抬，-1.5 平举；eR eL 是肘；eyes mouth look brow sweat handR 这些照旧直接传"""
    STEP=.34;st=STEP/2/MPU;p=math.pi*d/STEP;c=math.cos(p);br=math.sin(t*2.1);bob=-math.cos(2*(p-.30));sw=.46*wk
    def foot(q):
        u=(d/(2*STEP)+q*.5)%1
        if u<.5:x,y=st*(1-4*u),0.
        else:h=(u-.5)*2;x,y=-st*math.cos(math.pi*h),-8.5*math.sin(math.pi*h)
        return round(13*(1-wk)*(1 if q else -1)+wk*x,1),round(wk*y,1)
    free=lambda a:max(0.,1-max(0.,abs(a)-.35)/.5);aR=armR+sw*c*free(armR);aL=armL-sw*c*free(armL);df=lambda a:-.30-.2*wk if abs(a)<.5 else -.12;eR=df(armR) if eR is None else eR;eL=df(armL) if eL is None else eL
    R=dict(hf=1,face=0,hx_=1.,hy_=1.,stR=1.,stL=1.,lean=lean+.05*wk,tilt=tilt+.025*math.sin(2*p+.8)*wk+.012*br*(1-wk),hy=hy+.7*br*(1-wk)+(1.8-1.6*bob)*wk,hx=hx,sR=aR-eR*.5,eR=eR,sL=aL-eL*.5,eL=eL,iR=aR,iL=aL,fA=foot(0),fB=foot(1),hem=4*wind+1.6*math.sin(2*p)*wk);T=[]
    for k in(0,1):
        P=[];X,Y=(-20,-66) if k==0 else(-15,-66)
        for j in range(6):a=.9*wind*(.5+.12*j)+.25*math.sin(t*5-j*.8+k*1.3)*(j/5);P.append((X,Y));X-=8*math.sin(a)+.8;Y+=8*math.cos(a)
        T.append(P)
    R['tail']=T;w=lambda q:math.sin(t*q);SC.update(a=4*w(6.1),b=4*w(6.1-.0)+3*math.sin(t*6.1-1.2));o.setdefault('flut',round(t,3));return dict(o,rig=R,fR=fR,fL=fL,t=t)
def trot(t,d=0.,wk=0.,**o):
    """宠物的一帧：d 走过的米数，wk 0~1"""
    C=.46;a=13*wk;p=2*math.pi*d/C;L=[]
    for q in(0,.5,.5,0):u=(d/C+q)%1;L.append(round(a*(1-4*u) if u<.5 else -a*math.cos(math.pi*(u-.5)*2),1))
    o.setdefault('tail',round(.06*math.sin(p-.8)*wk+.03*math.sin(t*2.4),3));o.setdefault('bob',round(-2.2*abs(math.sin(p))*wk+.6*math.sin(t*2.6)*(1-wk),2));return dict(o,legs=tuple(L))
