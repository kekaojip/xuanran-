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
def hudof(t):
    if OPEN: return '第62天 · 好感62%|炼气一层'
    D = next(d for b, d in ((274, 92), (267, 85), (263, 80), (258, 75), (255, 73), (150, 68), (124, 67), (114, 66), (113, 64), (56, 63), (0, 62)) if t >= T(b))
    if D == 0: return ''
    lv = '炼气二层' if t >= T(125) else '炼气一层'
    return f'第{D}天 · 好感{D}%|{lv}'
POPS = [] if OPEN else [T(125)]; lib6.hudof = hudof; lib6.POPS = POPS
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
HAN0, WAN0, SHEN0, YOU0 = (-2.6, 7.6), (-.6, 7.8), (3.4, 6.4), (.6, 5.6)
@tk(0, 0, 5, 1, 'HX', DAY, [(0, 0, R_(4.6, 1.95, 2.6, 4.4, 2.05, 6.0, 1550), 3.4), (1, 0, R_(4.3, 1.92, 2.7, 3.9, 2.0, 6.2, 1500), 3.6), (1, .02, R_(.7, 1.8, 1.4, 1.1, 1.6, 6.6, 1150), 5.2), (2, 1, R_(.6, 1.8, 1.1, 1.0, 1.6, 6.6, 1120), 5.5),
    (3, 0, R_(.6, 1.8, 1.1, 1.0, 1.6, 6.6, 1120), 5.5), (3, .02, R_(-2.4, 1.85, 4.4, -2.6, 2.0, 7.6, 1380), 3.2), (3, 1, R_(-2.4, 1.85, 4.5, -2.6, 2.0, 7.6, 1400), 3.1),
    (4, 0, R_(-2.4, 1.85, 4.5, -2.6, 2.0, 7.6, 1400), 3.1), (4, .02, R_(-.9, 1.85, 4.6, -.6, 2.0, 7.8, 1380), 3.2), (4, 1, R_(-.9, 1.85, 4.7, -.6, 2.0, 7.8, 1400), 3.1),
    (5, 0, R_(-.9, 1.85, 4.7, -.6, 2.0, 7.8, 1400), 3.1), (5, .02, R_(4.0, 1.9, 3.0, 3.4, 2.1, 6.4, 1300), 3.5), (5, 1, R_(4.0, 1.95, 3.1, 3.4, 2.15, 6.4, 1400), 3.4)], fade=.0)
def _(c):
    f = c.T; up = f > T(0, .55)
    M(c, 'you', *YOU0, eyes='open' if not up else ('wide' if f < T(1, .4) else 'open'), look=(3, -3) if up else (0, 2), mouth='flat' if f < T(0, .6) else 'o' if f < T(1, .2) else 'flat', armR=-.3, tilt=-.04*up)
    M(c, 'han', *HAN0, eyes='half', look=(3, 0), mouth='flat', armR=-.9, eR=-1.2, handR=lib6.pg_(-1.0))
    M(c, 'wan', *WAN0, flip=True, eyes='happy', mouth='smile', armR=-.5, look=(-2, 0))
    xs, zs, _, ws, _ = way(c, (0, 0, 4.7, 5.9), (1, .6, SHEN0[0], SHEN0[1]))
    M(c, 'shen', xs, zs, walk=ws, flip=True, eyes='open', mouth='flat', armR=-.3, look=(-2, 0))
    n = 61+30*min(1, max(0, (f-T(0, .1))/(T(5, .1)-T(0, .1))))**1.4 # 条一直在涨，到“九十一”才停
    c.B(round(n), xs, zs); c.B(63, *HAN0, a=c.on(3, 0, .2)); c.B(66, *WAN0, a=c.on(4, 0, .2))
    f < T(5, .2) and c.F(lambda F, J: gl_(F, J, xs, 2.15, zs, .7, .35+.15*math.sin(c.t*6), GOLD))
@tk(6, 0, 10, 1, 'TP', TPD, [(6, 0, R_(-.1, 1.5, -.6, -.1, 1.3, 3.4, 1350), 3.8), (8, 0, R_(-.3, 1.45, .3, -.4, 1.1, 3.4, 1400), 3.0), (10, 1, R_(-.4, 1.45, .5, -.6, 1.25, 3.4, 1450), 2.8)], fade=.35)
def _(c):
    f = c.T; c.P('ce', -.5, 3.3, 1.25, y=.46, fl=0, key=-.1)
    M(c, 'you', -1.05, 3.5, y=.45, sit=True, eyes='open' if f < T(9) else 'half' if f < T(10) else 'wide', look=(2, 4) if f < T(10) else (3, -2), mouth='flat', armR=-.9-.3*has(c, 6, .2, .7), eR=-.8, armL=-.6)
    M(c, 'wan', .9, 3.5, y=.45, rot=1.4, dy=10, eyes='closed') if f < T(9) else M(c, 'wan', .68, 3.5, y=.45, sit=True, flip=True, eyes='half', mouth='flat', armR=-.4)
    a = c.on(6, .5, .3)*(1-c.on(10, .3, .3)); c.post(lambda V: ledger(V, a, c.on(7, 0, 2.2)))
@tk(11, 0, 12, 1, 'TP', TPD, [(11, 0, R_(-.1, 1.5, .2, -.1, 1.3, 3.4, 1350), 3.2), (12, 1, R_(.3, 1.45, .8, .5, 1.25, 3.4, 1420), 2.6)])
def _(c):
    f = c.T; M(c, 'you', -1.05, 3.5, y=.45, sit=True, eyes='open', look=(3, 0), mouth=say(c, (11, .0, 1), e='flat'), armR=-.5, eR=-.6)
    M(c, 'wan', .68, 3.5, y=.45, sit=True, flip=True, eyes='open' if f < T(12) else 'happy', mouth=say(c, (12, 0, 1), e='smile'), armR=-.4-.7*has(c, 12, 0, .8), eR=-.4, look=(-3, 0), tilt=.06*has(c, 12, 0, 1))
@tk(13, 0, 19, 1, 'YM', EVE, [(13, 0, R_(.2, 1.7, .8, .5, 1.5, 7.2, 1300), 6.2), (14, .2, R_(.9, 1.6, 3.4, .5, 1.45, 7.2, 1400), 3.8), (16, 0, R_(1.2, 1.6, 3.6, 1.0, 1.4, 7.2, 1450), 3.6), (18, 0, R_(1.4, 1.6, 3.9, 1.2, 1.35, 7.1, 1500), 3.2), (19, 1, R_(1.4, 1.6, 4.1, 1.2, 1.3, 7.1, 1560), 3.0)], fade=.3)
def _(c): # 回忆：昨晚，院门口，万小山连比画带演
    f = c.T; crush = T(19, .3)
    nose = has(c, 14, .1, 1); blk = has(c, 16, .1, .9); grab = has(c, 17, .1, 1)
    arm = -2.3*nose-1.4*blk-.8*grab-.4
    stick = lib6.shuz if (nose or blk or f < T(14)) and f < T(16, .6) else None
    M(c, 'wan', .2, 7.2, eyes='happy' if f < T(15) else ('open' if f < T(19, .3) else 'wide'), mouth=say(c, (13, 0, 1), (14, 0, 1), (15, 0, 1), (16, 0, 1), (17, 0, 1), (19, 0, 1), e='flat' if f < crush else 'o'),
      armR=arm, eR=-1.6*nose-.8*blk, armL=-.8*grab, eL=-.6*grab, handR=stick, look=(3, 0) if f < crush else (3, -1), hy=-8*grab, lean=.15*grab)
    T(16, .6) < f < T(16, .9) and c.F(lambda F, J: burst(F, J, .55, 1.5, 7.1, (f-T(16, .6))/(T(16, .9)-T(16, .6)), 1, .25, 5, CREAM))
    hold_ = f < crush; tense = c.on(15, .5, .5)
    M(c, 'shen', 2.1, 7.2, flip=True, eyes='half' if f < T(15, .3) else 'open', mouth=say(c, (18, 0, 1), e='flat'), armR=-1.0-.2*tense, eR=-1.2, handR=lib7cup if hold_ else None, look=(-3, 0), lean=.08*tense, hx=1.5*math.sin(c.t*30)*tense*(f < crush))
    s = f-crush
    0 < s < .5 and c.F(lambda F, J: [F.dot(*(J(1.75+.25*math.cos(k*1.3)*s*2, 1.05-1.2*s*s+.15*math.sin(k)*s, 7.1)[0]), J(0, 1, 7.1)[1]*.022, CREAM, 1-s*1.6, False) for k in range(9)])
    s > .25 and c.P('bowl', 1.7, 7.05, .5, y=.02, fl=0, key=-.1)
    c.post(lambda V: memtint(V))
@tk(20, 0, 21, 1, 'TP', TPD, [(20, 0, R_(.2, 1.45, .4, .3, 1.15, 3.4, 1400), 3.0), (21, 0, R_(.6, 1.35, .9, .9, 1.0, 3.3, 1450), 2.4), (21, 1, R_(.6, 1.35, 1.0, .9, 1.0, 3.3, 1460), 2.3)], fade=.3)
def _(c):
    f = c.T; dig = c.on(20, .1, .6); up = c.on(20, .6, .5)
    M(c, 'you', -1.05, 3.5, y=.45, sit=True, eyes='open' if f < T(21) else 'half', look=(3, -1), mouth='flat')
    M(c, 'wan', .68, 3.5, y=.45, sit=True, flip=True, eyes='open' if f < T(21) else 'happy', mouth=say(c, (21, 0, 1), e='grin'), armR=-1.0*dig, armL=-1.0*dig, eR=-.6, eL=-.6, lean=.3*dig*(1-up), hy=12*dig*(1-up))
    if up > 0:
        for k in range(8): c.P('bowl', 1.42, 3.4, 1.5, y=.1+.35*up+k*.09, fl=0, key=-.1)
# 后山下来的闭关师兄
@tk(22, 0, 25, 1, 'SD', AFT, [(22, 0, R_(-.6, 1.7, -1.6, .2, 1.65, 8, 1300), 8.), (23, .5, R_(-.2, 1.65, 1.6, .3, 1.5, 6.5, 1380), 4.4), (25, 1, R_(-.1, 1.6, 2.0, .3, 1.5, 6.4, 1400), 4.1)], fade=.45)
def _(c):
    f = c.T; x, z, _, w, d = way(c, (22, 0, 1.2, 12.), (23, .2, .9, 6.6)); up = f > T(23, .3)
    M(c, 'bg', x, z, walk=w, flip=True, eyes='half' if not up else 'open', look=(0, 4) if not up else (0, 0), mouth=say(c, (25, 0, 1), e='flat'))
    M(c, 'you', -.5, 6.3, eyes='open', look=(3, 0), mouth=say(c, (24, .2, .95), e='flat'), armR=-.3-.5*has(c, 24, .2, .9))
    pop(c, 1, x, z, T(23, .45))
