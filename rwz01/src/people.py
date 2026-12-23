# -*- coding: utf-8 -*-
"""前几集的圆头小人，一模一样的脸型、五官、身形和动作参数，矢量重画。只收拾三处：线细一点换深褐色，衣服有褶子，头发两笔亮光。
人高 1.75 米，画在 420×340 的格子里，脚底中心 (210,328)。o 里的参数跟旧引擎 scene3d.js 的 person 相同"""
from ink import *
INK='#33282b'; WHITE='#fffdf4'; wk=.82
CAST=dict( # 定妆：颜色跟已播的集一致，不要改
 you=dict(cloth='#8a7f6c',light='#a99d86',belt='#5a4a3c',hair='#30383e',tie='#9c8f78'),
 wan=dict(cloth='#c49a4a',light='#dbb76a',belt='#6b4a2e',hair='#4a3a30',tie='#6b4a2e'),
 han0=dict(cloth='#a9a291',light='#c7c0ae',belt='#4b3f36',hair='#30383e',tie='#4b3f36'),      # 韩立进谷前
 han=dict(cloth='#c9a640',light='#e0c46a',belt='#6b5328',hair='#30383e',tie='#6b5328'),       # 韩立穿黄衫
 qing=dict(cloth='#56606c',light='#76808c',belt='#2f4a48',hair='#2b2f33',tie='#3f8a80'),
 dizi=dict(cloth='#b8994c',light='#d2b56c',belt='#5a4426',hair='#2b2f33',tie='#5a4426'),      # 谷里弟子，黄衫
 zhishi=dict(cloth='#8f8360',light='#aa9e7a',belt='#4b3f2a',hair='#3a3530',tie='#4b3f2a'),
 jie=dict(cloth='#d3b264',light='#ecd9a0',belt='#7fa79a',hair='#2a2528',tie='#c06a5e'),          # 炼丹房师姐
 meng=dict(cloth='#b8994c',light='#d2b56c',belt='#7a3f30',hair='#2b2f33',tie='#7a3f30'),       # 孟师兄
 shou=dict(cloth='#b8994c',light='#d2b56c',belt='#3f5a58',hair='#2b2f33',tie='#3f5a58'),       # 守门师兄
 zhou=dict(cloth='#4f6f78',light='#7f9fa4',belt='#2c3a40',hair='#2b2d31',tie='#2c3a40'),       # 周师兄
 huo=dict(cloth='#7d8a72',light='#a3ad92',belt='#4a4538',hair='#3a3530',tie='#4a4538'),        # 茶摊伙计
 cun=dict(cloth='#8c6a5c',light='#b08f7e',belt='#4a3830',hair='#37322f',tie='#4a3830'),        # 过路人
 pu=dict(cloth='#7a5a6a',light='#a3808f',belt='#3a2c34',hair='#6d6a66',tie='#3a2c34'),         # 符铺掌柜
 lao=dict(cloth='#86683a',light='#a5875a',belt='#4a3a22',hair='#b4b3ab',tie='#c59549'))
