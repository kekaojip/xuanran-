# -*- coding: utf-8 -*-
"""第8集《万人皆师》镜头表。python3 film8.py n | grid 文件 起 止 隔 | at 文件 秒… | one 文件 秒 | seg 起帧 止帧 文件"""
from sets8 import *
import lib6, kit
lib6.SETS6 = SETS8
OPEN = os.path.exists('open.txt') if 'os' in dir() else __import__('os').path.exists('open.txt')  # 只渲新开头
_tk = tk
def tk(b0, *a, **k): return (lambda fn: fn) if OPEN and b0 >= 22 else _tk(b0, *a, **k)
_p6 = lib6.prep
def prep8(S):
    _p6(S); tian7(S)
    if 'gao' not in S:
        def gao(g): # 山门告示：木框里一张纸
            g.shp(R4(10, 10, 310, 420), '#7a4d34', 4, '#33211a'); g.shp(R4(26, 26, 294, 404), '#f3e8c8', 2, '#6b5a48')
            for i, l in enumerate(('告 示', '门内小比', '炼气一至四层', '单独一组', '前八 赏灵石', '前三 住洞府', '头名 上品法器')):
                g.add(f'<text x="160" y="{80+i*50}" {SF} font-size="{40 if i==0 else 30}" text-anchor="middle" fill="{"#a8321f" if i==0 else "#3a3028"}">{l}</text>')
            g.ln(np.array([[40., 410], [40, 520]]), 10, '#6b4a2e', 1, 0, 0); g.ln(np.array([[280., 410], [280, 520]]), 10, '#6b4a2e', 1, 0, 0)
        S['gao'] = (bake('gao8', 320, 520, gao, 2), 1.3, 2.1)
        S['ba'] = (bake('ba8', 160, 300, lambda g: (g.ln(np.array([[80., 120], [80, 300]]), 14, '#6b4a2e', 1, 0, 0), g.shp(El(80, 70, 66, 66), '#c9975c', 3, '#4a2f1c'), g.ln(El(80, 70, 44, 44), 5, '#a8321f', 1, 0, 0), g.ln(El(80, 70, 20, 20), 5, '#a8321f', 1, 0, 0), g.fill(El(80, 70, 7, 7), '#a8321f')), 2), .7, 1.3)
        S['coin'] = (bake('coin8', 60, 60, lambda g: (g.shp(El(30, 30, 26, 26), '#d8b56c', 2.4, '#6b4a22'), g.shp(np.array([[22., 22], [38, 22], [38, 38], [22, 38]]), '#f3e8cc', 1.6, '#6b4a22')), 3), .14, .14)
        S['dun'] = (bake('dun8', 120, 140, lambda g: (g.shp(cr([[10, 10, 1], [110, 10, 1], [104, 80], [60, 132, 1], [16, 80]], 4, True), '#8a9aa0', 3, '#2f3a3e'), g.ln(cr([[60, 18], [60, 120]], 3), 3, '#5f6f74', .8)), 3), .42, .49)
        S['cush'] = (bake('cush', 120, 52, cushion, 2), .95, .41); S['lamp'] = (bake('oillamp', 80, 96, lampdraw, 3), .30, .36)
        S['xia'] = (bake('xia8', 180, 70, lambda g: (g.shp(R4(6, 10, 174, 62), '#5a3f6e', 3, '#2a1f30'), g.ln(np.array([[14., 36], [166, 36]]), 3, '#d4a84a', 1, 0, 0)), 3), .5, .2)
lib6.prep = prep8
SANS = None
# ---------- 常用 ----------
def R_(x, y, z, tx, ty, tz, f, px=650.): # 镜头不许贴脸：离看的点至少能装下 px 高的人
    d = math.dist((x, y, z), (tx, ty, tz)); m = f*1.75/px
    if d < m: k = m/d; x, y, z = tx+(x-tx)*k, ty+(y-ty)*k*.6, tz+(z-tz)*k
    return look_at(x, y, z, tx, ty, tz, f)