# 山门：七个新弟子
NEWX = [-2.6, -1.8, -1.0, -.2, .6, 1.4, 2.2]
@tk(26, 0, 34, 1, 'GK', AFT, [(26, 0, R_(0, 1.8, -2.5, 0, 1.8, 8, 1100), 7.), (27, .2, R_(.0, 1.8, -.2, -.1, 1.6, 6.4, 1150), 6.6), (28, .5, R_(1.2, 1.7, 2.2, 2.0, 1.6, 6.5, 1300), 4.4), (31, 1, R_(1.0, 1.7, 2.4, 1.8, 1.6, 6.4, 1320), 4.2), (32, .2, R_(.2, 1.75, 1.2, .4, 1.55, 6.2, 1200), 5.2), (34, 1, R_(.2, 1.75, 1.4, .5, 1.55, 6.2, 1220), 5.0)], fade=.45)
def _(c):
    f = c.T; x, z, _, w, d = way(c, (26, 0, -.6, 1.5), (26, .8, 1.0, 5.6))
    M(c, 'you', x, z, walk=w, eyes='open', look=(3, 0) if f > T(28) else (0, 0), mouth=say(c, (32, .1, 1), (33, 0, 1), (34, 0, .4), e='flat') if 0 else 'flat', armR=-.25)
    for i, X in enumerate(NEWX):
        last = i == 6; M(c, 'xin', X, 6.4+.1*(i % 2), flip=False if X < 1 else True, eyes='open' if not last or f < T(29) else 'happy', mouth='flat' if not last else say(c, (30, 0, 1), (31, 0, 1), e='smile'), armR=-.25-.9*(last and has(c, 30, .1, .6)))
        pop(c, 62 if last else 1, X, 6.4+.1*(i % 2), T(27, .25+.08*i) if not last else T(28, .1))
    th = c.on(32, 0, .4)*(1-c.on(34, .95, .2)); c.post(lambda V: th > .01 and (pane(V, th), txt(V, '睡一百天 · 人人都喜欢你', 960, 400, 56, th*(1-c.on(34, .2, .3)), '#8a7a5c'), txt(V, '先得让人看见你', 960, 520, 60, th*c.on(34, .2, .3), '#7a2c20')))
# 告示
@tk(35, 0, 47, 1, 'GK', AFT, [(35, 0, R_(-1.0, 1.7, 3.0, -2.2, 1.6, 7.6, 1300), 4.6), (37, 0, R_(-1.6, 1.75, 5.2, -2.3, 1.7, 7.7, 1400), 2.5), (40, 0, R_(-1.0, 1.7, 3.4, -1.8, 1.5, 7.4, 1350), 4.0), (44, 0, R_(-.4, 1.65, 3.6, -1.2, 1.45, 7.2, 1380), 3.6), (47, 1, R_(-.4, 1.65, 3.9, -1.2, 1.45, 7.2, 1400), 3.3)])
def _(c):
    f = c.T; c.P('gao', -2.3, 7.9, 1.)
    x, z, _, w, d = way(c, (40, 0, -.2, 6.6), (40, .7, -1.4, 7.1)); M(c, 'you', x, z, walk=w, flip=True, eyes='open', look=(-2, -3) if f < T(40) else (0, 0), mouth=say(c, (41, 0, 1), e='flat'), armR=-.25-1.2*c.on(43, .2, .3)*(1-c.on(43, .8, .2)), eR=-.3)
    M(c, 'dizi', -2.9, 7.0, eyes='half', mouth=say(c, (42, 0, 1), e='flat'), armR=-.3, handR=lib6.zhih)
    for i, X in enumerate((.4, 1.1, 1.8)): M(c, 'dizi' if i != 1 else 'xin', X, 7.6+.2*i, flip=True, eyes='open', look=(-3, -2))
    xw, zw, _, ww, _ = way(c, (44, 0, 1.6, 4.6), (44, .7, .2, 6.6)); M(c, 'wan', xw, zw, walk=ww, run=1, flip=True, eyes='wide', mouth=say(c, (45, 0, 1), (46, 0, 1), (47, 0, 1), e='o'), armR=-1.3*has(c, 45, 0, 1), eR=-.3, sweat=f > T(44)) if f > T(44) else None
    a = c.on(36, 0, .4)*(1-c.on(39, .95, .3)); c.post(lambda V: a > .01 and (soften(V, a*.6, .6), [txt(V, s, 960, 300+i*110, 70 if i == 0 else 56, a*ease(c.at(36+i if i < 4 else 39, .1)/.3), '#a8321f' if i == 0 else '#2a2420') for i, s in enumerate(('黄枫谷 门内小比', '炼气一至四层 单独一组', '前八 赏灵石', '前三 住半年洞府', '头名 再加上品法器'))]))
    v = c.at(43, .5); 0 < v < .4 and c.F(lambda F, J: burst(F, J, -2.15, 1.6, 7.6, v/.4, 1, .4, 3, (60, 60, 210)))
# 当晚 · 买卖簿
@tk(48, 0, 55, 1, 'TP', TPNN, [(48, 0, R_(-.1, 1.5, -.6, -.1, 1.4, 3.4, 1350), 3.8), (52, 0, R_(-.2, 1.45, .4, -.2, 1.1, 3.4, 1400), 2.9), (55, 1, R_(-.2, 1.45, .2, -.2, 1.2, 3.4, 1380), 3.2)], fade=.5)
def _(c):
    f = c.T; c.P('ce', -.2, 3.22, 1.25, y=.46, fl=0, key=-.1); wr = has(c, 52, 0, 1)
    M(c, 'you', -1.05, 3.5, y=.45, sit=True, eyes='open', look=(2, 3) if f < T(53) else (0, 0), mouth=say(c, (49, 0, 1), (51, 0, 1), e='flat'), armR=-.7-.4*has(c, 48, .3, .8), eR=-.9)
    M(c, 'wan', .68, 3.5, y=.45, sit=True, flip=True, eyes='open' if f < T(51) else 'wide' if f < T(52) else 'half', look=(-2, 4) if wr else (0, 0), mouth=say(c, (50, 0, 1), e='flat'), armR=-1.1-.2*math.sin(c.t*14)*wr, eR=-.8, handR=lib6.shuz if f > T(49) else None)
    a = c.on(53, 0, .4)*(1-c.on(55, .9, .2)); c.post(lambda V: a > .01 and (pane(V, a), txt(V, '天灵根', 640, 380, 64, a, '#2a5a4c'), txt(V, '一层 → 二层', 640, 470, 44, a), txt(V, '早忘了', 640, 540, 40, a*c.on(54, 0, .3), '#8a7a5c'), txt(V, '伪灵根', 1280, 380, 64, a*c.on(55, 0, .3), '#7a2c20'), txt(V, '练到十二层', 1280, 470, 44, a*c.on(55, .3, .3), '#c4502e')))
# 第63天：十一位伪灵根师兄
BRO = [('zhao', -2.4, 6.4), ('qian', -1.6, 7.2), ('chen', 1.8, 6.6), ('dizi', -.6, 8.0), ('dizi', .4, 8.2), ('xin', 1.2, 7.8), ('dizi', 2.4, 7.6), ('dizi', -2.8, 7.8), ('xin', -1.8, 8.6), ('dizi', .2, 9.0), ('dizi', 1.6, 8.8)]
def bros(c, skip=(), **o):
    for i, (w, x, z) in enumerate(BRO):
        if i in skip: continue
        M(c, w, x, z, flip=x > 0, eyes='open', look=o.get('look', (0, 0)), mouth='flat', tilt=.04*math.sin(c.t*2+i), armR=-.25)
@tk(56, 0, 59, 1, 'HX', DAY, [(56, 0, R_(-1.0, 2.0, -.2, -.3, 1.2, 7.4, 1150), 7.), (59, 1, R_(-.8, 1.8, .8, -.2, 1.2, 7.4, 1220), 6.4)], fade=.5)
def _(c):
    f = c.T
    for i, (w, x, z) in enumerate(BRO):
        t0 = T(56, .1+.05*i); xx, zz, _, ww, _ = way(c, (56, .1+.05*i, -3.8, 9.8), (56, .6+.05*i, x, z)) if f < T(57, .5) else (x, z, 0, 0, 0)
        M(c, w, xx, zz, walk=ww, flip=xx > 0 if not ww else False, eyes='open', mouth='flat')
    M(c, 'you', -.6, 5.2, eyes='wide', mouth='o', look=(-3, 1)); M(c, 'wan', .7, 5.0, flip=True, eyes='happy', mouth=say(c, (58, 0, 1), (59, 0, 1), e='smile'), armR=-1.2*has(c, 58, 0, 1), eR=-.3)