def person(g,x,y,h,fl,c,o):
    """x,y 脚底；h 身高（格子单位）；fl 朝右 1 朝左 -1"""
    c=CAST[c] if isinstance(c,str) else c; k=h/185; out=[]; ink=INK; t=o.get('t',0)
    def P(d,f=None,b=None,w=1,op=1): out.append(f'<path d="{d}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b==ink else 1):.2f}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f=None,b=None,w=1,op=1): out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{max(.1,a):.2f}" ry="{max(.1,b_):.2f}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w*(wk if b else 1):.2f}" opacity="{op}"/>')
    G=lambda s:out.append(f'<g transform="{s}">'); E=lambda:out.append('</g>'); deg=lambda a:a*57.29578
    def cl(a,b,x0,y0,x1,y1): i=g.id(); g.d.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'); return f'url(#{i})'
    pt=(P,O,ink,G,E)
    if o.get('contact',1) and not o.get('rot'): i=g.id(); g.d.append(f'<filter id="{i}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="5 1.4"/></filter>'); out.append(f'<ellipse cx="3" cy="0" rx="{42 if not o.get("sit") else 48}" ry="5" fill="#2b3a3c" opacity=".5" filter="url(#{i})"/>')
    G(f'translate({o.get("dx",0)} {o.get("dy",0)}) rotate({deg(o.get("rot",0)+o.get("lean",0)):.2f})'); st=math.sin(t*10) if o.get('walk') else 0
    if o.get('sit'): # 盘腿
        G('translate(0 30)'); P('M-36 -44Q-12 -30 0 -37Q12 -30 36 -44Q44 -31 32 -23Q0 -15 -32 -23Q-44 -31 -36 -44Z',o.get('pants','#4a4540'),ink,3); O(-31,-29,9,6,ink); O(31,-29,9,6,ink)
    elif o.get('chair'): # 坐凳子，侧坐；座面约在脚底上 40（0.4 米）
        G('translate(0 19)')
        for j in (-1,1): P(f'M{j*7} -60L{34+j*4} -54L{34+j*5} -23',None,ink,7/wk); O(38+j*5,-23,10,5,ink); P(f'M{29+j*5} -19.6h19',None,'#e4d9c0',1.4)
    else:
        G(f'translate(0 {-abs(math.cos(t*10))*4 if o.get("walk") else 0:.2f})')
        for j in (-1,1): u=o.get('legs',13)*j+st*j*18; P(f'M{j*9} -57L{u*.7:.1f} -29L{u:.1f} -4',None,ink,7/wk); O(u+j*3,-4,10,5,ink); P(f'M{u+j*3-9:.1f} -1.4h19',None,'#e4d9c0',1.4)
    if o.get('back'): o['back'](*pt)
    L=cl(mix(c['light'],'#fff0c8',.22),mix(c['light'],c['cloth'],.35),-10,0,8,36); cuff=mix(c['light'],'#fff6dc',.45)
    na=o.get('rear') and o.get('over'); P0,O0=P,O
    if na: P=lambda *a,**k:None; O=lambda *a,**k:None
    def finger(): P('M3 39q4 1 4 3M2 43q4 1 5 2',None,ink,.9,.6)
    G(f'translate(16 -89) rotate({deg(o.get("armR",.18)):.2f})'); P('M-8 -4L10 1L12 36H-12Z',L,ink,2); P('M-2 6Q2 18 -2 30M5 8Q8 18 6 30',None,ink,1,.55); P('M-11.4 30L11.7 30.6L12 36H-12Z',cuff,ink,1.2); O(1,42,7,8,WHITE,ink,2); finger()
    if o.get('handR'): o['handR'](*pt)
    E()
    P,O=P0,O0
    P('M-20 -97Q0 -109 17 -96L19 -72L29 -40Q0 -32 -29 -40L-20 -72Z',c['light'],ink,2.5); P('M-17 -92L12 -71L19 -41L-26 -40L-19 -75Z',cl(mix(c['cloth'],'#fff0c8',.14),mix(c['cloth'],'#2a2026',.14),-10,-90,10,-38)); P('M-20 -97Q-26 -70 -29 -40L-22 -41Q-20 -70 -15 -95Z','#fff0cd',None,1,.45)
    P('M-12 -61Q-14 -50 -17 -41M-4 -61Q-4 -50 -5 -40M5 -61Q8 -50 10 -40M13 -62Q18 -50 21 -42',None,ink,1.1,.6); P('M-14 -93Q-6 -80 10 -72M12 -95Q8 -84 0 -78',None,mix(c['light'],'#fff6dc',.5),2.4); P('M-28 -42Q0 -34 28 -42',None,mix(c['light'],'#fff6dc',.4),1.3,.9)
    if o.get('front'): o['front'](*pt)
    P('M-21 -70h43v8h-43Z',c['belt'],ink,1.8); P('M-20 -67.4h41',None,mix(c['belt'],'#fff0c8',.4),.9,.8)
    if o.get('beltItems'): o['beltItems'](*pt)
    if na: P=lambda *a,**k:None; O=lambda *a,**k:None
    G(f'translate(-17 -89) rotate({deg(o.get("armL",-.18)):.2f})'); P('M-9 0Q-14 12 -8 35L10 34L8 2Z',L,ink,2); P('M-5 8Q-7 18 -4 29M2 9Q4 18 2 29',None,ink,1,.55); P('M-9 29L9.4 28.6L10 34L-8 35Z',cuff,ink,1.2); O(1,42,7,8,WHITE,ink,2); finger()
    if o.get('handL'): o['handL'](*pt)
    E()
    P,O=P0,O0
    G(f'translate(0 -135) rotate({deg(o.get("tilt",0)):.2f})'); O(-12,-43,16,14,c['hair'],ink,2); hl='#8d938f' if c['hair']<'#8' else '#efeee6'; P('M-22 -46Q-14 -56 -4 -50M-23 -41Q-12 -50 0 -44',None,hl,1,.7); P('M-27 -38h30v7h-30Z',c['tie'],ink,2)
    i=g.id(); g.d.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="46" fx="-14" fy="-14"><stop offset="0" stop-color="#fffdf4"/><stop offset=".7" stop-color="#f5f1e4"/><stop offset="1" stop-color="#e2d3b8"/></radialGradient>'); O(0,0,41,40,f'url(#{i})',ink,2.6)
    if o.get('red'): O(0,0,40,39,'#d8412f',op=.42*o['red'])
    P('M-40 8C-53 -44 9 -60 36 -22Q18 -21 13 -32Q-6 -17 -27 -20L-34 6Z',c['hair'],ink,2); P('M-37 -8C-34 -30 -12 -42 12 -38M-36 0C-35 -22 -18 -34 4 -33M24 -29C20 -33 14 -36 8 -37',None,hl,1.1,.65); O(-36,8,6,7,WHITE,ink,1.8); P('M-39 5q4 -3 5 1t-2 5',None,ink,.9,.6)
    if o.get('rear'): O(0,0,41,40,c['hair'],ink,2.6); P('M-30 -20C-20 4 18 4 30 -18M-34 -4C-20 18 20 18 34 -2M-26 16C-12 28 14 28 26 16',None,hl,1.2,.6)
    lx,ly=o.get('look',(0,0)); e='none' if o.get('rear') else o.get('eyes','open'); b=-1 if e=='angry' else o.get('brow',0); Q=2.6/wk
    if o.get('blush',1) and not o.get('rear'): O(-18,14,6,4,'#f2a58f',op=.45); O(34,14,5,4,'#f2a58f',op=.45)
    for u in () if o.get('rear') else (-3,26):
        ex,ey=u+lx,4+ly
        if e=='closed': P(f'M{ex-6} {ey}h12',None,ink,Q)
        elif e=='happy': P(f'M{ex-6} {ey+2}q6 -8 12 0',None,ink,Q)
        elif e=='half': P(f'M{ex-7} {ey-3}h14',None,ink,Q); O(ex,ey+1,3,2.6,ink)
        elif e=='wide': O(ex,ey,5,8,'#fff',ink,1.6); O(ex+lx*.3,ey+ly*.3,2.6,3.4,ink)
        elif e=='strain': P(f'M{ex-5} {ey-5}L{ex+5} {ey}L{ex-5} {ey+5}' if u<0 else f'M{ex+5} {ey-5}L{ex-5} {ey}L{ex+5} {ey+5}',None,ink,Q)
        else: O(ex,ey,3.4,6.6,ink)
        if b: P(f'M{u-7} -11l13 {(-b if u<0 else b)*5}',None,ink,Q)
    m='none' if o.get('rear') else o.get('mouth','flat')
    if m=='flat': P('M8 22h10',None,ink,2.2/wk)
    elif m=='o': O(13,22,4,4.5,ink)
    elif m=='smile': P('M6 19q7 7 14 0',None,ink,2.4/wk)
    elif m=='grin': P('M2 16Q13 34 26 16Z','#7a3b32',ink,2)
    elif m=='frown': P('M5 24q8 -6 16 0',None,ink,2.4/wk)
    elif m=='teeth': P('M2 17h23v9h-23Z',WHITE,ink,1.8); P('M2 21.5h23M8 17v9M13.5 17v9M19 17v9',None,ink,1)
    elif m=='talk': O(13,21,4,1+4*o.get('open',abs(math.sin(t*15))),ink)
    if o.get('sweat'): P('M-30 -4Q-38 10 -30 13Q-23 12 -30 -4','#8fc8d1',ink,1.4)
    if o.get('faceExtra'): o['faceExtra'](*pt)
    E()
    if o.get('over'): o['over'](*pt)
    E(); E(); g.add(f'<g transform="translate({x} {y}) scale({k*fl} {k})">'+''.join(out)+'</g>')
# ---------- 签名道具（按名字用，见 LOOK） ----------
def patch(P,O,ink,G,E): P('M-12 -60h12v11h-12Z','#855348',ink,1.4); P('M-10 -58l8 7M-2 -58l-8 7',None,'#e7c9a0',1); P('M6 -54h9v8h-9Z','#855348',ink,1.2)
def broom(P,O,ink,G,E): G('translate(2 46) rotate(-20)'); P('M-2 -40h4v100h-4Z','#b08a54',ink,1.4); P('M-14 58L14 58L22 96L-22 96Z','#c9ad6e',ink,1.6); [P(f'M{-10+i*5} 62L{-17+i*8.5} 94',None,'#7a5a34',1) for i in range(5)]; P('M-14 64h28',None,'#7a3f2c',2.4); E()
def wave(P,O,ink,G,E): [P(f'M{x} {y}q5 4 0 8q-5 4 0 8',None,'#5fb0a3',2.2) for x,y in ((-15,-88),(4,-84),(-8,-56),(10,-52))]; P('M-22 -45Q0 -40 24 -45',None,'#5fb0a3',2.4)
def goat(P,O,ink,G,E): P('M8 30Q15 34 22 30Q22 42 15 55Q9 43 8 30Z','#2b2f33',ink,1.4); P('M12 13Q4 13 -1 20M18 13Q25 13 30 19',None,'#2b2f33',2.2)
def sheath(P,O,ink,G,E):
    P('M-18 -66L-52 -38L-47 -32L-13 -60Z','#4a3029',ink,2); P('M-40 -48l7 7',None,'#c9a661',3); P('M-26 -171Q-44 -178 -58 -170Q-66 -166 -74 -172Q-66 -158 -54 -160Q-42 -164 -28 -162Z','#4fa294',ink,1.6); P('M-27 -166Q-42 -162 -52 -150Q-60 -144 -66 -146Q-58 -136 -46 -144Q-38 -152 -26 -158Z','#4fa294',ink,1.6)
def hilt(P,O,ink,G,E): P('M-5 34L6 34L4 52L-4 52Z','#3b2a27',ink,1.5); O(0,54,4,3.2,'#d8b56c',ink,1.3)
def bundle(P,O,ink,G,E): G('translate(-22 -80) rotate(-7)'); O(-10,-6,44,40,'#5b6f8a',ink,2.4); P('M-40 -14Q-10 4 22 -18M-34 8Q-14 18 8 6',None,'#7e93ad',2); P('M14 -40q16 -14 24 0q-8 10 -24 0','#5b6f8a',ink,1.8); E()
def strap(P,O,ink,G,E): P('M-25 -96L18 -42',None,'#3f4f66',5)
def pouches(n=4):
    def f(P,O,ink,G,E):
        for i in range(n): G(f'translate({-14+i*9} -62) rotate({(i-n/2)*6})'); P('M-5 0Q-8 12 0 15Q8 12 5 0Z',['#6f5b46','#5c6e6a','#7b5a4a','#4f5a62','#7a6a3e'][i%5],ink,1.4); P('M-4 1h8',None,'#d9c79a',1.4); E()
    return f
def longhair(P,O,ink,G,E): P('M-44 -140Q-58 -112 -50 -84Q-46 -58 -56 -34Q-36 -40 -28 -62Q-22 -96 -20 -130Z','#2a2528',ink,2); P('M-44 -124Q-50 -100 -44 -76M-36 -120Q-40 -90 -38 -60',None,'#8d938f',1,.6); P('M-52 -78h22',None,'#c06a5e',3)
def flowers(P,O,ink,G,E):
    for x,y in ((-30,-30),(-20,-40)): [O(x+5*math.cos(k*1.257),y+5*math.sin(k*1.257),3.6,3.6,'#e88f86','#8a3f3a',.9) for k in range(5)]; O(x,y,2.6,2.6,'#f6dc8a')
def moust(P,O,ink,G,E): P('M12 14Q5 13 0 18M18 14Q25 13 30 18',None,'#2b2f33',2)
def sword(P,O,ink,G,E): P('M-22 -74L-50 -24L-45 -21L-16 -70Z','#4a3a30',ink,2); P('M-22 -80L-10 -74L-14 -67L-26 -73Z','#c9a661',ink,1.6); P('M-17 -80L-10 -92',None,'#3b2a27',5)
def vase(P,O,ink,G,E): P('M-4 34h9v5q6 4 6 12q0 9 -10 9t-10 -9q0 -8 5 -12Z','#f3efe2',ink,1.6); P('M-5 33h11',None,'#c4503a',3.4)
def _n(f,name): f.__name__=name; return f
def blade(n,ang=-70): # 刀：n 出鞘几成，ang 刀尖朝向
    def f(P,O,ink,G,E): G(f'translate(1 44) rotate({ang})'); L=96*n; P('M-4 -18h9v18h-9Z','#3b2a27',ink,1.5); P('M-9 -2h19v5h-19Z','#d8b56c',ink,1.3); n>.02 and (P(f'M-4 3H6L{6-n*2:.1f} {3+L*.82:.1f}L{-4+n*1:.1f} {3+L:.1f}Z','#e9f1f0',ink,1.6),P(f'M3.5 5L{3.5-n*1.5:.1f} {L*.82:.1f}',None,'#9fb7bb',1.4)); E()
    return _n(f,f'blade{n:.2f}_{ang}')
def hold(k,n=1): # 手里托着东西
    def f(P,O,ink,G,E):
        for i in range(n):
            x=1+(i-(n-1)/2)*9; y=54-(i%2)*3
            if k=='peach': O(x,y+3,9,9,'#f2a58f',ink,1.6); P(f'M{x+1} {y-5}q3 8 0 15',None,'#c96a55',1.2); P(f'M{x} {y-6}q8 -8 12 -2q-6 5 -12 2','#7fa65a',ink,1.1)
            elif k=='stone': P(f'M{x-6} {y}L{x-2} {y-6}L{x+5} {y-5}L{x+7} {y+2}L{x} {y+7}Z','#a9dde0',ink,1.4); P(f'M{x-2} {y-6}L{x} {y+1}L{x+7} {y+2}M{x} {y+1}L{x-6} {y}',None,'#eafcfb',1)
            elif k=='bowl': P(f'M{x-13} {y-4}h26q-2 14 -13 14t-13 -14Z','#f3efe2',ink,1.6); O(x,y-4,13,4,'#fffaf0',ink,1.4); O(x,y-7,9,5,'#fff',ink,1)
    return _n(f,k+str(n))
def fing(n): # 竖起 n 根指头
    def f(P,O,ink,G,E): [(P(f'M{-6+i*(14/max(1,n-1))} 44L{-10+i*(22/max(1,n-1))} {60-abs(i-(n-1)/2)*2}',None,ink,8.2),P(f'M{-6+i*(14/max(1,n-1))} 43L{-10+i*(22/max(1,n-1))} {60-abs(i-(n-1)/2)*2}',None,WHITE,4.6)) for i in range(n)]; O(1,43,7,7,WHITE)
    return _n(f,f'fing{n}')
def mark(P,O,ink,G,E): patch(P,O,ink,G,E); P('M-20 -99L18 -99L4 -64L-8 -66Z','#f8ead8',ink,1.6); P('M-17 -88Q0 -78 14 -89',None,'#c23340',6.5,.9); P('M-13 -80Q0 -71 9 -81',None,'#8a2a4a',3.6,.8); P('M-15 -91Q0 -82 12 -92',None,'#e88a86',1.4,.9)
def scarf(P,O,ink,G,E): P('M-26 -171Q-44 -178 -58 -170Q-66 -166 -74 -172Q-66 -158 -54 -160Q-42 -164 -28 -162Z','#4fa294',ink,1.6); P('M-27 -166Q-42 -162 -52 -150Q-60 -144 -66 -146Q-58 -136 -46 -144Q-38 -152 -26 -158Z','#4fa294',ink,1.6)
def drawk(n): # 拔到一半的刀：柄、露出来的刀身、还套在鞘里的那截
    def f(P,O,ink,G,E): G('translate(1 44) rotate(52)'); L=62*n; P('M-4 -20h9v20h-9Z','#3b2a27',ink,1.5); L>2 and (P(f'M-4 2H6V{L+6:.1f}H-4Z','#eef6f5',ink,1.5),P(f'M3 4V{L+4:.1f}',None,'#9fb7bb',1.3)); P(f'M-6 {L+4:.1f}h14l-2 {60-L*.5:.1f}h-9Z','#4a3029',ink,1.8); P(f'M-6 {L+6:.1f}h14',None,'#c9a661',3); P('M-9 -2h19v5h-19Z','#d8b56c',ink,1.3); E()
    return _n(f,f'drawk{n:.1f}')
def glowhand(P,O,ink,G,E): # 背着手：左手握着右胳膊，右手缩在袖子里，袖口漏光
    P('M-18 -95Q-40 -86 -35 -64Q-30 -54 -14 -56L8 -58L6 -70L-14 -72L-8 -90Z','#dcbf5f',ink,2.3); P('M-30 -80Q-30 -68 -20 -64M-24 -86Q-24 -74 -12 -68',None,ink,1,.55); O(9,-63,7.5,8,WHITE,ink,2); P('M8 -67q5 0 6 3M8 -62q5 0 6 2',None,ink,1,.7)
    O(-17,-46,17,14,'#ffd85a',op=.35); P('M17 -95Q42 -84 36 -58Q32 -44 14 -44L-11 -37L-17 -54L10 -62Q14 -64 12 -72L6 -90Z','#e6cb70',ink,2.3); P('M30 -78Q30 -62 18 -56M24 -86Q26 -72 18 -64',None,ink,1,.55); P('M-5 -58.4L1 -41.2',None,mix('#e6cb70','#fff6dc',.5),3)
    P('M-11 -37L-17 -54Q-22 -51 -21 -44Q-18 -37 -11 -37Z','#fffbe0','#e09a35',1.8); P('M-24 -50L-35 -54M-25 -44L-38 -42M-22 -38L-31 -30',None,'#ffe070',2.2,.95)
LOOK=dict(jie=dict(back=longhair,faceExtra=flowers),meng=dict(faceExtra=moust),shou=dict(back=sword),you=dict(front=patch),wan=dict(back=bundle,front=strap),qing=dict(front=wave,faceExtra=goat,back=sheath),han=dict(beltItems=pouches(4)),han0=dict(beltItems=pouches(4)))