TH = 0.
def M(c, who, x, z, **o): c.M(who, x, z, **dict(dict(eyes='open', mouth='flat'), **o))
def gl_(F, J, x, y, z, r, a=.5, c=QI): p, k = J(x, y, z); F.glow(*p, k*r, c, a)
def knife(c, x, y, z, r=0., flip=True, s=1.15, key=-.14): t, a, b = c.S['dao']; a *= s; b *= s; c.w.bill(t, x, z, a, b, c.cam, y=y-b/2, fl=32, key=key, rot=r, piv=(0, b/2), flip=flip, out=c.out, L=(1.05, 0))
def ktrail(F, J, f, t, n=14, dt=.016, w=.13, a=.85): P = [J(*f(t-j*dt))[0] for j in range(n, -1, -1)]; k = J(*f(t))[1]; F.rib(P, k*w, (84, 150, 40), .72*a, False, ta=.95, tb=.05); F.rib(P, k*w*.42, (190, 245, 205), .95*a, False, ta=.95, tb=.05)
def jolt(c, t0, amp, k=8.):
    s = c.T-t0; 0 <= s < .6 and c.post(lambda V: V.out.__setitem__(slice(None), cv2.warpAffine(V.out, np.float32([[1, 0, amp*math.exp(-s*k)*math.sin(int(c.T*25)*2.4)], [0, 1, amp*.8*math.exp(-s*k)*math.sin(int(c.T*25)*3.1+1)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT)))
def drain(c, x, z, t0, v0, v1, d=.55, y=2.15): # 条从 v0 掉到 v1
    u = min(1, max(0, (c.T-t0)/d)); n = round(v0+(v1-v0)*ease(u)); c.B(n, x, z, y=y)
    0 < u < 1 and c.F(lambda F, J: [F.dot(*(J(x+(i/13-.5)*.5, y+.05, z)[0]+J(0, 1, z)[1]*np.array([.2*math.sin(i*2.1)*s_, .6*s_*s_-.2*s_])), J(0, 1, z)[1]*.02*(1-s_*.6), AMB if i % 2 else CREAM, 1-s_, False) for i in range(14) for s_ in [min(1, max(0, u*1.5-i/28))] if 0 < s_ < 1])
def pop(c, n, x, z, t0, y=2.15): # 头一回看见你：条冒出来
    if c.T < t0: return
    u = min(1, (c.T-t0)/.35); c.B(n, x, z, y=y+.08*(1-ease(u)), a=ease(u))
    u < 1 and c.F(lambda F, J: gl_(F, J, x, y+.06, z, .5, .6*(1-u), GOLD))
def sit(c, who, x, z, **o): M(c, who, x, z, chair=True, **o)
def figim(who, h, **o): # 小人单独一张图
    p = dict(armR=-.25, armL=.12, eR=-.35, eL=-.35); p.update(o); R = dict(lean=0, tilt=o.get('tilt', 0), hx=0, hy=0, stR=1, stL=1, hem=0, fA=(-13, 0), fB=(13, 0)); aR, aL, eR, eL = [p.pop(k) for k in ('armR', 'armL', 'eR', 'eL')]; p.pop('tilt', None); R.update(sR=aR-eR*.5, eR=eR, sL=aL-eL*.5, eL=eL, iR=aR, iL=aL, tail=tuple(tuple((X-8*j*.12, -66+8*j) for j in range(6)) for X in (-20, -15))); q = dict(people.LOOK.get(who, {}), **p); q['rig'] = R; q['contact'] = 0
    key = ('fig', who, h, repr(sorted((k, str(v)) for k, v in o.items())))
    if key not in kit._ic: t = svgimg(420, 340, lambda g: person_rig(g, 210, 328, 300, 1, who, q), 3.); k = h/300; kit._ic[key] = cv2.resize(t, (int(420*k), int(340*k)), interpolation=cv2.INTER_AREA).astype(np.uint8)
    return kit._ic[key]
# ---------- 画面上的东西 ----------
def pane(V, a, k=.6): soften(V, a*.8, .6); sheet(V, a, 1240, 560, 340, 200)
def bigbar(V, a, tot, lit0, lit1, val=None, gold=False, y=250, lab=None, cut=0.): # 一长条格子：lit0..lit1 这几格亮；cut 结算后亮的那几格掉下去
    if a <= .01: return
    soften(V, a*.85, .6); W_ = min(1500, tot*22); x0 = 960-W_/2; cw = W_/tot; y0 = y
    im = V.out
    cv2.rectangle(im, (int(x0-14), int(y0-14)), (int(x0+W_+14), int(y0+74)), (214, 230, 239), -1, cv2.LINE_AA); cv2.rectangle(im, (int(x0-14), int(y0-14)), (int(x0+W_+14), int(y0+74)), (43, 40, 51), 4, cv2.LINE_AA)
    for i in range(tot):
        on = i < tot-cut*(lit1-lit0) if cut else True
        lit = lit0 <= i < lit1
        if not on: continue
        c = (58, 178, 232) if gold else (79, 120, 217); c2 = (160, 236, 255) if lit else c
        dy = 0
        if cut and lit: dy = int(cut*cut*260)
        cv2.rectangle(im, (int(x0+i*cw+1), int(y0+dy)), (int(x0+(i+1)*cw-2), int(y0+60+dy)), c2, -1, cv2.LINE_AA)
        if lit: cv2.rectangle(im, (int(x0+i*cw-1), int(y0-2+dy)), (int(x0+(i+1)*cw), int(y0+62+dy)), (230, 250, 255), 2, cv2.LINE_AA)
    if val is not None: txt(V, str(val), 960, y0+150, 80, a, '#c4502e' if not gold else '#c9973a')
    lab and txt(V, lab, 960, y0-60, 44, a, '#7a2c20')
def trio(V, a, u): # 三个人的读数
    if strip(V, a, 380, None, 70, 1300) is None: return
    for i, (w, n, v) in enumerate((('han', '韩立', 63), ('wan', '万小山', 66), ('shen', '沈师姐', 91))):
        e = ease(u*3-i)*a
        if e <= 0: continue
        x = 600+i*360; im = figim(w, 260, eyes='open', mouth='flat'); ov(V, im[:200], x-im.shape[1]/2, 110, e); txt(V, n, x, 330, 44, e); txt(V, str(v), x, 400, 64, e, '#c4502e')
def listp(V, a, u, red=0.): # 沈师姐的名单
    if a <= .01: return
    sheet(V, a, 620, 760, 650, 160); txt(V, '八十六人', 960, 230, 46, a, '#7a2c20')
    for j in range(12):
        y = 300+j*48; w_ = 420-60*(j % 3); cv2.line(V.out, (int(960-w_/2), y), (int(960+w_/2), y), (90, 100, 110), 3, cv2.LINE_AA)
        if j in (3, 7, 10) and red > 0: e = min(1, red*3-(0, 1, 2)[(3, 7, 10).index(j)]); e > 0 and cv2.line(V.out, (int(960-w_/2-20), y), (int(960-w_/2-20+(w_+40)*e), y), (40, 50, 200), 9, cv2.LINE_AA)
def card(V, a, who, name, sub, x): # 介绍人物的小卡
    if a <= .01: return
    sheet(V, a, 420, 470, x, 150); im = figim(who, 300, eyes='half', mouth='flat'); ov(V, im[:240], x+210-im.shape[1]/2, 190, a); txt(V, name, x+210, 480, 50, a, '#7a2c20'); txt(V, sub, x+210, 548, 34, a)
OFF = 3; T0_ = kit.T # 开头加了三句，后面的句号照旧写，这里统一往后挪
def T(b, f=0.): return T0_(b+OFF, f)
kit.T = T; lib6.T = T
def dayn(t): # 开场：第1天飞快翻到第92天
    a, b = T(-2, .12), T(-1, .70); u = min(1, max(0, (t-a)/(b-a))); return 1+int(round(91*u**1.35))
def hudof(t): return '第92天|炼气二层' if t >= T(0) else f'第{dayn(t)}天|好感 +1'
POPS = []; lib6.hudof = hudof; lib6.POPS = POPS
NIGHTY = dict(NIGHT, amb=(.80, .70, .66), lamps=[(-1.0, 2.2, 6.8, .22, .48, .80, 6.), (1.6, 2.0, 4.2, .18, .40, .66, 5.)])
TPD = dict(TPM); TPNN = dict(TPN)
CTR = (-2.6, 5.6) # 传功阁柜台
# ================= 新开头 · 第62天 =================
def memtint(V, a=1.): # 回忆：褪色发暖
    if a <= .01: return
    g = cv2.cvtColor(cv2.cvtColor(V.out, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); w = cv2.addWeighted(g, .7, np.full_like(g, (150, 196, 226)), .3, 0)
    V.out[:] = cv2.addWeighted(V.out, 1-.75*a, w, .75*a, 0)
def ledger(V, a, u): # 账本：昨天61，今天91
    if a <= .01: return
    sheet(V, a, 760, 520, 580, 170); txt(V, '账  本', 960, 240, 46, a, '#7a2c20')
    cv2.line(V.out, (960, 280), (960, 640), (120, 120, 130), 2, cv2.LINE_AA)
    txt(V, '昨天 · 第六十一天', 770, 330, 34, a); txt(V, '沈师姐', 770, 420, 40, a); txt(V, '61', 770, 540, 110, a*min(1, u*3), '#2a2420')
    e = min(1, max(0, u*3-1.6)); txt(V, '今天 · 第六十二天', 1150, 330, 34, a*e); txt(V, '沈师姐', 1150, 420, 40, a*e); txt(V, '91', 1150, 540, 110, a*e, '#c4502e')
# ================= 第9集《连老天爷都喜欢你》：全在第八擂台上 =================
C_ = people.CAST; L_ = people.LOOK
def spikes(P, O, ink, G, E): # 炸毛 + 熏黑
    P('M-40 -2L-62 -22L-44 -22L-58 -50L-34 -38L-38 -70L-18 -48L-10 -82L2 -50L18 -78L20 -46L42 -62L34 -34L54 -36L38 -18Q18 -22 12 -32Q-8 -18 -28 -20L-34 4Z', '#23211f', ink, 2)
    O(-14, 16, 9, 6, '#3a322c', op=.5); O(30, 10, 7, 9, '#3a322c', op=.45); O(8, -10, 10, 5, '#3a322c', op=.35); O(20, 30, 8, 4, '#3a322c', op=.45)
def lumz_(P, O, ink, G, E): L_['lum']['faceExtra'](P, O, ink, G, E) if 0 else None; spikes(P, O, ink, G, E)
C_['lumz'] = dict(cloth='#a9a8a2', light='#c6c4bc', belt='#3d5a78', hair='#23211f', tie='#3d5a78'); L_['lumz'] = dict(faceExtra=spikes)
def sootb(P, O, ink, G, E): L_['you']['front'](P, O, ink, G, E); O(4, -80, 11, 8, '#2a2420', op=.4); O(-10, -52, 9, 6, '#2a2420', op=.4)
C_['youz'] = dict(cloth='#5f584d', light='#7c7365', belt='#40362c', hair='#1f1d1c', tie='#4a4238'); L_['youz'] = dict(faceExtra=spikes, front=sootb)
def bingc(P, O, ink, G, E): O(2, 54, 18, 17, '#5a3a22', ink, 1.9); P('M-6 50l4 -2M6 56l4 1M4 46l3 1M-4 60l5 2', None, '#c97a35', 2.6)
def bingb(P, O, ink, G, E): P('M-16 54Q-16 38 0 37Q6 38 8 43Q3 46 7 50Q12 49 18 52Q18 70 2 71Q-14 70 -16 54Z', '#5a3a22', ink, 1.9); P('M8 43Q3 46 7 50Q12 49 18 52', None, '#f0cc80', 3); P('M-6 54l4 -2M4 60l4 1', None, '#c97a35', 2.4)
def broomp(P, O, ink, G, E): G('translate(2 46) rotate(-4)'); P('M-2 -30h4v74h-4Z', '#b08a54', ink, 1.4); P('M-9 42L9 42L15 72L-15 72Z', '#c9ad6e', ink, 1.6); [P(f'M{-7+i*3.5} 45L{-12+i*6} 70', None, '#7a5a34', 1) for i in range(5)]; P('M-9 46h18', None, '#7a3f2c', 2.4); E()
JL = lambda J: (lambda x, y, z: J(x, y+LH, z)) # 尘土、光圈落在擂台面上
STORM = dict(DAY, amb=(.93, .88, .84), sun=(.50, .56, .62), sky=sky('#46566c', '#b9c2bd', '#e8dcb4', -.5, .35), fog=('#aab4b4', 16, 130, .66), sat=.95, bright=1.02)
RAIN = dict(DAY, amb=(.92, .86, .80), sun=(.34, .36, .38), sky=sky('#5a6878', '#aeb8ba', '#c8c8b8', -.5, .2), fog=('#9caab0', 10, 90, .8), sat=.9, bright=1.0)
YX, YZ9 = -.6, 6.2; LX, LZ = 1.35, 6.3; SX, SZ = -2.75, 6.9; WXX, WZZ = 2.95, 6.7
BLU, WHT = (255, 214, 150), (255, 252, 244)
def cat3(P, n=16): # 穿过各点的顺滑曲线
    P = np.array(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        a, b, c_, d = Q[i-1:i+3]; t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5*((2*b)+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3))
    return np.vstack(o+[P[-1:]])
def bolt(c, P, u, a=1., tail=1., w=1., amp=.16, head=True): # 一条闪电沿 P 走到 u 处；tail 尾巴留多长；每 0.08 秒抖一次
    if a <= .02 or u <= 0: return
    P = np.array(P, float); n = len(P); i1 = max(3, int(n*min(1, u))); i0 = max(0, int(i1-tail*n)); S_ = P[i0:i1]
    if len(S_) < 4: return
    rs = np.random.RandomState(int(c.t/.08)*7+3); m = len(S_); k = max(3, m//5)
    def jag(am, step): g = rs.uniform(-1, 1, (m//step+3, 3))*am; x = np.arange(m)/step; e = np.minimum(1, np.minimum(np.arange(m), m-1-np.arange(m))/4.)[:, None]; return S_+np.stack([np.interp(x, range(len(g)), g[:, j]) for j in range(3)], 1)*e*[1, 1, .4]
    M_ = jag(amp, 3); B_ = [jag(amp*1.9, 4) for _ in range(2)]
    def f(F, J):
        kk = J(*M_[-1])[1]; pr = lambda Q: [J(*q)[0] for q in Q]; s = w*kk
        s = min(s, 420*w)
        F.rib(pr(M_), s*.34, BLU, .55*a, ta=.05, tb=.05); F.rib(pr(M_), s*.13, (250, 196, 110), .95*a, False, ta=.05, tb=.05); F.rib(pr(M_), s*.062, WHT, a, False, ta=.05, tb=.05)
        for q in B_: F.rib(pr(q), s*.028, (255, 226, 170), .85*a, False, ta=.2, tb=.2)
        for j in range(3): # 小岔
            i = rs.randint(1, m-1); d = rs.uniform(-1, 1, 3)*[.55, .5, .2]; Q = [M_[i]+d*v+rs.uniform(-.06, .06, 3) for v in np.linspace(0, 1, 6)]; F.rib(pr(Q), s*.03, WHT, .8*a, False, ta=.05, tb=.8)
        if head: h = J(*M_[-1])[0]; F.glow(*h, s*.75, BLU, .9*a); F.glow(*h, s*.22, WHT, a)
    c.F(f)
def white(c, t0, a=.85, d=.4): # 打中时满屏一白
    s = c.T-t0
    if -.02 <= s < d: c.post(lambda V: V.out.__setitem__(slice(None), cv2.addWeighted(V.out, 1-a*(1-max(0, s)/d)**1.6, np.full_like(V.out, 250), a*(1-max(0, s)/d)**1.6, 0)))
def zapped(c, x, y, z, t0, d=.55): # 身上乱窜的电
    s = c.T-t0
    if 0 <= s < d:
        rs = np.random.RandomState(int(c.t*12.5)); c.F(lambda F, J: [F.rib([J(x+rs.uniform(-.55, .55), y+rs.uniform(-.1, 1.), z-.2)[0] for _ in range(5)], J(x, y, z)[1]*.03, WHT, 1-s/d, False, ta=.1, tb=.3) for _ in range(6)])
def smoke(c, x, y, z, a=1., n=5, h=1.4, col=(96, 92, 90)): # 冒烟：几缕，越飘越散
    def f(F, J):
        for i in range(n):
            for q in range(6):
                u = (c.t*.42+i*.37+q*.045) % 1; k = J(x, y, z)[1]; p = J(x+(i-(n-1)/2)*.16+.12*math.sin(u*7+i*2)*u, y+h*u, z-.05)[0]; F.dot(*p, k*(.035+.13*u), col, .20*a*(1-u)**1.2*min(1, u/.08), False)
    c.F(f)
def dcloud(S):
    if 'dyun' not in S:
        import nature
        def tint(q): q = q.copy(); g = q[..., :3].astype(np.float32); q[..., :3] = np.clip(g*[.62, .57, .54]*(.72+.28*(g.mean(2, keepdims=True)/255)), 0, 255).astype(np.uint8); return q
        S['dyun'] = (bake('dyun9', 900, 300, lambda g: [nature.cloud(g, x, y, w_, n, lc='#3f4a55', s=2.2) for x, y, w_, n in ((250, 150, 430, 5), (640, 130, 470, 6), (450, 235, 640, 7))], 1.2, fun=tint), 30., 10.)
def clouds(c, away=0., y0=27., a=1.): # 压在头上的乌云；away 往两边缩
    dcloud(c.S)
    for i, (x, y, z, s) in enumerate(((-34, 8, 62, 1.5), (30, 9, 64, 1.6), (-4, 13, 66, 1.7), (-60, 14, 70, 1.6), (58, 15, 72, 1.6), (14, 20, 74, 1.6), (-26, 21, 76, 1.7))):
        d = away*(34+7*(i % 3))*(1 if x > 0 else -1); c.P('dyun', x+d+1.2*math.sin(c.t*.4+i), z+away*14, s*(1-.12*away), y=y0+y-12+away*7+.5*math.sin(c.t*.7+i*2), fl=32, L=(.92, 0), op=a)
CROWD = [(x, z) for z, xs in ((10.6, (-4.6, -3.3, 3.2, 4.5)), (11.6, (-5.2, -3.8, -2.4, 2.6, 3.9, 5.2)), (12.8, (-4.6, -3.1, -1.6, 1.8, 3.2, 4.8)), (14.0, (-3.8, -2.2, -.7, .8, 2.3, 4.))) for x in xs]
FRD = (('shen', -1.5, 10.8), ('zhao', -.55, 11.1), ('qian', .5, 10.9), ('han', 1.5, 11.2))
def crowd(c, flee=None, bars=0., **o):
    for i, (x, z) in enumerate(CROWD):
        w_ = ['dizi', 'xin', 'dizi'][i % 3]
        if flee is not None and c.T > flee+.05*(i % 7):
            s = c.T-flee-.05*(i % 7); v = (2.4+.35*(i % 4))*s; x2, z2 = x+(1 if x > 0 else -1)*v*.8, z+v*.55; M(c, w_, x2, z2, walk=True, run=1, flip=x < 0, eyes='wide', mouth='o', armR=-2.3+.3*math.sin(c.t*14+i), armL=-2.1+.3*math.cos(c.t*13+i))
        else: M(c, w_, x, z, flip=x > 0, look=(0, -2), tilt=.03*math.sin(c.t*2+i), **o)
    for k, (w_, x, z) in enumerate(FRD): M(c, w_, x, z, flip=x > 0, eyes='wide' if flee is not None and c.T > flee else o.get('eyes', 'open'), look=(0, -2), mouth='o' if flee is not None and c.T > flee else 'flat')
def lie(c, who, x, z, left=False, y=LH, **o): M(c, who, x, z, y=y+.17, rot=1.30 if left else -1.30, contact=0, **o)
Q0 = lambda x, z, f=1.: None
# ---- 1 雷拐弯 ----
P0_ = cat3([(-3.2, 11, 8.), (-2.0, 7.2, 7.), (-1.2, 5.2, 6.4), (-.35, LH+2.75, 6.0), (-.10, LH+1.75, 5.9), (.10, LH+1.42, 5.9), (.36, LH+1.75, 5.9), (.75, LH+2.55, 6.), (1.15, LH+2.45, 6.1), (LX, LH+1.65, LZ-.1)])
@tk(0, 0, 4, 1, 'BS', STORM, [(0, 0, R_(-.5, 2.45, 3.0, -.2, 2.5, 6.2, 1330), 3.3), (0, .8, R_(-.3, 2.45, 2.6, .1, 2.4, 6.2, 1300), 3.7), (1, .5, R_(-.5, 2.5, 1.8, .55, 2.05, 6.2, 1250), 4.3), (2, .35, R_(.1, 2.3, 2.2, 1.3, 1.5, 6.3, 1300), 4.2), (3, 1, R_(.3, 2.35, 2.1, 1.1, 1.75, 6.3, 1250), 4.4), (4, .35, R_(.6, 3.5, .2, .3, 1.7, 9, 1100), 8.), (4, 1, R_(.7, 3.8, -.3, .3, 1.6, 9, 1080), 9.)])
def _(c):
    f = c.T; hit = T(1, .30); near = T(0, .42)
    # 走到脑门前慢下来，拐过去再加速
    u = np.interp(f, [0, near, T(0, .75), T(0, 1), hit], [.36, .52, .60, .72, 1.])
    bolt(c, P0_, u, a=1-max(0, (f-hit)/.25), tail=1. if f < hit else 1., w=.95)
    M(c, 'you', YX, YZ9, y=LH, eyes='wide' if f < T(3) else 'open', look=(5, -3) if f < T(0, .6) else (5, -2) if f < hit else (4, 3), mouth='o' if f < T(2, .4) else 'flat', armR=-2.2 if f < T(1, .1) else -.4, armL=-1.9 if f < T(1, .1) else -.2, eR=-1.1 if f < T(1, .1) else -.3, eL=-1.1 if f < T(1, .1) else -.3, lean=-.16 if f < T(1, .1) else 0., tilt=-.12 if f < T(1, .1) else 0., hy=6 if f < T(1, .1) else 0)
    if f < hit: M(c, 'lum', LX, LZ, y=LH, flip=True, eyes='half' if f < T(0, .6) else 'wide', mouth='smile' if f < T(0, .6) else 'o', armR=-2.0 if f < T(0, .85) else -.8, eR=-.2, fR='jue', look=(-3, -3), lean=-.1 if f > T(0, .85) else 0)
    elif f < hit+.42: M(c, 'lumz', LX, LZ, y=LH, dy=.35*math.sin(math.pi*min(1, (f-hit)/.42)), flip=True, eyes='strain', mouth='teeth', armR=-1.7+.3*math.sin(c.t*60), armL=1.6+.3*math.cos(c.t*55), snap=1)
    else: lie(c, 'lumz', LX-1.05, LZ, eyes='closed' if f < T(2, .55) else 'angry' if f > T(3) else 'half', mouth=say(c, (3, .04, .97), e='teeth' if f > T(3) else 'frown'), armR=-2.6 if f > T(2, .9) else -.3, eR=-.1, armL=-.5, tilt=-.42 if f > T(2, .8) else 0, fR='jue' if f > T(2, .9) else None)
    white(c, hit, .8, .3); zapped(c, LX, LH+.3, LZ, hit, .5); jolt(c, hit, 15)
    f > hit+.4 and smoke(c, LX-.05, LH+.5, LZ, min(1, (f-hit-.4)/.5), 4)
    v = f-hit-.42; 0 < v < .5 and c.F(lambda F, J: (puff(F, JL(J), LX, LZ, v/.5, 1, 9, 1.2), puff(F, JL(J), LX, LZ, v/.5, -1, 9, 1.2)))
    M(c, 'wan', WXX, WZZ+.1, y=LH, flip=True, eyes='wide' if f > hit else 'open', mouth='o' if f > hit else 'flat', armR=-1.1, eR=-1.0, handR=lib6.wholeh, look=(-2, 1))
    crowd(c, flee=T(4, .08)); clouds(c)
# ---- 2 师祖下来 ----
@tk(5, 0, 7, 1, 'BS', STORM, [(5, 0, R_(.9, 2.2, 1.2, -1.5, 4.6, 12, 1150), 9.), (5, .75, R_(1.0, 2.3, 1.5, -1.8, 2.3, 6.8, 1200), 5.8), (6, 1, R_(.6, 2.3, 1.7, -1.75, 2.0, 6.7, 1250), 5.4), (7, 1, R_(.1, 2.25, 2.2, -1.75, 1.95, 6.7, 1300), 5.)])
def _(c):
    f = c.T; u = ease((f-T(5))/(T(5, .8)-T(5))); x, y, z = SX+1.6*(1-u), LH+6.6*(1-u)**1.25, SZ+11*(1-u); fly = u < .995
    if fly: c.P('fsw', x, z+.05, 1.3, y=y-.12, fl=32, key=-.1); c.F(lambda F, J: gl_(F, J, x, y, z, .9, .4, GOLD))
    M(c, 'jd', x, z, y=y, eyes='half' if f < T(6) else 'angry', mouth=say(c, (6, .05, .97), (7, .03, .95), e='flat'), armL=.35, armR=-.35 if f < T(6, .1) else (-1.5 if f < T(6, .95) else -.6) if f < T(7, .55) else -2.0+1.1*c.on(7, .72, .2), eR=-.2, fR='jue' if f > T(6, .1) else None, look=(3, 0), lean=.05*(f > T(6)))
    v = f-T(5, .8); 0 < v < .6 and c.F(lambda F, J: ring(F, JL(J), SX, SZ, v/.6, 1.5, GOLD)); jolt(c, T(5, .8), 6)
    M(c, 'you', YX, YZ9, y=LH, flip=True, eyes='open' if f < T(7) else 'wide', look=(3, 0), mouth='flat' if f < T(7, .5) else 'o', sweat=f > T(7, .4), armR=-.25, lean=-.08*c.on(7, .55, .3), tilt=.05*math.sin(c.t*2))
    lie(c, 'lumz', LX-1.05, LZ, eyes='angry', mouth='teeth', armR=-.4, tilt=-.35*has(c, 7, 0, 1)); smoke(c, LX-.05, LH+.5, LZ, .7, 3)
    M(c, 'wan', WXX, WZZ+.1, y=LH, flip=True, eyes='wide', armR=-1.1, eR=-1.0, handR=lib6.wholeh); clouds(c)
    for i, (xx, zz) in enumerate(CROWD): M(c, ['dizi', 'xin', 'dizi'][i % 3], xx*1.25, zz+2.6, flip=xx > 0, look=(0, -2))
    for k, (w_, xx, zz) in enumerate(FRD): M(c, w_, xx, zz, flip=True, look=(0, -2))
# ---- 3 规则：台下的条，再到师祖那孤零零一格 ----
BV = dict(shen=100, zhao=88, qian=76, han=92, wan=95)
@tk(8, 0, 10, 1, 'BS', STORM, [(8, 0, R_(1.5, 2.4, 1.8, -.2, 1.95, 7., 1250), 5.0), (8, .75, R_(1.7, 2.5, 2.6, -.0, 1.95, 7.5, 1230), 5.0), (9, .6, R_(1.9, 2.75, 6.0, .1, 1.95, 11., 1200), 5.2), (10, 1, R_(1.0, 2.6, 6.9, .1, 2.0, 11., 1250), 4.2)])
def rules0(c): rules(c)
def rules(c):
    f = c.T
    lie(c, 'lumz', LX-1.05, LZ, eyes='closed', mouth='frown', armR=-.4); smoke(c, LX-.05, LH+.5, LZ, .5, 3); M(c, 'wan', 3.35, 6.35, y=LH, flip=True, eyes='open', armR=-1.1, eR=-1.0, handR=lib6.wholeh)
    M(c, 'you', YX, YZ9, y=LH, flip=f > T(10, .95), eyes='open' if f < T(12, .2) else 'half', look=(0, 2) if f < T(9) else (3, 2) if f < T(10, .95) else (3, -5), mouth='flat', armR=-.3-1.0*has(c, 10, .5, .9), eR=-.6, tilt=-.08*c.on(12, .3, .3))
    for k, (w_, x, z) in enumerate(FRD):
        t0 = T(9, .25+.12*k); M(c, w_, x, z, flip=x > 0, eyes='happy' if f > t0 else 'open', mouth='smile' if f > t0 else 'flat', look=(0, -2), armR=-2.2+.25*math.sin(c.t*9) if (f > T(10, .45) and k == 1) else -.25)
        if f > t0: n = BV[w_]-(k == 1)*round(8*c.on(10, .55, .4)); u = min(1, (f-t0)/.35); c.B(n, x, z, y=2.15+.1*(1-ease(u)), a=ease(u))
        0 < f-t0 < .4 and c.F(lambda F, J, x=x, z=z, t0=t0: gl_(F, J, x, 2.2, z, .5, .6*(1-(f-t0)/.4), GOLD))
    for i, (x, z) in enumerate(CROWD):
        M(c, ['dizi', 'xin', 'dizi'][i % 3], x*1.1, z+1.2, flip=x > 0, look=(0, -2)); f > T(9, .6) and c.B(92-(i*7) % 40, x*1.1, z+1.2, y=2.15, a=min(1, (f-T(9, .6))/.4))
    M(c, 'jd', SX, SZ, y=LH, eyes='half', look=(3, 1), mouth='flat', armL=.35, armR=-.35, eR=-.9)
    t1 = T(11, .75); f > t1 and c.B(1, SX, SZ, y=LH+2.15, a=(1 if f > t1+.9 or int((f-t1)/.15) % 2 == 0 else .25))
    f > t1 and c.F(lambda F, J: gl_(F, J, SX-.28, LH+2.22, SZ, .35, .35+.25*math.sin(c.t*8), GOLD)); clouds(c)
@tk(11, 0, 12, 1, 'BS', STORM, [(11, 0, R_(1.3, 2.4, 1.9, -1.0, 2.0, 6.5, 1250), 5.), (11, .8, R_(.2, 2.45, 2.2, -2.0, 2.25, 6.8, 1300), 4.8), (12, .5, R_(-1.0, 2.5, 3.5, -2.45, 2.55, 6.9, 1450), 3.6), (12, 1, R_(-1.0, 2.5, 3.6, -2.45, 2.55, 6.9, 1470), 3.5)])
def _(c): rules(c)
# ---- 4 第一道：拿脑袋接，饼烤了 ----
P1_ = cat3([(-3.5, 15, 9.5), (-1.9, 9., 7.6), (-.8, 5.4, 6.4), (-.45, LH+3.05, 6.15), (-.1, LH+2.95, 6.1), (.7, LH+3.5, 6.1), (1.9, LH+2.8, 6.4), (2.35, LH+1.6, 6.75), (WXX-.33, LH+.98, WZZ)])
@tk(13, 0, 16, 1, 'BS', STORM, [(13, 0, R_(.2, 2.2, 1.9, -.7, 2.0, 6.2, 1300), 4.4), (13, 1, R_(.1, 2.3, 1.5, -.4, 2.3, 6.2, 1200), 4.8), (14, 1, R_(.2, 2.5, .9, .5, 2.6, 6.2, 1130), 5.4), (15, .55, R_(1.1, 2.3, 1.7, 1.9, 2.0, 6.6, 1250), 4.9), (16, 0, R_(1.6, 2.2, 2.6, 2.5, 1.9, 6.9, 1350), 4.3), (16, 1, R_(1.7, 2.2, 2.9, 2.6, 1.9, 6.9, 1380), 4.)])
def _(c):
    f = c.T; j0 = T(14, .42); jd_ = .95; u = (f-j0)/jd_; hop = 1.0*4*u*(1-u) if 0 < u < 1 else 0.; hit = T(15, .62)
    pre = c.on(14, .22, .3)*(1-c.on(14, .42, .08))
    M(c, 'you', YX, YZ9, y=LH, dy=hop, flip=f < T(13, .35), eyes='half' if f < T(13, .6) else 'strain' if 0 < u < .5 else 'wide' if .5 <= u and f < T(16) else 'open', mouth='flat' if f < j0 else 'o' if f < T(16) else 'flat', look=(0, -4) if f < j0 else (4, 1), armR=-.3+.9*pre-2.4*(hop > .02), armL=-.2+.9*pre-2.2*(hop > .02), eR=-.4, eL=-.4, hy=13*pre, lean=.16*pre, stR=1.)
    v = f-j0-jd_; 0 < v < .45 and c.F(lambda F, J: (puff(F, JL(J), YX, YZ9, v/.45, 1), puff(F, JL(J), YX, YZ9, v/.45, -1)))
    w0 = T(14, .30); uu = np.interp(f, [w0, j0+.42, j0+.62, T(15, .25), hit], [0, .40, .50, .62, 1.]); f > w0 and bolt(c, P1_, uu, a=1-max(0, (f-hit)/.22), w=.95)
    white(c, hit, .6, .25); zapped(c, WXX-.3, LH+.6, WZZ, hit, .3); jolt(c, hit, 8)
    bk = f > hit; bite = T(16, .28)
    M(c, 'wan', WXX, WZZ, y=LH, flip=True, eyes='open' if f < T(15, .3) else 'wide' if f < T(16, .02) else 'half' if f < bite else 'happy', mouth='flat' if f < T(15, .3) else 'o' if f < T(16, .1) else 'teeth' if bite-.12 < f < bite+.12 else say(c, (16, .4, .85), e='smile' if f > bite else 'flat'), look=(-3, -3) if f < hit else (4, 5), armR=-1.05-(1.05 if bite-.2 < f < bite+.4 else 0), eR=-1.0, armL=-.3, handR=lib6.wholeh if not bk else bingc if f < bite+.1 else bingb, blink=0, lean=-.12*(T(15, .3) < f < T(16)))
    bk and smoke(c, WXX-.33, LH+1.05, WZZ, 1., 3, .9, (206, 214, 220))
    lie(c, 'lumz', LX-1.05, LZ+.9, eyes='closed' if f < hit else 'half', mouth='frown', armR=-.4, look=(0, 0)); smoke(c, LX-.05, LH+.5, LZ+.9, .5, 3)
    M(c, 'jd', SX, SZ, y=LH, eyes='half', look=(3, -3), mouth='flat', armR=-2.4*has(c, 14, .1, .5)-.35, eR=-.2, fR='jue')
    crowd(c); clouds(c)
# ---- 5 第二道：搂腰 ----
BXX = YX-.44
P2_ = cat3([(3.0, 14, 9.), (1.6, 8., 7.4), (.35, 4.6, 6.4), (-.15, LH+2.15, 6.1), (.5, LH+1.95, 5.9), (1.15, LH+1.25, 5.8), (.95, LH+.45, 5.7), (.1, LH+.22, 5.4), (-1.2, LH+.35, 5.2), (-2.25, LH+.85, 5.6), (-2.35, LH+1.35, 6.1), (-1.8, LH+1.1, 6.35), (BXX-.3, LH+.62, 6.3)])
@tk(17, 0, 19, 1, 'BS', STORM, [(17, 0, R_(.3, 2.2, 1.7, .2, 1.8, 6.3, 1250), 4.8), (17, .6, R_(.0, 2.2, 2.1, -.7, 1.8, 6.3, 1330), 4.4), (18, .1, R_(-.2, 2.3, 1.4, -.7, 2.1, 6.3, 1180), 5.), (18, .85, R_(-.4, 2.2, 1.7, -.8, 1.95, 6.3, 1230), 4.7), (19, .35, R_(.0, 2.1, 2.3, .2, 1.65, 6.4, 1330), 4.1), (19, 1, R_(.0, 2.1, 2.5, .2, 1.65, 6.4, 1340), 4.)])
def _(c):
    f = c.T; hit = T(18, .80); gr = T(17, .52)
    x, z, _, ww, d = way(c, (17, .0, 1.5, 6.9), (17, .42, BXX+.1, 6.55), (17, .52, BXX, 6.32))
    hug = c.on(17, .5, .15)
    if f < hit: M(c, 'lumz', x, z, y=LH, walk=ww, run=1, flip=f < T(17, .44), eyes='wide' if f < T(18, .45) else ('closed' if f < T(18, .55) else 'wide'), mouth='teeth', look=(3, -4) if f < T(18, .5) else (-5, 2), armR=-1.35*hug-.3, armL=-1.25*hug-.3, eR=-.3, eL=-.3, lean=.22*hug, tilt=.1*hug, hy=8*hug, hx=1.2*math.sin(c.t*38)*hug)
    elif f < hit+.55: u = (f-hit)/.55; M(c, 'lumz', BXX+(.55-BXX)*u, 6.32+.4*u, y=LH, dy=1.6*4*u*(1-u)*.8+.0, eyes='strain', mouth='grin', armR=.9+.4*math.sin(c.t*50), armL=.9, snap=1)
    else: lie(c, 'lumz', .55, 6.72, eyes='closed', mouth='frown', armR=-2.4)
    f > hit+.5 and (smoke(c, 1.5, LH+.55, 6.7, 1., 5), None); v = f-hit-.55; 0 < v < .5 and c.F(lambda F, J: (puff(F, JL(J), 1.1, 6.6, v/.5, 1), puff(F, JL(J), 1.1, 6.6, v/.5, -1)))
    w0 = T(18, -.02) if 0 else T(17, .97); uu = np.interp(f, [w0, T(18, .18), T(18, .30), T(18, .62), hit], [0, .31, .38, .74, 1.]); f > w0 and bolt(c, P2_, uu, a=1-max(0, (f-hit)/.22), tail=.6, w=.8, amp=.12)
    white(c, hit, .6, .25); zapped(c, BXX-.2, LH+.4, 6.3, hit, .5); jolt(c, hit, 13)
    M(c, 'you', YX, YZ9, y=LH, eyes='open' if f < gr else 'wide' if f < T(19) else 'half', look=(0, -3) if f < gr else (-5, 2) if f < T(18, .1) else (4, 0) if f < T(18, .4) else (-5, 4) if f < hit+.3 else (5, 4), mouth='flat' if f < gr or f > T(19) else 'o', armR=-1.2*hug*(f < hit)-.3-.9*has(c, 19, .35, .9), armL=-.9*hug*(f < hit)-.2, eR=-.8, lean=-.1*hug*(f < hit), hy=3*hug*(f < hit), tilt=.10*c.on(19, .2, .3))
    M(c, 'jd', SX-.35, SZ+.8, y=LH, eyes='open' if f > T(18) else 'half', look=(3, 0), mouth='o' if hit < f < T(19) else 'flat', armR=-.35)
    M(c, 'wan', WXX, WZZ, y=LH, flip=True, eyes='happy' if f < T(18) else 'wide', mouth='smile' if f < T(18) else 'flat', armR=-1.05-.9*(f % 1.1 < .35)*(f < T(18)), eR=-1., handR=bingb); crowd(c); clouds(c)
# ---- 6 拔剑、老头、抬头 ----
@tk(20, 0, 23, 1, 'BS', STORM, [(20, 0, R_(-.7, 2.1, 2.3, -2.2, 1.9, 6.8, 1300), 4.6), (20, 1, R_(-.1, 2.3, 1.6, -1.2, 1.9, 6.5, 1230), 5.), (21, .5, R_(.6, 2.3, 1.7, .2, 1.8, 6.2, 1250), 4.7), (22, 0, R_(.6, 2.2, 2.4, .3, 1.8, 6.2, 1330), 4.), (22, 1, R_(.4, 2.2, 2.6, .1, 1.85, 6.2, 1350), 3.8), (23, 1, R_(-.1, 2.0, 3.0, -.55, 1.95, 6.2, 1400), 3.3)])
def _(c):
    f = c.T; dr = c.on(20, .45, .25)
    M(c, 'jd', SX, SZ, y=LH, eyes='angry', mouth='frown', look=(3, 0), armR=-.9*c.on(20, .1, .3)-1.35*dr, eR=-.3, handR=lib6.jian(-70) if dr > .3 else None, armL=.4, stR=1.)
    v = f-T(20, .52); 0 < v < .4 and c.F(lambda F, J: burst(F, J, SX+.7, LH+1.7, SZ-.1, v/.4, 1, .5, 5, GOLD))
    lie(c, 'lumz', .75, 7.5, eyes='closed', mouth='frown', armR=-.6); smoke(c, 1.7, LH+.5, 7.5, .5, 3)
    x, z, _, ww, d = way(c, (20, .7, 3.3, 5.4), (21, .55, .62, 5.95)); pk = has(c, 21, .66, .78) or has(c, 21, .88, .98)
    f > T(20, .7) and M(c, 'old', x, z, y=LH, walk=ww, flip=True, eyes='half' if f < T(22) else 'happy' if f > T(22, .9) else 'half', mouth=say(c, (22, .04, .96), e='smile' if f > T(22, .9) else 'flat'), handR=broomp if f > T(21, .55) else people.broom, armR=-.5-.95*(f > T(21, .58))*(f < T(22, .05))-.25*pk, eR=-.5+.4*pk, armL=-.3-2.2*c.on(22, .55, .25)*(1-c.on(23, .1, .3)), eL=-.2, fL='jue' if f > T(22, .5) else None, look=(3, 0) if f < T(22, .6) else (2, -4), lean=.1*pk)
    kn = c.on(23, .45, .4)
    M(c, 'you', YX, YZ9, y=LH, flip=f < T(21, .66), eyes='wide' if f > T(23, .25) or f < T(21) else 'open', look=(4, 0) if f < T(21, .66) else (4, -1) if f < T(22, .8) else (2, -7), mouth='flat' if f < T(23, .3) else 'o', sweat=f < T(21), armR=-.3, armL=-.2, tilt=-.30*c.on(22, .9, .4), lean=-.06*pk-.08*kn, hy=12*kn+1.8*math.sin(c.t*30)*kn, hx=1.4*math.sin(c.t*34)*kn, stR=1)
    M(c, 'wan', WXX, WZZ, y=LH, flip=True, eyes='open', handR=bingb, armR=-1., eR=-1.); crowd(c); clouds(c)
    g = c.on(23, .3, .5); g > 0 and c.F(lambda F, J: gl_(F, J, YX, LH+1.6, YZ9-.2, 1.3, .35*g, GOLD))
# ---- 7 天上那根条 ----
BZ, BY, BWID, BHI = 86., 33., 132., 10.5
def skyt(n):
    def d(g):
        g.fill(R4(16, 16, 1584, 104), '#1c2624', .35, 8); g.shp(cr([[24, 10, 1], [1576, 10, 1], [1590, 52], [1576, 94, 1], [24, 94, 1], [10, 52]], 6, True), '#efe6cf', 7, people.INK)
        cw = 1540/100
        for i in range(n): x = 30+i*cw; g.add(f'<rect x="{x+.8:.1f}" y="20" width="{cw-1.6:.1f}" height="64" rx="3" fill="{"#eeb23a" if i % 2 else "#f3bf4e"}"/><rect x="{x+.8:.1f}" y="24" width="{cw-1.6:.1f}" height="12" rx="3" fill="#ffe9a8" opacity=".85"/>')
        for i in range(1, 100): x = 30+i*cw; g.add(f'<path d="M{x:.1f} 18V86" stroke="#b9a888" stroke-width="{2.4 if i % 10 == 0 else 1}" opacity=".8"/>')
    return d
def skybar(c, n, a=1.):
    if a <= .02: return
    t = world.live(('sky', n), lambda: svgimg(1600, 120, skyt(n), 1.25)); y0, x0 = BY, -BWID/2; y0 += .25*math.sin(c.t*.8)
    c.w.quad([(x0, y0+BHI, BZ), (-x0, y0+BHI, BZ), (-x0, y0, BZ), (x0, y0, BZ)], t, fl=36, op=a, L=(1.12, 0), key=-30., out=c.out)
    def f(F, J):
        for i in range(0, 13): q = (i+.5)/13; x = x0+BWID*(.02+.96*q); q*100 < n and gl_(F, J, x, y0+5, BZ, 15, .16*a*(1+.25*math.sin(c.t*2+i)), GOLD)
        for i in range(16): u = (c.t*.22+i*.37) % 1; x = x0+BWID*((i*.618) % 1)*n/100; F.dot(*J(x, y0+7+9*u, BZ)[0], 3.2*(1-u)+1, CREAM, a*(1-u)*min(1, u*6), False)
    c.F(f)
import world
SKYC = lambda px, py, pz, ty, f: look_at(px, py, pz, 0, ty, BZ, f)
@tk(24, 0, 25, 1, 'BS', STORM, [(24, 0, SKYC(.7, 2.0, 1.6, 9., 1000), 8.), (24, .35, SKYC(.5, 2.0, 1.2, 32., 900), 40.), (24, 1, SKYC(.2, 1.9, .6, 33., 830), 60.), (25, 1, SKYC(-.2, 1.8, .2, 33., 800), 60.)], dof=.35, every=.16)
def _(c):
    f = c.T; M(c, 'you', YX, YZ9, y=LH, rear=True, tilt=-.16, armR=-.2, armL=.1, hy=5+1.2*math.sin(c.t*26), hx=.8*math.sin(c.t*31), lean=-.08)
    M(c, 'old', .75, 6.1, y=LH, rear=True, handR=people.broom, armR=-.4, tilt=-.1); crowd(c)
    a = ease((f-T(24, .22))/.8); skybar(c, 92, a); clouds(c, away=.16, y0=33)
    e = c.on(25, .02, .25)*(1-c.on(25, .95, .2)); c.post(lambda V: e > .01 and ov(V, kit.pic('n92', 520, 190, lambda g: g.add(f'<text x="260" y="140" {SF} font-size="130" text-anchor="middle" fill="#fff6de" stroke="#7a2c20" stroke-width="16" paint-order="stroke">92 格</text>'), 1.), 700, 560+20*(1-e), e))
# ---- 8 求它劈 ----
@tk(26, 0, 32, 1, 'BS', STORM, [(26, 0, R_(-.3, 1.95, 3.3, -.5, 2.05, 6.2, 1400), 3.), (26, .9, R_(-.3, 1.9, 3.0, -.5, 2.15, 6.2, 1350), 3.2), (27, .45, look_at(-.3, 1.2, .9, -.3, 3.62, 6.2, 860), 5.4), (28, 1, look_at(-.35, 1.2, 1.2, -.35, 3.55, 6.2, 860), 5.1), (29, .3, R_(-.6, 2.0, 2.4, -.5, 2.35, 6.2, 1250), 3.8), (29, .85, R_(-.6, 2.0, 2.6, -.5, 2.4, 6.2, 1270), 3.7), (30, .3, look_at(-.4, 1.4, 1.6, -.4, 3.75, 6.2, 1000), 8.), (31, .2, look_at(-.7, 1.4, 1.6, -.7, 3.7, 6.2, 1000), 8.), (32, 1, look_at(-.4, 1.2, 1.3, -.4, 3.5, 6.2, 860), 5.)], dof=.4, every=.12)
def _(c):
    f = c.T; sh = has(c, 27, .3, .97); s2 = has(c, 29, .02, .97); stop = c.on(31, .45, .12)
    p0, p1 = T(29, .8), T(31, .45); u = min(1, max(0, (f-p0)/(p1-p0))); n = 92 if f < p0 else max(1, round(92-91*(.10*u+.90*u*u)))
    arm = -2.5 if sh else -2.2-.35*math.sin(c.t*16) if s2 else -.5 if f < T(27, .2) else -1.0
    M(c, 'you', YX, YZ9, y=LH, eyes='wide' if f < T(27) else 'strain' if (sh or s2) and int(c.t*3) % 3 == 0 else 'wide' if stop > .5 and f < T(32) else 'open', look=(2, -6), mouth=say(c, (27, .3, .96), (29, .02, .96), (31, .5, .95), e='o' if f < T(27) or f > T(31, .4) and f < T(32) else 'flat'), tilt=-.24, armR=-2.75 if stop > .3 else arm, armL=-2.6*(stop > .3)-(.3 if not s2 else 2.0), eR=-.15, eL=-.15, fR='palm' if stop > .3 else None, fL='palm' if stop > .3 else None, sweat=f < T(27, .3) or f > T(28), hy=(-5 if sh or s2 else 2), lean=-.06)
    M(c, 'jd', SX, SZ, y=LH, eyes='half', look=(3, 0), mouth='flat' if not sh else 'o', armR=-2.2, eR=-.3, handR=lib6.jian(-70)); M(c, 'old', 1.35, 6.5, y=LH, flip=True, eyes='happy', mouth='smile', handR=people.broom, armR=-.5, look=(2, -4))
    M(c, 'wan', WXX, WZZ, y=LH, flip=True, eyes='wide' if sh or s2 else 'open', mouth='o' if sh or s2 else 'flat', handR=bingb, armR=-1., eR=-1.); crowd(c)
    skybar(c, n, 1.); rc = T(28, .34); clouds(c, away=.16+1.05*ease((f-rc)/.55)-1.05*ease((f-T(31))/2.2), y0=33); jolt(c, T(28, .05), 6)
    if T(28, .02) < f < T(28, .5): s = f-T(28, .02); bolt(c, cat3([(-30, 44, 80), (-10, 47, 80), (12, 44, 80), (34, 48, 80)]), 1, a=max(0, 1-s/.5)*(int(c.t/.08) % 2 == 0), w=5., amp=2.4, head=False); white(c, T(28, .02), .22, .4)
    if p0 < f < p1+1.: # 花掉的格子化成金屑往下落
        def g(F, J):
            for i in range(91):
                k = 91-i; ti = p0+(p1-p0)*((-.10+math.sqrt(.01+3.6*(i/91)))/1.8); s = f-ti
                if 0 < s < 1.: x = -BWID/2+BWID*(.02+.96*(k+.5)/100)+math.sin(k*2.3)*3*s; p, q = J(x, BY+3-16*s*s-2*s, BZ-1); F.poly([p+q*np.array(v)*[.55, 1.9]*(1-.5*s) for v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (90, 190, 248), (1-s)**.8, False)
        c.F(g)
    if stop > .5: gg = min(1, (f-T(31, .5))/.4); c.F(lambda F, J: (gl_(F, J, -BWID/2+BWID*.028, BY+3.5, BZ, 9, .8*gg*(.8+.2*math.sin(c.t*7)), GOLD), gl_(F, J, YX, LH+1.9, YZ9, 1.2, .25*gg, GOLD)))
# ---- 9 第三道：停一下 ----
P3_ = cat3([(-2.4, 17, 10.), (-1.7, 12.5, 8.8), (-.1, 9.2, 7.8), (-1.1, 6.6, 7.), (-.35, 5.0, 6.5), (-.55, LH+2.62, 6.2)])
@tk(33, 0, 34, 1, 'BS', STORM, [(33, 0, look_at(-.4, 1.2, 1.3, -.4, 3.5, 6.2, 860), 5.), (33, 1, look_at(-.6, 1.6, 1.7, -.55, 2.95, 6.2, 1050), 4.6), (34, .45, R_(-.7, 2.0, 2.2, -.55, 2.55, 6.2, 1250), 4.1), (34, 1, R_(-.7, 2.0, 2.6, -.55, 2.5, 6.2, 1280), 3.8)], dof=.6, every=.16)
def _(c):
    f = c.T; hold = T(33, .97); go = T(34, 1)-.42
    u = np.interp(f, [T(33, .12), hold], [0, 1.]); near = f > hold; dn = min(1, max(0, (f-go)/.09)); hv = (.06*math.sin(c.t*9)+.05*math.sin(c.t*23)) if near else 0
    Pz = P3_.copy(); w_ = np.clip((np.arange(len(Pz))-len(Pz)*.55)/(len(Pz)*.45), 0, 1)**2; Pz[:, 1] += w_*(hv-.62*dn); Pz[:, 0] += w_*.10*math.sin(c.t*6)*near*(1-dn)
    f > T(33, .12) and bolt(c, Pz, max(.05, u**1.3), w=1.05, amp=.17)
    if near and dn <= 0: c.F(lambda F, J: (gl_(F, J, -.55, LH+2.62+hv, 6.15, .42+.05*math.sin(c.t*30), .9, WHT), gl_(F, J, -.55, LH+2.62+hv, 6.15, 1.1, .45, BLU)))
    M(c, 'you', YX, YZ9, y=LH, eyes='wide' if f < T(33, .6) else 'strain' if f < T(34, .52) or f > go else 'half', look=(1, -7), mouth='o' if f < T(33, .6) else 'teeth' if f < T(34, .52) or f > go-.02 else 'flat', armR=-.55, armL=-.5, eR=-1.4, eL=-1.4, fR='fist', fL='fist', tilt=-.06-.12*(T(34, .52) < f < go), hy=7, hx=1.1*math.sin(c.t*34)*(f < T(34, .52)), lean=-.03)
    M(c, 'jd', SX, SZ, y=LH, eyes='wide' if near else 'open', look=(3, -4), mouth='o' if near else 'flat', armR=-2.2, eR=-.3, handR=lib6.jian(-70)); M(c, 'old', 1.45, 6.7, y=LH, flip=True, eyes='open' if not near else 'happy', handR=people.broom, armR=-.5, look=(2, -4)); M(c, 'wan', WXX, WZZ+.2, y=LH, flip=True, eyes='closed' if near else 'wide', mouth='teeth' if near else 'o', armR=-2.0 if near else -1., armL=-2.0 if near else -.3, eR=-1.2, eL=-1.2); crowd(c); clouds(c, away=.16, y0=33)
    skybar(c, 1, 1-c.on(33, .7, .5)); s = f-go-.07
    if s > 0: k = min(1, s/.10); c.post(lambda V: V.out.__setitem__(slice(None), cv2.addWeighted(V.out, 1-k, np.full_like(V.out, 252), k, 0)))
# ---- 10 糊了 ----
@tk(35, 0, 36, 1, 'BS', STORM, [(35, 0, R_(.1, 2.4, 2.2, -.1, 1.55, 6.1, 1250), 4.4), (35, .9, R_(-.2, 2.2, 2.7, -.5, 1.65, 6.1, 1320), 3.8), (36, 1, R_(-.3, 2.1, 3.0, -.65, 1.7, 6.1, 1370), 3.5)])
def _(c):
    f = c.T; white(c, T(35)-.01, 1., .7)
    lie(c, 'youz', YX+1.35, 6.0, left=True, eyes='wide' if f < T(35, .5) else 'open' if f < T(36, .6) else 'half', look=(0, -4) if f < T(36) else (-4, 0), mouth='o' if f < T(35, .5) else 'flat', armR=-.3, armL=.2); smoke(c, YX+.55, LH+.5, 6.0, 1.3, 7, 1.7)
    x, z, _, ww, d = way(c, (35, .35, SX+.2, 6.7), (35, .72, YX-.95, 6.35)); bd = c.on(35, .72, .3)*(1-c.on(36, .02, .2)); sn = bd*(.5+.5*math.sin(c.t*22))
    M(c, 'jd', x, z, y=LH, walk=ww, eyes='half' if f < T(36) else 'open', mouth=say(c, (36, .05, .62), e='flat'), look=(3, 5) if f < T(36, .5) else (3, 0), lean=.55*bd, tilt=.10*sn, hy=7*bd, armR=-.3-1.2*c.on(36, .42, .15), eR=-.4, armL=.5*bd+.2, fR='jue' if f > T(36, .4) else None)
    M(c, 'old', 1.75, 6.8, y=LH, flip=True, eyes='happy', mouth='smile', handR=people.broom, armR=-.5, look=(2, 3)); M(c, 'wan', WXX, WZZ+.2, y=LH, flip=True, eyes='wide', mouth='o' if f < T(36, .6) else 'smile', armR=-.8, eR=-1.2, armL=-.8, eL=-1.2, look=(3, 4)); crowd(c); clouds(c, away=.2, y0=29)
# ---- 11 大雨 ----
DRY = (YX+.62, 6.0, 1.35)
def wetq(g): # 湿地：中间留一圈干的
    R=400; g.add(f'<defs><radialGradient id="wetg" gradientUnits="userSpaceOnUse" cx="{R}" cy="{R}" r="{R}"><stop offset="0" stop-color="#26343c" stop-opacity="0"/><stop offset=".205" stop-color="#26343c" stop-opacity="0"/><stop offset=".235" stop-color="#26343c" stop-opacity=".70"/><stop offset=".97" stop-color="#26343c" stop-opacity=".62"/><stop offset="1" stop-color="#26343c" stop-opacity=".62"/></radialGradient></defs><rect width="800" height="800" fill="url(#wetg)"/>')
def rain(c, a=1.):
    rs = np.random.RandomState(4); X, Z = rs.uniform(-7, 7, 330), rs.uniform(1.0, 15, 330); ph = rs.uniform(0, 1, 330); X2, Z2 = rs.uniform(-6, 6, 90), rs.uniform(1.5, 12, 90)
    def f(F, J):
        for x, z, p in zip(X, Z, ph):
            if math.hypot(x-DRY[0], z-DRY[1]) < DRY[2]+.06: continue
            v = (c.t*1.9+p) % 1; y = 8.5*(1-v); p0, k = J(x, y, z); p1 = J(x+.05, y+.55, z)[0]
            if not(-50 < p0[0] < 1970 and -200 < p0[1] < 1200): continue
            w_ = max(1.5, min(5, k*.012)); F.poly([p0+[-w_/2, 0], p0+[w_/2, 0], p1+[w_/2, 0], p1+[-w_/2, 0]], (232, 222, 208), .50*a, False)
        for i, (x, z) in enumerate(zip(X2, Z2)): # 溅起的水花
            dd = math.hypot(x-DRY[0], z-DRY[1])
            if dd < DRY[2]+.1: continue
            on = math.hypot(x, z-6) < 3.4; y = LH if on else 0; v = (c.t*2.3+i*.37) % 1; o, k = J(x, y+.02, z); F.rib([o+k*np.array([.13*v*math.cos(q), .05*v*math.sin(q)]) for q in np.linspace(0, 6.28, 12)], max(1.5, k*.012), (236, 230, 220), .7*a*(1-v), False, ta=.01, tb=.01)
        rm = [(DRY[0]+(DRY[2]+.05)*math.cos(q), DRY[1]+(DRY[2]+.05)*math.sin(q)) for q in np.linspace(0, 6.28, 26)[:-1]] # 圈边上溅一圈，看得出雨到这儿就断
        for i, (x, z) in enumerate(rm): v = (c.t*2.0+i*.618) % 1; o, k = J(x, LH+.02+.16*4*v*(1-v), z); F.dot(*o, max(1.5, k*.016), (240, 234, 224), .8*a*(1-v*.6), False)
    c.F(f)
@tk(37, 0, 39, 1, 'BR', RAIN, [(37, 0, R_(.2, 2.6, 1.0, -.2, 1.7, 7.5, 1120), 6.), (38, .3, R_(.4, 4.0, -.8, -.1, 1.2, 7.4, 1080), 8.), (39, .15, look_at(.2, 6.6, .2, .0, .9, 6.3, 1200), 8.), (39, .6, look_at(.1, 7.6, 1.2, .0, .9, 6.0, 1450), 8.2)], fade=.45, dof=.4, every=.16)
def _(c):
    f = c.T; r = ease((f-T(37, .35))/.7); lie(c, 'youz', YX+1.35, 6.0, left=True, eyes='closed' if f < T(39, .2) else 'open' if f < T(39, .55) else 'happy', look=(0, -4), mouth='flat' if f < T(39, .5) else 'smile', armR=-.3, armL=.2); smoke(c, YX+.55, LH+.5, 6.0, .8*(1-c.on(39, .1, 1.)), 4, 1.2)
    t = bake('wet9', 800, 800, wetq, 1.); X0, Z0, RR = DRY[0], DRY[1], 1.35/.22
    if r > .02: c.w.grid(lambda a, b: (min(LR*.985, max(0, b*LR*.985))*math.sin(a*6.283+math.pi/8), LH+.012, 6+b*LR*.985*math.cos(a*6.283+math.pi/8)), 24, 1, t) if 0 else None
    if r > .02:
        n_ = 24; ring_ = [(LR*.93*math.sin(q), 6+LR*.93*math.cos(q)) for q in np.linspace(0, 6.2832, n_+1)]; uv = lambda x, z: (.5+(x-X0)/(2*RR), .5-(z-Z0)/(2*RR))
        for (xa, za), (xb, zb) in zip(ring_, ring_[1:]): c.w.tri([np.array([X0, LH+.015, Z0]), np.array([xa, LH+.015, za]), np.array([xb, LH+.015, zb])], [uv(X0, Z0), uv(xa, za), uv(xb, zb)], t, 36, r, -.05, [(1., 0)]*3, c.out)
        gw = bake('wetp9', 16, 16, lambda g: g.add('<rect width="16" height="16" fill="#26343c"/>'), 1.); flat(c.w, gw, -26, 26, -8, 30, .015, c.out, fl=36, op=.50*r)
        g = c.on(39, .1, .8); g > 0 and c.F(lambda F, J: gl_(F, J, X0, LH+.1, Z0, 1.5, .20*g, GOLD))
    rain(c, r); q = T(37, .25)
    for i, (x, z) in enumerate(CROWD+[(xx, zz) for _, xx, zz in FRD]+[(-5.6, 3.6), (5.8, 3.8), (-7, 6), (7.4, 7), (-8, 9), (8.6, 10), (-6, 15.4), (6.4, 15.8), (-2, 15.6), (2.2, 16), (-9, 13), (9.4, 13.4), (0, 17), (-4, 17.5), (4.4, 17.6)]):
        s = max(0, f-q-.16*(i % 9)); sd = 1 if (i*7) % 3 else -1; v = (2.0+.3*(i % 4))*s; run_ = s > 0
        x2, z2 = x+sd*v, z+(.5 if z > 5 else -.12)*v*.5
        if abs(x2) > 13: x2 = ((x2+13) % 26)-13
        if math.hypot(x2, z2-6) < 4.3: z2 = 6+(1 if z2 > 6 else -1)*math.sqrt(max(0, 4.3**2-x2*x2))
        M(c, ['dizi', 'xin', 'dizi', 'zhao'][i % 4], x2, z2, walk=run_, run=1, flip=sd < 0, eyes='strain' if i % 2 else 'half', mouth='o' if run_ else 'flat', armR=-2.55 if run_ else -.3, armL=-2.45 if run_ else -.2, eR=-.9, eL=-.9, lean=.1*run_)
    x, z, _, ww, d = way(c, (37, .3, YX-1.6, 6.7), (38, .3, -7.5, 7.6)); f < T(38, .3) and M(c, 'jd', x, z, y=LH if x > -3.5 else 0., walk=ww, run=1, flip=True, eyes='strain', armR=-2.5, armL=-2.4, eR=-.9, eL=-.9)
# ---- 0 假如 ----
INN = (('han', -2.75, 7.5, 0), ('shen', -1.75, 7.15, 1), ('wan', .75, 7.1, 2), ('zhao', 1.75, 7.35, 3), ('qian', 2.7, 7.8, 4))
def plus(V, x, y, s, a): im = kit.pic(('plus', s), 170, 110, lambda g: g.add(f'<text x="85" y="84" {SF} font-size="76" text-anchor="middle" fill="#ffd24a" stroke="#8a3420" stroke-width="16" paint-order="stroke">+1</text>'), s); ov(V, im, x-im.shape[1]/2, y-im.shape[0]/2, a)
@tk(-3, 0, -1, 1, 'BS', AFT, [(-3, 0, R_(-.4, 2.5, 1.3, -.5, 2.9, 6.3, 1130), 5.), (-3, .5, R_(-.4, 2.35, 1.7, -.5, 2.05, 6.4, 1200), 4.8), (-2, .5, R_(-.3, 2.5, 2.3, -.35, 2.2, 6.9, 1250), 4.6), (-2, .97, R_(-.3, 2.5, 2.5, -.35, 2.25, 6.9, 1260), 4.4), (-1, .42, look_at(-.35, 1.5, 1.7, -.35, 4.05, 6.6, 960), 9.), (-1, 1, look_at(-.35, 1.5, 1.6, -.35, 4.15, 6.6, 940), 9.)], dof=.45, every=.12)
def _(c):
    f = c.T; land = T(-3, .36); up = T(-3, .74); d = dayn(f); tw = (f-T(-3))/(land-T(-3)); pr = min(1, max(0, (f-T(-2, .12))/(T(-2, .95)-T(-2, .12))))
    if f < land: # 手舞足蹈从天上掉下来
        yc = LH+.45+(1-tw**1.8)*2.75; ro = 4.4*(1-tw)-1.30*tw; y = yc-.55
        M(c, 'you', YX+.85*math.sin(ro), YZ9+.1, y=LH, dy=yc-.85*math.cos(ro)-LH, rot=ro, contact=0, eyes='wide', mouth='o', armR=-2.4+.6*math.sin(c.t*24), armL=2.2+.6*math.cos(c.t*22), eR=-.4, eL=.4, snap=1)
        c.F(lambda F, J: [F.rib([J(YX+q*.17, y+1.7+k*.28, YZ9+.3)[0] for k in range(9)], J(0, 1, 6)[1]*.035, CREAM, .75, False, ta=.05, tb=.8) for q in (-3, -1.4, 1.4, 3)])
    elif f < up: lie(c, 'you', YX-.75, YZ9, eyes='strain', mouth='teeth', armR=-2.2, armL=-2.0)
    else: M(c, 'you', YX, YZ9, y=LH, eyes='wide' if f < T(-2, .55) else 'open' if f < T(-1, .1) else 'wide', mouth='flat' if f < T(-2, .4) else 'o' if f > T(-1, .15) else 'smile', look=(-4, 0) if f < T(-2, .3) else (4, 0) if f < T(-1, .05) else (2, -7), tilt=-.24*c.on(-1, .05, .3), armR=-.3-1.0*has(c, -2, .55, .95), eR=-.7, armL=-.2)
    jolt(c, land, 9); v = f-land; 0 < v < .55 and c.F(lambda F, J: (puff(F, JL(J), YX+.2, YZ9, v/.55, 1, 11, 1.3), puff(F, JL(J), YX+.2, YZ9, v/.55, -1, 11, 1.3), ring(F, JL(J), YX, YZ9, v/.55, 1.5, CREAM)))
    for w_, x, z, k in INN: # 围上来的人：从冷脸到笑脸，越站越近
        t0 = T(-2, .02+.03*k); xx = x+(YX-x)*.20*pr; zz = z-.25*pr; warm = d > 18+6*k; hot = d > 52+5*k
        M(c, w_, xx, zz, y=LH, flip=x > YX, walk=0 < pr < 1 and False, eyes='wide' if land < f < up+.1 else 'happy' if hot else 'open' if warm else 'half', mouth='o' if land < f < up+.1 else 'grin' if hot and k % 2 else 'smile' if warm else 'flat', armR=-.3-(1.5+.25*math.sin(c.t*9+k))*(hot and k in (1, 3)), armL=-.2, eR=-.6, lean=.07*pr, look=(3, 1) if f < T(-1) else (2, -4), hy=-3*abs(math.sin(c.t*7+k))*hot)
        f > t0 and c.B(d, xx, zz, y=LH+2.15, a=min(1, (f-t0)/.2))
    for i, (x, z) in enumerate(CROWD):
        M(c, ['dizi', 'xin', 'dizi'][i % 3], x, z, flip=x > 0, look=(0, -2), eyes='happy' if d > 40+(i*11) % 40 else 'open', mouth='smile' if d > 30 else 'flat'); f > T(-2, .1) and c.B(d, x, z, y=2.15, a=min(1, (f-T(-2, .1))/.3))
    if T(-2, .15) < f < T(-1, .5): # 头顶一个个冒 +1
        def g(V):
            for w_, x, z, k in INN:
                for q in range(2):
                    u = ((f-T(-2, .15))*1.6+k*.23+q*.5) % 1; X, Y = kit.proj(c.cam, x+(YX-x)*.2*pr+.30, LH+2.42+.55*u, z-.3); plus(V, X, Y, .62, min(1, u*6)*(1-u)**.8)
        c.post(g)
    a = c.on(-1, 0, .35); n = max(1, d); a > 0 and skybar(c, n, a); done = T(-1, .70)
    if a > .3: e = min(1, (a-.3)/.4); X, Y = kit.proj(c.cam, 0, BY+BHI+9, BZ); c.post(lambda V: ov(V, kit.pic('tiandao', 420, 190, lambda g: g.add(f'<text x="210" y="140" {SF} font-size="128" text-anchor="middle" fill="#fff6de" stroke="#7a2c20" stroke-width="16" paint-order="stroke">天道</text>'), 1.), X-210, max(20, Y-120), e))
    s = f-done; 0 < s < .5 and c.F(lambda F, J: gl_(F, J, 0, BY+5, BZ, 55, .55*(1-s/.5), GOLD))
kit.SH.sort(key=lambda s: s['t0']); bad = [(a['b'], a['t1'], b['t0']) for a, b in zip(SH, SH[1:]) if abs(a['t1']-b['t0']) > 1e-6]; assert not bad and abs(SH[-1]['t1']-TOTAL) < 1e-6, (bad, SH[-1]['t1'], TOTAL)
frame = lib6.frame
import os, kit3
if not os.environ.get('OLD'): kit3.install(lib6, sys.modules[__name__])
if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'n': print(len(SH), TOTAL/len(SH), [(s['b'], round(s['t1']-s['t0'], 1)) for s in SH])
    if a in ('grid', 'at'):
        I = []; ts = [float(x) for x in sys.argv[3:]] if a == 'at' else list(np.arange(*map(float, sys.argv[3:6])))
        for t in ts: q = cv2.resize(frame(min(t, TOTAL-.65)), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(q, f"{t:.1f}", (560, 30), 0, .7, (0, 0, 255), 2); I.append(q)
        while len(I) % 3: I.append(np.zeros((360, 640, 3), np.uint8))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[k:k+3]) for k in range(0, len(I), 3)]), [1, 86])
    if a == 'mid': # 每个镜头中间一帧
        I = []
        for s in SH[int(sys.argv[3]):int(sys.argv[4])]:
            t = s['t0']+(s['t1']-s['t0'])*float(sys.argv[5] if len(sys.argv) > 5 else .6); q = cv2.resize(frame(t), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(q, f"{s['b']} {t:.1f}", (440, 30), 0, .7, (0, 0, 255), 2); I.append(q)
        while len(I) % 3: I.append(np.zeros((360, 640, 3), np.uint8))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[k:k+3]) for k in range(0, len(I), 3)]), [1, 86])
    if a == 'one': cv2.imwrite(sys.argv[2], frame(float(sys.argv[3])), [1, 93])
    if a == 'seg':
        import subprocess; from world import film
        n0, n1 = int(sys.argv[2]), int(sys.argv[3]); o = sys.argv[4]
        lib6.TWIN[0] = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p {o}_clean.mp4'.split(), stdin=subprocess.PIPE)
        film(o+'.mp4', lambda i: frame((n0+i)/25), n1-n0); lib6.TWIN[0].stdin.close(); lib6.TWIN[0].wait()