# 飞刀：掉地 → 越墙 → 一把变两把
KS = (-.6, 1.25, 5.3)
@tk(60, 0, 70, 1, 'HX', DAY, [(60, 0, R_(-2.6, 1.6, 2.6, -.4, 1.3, 7., 1300), 4.6), (62, .5, R_(.6, 1.6, 2.4, -.7, 1.15, 6.4, 1300), 4.4), (63, 0, R_(.5, 1.6, 2.8, -.8, 1.3, 5.4, 1400), 3.2), (65, 0, R_(-2.4, 1.8, 2.0, .2, 2.2, 9.4, 1150), 7.), (66, .5, R_(-1.2, 1.6, 3.0, .4, 1.4, 6.2, 1350), 4.0), (69, 0, R_(.2, 1.5, 3.4, -.3, 1.35, 5.2, 1500), 2.2), (70, 1, R_(.2, 1.55, 3.2, -.3, 1.4, 5.2, 1480), 2.4)])
def _(c):
    f = c.T; th1 = T(60, .55); th2 = T(65, .05)
    hold_ = f < th1 or (T(63) < f < th2) or f > T(69)
    M(c, 'you', -.6, 5.2, eyes='open' if f < T(62) else 'half' if f < T(63) else 'open', mouth='flat', armR=-1.5 if hold_ else -.4, eR=-.2, handR=lib6.jue if not hold_ else None, armL=-.3)
    M(c, 'zhao', -1.4, 5.8, flip=False, eyes='half' if f < T(63) else 'open', mouth=say(c, (64, 0, 1), e='flat'), armR=-1.3*c.on(63, 0, .3), eR=-.3) if f > T(62, .8) else M(c, 'zhao', -2.4, 6.4, eyes='half', mouth='flat')
    bros(c, skip=(0,) + ((1,) if T(66) < f < T(67, .8) else ()))
    # 第一刀：飞三丈，掉地上
    if th1 <= f < T(63):
        s = f-th1; d = min(s/.7, 1); x = KS[0]+3.0*d; y = KS[1]+.3*math.sin(math.pi*d) if s < .7 else max(.05, KS[1]-4.9*(s-.7)**2); knife(c, x, y, KS[2]+1.4*d, r=-1.5 if s < .7 else -2.6*min(1, (s-.7)/.3))
        s < .7 and c.F(lambda F, J: ktrail(F, J, lambda t: (KS[0]+3.0*min(1, (t-th1)/.7), KS[1]+.3*math.sin(math.pi*min(1, (t-th1)/.7)), KS[2]+1.4*min(1, (t-th1)/.7)), f))
    # 第二刀：越过院墙
    if th2 <= f < T(66):
        s = f-th2; d = s/1.0; x = KS[0]+2.0*d; y = KS[1]+2.4*d; z = KS[2]+5.*d; d < 1.2 and knife(c, x, y, z, r=-1.2)
        d < 1.2 and c.F(lambda F, J: ktrail(F, J, lambda t: (KS[0]+2*(t-th2), KS[1]+2.4*(t-th2), KS[2]+5*(t-th2)), f))
    v = c.at(65, .7); 0 < v < .5 and c.F(lambda F, J: burst(F, J, 1.6, 3.2, 11., v/.5, 1, .8, 4, (60, 60, 210)))
    # 钱师兄捡回两把
    if f > T(66):
        xq, zq, _, wq, _ = way(c, (66, .0, -1.6, 7.2), (66, .25, -3.6, 9.4), (67, .2, -3.6, 9.4), (67, .9, -.4, 5.9))
        two = f > T(67, .2); M(c, 'qian', xq, zq, walk=wq, flip=xq > -.4 and f > T(67, .2), eyes='happy' if two else 'open', mouth=say(c, (68, 0, 1), e='smile'), armR=-1.2 if two else -.2, armL=-1.2 if two else -.2, eR=-.3, eL=-.3)
        if two and f < T(69, .2): knife(c, xq+.35, 1.1, zq-.05, r=-.4, s=1.); knife(c, xq-.35, 1.1, zq-.05, r=.4, s=.8)
    if f > T(69, .2): # 小的推进大的刀背
        u = c.on(69, .2, .9); knife(c, -.2, 1.35, 5.0, r=-1.57, s=1.3); knife(c, -.2+.5*(1-u), 1.35, 5.0, r=-1.57, s=1.0, key=-.18)
        v = c.at(69, .8); 0 < v < .3 and c.F(lambda F, J: burst(F, J, -.2, 1.35, 5.0, v/.3, 1, .35, 6, GOLD))
# 陈师兄：黄龙丹、搭脉、倒茶、捂杯
CX, CZ = 1.0, 5.4
@tk(71, 0, 87, 1, 'HX', DAY, [(71, 0, R_(.2, 1.55, 1.4, .3, 1.3, 5.6, 1300), 4.3), (75, 0, R_(.1, 1.5, 2.6, .2, 1.25, 5.4, 1450), 2.9), (79, 0, R_(-.2, 1.55, 2.2, .4, 1.25, 5.4, 1400), 3.3), (84, 0, R_(.3, 1.45, 2.4, .2, 1.1, 5.5, 1450), 3.2), (87, 1, R_(.5, 1.45, 2.9, .3, 1.05, 5.4, 1500), 2.6)])
def _(c):
    f = c.T; table(c.w, .2, 5.55, 1.3, .7, .6, n='tabtop') if 0 else None
    c.P('bowl', .2, 5.55, .9, y=.0, fl=0) if 0 else None
    pulse = has(c, 75, 0, 1) or has(c, 76, 0, 1); tea = f > T(84); cover = f > T(86, .4)
    M(c, 'you', -.6, 5.3, eyes='open' if f < T(77) else 'half' if f < T(79) else 'open', mouth=say(c, (74, 0, 1), e='flat'), armR=-1.0*pulse-1.3*has(c, 77, 0, 1)-1.1*has(c, 84, 0, 1)-1.1*has(c, 86, 0, .5), eR=-.3, handR=lib6.danh(1) if 0 else (lib7cup if has(c, 84, 0, 1) or has(c, 86, 0, .5) else None))
    M(c, 'chen', CX, CZ, flip=True, eyes='half' if f < T(79) else 'open' if f < T(86) else 'half', mouth=say(c, (72, 0, 1), (73, 0, 1), (76, 0, 1), (78, 0, 1), (87, 0, 1), e='flat'), armR=-1.1*(f < T(75))-1.3*pulse-1.0*has(c, 85, 0, 1)-1.6*cover, eR=-.4, handR=lib6.pg_(-1.1) if f < T(75) else (lib7cup if f > T(85) else None), armL=-.3)
    bros(c, skip=(0, 1, 2), look=(0, 0)); M(c, 'zhao', -2.4, 6.6, eyes='open', mouth='flat'); M(c, 'qian', -1.7, 7.3, eyes='open', mouth='flat', handR=lambda P, O, ink, G, E: None)
    a = c.on(79, 0, .4)*(1-c.on(83, .9, .3)); c.post(lambda V: a > .01 and (pane(V, a), txt(V, '十二天前那颗丹', 960, 300, 50, a, '#7a2c20'), txt(V, '还剩一小半', 960, 380, 64, a*c.on(79, .5, .3), '#c4502e'), txt(V, '陈师兄的法子 · 吸收七成', 960, 500, 46, a*c.on(81, 0, .3)), txt(V, '四灵根 · 炼气十二层', 960, 600, 46, a*c.on(82, 0, .3), '#2a5a4c')))
    pulse and c.F(lambda F, J: gl_(F, J, -.2, 1.05, 5.3, .25, .5, QI))
def lib7cup(P, O, ink, G, E): O(0, 50, 9, 5.5, '#e8e2cf', ink, 1.6); P('M-9 50Q-7 61 0 61Q7 61 9 50Z', '#f6f0e0', ink, 1.6)
# 只动最后一格
@tk(88, 0, 104, 1, 'HX', DAY, [(88, 0, R_(.6, 1.9, 2.6, .9, 2.2, 5.4, 1450), 2.8), (91, 0, R_(.2, 1.7, 2.2, .7, 1.8, 5.4, 1400), 3.2), (96, 0, R_(-.2, 1.55, 2.6, .3, 1.5, 5.4, 1400), 2.9), (101, 0, R_(.6, 1.9, 2.6, .9, 2.2, 5.4, 1450), 2.8), (104, 1, R_(.4, 1.8, 2.5, .7, 1.9, 5.4, 1420), 2.9)])
def _(c):
    f = c.T; cover = f < T(99, .6)
    M(c, 'you', -.6, 5.3, eyes='open' if f < T(94) else 'wide' if f < T(96) else 'open', look=(3, -4) if f < T(96) or f > T(101) else (3, 0), mouth=say(c, (96, 0, 1), e='flat'), armR=-.3, armL=-.2)
    M(c, 'chen', CX, CZ, flip=True, eyes='half' if f < T(98) else 'open', look=(-2, 4) if has(c, 98, .2, 1) else (0, 0), mouth=say(c, (100, 0, 1), e='flat'), armR=-1.6 if cover else -.3, eR=-.4, handR=lib7cup)
    c.B(63 if f < T(99, .5) else 51, CX, CZ, a=1-c.on(89, 0, .3)*(1-c.on(94, .5, .3)))
    # 闪回：整条齐亮；再到只亮末格、5、10、12
    a = c.on(89, 0, .3)*(1-c.on(94, .4, .3)); full = c.on(91, 0, .4)
    c.post(lambda V: bigbar(V, a, 59, 0, 59 if full > .5 else 0, val=59, lab='前天 · 青纹 · 整根都亮', cut=c.on(91, .4, .6)) if a > .01 else None)
    a2 = c.on(94, .4, .3)*(1-c.on(100, .5, .3)); k = 1 if f < T(97) else 5 if f < T(98) else 10 if f < T(99) else 12
    c.post(lambda V: bigbar(V, a2, 63, 63-k, 63, val=f'{k} 格', lab='陈师兄 · 六十三') if a2 > .01 else None)
    a3 = c.on(102, 0, .3)*(1-c.on(104, .9, .3)); c.post(lambda V: a3 > .01 and (pane(V, a3), txt(V, '陈师兄  12 格 · 还剩 51', 960, 380, 58, a3, '#c4502e'), txt(V, '周师兄  33 格 · 改一句账', 960, 500, 50, a3*c.on(103, .3, .3), '#7a2c20')))
    drain(c, CX, CZ, T(99, .45), 63, 51) if T(99, .45) < f < T(99, .45)+.6 else None
@tk(105, 0, 111, 1, 'HX', dict(DAY, amb=(.96, .96, .98)), [(105, 0, R_(-.1, 1.4, 2.4, .1, 1.0, 5.6, 1350), 3.3), (108, 0, R_(-.2, 1.35, 2.8, .1, .95, 5.6, 1400), 2.8), (111, 1, R_(-.3, 1.4, 2.6, .1, 1.0, 5.6, 1380), 3.0)])
def _(c):
    f = c.T; M(c, 'you', -.5, 5.6, sit=True, eyes='open' if f < T(107) else 'closed', look=(3, 0), mouth=say(c, (106, 0, 1), e='flat'), armR=-.5, armL=-.5, eR=-1.4, eL=-1.4)
    M(c, 'chen', .7, 5.6, sit=True, flip=True, eyes='half', mouth=say(c, (105, 0, 1), (110, 0, 1), (111, 0, 1), e='flat'), armR=-1.3*has(c, 107, 0, 1)-1.3*has(c, 108, 0, 1), eR=-.3)
    g = c.on(107, 0, .5)*(1-c.on(111, .9, .3)); g > 0 and c.F(lambda F, J: gather(F, J, -.5, 5.6, c.t, g*(.6+.4*(f > T(109))), 1.2))
    v = c.at(108, .1); 0 < v < 1.6 and c.F(lambda F, J: [F.rib([J(-.5+.35*math.cos(a_+v*3), .75+.35*math.sin(a_+v*3), 5.6)[0] for a_ in np.linspace(0, 4.8, 18)], J(0, 1, 5.6)[1]*.03, GOLD, .7*(1-v/1.6), False)])
@tk(112, 0, 113, 1, 'TP', TPNN, [(112, 0, R_(-.6, 1.4, .2, -.8, 1.1, 3.4, 1380), 3.2), (113, 1, R_(-.6, 1.4, .5, -.8, 1.1, 3.4, 1400), 2.9)], fade=.5)
def _(c):
    f = c.T; M(c, 'you', -1.05, 3.5, y=.45, sit=True, eyes='closed', armR=-.5-1.2*has(c, 113, .1, .5), eR=-1.4, armL=-.5, eL=-1.4, handR=lib6.danh(1) if has(c, 113, .1, .5) else None); M(c, 'wan', .9, 3.5, y=.45, rot=1.4, dy=10, eyes='closed')
    c.F(lambda F, J: gather(F, J, -1.05, 3.5, c.t, .5+.3*(f > T(113, .5)), 1.0))
# 第66天：韩立来取护身符
@tk(114, 0, 123, 1, 'HX', AFT, [(114, 0, R_(-1.0, 1.9, .2, -.3, 1.2, 7.2, 1180), 6.6), (117, 0, R_(-.6, 1.6, 2.2, -.8, 1.3, 6.2, 1350), 4.0), (120, 0, R_(.6, 1.55, 2.6, 1.2, 1.3, 6.4, 1400), 3.6), (122, 0, R_(.2, 1.5, 2.8, .7, 1.2, 6.2, 1450), 3.4), (123, 1, R_(.2, 1.5, 3.0, .7, 1.2, 6.2, 1450), 3.2)])
def _(c):
    f = c.T; eve = f > T(122)
    x, z, _, w, d = way(c, (114, .1, -3.6, 9.8), (114, .8, 1.4, 6.6))
    M(c, 'han', x, z, walk=w, flip=x > .3 and not w, eyes='half', look=(-3, 0), mouth=say(c, (120, 0, 1), (123, 0, 1), e='flat'), armR=-1.1*eve, eR=-.4, handR=lib6.pg_(-1.1) if eve else None)
    M(c, 'zhao', -1.3, 5.6, eyes='open', mouth=say(c, (119, 0, 1), e='flat'), armR=-1.5*has(c, 117, 0, 1)-1.2*has(c, 118, .2, 1), eR=-.3, fR='jue' if has(c, 117, 0, 1) else None, handR=stn(2) if has(c, 118, .2, 1) else None)
    M(c, 'you', -.5, 5.3, flip=True, eyes='open', mouth='flat', armR=-1.4*has(c, 117, 0, 1), eR=-.2, fR='jue' if has(c, 117, 0, 1) else None) if not eve else M(c, 'you', -.3, 5.4, eyes='open', mouth='flat', look=(3, 0))
    M(c, 'wan', 2.3, 6.2, flip=True, eyes='half' if f < T(121) else 'open', mouth=say(c, (121, 0, 1), e='flat'), armR=-.3)
    has(c, 117, 0, 1) and SW(c, -.95+.2*math.sin(c.t*2), 1.45+.1*math.sin(c.t*3), z=5.5)
# 第67天：炼气二层，母刀中靶，子刀切饼
TGT = (2.8, 7.2)
@tk(124, 0, 130, 1, 'HX', DAY, [(124, 0, R_(-1.8, 1.6, 2.4, -1.4, 1.3, 7.4, 1300), 4.8), (126, 0, R_(-2.4, 1.7, 2.6, .4, 1.4, 8.2, 1200), 6.4), (127, .4, R_(.3, 1.55, 3.6, 1.0, 1.3, 6.4, 1450), 2.8), (130, 1, R_(.4, 1.5, 3.8, 1.0, 1.25, 6.4, 1480), 2.6)], fade=.4)
def _(c):
    f = c.T; out_ = way(c, (124, .1, -2.8, 8.6), (124, .7, -1.4, 6.8)); x, z, _, w, d = out_
    br = c.on(125, 0, .5)*(1-c.on(125, .9, .4))
    M(c, 'you', x, z, walk=w, eyes='open' if f < T(125) else 'happy' if f < T(126) else 'open', mouth='flat', armR=-1.6*has(c, 126, 0, .6), eR=-.1, fR='jue' if has(c, 126, 0, .6) else None)
    br > 0 and c.F(lambda F, J: (gather(F, J, x, z, c.t, br, 1.5), ring(F, J, x, z, c.on(125, .1, .8), 1.6)))
    c.P('ba', TGT[0], TGT[1], 1.)
    th = T(126, .25); s = f-th
    if 0 <= s < .5: d_ = s/.5; knife(c, x+(TGT[0]-x)*d_, 1.3+.0*d_, z+(TGT[1]-z)*d_, r=-1.4); c.F(lambda F, J: ktrail(F, J, lambda t: (x+(TGT[0]-x)*min(1, (t-th)/.5), 1.3, z+(TGT[1]-z)*min(1, (t-th)/.5)), f))
    if s >= .5: knife(c, TGT[0]-.15, 1.05, TGT[1]-.08, r=-1.4, key=-.2)
    0 < s-.5 < .4 and c.F(lambda F, J: burst(F, J, TGT[0], 1.05, TGT[1], (s-.5)/.4, 1, .45, 4, GOLD))
    # 子刀：从万小山手里的饼中间穿过去，绕肩回来
    WX = 1.0; WZ = 6.4; cut_ = f > T(127, .55)
    M(c, 'wan', WX, WZ, flip=True, eyes='happy' if f < T(127, .55) else 'wide' if f < T(129) else 'half', mouth='grin' if f < T(127, .5) else 'o' if f < T(129) else say(c, (130, 0, 1), e='flat'), armR=-1.6 if f < T(127, .4) else -1.0, eR=-.4, handR=lib6.wholeh if not cut_ else lib6.halfh, look=(0, 4) if has(c, 129, 0, 1) else (0, 0))
    t2 = T(127, .45); s2 = f-t2
    if 0 <= s2 < 1.4: p_ = lambda t: (WX-.4+1.2*math.cos((t-t2)*3.3), 1.35+.3*math.sin((t-t2)*3.3), WZ-.2+.8*math.sin((t-t2)*3.3)); knife(c, *p_(f)[:2], p_(f)[2], r=-1.2+s2*3, s=.8); c.F(lambda F, J: ktrail(F, J, p_, f, w=.09))
@tk(131, 0, 141, 1, 'HX', NIGHTY, [(131, 0, R_(-1.6, 2.2, 1.6, -.4, 1.0, 6.4, 1200), 5.2), (133, 0, R_(-1.3, 2.0, 2.4, -.4, 1.0, 6.2, 1250), 4.4), (135, 0, R_(-.6, 1.55, 3.6, -.4, 1.2, 6.0, 1350), 2.6), (138, 0, R_(-1.2, 1.7, 3.4, -.6, 1.6, 6.4, 1450), 3.2), (141, 1, R_(-1.2, 1.7, 3.6, -.6, 1.6, 6.4, 1450), 3.0)], fade=.5)
def _(c): # 院里一桌饭；沈师姐来送名单
    f = c.T; table(c.w, -.3, 6.2, 2.4, 1.1, .60, n='fttab') if 0 else None
    c.P('lamp', -.3, 6.2, 1., y=.6, fl=0, key=-.1, L=(1.5, 0)) if 'lamp' in c.S else None
    for i, (w, x, z) in enumerate((('zhao', -1.7, 6.6), ('qian', -1.7, 5.8), ('chen', 1.1, 6.6), ('dizi', -.9, 7.0), ('dizi', .3, 7.0), ('xin', 1.1, 5.8), ('dizi', -.3, 7.2))):
        sit(c, w, x, z, flip=x > 0, eyes='open' if f < T(132) else 'wide' if f < T(134) else 'open', look=(-2, 0) if f > T(132) else (0, 0), mouth='smile' if f < T(132) else 'flat', armR=-.8+.2*math.sin(c.t*3+i), eR=-.9)
    x, z, _, w, d = way(c, (132, .1, -3.8, 9.6), (132, .9, -1.6, 5.0)); arr = f > T(132, .2)
    arr and M(c, 'shen', x, z, walk=w, eyes='open', mouth=say(c, (139, 0, 1), e='flat'), armR=-1.2*has(c, 134, .3, 1), eR=-.3, handR=lib6.zhih if f < T(135) else None)
    sit(c, 'you', -.9, 5.6, eyes='open', look=(-3, 0) if arr else (0, 0), mouth=say(c, (138, 0, 1), e='flat'), armR=-1.0*(f > T(134, .5)), eR=-.6, handR=lib6.zhih if f > T(134, .6) else None)
    sit(c, 'wan', .3, 5.6, flip=True, eyes='open', mouth='flat', armR=-.9-.6*has(c, 133, 0, 1), eR=-.4, hx=-6*has(c, 133, 0, 1))
    arr and c.B(99, x, z, a=c.on(140, 0, .3)*(1-c.on(141, .9, .2)))
    a = c.on(135, 0, .3)*(1-c.on(139, .95, .3)); c.post(lambda V: listp(V, a, c.on(135, .2, 1.5), c.on(137, .2, 1.6)))
@tk(142, 0, 149, 1, 'TP', TPNN, [(142, 0, R_(-.1, 1.5, -.6, -.1, 1.4, 3.4, 1350), 3.8), (145, 0, R_(.0, 1.45, .2, .2, 1.2, 3.4, 1380), 3.0), (149, 1, R_(.0, 1.45, .4, .2, 1.2, 3.4, 1400), 2.8)], fade=.5)
def _(c):
    f = c.T; x, z, _, w, d = way(c, (142, .1, 2.6, 1.6), (142, .8, 1.0, 3.0))
    M(c, 'you', -1.05, 3.5, y=.45, sit=True, eyes='open' if f < T(145) else 'wide' if f < T(148) else 'half' if f < T(149) else 'wide', mouth=say(c, (144, 0, 1), (146, 0, 1), e='flat' if f < T(149) else 'o'))
    M(c, 'wan', x, z, walk=w, flip=True, eyes='open', mouth=say(c, (143, 0, 1), (145, 0, 1), (147, 0, 1), (149, 0, 1), e='flat'), armR=-1.0*has(c, 145, 0, 1), fR=None)
# 第68天：金色满格、洞府、蒲团、花五格
@tk(150, 0, 168, 1, 'DQ', AFT, [(150, 0, R_(-3.6, 2.2, -4.4, 1.0, 2.6, 7, 1000), 7.), (151, 0, R_(-.6, 1.9, 1.4, .2, 2.1, 4.6, 1400), 3.4), (153, 0, R_(-2.2, 1.8, -1.0, .8, 1.7, 6.0, 1150), 6.), (158, 0, R_(-.6, 1.6, 4.6, -.2, 1.2, 8.4, 1450), 3.8), (162, 0, R_(-1.2, 1.6, 2.6, .0, 1.3, 5.4, 1350), 3.0), (164, 0, R_(-.2, 1.9, 2.8, .2, 2.2, 5.0, 1450), 2.4), (168, 1, R_(-.6, 1.6, 2.4, .0, 1.4, 5.0, 1350), 2.8)], fade=.5)
def _(c):
    f = c.T; x, z, _, w, d = way(c, (150, 0, -2.2, -1.0), (151, .2, .2, 4.4), (153, .2, .2, 4.4), (154, .3, 1.6, 5.4), (157, .9, 1.6, 5.4), (158, .3, .2, 7.6), (160, .9, .2, 7.6), (161, .5, .6, 5.0))
    sx, sz, _, sw, _ = way(c, (150, 0, -1.5, -1.2), (151, .2, 1.0, 4.4), (153, .2, 1.0, 4.4), (154, .3, 2.4, 5.0), (157, .9, 2.4, 5.0), (158, .3, .9, 7.4), (160, .9, .9, 7.4), (161, .5, 1.4, 5.0))
    roll = f > T(161, .2)
    M(c, 'you', x, z, walk=w, flip=sx < x, eyes='open' if f < T(161) else 'half', mouth=say(c, (156, 0, 1), (159, 0, 1), (162, 0, 1), (163, 0, 1), e='flat'), armR=-1.2*roll, eR=-.4, handR=lib6.muj if 0 else None)
    if f > T(158) and not roll: c.P('cush', .15, 8.2, 1., y=.0, fl=0) if 'cush' in c.S else None
    if roll: c.P('cush', x-.35, z-.05, .45, y=.8, fl=0, key=-.12) if 'cush' in c.S else None
    M(c, 'shen', sx, sz, walk=sw, flip=sx > x, eyes='happy' if f < T(161) else 'wide' if f < T(163) else 'half' if f < T(167) else 'happy', mouth=say(c, (155, 0, 1), (157, 0, 1), (160, 0, 1), (168, 0, 1), e='smile' if f < T(161) else 'flat'), armR=-1.2*has(c, 153, .2, 1)-1.0*has(c, 155, 0, 1), eR=-.3)
    v = 100 if f < T(164, .6) else 95; spend = T(166, .2)
    if f < spend: c.B(100, sx, sz, a=c.on(151, 0, .3))
    else: drain(c, sx, sz, spend, 100, 95)
    c.on(151, 0, .3) > 0 and f < T(152, .9) and c.F(lambda F, J: gl_(F, J, sx, 2.2, sz, .8, .5*c.on(151, .1, .4), GOLD))
    a = c.on(164, .1, .3)*(1-c.on(167, .8, .3)); k = c.on(164, .3, .6)
    c.post(lambda V: bigbar(V, a, 100, 95, 100 if k > .2 else 95, val=95 if f > T(167) else 100, gold=f < T(167), lab='金色 · 一百', cut=c.on(166, .2, .7)) if a > .01 else None)
@tk(169, 0, 174, 1, 'DQ', AFT, [(169, 0, R_(-.6, 1.6, 2.4, .0, 1.4, 5.0, 1350), 2.8), (171, 0, R_(-.4, 1.65, 2.8, .2, 1.4, 5.2, 1400), 2.6), (174, 1, R_(-.4, 1.65, 2.9, .2, 1.4, 5.2, 1400), 2.5)])
def _(c):
    f = c.T; M(c, 'you', .6, 5.0, flip=True, eyes='open' if f < T(169, .4) else 'wide', mouth='flat'); M(c, 'shen', 1.4, 5.0, flip=True, eyes='open' if f < T(170) else 'half', mouth='flat', armR=-1.3*c.on(169, .4, .3), eR=-.9, handR=lib6.zhih)
    v = c.at(169, .3); 0 < v < 1.4 and c.F(lambda F, J: (gl_(F, J, 1.2, 1.0, 5.0, .45, .6, GOLD), [F.rib([J(-3+4.2*min(1, v/.6)-.3*q, 2.2-.9*min(1, v/.6)+.1*q, 5.0)[0] for q in np.linspace(0, 1, 6)], J(0, 1, 5)[1]*.03, CREAM, .8, False) for _ in (0,)]))
    a1 = c.on(172, 0, .3)*(1-c.on(174, .9, .2)); a2 = c.on(173, 0, .3)*(1-c.on(174, .9, .2))
    c.post(lambda V: (card(V, a1, 'shenc', '沈长青', '沈师姐的爹 · 管炼丹房', 470), card(V, a2, 'luz', '陆振南', '伤者的叔叔 · 管传功阁', 1030), a2 > .01 and txt(V, '两个 · 筑基中期', 960, 700, 50, c.on(174, 0, .3)*a2, '#7a2c20')))
# 沈家：早饭桌上问话
@tk(175, 0, 186, 1, 'SJ', SJL, [(175, 0, R_(0, 1.7, -1.6, 0, 1.15, 5., 1250), 6.), (177, 0, R_(-1.4, 1.55, 1.8, -2.4, 1.4, 4.2, 1400), 3.0), (178, 0, R_(-.6, 1.6, .2, 1.4, 1.3, 4.4, 1300), 4.6), (181, 0, R_(-.4, 1.6, .2, 1.4, 1.4, 4.2, 1250), 4.4), (184, 0, R_(1.6, 1.6, 1.0, 1.9, 1.5, 3.2, 1400), 2.6), (186, 1, R_(1.4, 1.6, 1.2, 1.9, 1.5, 3.2, 1400), 2.6)], fade=.5)
def _(c):
    f = c.T; x, z, _, w, d = way(c, (175, 0, 4.0, 1.0), (175, .5, 2.2, 2.6))
    sit(c, 'shenc', -1.75, 4.6, eyes='half', look=(-3, 0) if f < T(178) else (3, 0), mouth=say(c, (175, .5, 1), (176, 0, 1), e='flat'), armR=-.8, eR=-.8)
    sit(c, 'luz', 1.75, 4.6, flip=True, eyes='angry', mouth=say(c, (179, 0, 1), (180, 0, 1), (182, 0, 1), (183, 0, 1), (185, 0, 1), e='frown'), armR=-1.0-1.0*has(c, 178, 0, .5)-.8*has(c, 181, 0, 1), eR=-.4, handR=lib6.shuz if f < T(178, .3) else (lib6.zhih if f > T(181, .3) else None))
    sit(c, 'lu2', .7, 5.55, flip=True, eyes='half', mouth='frown', handR=guai, armR=-.3)
    M(c, 'shen', -2.9, 3.3, eyes='half', look=(3, 0), mouth=say(c, (177, 0, 1), e='flat'), armR=-.3)
    M(c, 'you', x, z, walk=w, flip=True, eyes='open', mouth=say(c, (184, 0, 1), (186, 0, 1), e='flat'), armR=-1.2*has(c, 181, 0, .6), eR=-.3, handR=lib6.zhih if f < T(181, .5) and f > T(180) else None)
    v = c.at(178, .1); 0 < v < .3 and c.F(lambda F, J: puff(F, J, 1.2, 4.6, v/.3, .3, 5, .5, 2))
    a = c.on(181, .3, .3)*(1-c.on(183, .9, .3)); c.post(lambda V: listp(V, a, 1., 1.) if a > .01 else None)
# 回杂役院：八个人分开问；沈师姐认下
@tk(187, 0, 198, 1, 'HX', AFT, [(187, 0, R_(-1.2, 2.0, .4, -.4, 1.2, 7.2, 1180), 6.6), (190, 0, R_(.6, 1.6, 2.6, 1.0, 1.4, 6.4, 1350), 3.6), (192, 0, R_(-1.4, 1.6, 2.6, -1.8, 1.45, 6.0, 1400), 3.2), (194, 0, R_(.8, 1.6, 2.8, 1.4, 1.45, 6.2, 1400), 3.2), (196, 0, R_(-1.0, 1.9, .8, -.4, 1.3, 7.0, 1200), 6.0), (198, 1, R_(-1.0, 1.9, 1.0, -.4, 1.3, 7.0, 1220), 5.8)], fade=.5)
def _(c):
    f = c.T
    for i, (w, x, z) in enumerate((('wan', -2.6, 7.6), ('zhao', -1.8, 8.0), ('qian', -1.0, 8.2), ('chen', -.2, 8.3), ('dizi', .6, 8.2), ('xin', 1.4, 8.0), ('dizi', 2.2, 7.8), ('dizi', 2.9, 7.4))):
        q = has(c, 187, .4+i*.07, .5+i*.07) or has(c, 188, i*.1, i*.1+.12)
        M(c, w, x, z, flip=x > 0, eyes='open', mouth='talk' if q else 'flat', armR=-1.0*q, eR=-.3)
    M(c, 'luz', 1.4, 6.2, flip=True, eyes='angry' if f < T(191) else 'half', mouth=say(c, (191, 0, 1), (195, 0, 1), e='flat'), armR=-1.0*has(c, 190, 0, 1), eR=-.4, handR=lib6.zhih if f < T(190, .6) else None)
    M(c, 'shenc', -1.6, 6.0, eyes='half', mouth='flat', armR=-.3)
    M(c, 'shen', -2.4, 5.4, eyes='open' if f < T(193) else 'half', look=(3, 0), mouth=say(c, (193, 0, 1), e='flat'), armR=-.3, tilt=.04*has(c, 193, 0, 1))
    M(c, 'you', -.2, 5.4, eyes='open' if f < T(193) else 'wide', look=(-3, 0) if f > T(192) else (0, 0), mouth='flat')
    a = c.on(196, 0, .3)*(1-c.on(198, .95, .2)); c.post(lambda V: a > .01 and (soften(V, a*.55, .6), [txt(V, s, 960, 330+i*110, 56, a*c.on(196+i, 0, .3), col) for i, (s, col) in enumerate((('沈师姐 · 执法堂领罚', '#7a2c20'), ('沈家 · 出药 赔误工', '#2a2420'), ('三人 · 恢复参赛', '#2a5a4c')))]))
@tk(199, 0, 207, 1, 'HX', AFT, [(199, 0, R_(-1.8, 1.6, 2.6, -1.2, 1.4, 6.8, 1350), 3.6), (201, 0, R_(.4, 1.6, 3.6, 1.6, 1.45, 6.6, 1400), 2.8), (203, 0, R_(-1.2, 1.6, 4.0, -2.2, 1.45, 6.8, 1400), 2.8), (205, 0, R_(-.4, 1.6, 4.0, -1.4, 1.45, 7.0, 1400), 2.8), (206, 0, R_(-1.8, 1.65, 3.0, -1.2, 1.45, 6.6, 1300), 4.0), (207, 1, R_(-1.6, 1.65, 3.2, -1.0, 1.45, 6.6, 1320), 3.8)])
def _(c):
    f = c.T
    M(c, 'shenc', -1.2, 5.9, eyes='half', mouth=say(c, (199, .3, 1), (200, 0, 1), (202, 0, 1), (204, 0, 1), (206, 0, 1), e='flat'), look=(3, 0) if f < T(202) else (-3, 0) if f < T(206) else (2, 0), flip=T(202) <= f < T(206), armR=-.3)
    M(c, 'chen', 1.6, 6.6, flip=True, eyes='half', mouth=say(c, (201, 0, 1), e='flat'), armR=-.3)
    M(c, 'zhao', -2.2, 6.8, eyes='open', mouth=say(c, (203, 0, 1), e='flat'), armR=-.3)
    M(c, 'qian', -1.4, 7.4, eyes='happy', mouth=say(c, (205, 0, 1), (207, 0, 1), e='smile'), armR=-1.1*has(c, 205, .3, 1), eR=-.4, handR=lib6.zhih if has(c, 205, .3, 1) else None)
    M(c, 'luz', .6, 5.6, flip=True, eyes='half', mouth='flat', armR=-.3); M(c, 'you', -.2, 5.2, eyes='open', mouth='flat', look=(-2, 0))
# 院外一群人，巡山师兄挤进来认错
@tk(208, 0, 218, 1, 'YM', AFT, [(208, 0, R_(.4, 1.9, -.5, .6, 1.5, 7.4, 1050), 7.6), (211, 0, R_(.6, 1.7, 2.2, .8, 1.5, 7.0, 1300), 4.6), (215, 0, R_(.0, 1.75, 1.6, .4, 1.5, 7.2, 1250), 5.4), (216, .5, R_(1.2, 1.65, 4.2, 1.2, 1.6, 9.6, 1350), 5.4), (218, 1, R_(.8, 1.6, 3.6, 1.0, 1.4, 8.2, 1300), 4.6)], fade=.45)
def _(c):
    f = c.T
    for i in range(12): X = -3.2+i*.55; Z = 6.2+.5*(i % 3); M(c, ['dizi', 'xin', 'dizi', 'zhishi'][i % 4] if i != 6 else 'dizi', X, Z, flip=X > 0, eyes='open', look=(0, 2), mouth='talk' if int(c.t*3+i) % 4 == 0 and f < T(210) else 'flat', tilt=.05*math.sin(c.t*2+i))
    x, z, _, w, d = way(c, (210, .1, -3.6, 7.0), (211, .5, .6, 6.0), (213, .2, .6, 6.0), (214, .5, -2.4, 6.6))
    M(c, 'xun', x, z, walk=w, flip=d < 0 if w else False, eyes='open' if f < T(213) else 'wide', mouth=say(c, (212, 0, 1), e='flat'), armR=-1.4*has(c, 212, 0, 1), eR=-.3, fR='fist' if has(c, 212, 0, 1) else None)
    yx = .9 if f < T(213) else x+.6; M(c, 'you', yx, 6.0 if f < T(213) else z, walk=T(213) < f < T(214, .5), flip=True, eyes='wide' if f > T(212) else 'open', mouth=say(c, (214, 0, 1), e='flat'), armR=-1.2*has(c, 213, 0, 1), eR=-.3, sweat=has(c, 212, .3, 1))
    M(c, 'luz', 1.6, 6.6, flip=True, eyes='half' if f < T(212) else 'wide', mouth=say(c, (215, 0, .5), e='flat'), walk=f > T(218, .1), hx=-8*c.on(218, .1, .3)+8*c.on(218, .5, .3))
    M(c, 'shenc', 2.3, 6.6, flip=True, eyes='half', mouth=say(c, (215, .5, 1), e='flat'))
    M(c, 'zhishi', GX, 9.8, flip=True, eyes='half', mouth=say(c, (217, 0, 1), e='flat'), armR=-1.2*has(c, 216, 0, 1), eR=-.3)
# 传功阁
def cg_counter(c): c.w.box(CTR[0]-.9, CTR[0]+.9, 0, .82, CTR[1]-.3, CTR[1]+.3, t_wood('ctr8', 1.8, .82, '#7d4c38', planks=6), top=t_wood('ctr8t', 1.8, .6, '#9a6846', False), out=c.out) if 0 else None
@tk(219, 0, 239, 1, 'CG', CGL, [(219, 0, R_(.9, 1.7, -.5, 1.0, 1.25, 5.4, 1100), 6.4), (222, 0, R_(1.6, 1.6, 2.2, 2.4, 1.4, 6.0, 1350), 3.6), (223, 0, R_(-1.0, 1.7, .6, -1.6, 1.3, 5.8, 1250), 5.0), (227, 0, R_(-.4, 1.55, 2.4, -1.0, 1.4, 5.6, 1450), 3.0), (229, 0, R_(.2, 1.7, .8, .4, 1.4, 5.6, 1200), 5.0), (233, 0, R_(-1.0, 1.6, 2.6, -2.0, 1.2, 5.8, 1400), 3.2), (239, 1, R_(-.8, 1.6, 2.8, -1.8, 1.2, 5.8, 1420), 3.0)], fade=.5)
def _(c):
    f = c.T; c.P('rack', -2.6, 5.9, .7, fl=0) if 0 else None
    zx, zz, _, zw, _ = way(c, (222, .3, 2.4, 6.2), (222, .9, 3.6, 6.0))
    M(c, 'zhou', zx, zz, walk=zw, flip=True, eyes='open' if f < T(222) else 'half', mouth=say(c, (220, 0, 1), (221, 0, 1), e='flat'), armR=-.4)
    M(c, 'luz', 1.6, 5.4, flip=False if f < T(223) else True, eyes='half', mouth=say(c, (219, .4, 1), (224, 0, 1), (234, 0, 1), (236, 0, 1), (239, 0, 1), e='flat'), armR=-1.2*has(c, 233, .3, 1)-1.2*has(c, 238, 0, .6), eR=-.3, handR=lib6.bih if T(233, .3) < f < T(238, .5) else None)
    M(c, 'shenc', .6, 5.6, flip=f > T(223), eyes='half', mouth='flat', armR=-.3)
    x, z, _, w, d = way(c, (223, 0, -4.2, 4.4), (223, .7, -1.6, 4.8))
    M(c, 'you', x, z, walk=w, eyes='open' if f < T(224) else 'half', mouth=say(c, (228, 0, 1), (235, 0, 1), e='flat'), armR=-1.0*(f < T(233)), armL=-1.0*(f < T(233)), eR=-1.4, eL=-1.4, handR=lib6.bih if f < T(233, .3) else None)
    M(c, 'wuf', CTR[0], CTR[1]+.55, eyes='half', mouth=say(c, (237, .4, 1), e='flat'), armR=-.3, look=(3, 0))
    c.P('rack', -2.6, 6.6, .8) if 'rack' in c.S else None
    a = c.on(225, 0, .3)*(1-c.on(227, .95, .3)); bub(c, 1200, 70, T(225, .05), T(226, .95), 'df_laozu', '老祖要搜魂', None) if 0 else None
    c.post(lambda V: a > .01 and (pane(V, a), txt(V, '老祖要搜魂', 960, 380, 60, a, '#7a2c20'), txt(V, '红果子 · 折寿', 960, 480, 52, a*c.on(225, .5, .3), '#c4502e'), txt(V, '保住小命', 960, 580, 46, a*c.on(226, 0, .3))))
    a2 = c.on(229, 0, .3)*(1-c.on(232, .95, .3)); c.post(lambda V: a2 > .01 and (pane(V, a2), txt(V, '一个猜 · 老祖故人的后人', 960, 400, 52, a2*c.on(230, 0, .3), '#2a2420'), txt(V, '一个猜 · 特殊体质', 960, 500, 52, a2*c.on(231, 0, .3), '#2a2420'), txt(V, '都想看看', 960, 620, 56, a2*c.on(232, .4, .3), '#7a2c20')))
# 一路吵回杂役院
@tk(240, 0, 249, 1, 'SD', AFT, [(240, 0, R_(-.6, 1.7, -1.6, .2, 1.65, 8, 1250), 8.), (243, 0, R_(-.2, 1.65, 1.0, .3, 1.5, 5.6, 1350), 4.6), (248, 0, R_(-.3, 2.1, 1.6, .3, 2.0, 5.4, 1350), 3.8), (249, 1, R_(-.4, 1.9, 1.8, .3, 1.8, 5.4, 1380), 3.6)], fade=.5)
def _(c):
    f = c.T; k = c.at(240)/(T(249, 1)-T(240)); z0 = 9.-4.6*min(1, k*1.25); walking = f < T(247)
    M(c, 'shenc', -.5, z0, walk=walking, flip=True, eyes='angry', mouth=say(c, (241, 0, 1), (245, 0, 1), e='flat'), armR=-1.0*has(c, 241, 0, 1), eR=-.3, look=(3, 0))
    M(c, 'luz', .5, z0+.1, walk=walking, eyes='angry', mouth=say(c, (242, 0, 1), e='flat'), armR=-1.1*has(c, 242, 0, 1), eR=-.3, look=(-3, 0))
    M(c, 'you', .1, z0-.9, walk=walking, eyes='open', mouth=say(c, (244, 0, 1), (246, 0, 1), e='flat'), armR=-.9*has(c, 244, 0, 1), eR=-.4)
    a = c.on(248, 0, .3); c.B(1, -.5, z0, a=a); c.B(1, .5, z0+.1, a=a)
@tk(250, 0, 254, 1, 'YM', AFT, [(250, 0, R_(.6, 1.6, 2.6, .9, 1.4, 7.2, 1350), 4.6), (254, 1, R_(.6, 1.55, 3.2, .9, 1.35, 7.2, 1400), 4.0)])
def _(c):
    f = c.T; x, z, _, w, d = way(c, (250, .3, 2.6, 7.6), (250, .9, 1.4, 7.2))
    M(c, 'you', .5, 7.2, eyes='open', mouth=say(c, (252, 0, 1), (254, 0, 1), e='flat'), look=(3, 0), armR=-.9*has(c, 254, .3, 1), eR=-1.2)
    M(c, 'wan', x, z, walk=w, flip=True, eyes='open' if f < T(254) else 'wide', mouth=say(c, (251, 0, 1), (253, 0, 1), e='o' if f > T(254, .5) else 'flat'))
@tk(255, 0, 257, 1, 'DF', DFL, [(255, 0, R_(-.2, 1.8, -2.2, -.3, 1.6, 6, 1250), 6.), (257, 1, R_(.4, 1.6, 1.6, .8, 1.35, 5.0, 1350), 3.4)], fade=.5)
def _(c):
    f = c.T; M(c, 'jie', 1.4, 4.2, flip=True, eyes='happy', mouth=say(c, (256, 0, 1), (257, 0, 1), e='smile'), armR=-1.2*has(c, 255, .4, 1), eR=-.3, handR=lib6.pg_(-1.2) if f < T(256) else None)
    M(c, 'you', .4, 4.0, eyes='open', mouth='flat', armR=-1.1*(f > T(256)), eR=-.3, handR=lib6.pg_(-1.1) if f > T(256) else None)
@tk(258, 0, 262, 1, 'HX', DAY, [(258, 0, R_(-1.6, 1.6, 2.6, -1.0, 1.3, 6.8, 1300), 4.4), (260, 0, R_(-.4, 1.6, 1.4, -.6, 1.2, 5.6, 1200), 4.4), (262, 1, R_(-.8, 1.55, 2.0, -1.2, 1.3, 5.6, 1300), 3.8)], fade=.45)
def _(c):
    f = c.T; hit = T(260, .25); s = f-hit; push = min(1, max(0, s/.6)) if s > 0 else 0
    M(c, 'you', -.6-1.4*ease(push), 5.4, eyes='open' if s < 0 else 'strain' if push < 1 else 'happy', mouth='flat' if f < T(262) else say(c, (262, 0, 1), e='smile'), armL=-1.5, eL=-.3, handL=(lambda P, O, ink, G, E: P('M-14 30L16 30L14 70L0 82L-14 70Z', '#8a9aa0', ink, 2)), lean=-.15*(0 < push < 1), stR=1+.6*math.sin(push*14) if 0 < push < 1 else 1)
    up = c.on(260, 0, .2)*(1-c.on(260, .25, .05))
    M(c, 'xun', 1.2, 5.4, flip=True, eyes='angry' if f < T(261) else 'open', mouth=say(c, (261, 0, 1), e='flat'), armR=-2.2*up-1.2*c.on(260, .25, .1)*(1-c.on(260, .6, .3)), eR=-.2, handR=lib6.zd(-60, -2.2*up) if 0 else None, lean=.2*c.on(260, .24, .05)*(1-c.on(260, .5, .3)))
    0 < s < .45 and c.F(lambda F, J: (burst(F, J, -.25, 1.3, 5.4, s/.45, 1, .7, 5, GOLD), puff(F, J, -.6-1.4*ease(push), 5.4, s/.45, .5, 6, .7, 3)))
    jolt(c, hit, 9)
@tk(263, 0, 266, 1, 'YM', EVE, [(263, 0, R_(.4, 1.75, .6, .6, 1.5, 7.4, 1330), 6.8), (264, .5, R_(.6, 1.55, 3.2, .75, 1.3, 7.2, 1390), 4.0), (266, 1, R_(.4, 1.5, 3.6, .45, 1.25, 7.2, 1400), 3.6)], fade=.5)
def _(c):
    f = c.T; M(c, 'shen', .9, 7.2, flip=True, eyes='half' if f < T(265) else 'open', look=(0, 3) if f < T(265) else (0, 0), mouth=say(c, (265, 0, 1), e='flat'), armR=-1.0, armL=-1.0, eR=-1.2, eL=-1.2, handR=lambda P, O, ink, G, E: P('M-14 36L16 36L16 56L-14 56Z', '#5a3f6e', ink, 2), tilt=.05*math.sin(c.t*1.4))
    c.B(100, .9, 7.2, a=c.on(263, .3, .4))
    x, z, _, w, d = way(c, (264, .3, -.8, 8.6), (264, .9, -.1, 7.3)); M(c, 'you', x, z, walk=w, eyes='open', mouth='flat', armL=-1.4*c.on(266, .2, .3), eL=-.2)
@tk(267, 0, 269, 1, 'HX', DAY, [(267, 0, R_(-.2, 1.55, 2.6, .4, 1.5, 6.2, 1350), 3.6), (269, 0, R_(-.4, 1.5, 3.4, .5, 1.6, 5.8, 1450), 2.6), (269, 1, R_(-.4, 1.5, 3.5, .5, 1.6, 5.8, 1460), 2.5)], fade=.45)
def _(c):
    f = c.T; cut = T(269, .3); W_ = 1.6+.25*f
    M(c, 'zhao', 1.4, 6.0, flip=True, eyes='open', mouth='flat', armR=-1.4*has(c, 267, 0, .8), eR=-.3)
    M(c, 'you', -.6, 5.4, eyes='open' if f < cut else 'happy', mouth='flat', armR=-1.5*has(c, 269, 0, .5), eR=-.2, fR='jue' if has(c, 269, 0, .5) else None)
    for k, X in enumerate((.3, .9)):
        sw = .12*math.sin(f*2.2+k*1.7)
        if f < cut+.05: c.w.quad([(X+sw*.3, 2.3, 6.0), (X+sw*.3+.01, 2.3, 6.0), (X+sw+.01, 1.65, 6.0), (X+sw, 1.65, 6.0)], t_wood('xian8', .02, .6, '#5a4a3c'), fl=2, out=c.out)
        y = 1.6 if f < cut else max(.06, 1.6-4.9*(f-cut)**2); c.P('coin', X+sw, 6.0, 1., y=y-.07, fl=0, key=-.1)
    th = T(269, .1); s = f-th
    if 0 <= s < .5:
        for k, X in enumerate((.3, .9)): p_ = lambda t, X=X, k=k: (-.6+(X+.25-(-.6))*min(1, (t-th)/.3), 1.3+.4*min(1, (t-th)/.3)+.05*k, 5.4+.6*min(1, (t-th)/.3)); knife(c, *p_(f)[:2], p_(f)[2], r=-1.3, s=1. if k == 0 else .8); c.F(lambda F, J, p_=p_: ktrail(F, J, p_, f, w=.08))
    0 < s-.3 < .3 and c.F(lambda F, J: [burst(F, J, X, 1.65, 6.0, (s-.3)/.3, 1, .25, 7, GOLD) for X in (.3, .9)])
@tk(270, 0, 273, 1, 'HL', HLN, [(270, 0, R_(.1, 1.35, -.5, .1, 1.02, 2.9, 1350), 3.4), (272, 0, R_(-.2, 1.3, .6, -.5, .9, 2.9, 1450), 2.4), (273, 1, R_(-.2, 1.3, .8, -.5, .9, 2.9, 1460), 2.2)], fade=.5)
def _(c):
    f = c.T; c.P('lamp', -.72, HTZ-.55, y=.40, fl=0, key=-.1, L=(1.5, 0)) if 'lamp' in c.S else None
    M(c, 'han', -.62, HTZ+.15, sit=True, eyes='half', look=(0, 4), mouth='flat', armR=-.8, eR=-1.0, handR=lib6.ceh, armL=-.6-.3*has(c, 272, .3, 1), eL=-1.0)
    a = c.on(272, 0, .3); c.post(lambda V: a > .01 and (soften(V, a*.6, .6), [cv2.line(V.out, (520+i*10, 300), (520+i*10, 380), (60, 60, 60), 3, cv2.LINE_AA) for i in range(85) if i*10 < 860], txt(V, '此人所长，似乎在人', 960, 520, 64*1, a*c.on(273, 0, .4), '#2a2420')))
# ================= 第92天 · 小比 =================
OLD = (26+1.6*4-.9, 4*.9+.9, 20.)
YZ = 8.0 # 你站在第八台靠看台那边
BEHIND = R_(3.0, 2.8, 3.0, -.2, 1.1, 12., 1100)
def crowd_bars(c, t0, rad=60.):
    pts = []
    for x, z, n in LEI[1:]:
        for t_ in np.linspace(0, 1, 9)[:-1]: a_ = t_*6.283; R = LR+1.6; pts.append((x+R*1.25*math.sin(a_), 2.4, z-R*1.25*math.cos(a_)))
    for i in range(9):
        y = i*.9+.9+2.0; x0 = 26+i*1.6-1.3
        for z in np.arange(-3, 43, 2.2):
            if i == 4 and abs(z-OLD[2]) < 1.6: continue
            pts.append((x0, y, z))
    for p in pts:
        d = math.hypot(p[0]-0, p[2]-6); tt = t0+d/rad*4.0
        if c.T > tt:
            u = c.T-tt; c.B(1, p[0], p[2], y=p[1], a=min(1, u/.3))
            u < .7 and c.F(lambda F, J, p=p, u=u: gl_(F, J, p[0], p[1], p[2], .9, .75*(1-u/.7), GOLD))
def bs_crowd8(n=30):
    q = np.random.RandomState(3); return [((-4.6-1.2*(i % 3) if i < 15 else 4.6+1.2*(i % 3))+q.uniform(-.15, .15), 10.0-1.5*((i % 15)//3)+q.uniform(-.2, .2)) for i in range(n)]
C36 = bs_crowd8()
def contestants(c, gone_t=None, back_t=None, **o):
    f = c.T
    for i, (x, z) in enumerate(C36):
        if i < 6 and gone_t is not None and f > gone_t+.15*i and (back_t is None or f < back_t+.1*i):
            s = f-gone_t-.15*i; x2, z2 = x-2.2*s*(1 if x < 0 else -1), z+1.2*s; x2 > -14 and M(c, ['dizi', 'xin'][i % 2], x2, z2, walk=True, flip=True); continue
        if i < 6 and back_t is not None and back_t+.1*i <= f < back_t+.1*i+1.6: s = 1.6-(f-back_t-.1*i); M(c, ['dizi', 'xin'][i % 2], x-2.2*s*(1 if x < 0 else -1), z+1.2*s, walk=True); continue
        M(c, ['dizi', 'xin', 'dizi'][i % 3], x, z, flip=x > 0, look=(0, -2), tilt=.03*math.sin(c.t*2+i), **o)
FR = (('qian', 282, -2.4, 11.2), ('zhao', 283, -1.6, 11.8), ('dizi', 283, -2.6, 12.4), ('xin', 283, -1.5, 12.9), ('chen', 284, 1.9, 11.3), ('sun', 284, 2.5, 11.6), ('shen', 286, -.5, 10.4), ('han', 287, .9, 10.5), ('wan', 282, .2, 11.4))
UNC = (('luz', 288, -3.4, 13.4), ('shenc', 289, 3.4, 13.4))
GOS = ((-3.0, 15.4), (-1.8, 15.6), (1.6, 15.4), (2.8, 15.6))
@tk(274, 0, 278, 1, 'BS', AFT, [(274, 0, R_(-30, 12, -16, -2, 1, 22, 900), 30.), (275, 0, R_(-10, 5, -10, 0, 1.6, 8, 1000), 14.), (276, .5, R_(0, 6.5, -1.8, 0, .5, 7.5, 900), 11.), (278, 1, BEHIND, 9.)], fade=.6)
def _(c):
    f = c.T; M(c, 'you', 0, YZ, y=LH, rear=f > T(276, .2), eyes='open', look=(0, 3) if f > T(276) else (0, 0), mouth='flat')
    contestants(c, gone_t=T(278, .1))
@tk(279, 0, 292, 1, 'BS', AFT, [(279, 0, BEHIND, 9.), (280, .5, R_(3.2, 2.4, 5.0, -0.4, 1.3, 11.4, 1250), 6.), (282, .5, R_(2.6, 2.4, 5.2, -1.8, 1.2, 11.7, 1250), 6.), (284, .5, R_(-2.6, 2.4, 5.2, 1.9, 1.2, 11.5, 1250), 6.), (286, .3, R_(3.0, 2.4, 5.0, 0.0, 1.3, 10.6, 1250), 5.2), (288, 0, R_(3.4, 3.6, 1.6, 0, 1, 13, 1000), 11.), (290, 0, R_(2.8, 2.4, 5.6, -1.6, 1.3, 15.4, 1300), 9.4), (292, 1, R_(2.8, 2.4, 5.4, -1.6, 1.3, 15.4, 1300), 9.6)])
def _(c):
    f = c.T; M(c, 'you', 0, YZ, y=LH, rear=True, eyes='open', mouth=say(c, (280, 0, 1), (281, 0, 1), e='flat'), armR=-1.2*has(c, 280, 0, 1), eR=-.3)
    contestants(c, gone_t=-99.)
    for who, b, x, z in FR:
        if f < T(b, .1): continue
        xx, zz, _, ww, _ = way(c, (b, .1, x*1.6, z+4), (b, .8, x, z))
        M(c, who, xx, zz, walk=ww, eyes='open' if who != 'sun' else 'wide', mouth=say(c, (285, 0, 1), e='flat') if who == 'chen' else ('talk' if who == 'wan' and has(c, 281, 0, 1) else 'flat'), armR=-1.2*(who == 'chen' and has(c, 285, 0, 1))-.8*(who == 'qian'), eR=-.3, handR=lib6.fuh if who == 'qian' and hasattr(lib6, 'fuh') else None, look=(0, 3), **(dict(size=.66) if who == 'sun' else {}))
    for who, b, x, z in UNC:
        if f > T(b): xx, zz, _, ww, _ = way(c, (b, .1, x*2.5, 19), (b+1, .9, x, z)); M(c, who, xx, zz, walk=ww, flip=x > 0, eyes='half', mouth='flat', look=(0, 3))
    for k, (x, z) in enumerate(GOS):
        talk = (k == 0 and has(c, 290, 0, 1)) or (k == 1 and has(c, 291, 0, 1)) or (k == 0 and has(c, 292, 0, 1))
        M(c, ['dizi', 'xin'][k % 2], x, z, flip=x > 0, eyes='open', mouth='talk' if talk else 'flat', look=(0, 2))
@tk(293, 0, 307, 1, 'BS', AFT, [(293, 0, R_(2.8, 2.4, 5.4, -1.6, 1.3, 15.4, 1300), 9.6), (296, .5, R_(2.8, 2.4, 5.6, -1.6, 1.3, 15.4, 1300), 9.4), (297, .3, R_(3.2, 3.8, 2.0, 0, 1.2, 14, 950), 12.), (299, 0, R_(-8, 6, -18, 10, 2, 20, 900), 25.), (301, 0, R_(-6, 8, -22, 16, 3, 28, 880), 30.), (302, 0, R_(-2, 4, 30, 0, 8.4, 53, 1100), 23.), (304, .6, R_(-1.4, 4.4, 34, 0, 8.4, 53, 1250), 19.), (305, 0, R_(3.2, 2.4, 5.0, 0.0, 1.3, 11.4, 1250), 6.), (306, .5, BEHIND, 9.), (307, 1, R_(3.2, 2.9, 2.8, -0.2, 1.1, 12, 1100), 9.2)], fade=.3)
def _(c):
    f = c.T; M(c, 'you', 0, YZ, y=LH, rear=not (T(299) <= f < T(305)), eyes='open' if f < T(299) else 'wide' if f < T(306) else 'open', look=(-2, 3) if f > T(306) else (0, 0), mouth='flat')
    contestants(c, gone_t=-99., back_t=T(307, .1), hy=-6*has(c, 297, 0, 1))
    for who, b, x, z in FR+tuple((w, b, x, z) for w, b, x, z in UNC):
        M(c, who, x, z, eyes='open', mouth=say(c, (305, 0, 1), e='flat') if who == 'wan' else 'flat', armR=-1.6*has(c, 305, 0, 1)*(who == 'wan'), look=(0, 3), **(dict(size=.66) if who == 'sun' else {}))
    for k, (x, z) in enumerate(GOS): M(c, ['dizi', 'xin'][k % 2], x, z, flip=x > 0, eyes='open' if k > 1 else 'wide', mouth=say(c, (294, 0, 1), (296, 0, 1), e='flat') if k == 0 else (say(c, (295, 0, 1), e='flat') if k == 1 else 'flat'), look=(0, 2))
    for k in range(6): # 后排站上飞剑
        if f > T(298, .1+.1*k): h = min(1, (f-T(298, .1+.1*k))/.6)*1.2; x = -6+2.4*k; M(c, 'dizi', x, 16.8, y=h, flip=x > 0, eyes='open'); c.P('fsw', x, 16.85, .5, y=h-.05, fl=0, key=-.1) if 'fsw' in c.S else None
    crowd_bars(c, T(299, .1))
    M(c, 'jd', 0, 51.6, y=6., sit=True, eyes='half', look=(0, -3) if f > T(303) else (0, 0), armR=-.9*(f < T(302, .7)), eR=-1.0)
    pop(c, 1, 0, 51.6, T(304, .1), y=6.+1.65)
@tk(308, 0, 316, 1, 'BS', AFT, [(308, 0, R_(5.6, 1.9, -1.6, 7.6, 1.4, 3.8, 1250), 5.), (310, 0, R_(3.8, 1.9, 1.4, 6.8, 1.4, 3.8, 1300), 4.), (312, 0, R_(4.4, 2.2, 6.0, .2, 1.9, 7.2, 1250), 4.6), (313, .5, R_(-4.2, 2.2, 6.4, .4, 1.9, 7.2, 1250), 4.6), (316, 1, R_(-4.4, 2.2, 6.0, .2, 1.9, 7.2, 1200), 5.)])
def _(c):
    f = c.T; x, z, y, w, d = way(c, (309, .1, 9.2, 2.8, 0), (311, .5, 1.2, 2.6, 0), (312, .2, 1.0, 4.6, LH), (312, .8, 1.0, 6.4, LH))
    M(c, 'lum', x, z, y=y, walk=w, flip=True, eyes='half', look=(-3, 0) if f > T(312, .7) else (0, 0), mouth='flat', armR=-1.4*(f > T(314, .2)), eR=-.3)
    pop(c, 1, x, z, T(313, .0), y=y+2.15)
    M(c, 'you', -.6, YZ, y=LH, eyes='open', mouth='flat', armR=-1.3*c.on(315, .2, .3), eR=-.2, look=(3, 0))
    th = T(314, .4); s = f-th
    if s > 0: c.P('fsw', x+.55, z+.1, .7, y=y+1.2+.05*math.sin(c.t*4), fl=32, key=-.1) if 'fsw' in c.S else None; s < .5 and c.F(lambda F, J: burst(F, J, x+.55, y+1.2, z, s/.5, 1, .5, 8, (255, 200, 120)))
    t2 = T(315, .3); s2 = f-t2
    if s2 > 0:
        for k, (dx, dy) in enumerate(((-.5, 1.6), (.5, 1.75))): u = min(1, s2/.6); knife(c, -.6+dx*u, LH+1.0+(dy-1.0)*u+.04*math.sin(c.t*3+k), YZ-.1, r=-1.57+.2*math.sin(c.t*2+k), s=1. if k == 0 else .8)
        s2 < .6 and c.F(lambda F, J: gl_(F, J, -.6, LH+1.0, YZ, .5, .6*(1-s2/.6), GOLD))
    contestants(c)
@tk(317, 0, 326, 1, 'BS', AFT, [(317, 0, R_(4, 6, -4, 24, 4, 26, 1000), 25.), (318, .2, R_(22, 8.5, 17, OLD[0], OLD[1]+1., OLD[2], 1100), 10.), (320, 0, R_(26.4, 7.6, 18.8, OLD[0], OLD[1]+.9, OLD[2], 1350), 5.6), (321, .5, R_(-.4, 2.3, 1.8, -.6, 2.0, YZ, 1350), 4.0), (322, .5, R_(27.0, 7.2, 19.2, OLD[0], OLD[1]+.9, OLD[2], 1450), 4.8), (326, 1, R_(27.4, 7.0, 19.4, OLD[0], OLD[1]+.9, OLD[2], 1500), 4.4)])
def _(c):
    f = c.T; crowd_bars(c, -999.)
    M(c, 'old', OLD[0], OLD[2], y=OLD[1], sit=True, flip=True, eyes='happy' if f > T(321, .5) else 'half', look=(-3, 0), mouth='smile' if f > T(321, .5) else 'flat', armR=-.6, armL=-.6, eR=-1.2, eL=-1.2, handR=people.broom if 0 else None)
    c.F(lambda F, J: (F.rib([J(OLD[0], OLD[1]+.55, OLD[2]-.6)[0], J(OLD[0], OLD[1]+.6, OLD[2]+.55)[0]], J(*OLD)[1]*.035, (60, 100, 140), 1., False), F.rib([J(OLD[0], OLD[1]+.6, OLD[2]+.5)[0], J(OLD[0], OLD[1]+.62, OLD[2]+.85)[0]], J(*OLD)[1]*.13, (90, 170, 200), 1., False)))
    c.P('rope', OLD[0]-.05, OLD[2]-.02, 1., y=OLD[1]+.55, fl=0, key=-.05, rot=1.57) if 0 else None
    M(c, 'you', -.6, YZ, y=LH, eyes='open' if f < T(321) else 'half', look=(4, -1), mouth='flat')
    s = c.at(322, .5); s > 0 and c.F(lambda F, J: [F.rib([J(OLD[0]-q*(OLD[0]+.6), OLD[1]+1.2-q*(OLD[1]+1.2-LH-1.5)+.3*math.sin(q*3.1), OLD[2]-q*(OLD[2]-YZ-.4))[0] for q in np.linspace(max(0, min(1, s/2)-.25), min(1, s/2), 8)], J(0, 1, 10)[1]*.02, CREAM, .5, False)])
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
