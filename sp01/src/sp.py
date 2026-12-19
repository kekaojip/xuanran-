# -*- coding: utf-8 -*-
"""番外《师弟，你床底下还有谁？》镜头表。python3 sp.py at 图.jpg 秒 秒… | one 图.jpg 秒 | seg 起帧 止帧 文件
时间全部来自 beats.json（句号从 0 数）；配音对齐以后只改 beats.json 和 story.json。"""
import sys, os
from setxw import *
import lib6, kit
lib6.SETS6 = SETS8
_p6 = lib6.prep
def prep_sp(S):
    _p6(S)
    if 'lamp' not in S: S['lamp'] = (bake('oillamp', 80, 96, lampdraw, 3), .30, .36)
lib6.prep = prep_sp
def hud_sp(t):
    for b0, b1, s in ((22, 28, '七天前'), (28, 30, '穿越前'), (35, 38, '第三晚'), (52, 54, '穿越前'), (68, 78, '第二天 · 天刚亮'), (78, 90, '当天晚上')):
        if T(b0) <= t < T(b1): return s
    if t >= T(78): return '当天晚上'
    return '番外' if t >= T(1) else ''
def M(c, who, x, z, **o): c.M(who, x, z, **dict(dict(eyes='open', mouth='flat'), **o))
def jolt(c, t0, amp, k=8.):
    s = c.T-t0; 0 <= s < .6 and c.post(lambda V: V.out.__setitem__(slice(None), cv2.warpAffine(V.out, np.float32([[1, 0, amp*math.exp(-s*k)*math.sin(int(c.T*25)*2.4)], [0, 1, amp*.8*math.exp(-s*k)*math.sin(int(c.T*25)*3.1+1)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT)))
SHX, SHZ = -.45, 2.05  # 沈师姐蹲在屋中那根梁上（梁面 BM1）
YX, YZ = -.5, 2.0      # 你跪在床边，朝左掀着床单说话
LDX, LDZ = -.15, 1.85  # 她跳下来落脚的地方：离脚垫半步
CH = T(1, .49)         # 「噌」
KA = -.38, 2.55        # 床边凳子
FOOT = (-1.27, .56, 1.82)  # 你躺着时脚踝的位置
BX = -1.27             # 躺着时人在床的正中
def drain(c, x, z, t0, v0, v1, d=.55, y=2.15): # 条从 v0 掉到 v1
    u = min(1, max(0, (c.T-t0)/d)); n = round(v0+(v1-v0)*ease(u)); bar(c, n, x, z, y)
    0 < u < 1 and c.F(lambda F, J: [F.dot(*(J(x+(i/13-.5)*.5, y+.05, z)[0]+J(0, 1, z)[1]*np.array([.2*math.sin(i*2.1)*s_, .6*s_*s_-.2*s_])), J(0, 1, z)[1]*.02*(1-s_*.6), AMB if i % 2 else CREAM, 1-s_, False) for i in range(14) for s_ in [min(1, max(0, u*1.5-i/28))] if 0 < s_ < 1])
def bar(c, n, x, z, y, a=1.25): c.B(n, x, z, y=y, a=a)
def lying(c, zf=1.75, **o): M(c, 'you', BX, zf, y=.5, rot=-1.57, **o) # 躺在床上：脚在 zf，头朝床头
def sitbed(c, **o): M(c, 'you', -1.25, 2.75, y=.48, sit=True, **o)  # 在床上坐起来
def flap(c, k): # 剑尖挑起的那一角床单
    if k <= 0: return
    x1 = BD[1]+.04; c.w.quad([(x1, .51, 1.72), (x1, .51, 2.3), (x1+.32*k, .5-.3*k, 2.3), (x1+.32*k, .5-.3*k, 1.72)], tex('T_xwsheet.png'), (0, 0, .3, .7), fl=2, out=c.out)
SIDE = lambda d=0., h=1.15, f=1000: look_at(1.1-d, h, 2.55, -.95, .78, 2.75, f)  # 从屋子右边看床
# ===== 1 床边说话 → 噌 → 镜头往后往上拉，梁上蹲着沈师姐 =====
@tk(0, 0, 3, 1, 'XW', XWL, [(0, 0, look_at(.95, .55, .55, -.9, .45, 2.7, 1150), 2.6),
                           (1, .55, look_at(.96, .57, .5, -.9, .48, 2.7, 1150), 2.6),
                           (2, .45, look_at(1.0, 1.3, -1.35, -.45, 2.55, 2.2, 900), 4.0),
                           (3, 0, look_at(.97, 1.32, -1.28, -.44, 2.57, 2.2, 910), 3.9),
                           (3, 1, look_at(.9, 1.35, -1.1, -.42, 2.6, 2.2, 940), 3.7)], every=.3)
def _(c):
    f = c.T; up = f > CH+.12; lamp(c)
    M(c, 'you', YX, YZ, flip=True, hy=30 if not up else 22, lean=.45 if not up else .05, armR=-1.2 if not up else -.35, eR=-.1, armL=-.5 if not up else -.2, tilt=.06 if not up else 0,
      eyes='open' if not up else 'wide', look=(-2, 1) if not up else (0, -4), mouth=say(c, (0, 0, 1), e='flat') if not up else 'o', brow=-.5*up)
    flap(c, .35*(not up))
    drawn = f > CH+.18
    hand = lib6.jian(20) if drawn else people.drawk(0. if f < CH else min(1, (f-CH)/.18))
    M(c, 'shen', SHX, SHZ, y=BM1, hy=30, flip=True, armR=-1.0 if drawn else -.25, eR=-.2 if drawn else -.4, handR=hand, armL=-.9, eL=-.7,
      eyes='half', look=(-3, 3), mouth=say(c, (3, 0, 1), e='flat'), lean=.06)
    bar(c, 100, SHX, SHZ, BM1+1.85)
# ===== 2 她翻身落地，剑尖挑起床单；你趴下去看 =====
@tk(4, 0, 4, 1, 'XW', XWL, [(4, 0, look_at(1.0, 1.25, -.2, -.45, 1.3, 2.1, 900), 3.0), (4, 1, look_at(.85, .9, .3, -.55, .6, 2.1, 1000), 2.5)])
def _(c):
    f = c.T; lamp(c); u = min(1, max(0, c.at(4, 0)/.7)); e = ease(u)
    x = SHX+(LDX-SHX)*e; z = SHZ+(LDZ-SHZ)*e; y = BM1*(1-e)+.5*math.sin(math.pi*e)
    M(c, 'shen', x, z, y=y, flip=True, rot=-6.28*e if u < 1 else 0, hy=30*(1-e)+10*(u >= 1 and c.at(4, 0) < 1.0), handR=lib6.jian(20) if c.at(4, .4) < 0 else lib6.jian(70), armR=-1.0 if c.at(4, .4) < 0 else -.6, eR=-.2, eyes='half', look=(-3, 3), mouth='flat', snap=1 if u < 1 else 0)
    flap(c, ease(c.at(4, .4)/.5))
    lo = has(c, 4, .55, 1.01)
    M(c, 'you', YX, YZ, flip=True, hy=34 if lo else 22, lean=.95 if lo else .05, armR=-.6, eR=-.2, eyes='open' if lo else 'wide', look=(-3, 3) if lo else (0, -3), mouth='o' if not lo else 'flat')
    bar(c, 100, x, z, y+1.85 if u < 1 else 2.15)
# ===== 3 床底：两双鞋、一只袜子、万小山的饭碗 =====
@tk(5, 0, 6, 1, 'XWU', XWU_L, [(5, 0, look_at(-.05, .2, 2.5, -1.6, .17, 2.6, 820), .9), (6, 1, look_at(-.15, .2, 2.55, -1.6, .17, 2.75, 900), 1.1)])
def _(c):
    c.P('bowl', -1.05, 3.0, 1.3, fl=0, key=-.05)
    s = c.at(6, .1); 0 < s < 2.5 and c.F(lambda F, J: gl_(F, J, -1.05, .1, 3.0, .35, .5*math.sin(min(1, s/2.5)*math.pi), GOLD))
# ===== 4 猜反了；好感条半个月前就满了 =====
@tk(7, 0, 9, 1, 'XW', XWL, [(7, 0, look_at(.9, 1.1, .1, -.4, 1.2, 2.0, 950), 3.0), (8, .2, look_at(.9, 1.2, .1, -.35, 1.4, 2.0, 950), 3.0), (9, 0, look_at(.45, 1.55, .75, -.15, 1.95, 1.85, 1150), 1.3), (9, 1, look_at(.4, 1.6, .85, -.15, 2.0, 1.85, 1200), 1.2)])
def _(c):
    f = c.T; lamp(c)
    M(c, 'you', YX, YZ, flip=True, hy=12, armR=-.3, eyes='half' if has(c, 7, .55, 1) else 'open', look=(0, -4) if has(c, 7, .3, .55) else (2, 0), mouth='flat', tilt=-.05*has(c, 7, .55, 1))
    sh = 1-ease(c.at(8, .5)/.4)
    M(c, 'shen', LDX, LDZ, flip=True, handR=lib6.jian(70) if sh > .5 else None, armR=-.6*sh-.1, eR=-.2, eyes='half', look=(-3, 1), mouth='flat', tilt=.05*has(c, 9, .3, 1))
    bar(c, 100, LDX, LDZ, 2.15)
    a = ease(c.at(9, .2)/.4); a > 0 and c.F(lambda F, J: gl_(F, J, LDX, 2.15, LDZ, .7, .45*a*(1+.2*math.sin(c.t*4)), GOLD))
# ===== 5 你给她看脚上的同心锁，链子钻进脚垫底下 =====
@tk(10, 0, 11, 1, 'XW', XWL, [(10, 0, look_at(1.0, .9, .4, -.45, .8, 2.1, 950), 2.4), (11, 0, look_at(.95, .7, .7, -.45, .4, 2.2, 1000), 2.0), (11, 1, look_at(.7, .5, 1.1, -.4, .15, 2.4, 1050), 1.6)])
def _(c):
    f = c.T; lamp(c)
    M(c, 'you', -.72, 2.0, chair=True, armR=-1.3 if has(c, 10, .2, 1) else -.4, eR=-.3, fR='palm' if has(c, 10, .2, 1) else None, eyes='happy' if has(c, 10, .5, 1) else 'open', mouth=say(c, (10, 0, 1)), look=(2, 1))
    cuff(c, -.42, .07, 2.0); chain(c, (-.42, .07, 2.0), (-.42, .015, 2.32), .02); cuff(c, -.3, .02, 2.62, .9, 1.)
    M(c, 'shen', LDX, LDZ, flip=True, eyes='half', look=(-3, 2), mouth='flat', armR=-.15, armL=-.2, tilt=.04*math.sin(c.t))
    bar(c, 100, LDX, LDZ, 2.15)
    a = ease(c.at(10, .45)/.3)*(1-ease(c.at(11, 0)/.3))
    a > .01 and c.post(lambda V: (lib6.txt(V, '同心锁', 1380, 300, 70, a, '#7a2c20'), lib6.txt(V, '八块灵石', 1380, 400, 52, a)))
# ===== 6 差了半步；她踩住垫子边；挪进去，咔嚓 =====
@tk(12, 0, 17, 1, 'XW', XWL, [(12, 0, look_at(.7, .35, 1.0, -.35, .1, 2.3, 1050), 1.6), (13, .6, look_at(.75, .4, .95, -.35, .12, 2.3, 1050), 1.6), (14, 0, look_at(1.0, 1.0, .5, -.45, 1.0, 2.1, 950), 2.2), (15, 1, look_at(1.0, 1.05, .45, -.45, 1.0, 2.1, 950), 2.2), (16, .3, look_at(.7, .35, 1.0, -.3, .1, 2.4, 1100), 1.5), (17, 1, look_at(.6, .3, 1.15, -.25, .08, 2.45, 1200), 1.3)])
def _(c):
    f = c.T; lamp(c)
    reach = has(c, 13, 0, .6); z = LDZ+.3*ease(c.at(13, .4)/.25)+.3*ease(c.at(16, .3)/.6)
    M(c, 'you', -.72, 2.0, chair=True, lean=.35 if reach else 0, armR=-1.0 if reach else -.3, eR=-.1, eyes='wide' if c.at(13, .55) > 0 and f < T(14) else 'open', mouth=say(c, (15, 0, 1)), look=(2, 2) if f < T(14) else (2, 0))
    M(c, 'shen', LDX, z, flip=True, eyes='half', look=(-3, 2), mouth=say(c, (14, 0, 1)), armL=-.5*has(c, 16, 0, 1), eL=-.4, tilt=.06*has(c, 14, 0, 1), hy=4*has(c, 16, .2, .5))
    cuff(c, -.42, .07, 2.0); lock = c.at(17, .1) > 0
    chain(c, (-.42, .07, 2.0), (LDX+.03, .06, z) if lock else (-.3, .015, 2.6), .03)
    cuff(c, LDX+.03, .06, z) if lock else cuff(c, -.3, .02, 2.62, .9, 1.)
    s = c.at(17, .1); 0 < s < .4 and c.F(lambda F, J: burst(F, J, LDX+.03, .1, z, s/.4, 1, .25, 8, (255, 220, 150)))
    bar(c, 100, LDX, z, 2.15)
# ===== 7 她拖着链子走到桌边：还剩一截 =====
@tk(18, 0, 19, 1, 'XW', XWL, [(18, 0, look_at(1.4, 1.5, -1.3, -.6, .8, 1.0, 760), 4.), (19, 1, look_at(1.2, 1.45, -1.1, -.75, .9, .4, 820), 3.)])
def _(c):
    f = c.T; lamp(c); x, z, _, w, d = way(c, (18, 0, LDX, 2.15), (18, .9, -.55, -.05))
    M(c, 'you', -.72, 2.0, chair=True, eyes='open', look=(-1, 0), mouth='flat', armR=-.2)
    M(c, 'shen', x, z, walk=w, flip=d < 0 or z < .1, eyes='half', mouth=say(c, (19, 0, 1)), armR=-.9*has(c, 19, .2, 1), eR=-.6, look=(-2, 3) if has(c, 19, 0, .3) else (0, 0))
    chain(c, (-.42, .07, 2.0), (x+.03, .06, z), .0); stool(c, SX, SZ)
    bar(c, 100, x, z, 2.15)
# ===== 8 凳子拖到床边，坐下，掖被角：小爱是哪家的姑娘 =====
@tk(20, 0, 21, 1, 'XW', XWL, [(20, 0, SIDE(0., 1.2, 950), 2.6), (21, .4, SIDE(.25, 1.15, 1050), 2.4), (21, 1, SIDE(.35, 1.1, 1100), 2.3)])
def _(c):
    f = c.T; lamp(c); x, z, _, w, d = way(c, (20, 0, -.2, .9), (20, .45, KA[0], KA[1]))
    sx, sz = (x-.05, z-.32) if f < T(20, .45) else KA
    stool(c, sx, sz); quiltover(c)
    lying(c, eyes='open', look=(2, -1), mouth='flat')
    seated = f > T(20, .5)
    M(c, 'shen', x if not seated else KA[0], z if not seated else KA[1], walk=w and not seated, chair=seated, eyes='happy' if has(c, 21, 0, .5) else 'half', mouth=say(c, (21, 0, 1)), armR=-1.2*has(c, 20, .6, 1), eR=-.4, lean=.15*has(c, 21, .5, 1), look=(2, 0))
    chain(c, FOOT, (KA[0]+.05, .06, KA[1]), .1)
    bar(c, 100, KA[0], KA[1], 1.95 if seated else 2.15)
# ===== 9 回忆·七天前：万小山搬走，指着床头的灯；来收汤碗的师姐探回脑袋 =====
@tk(22, 0, 25, 1, 'XWO', XWL, [(22, 0, look_at(-.6, 1.5, -1.8, .3, 1.0, 1.4, 760), 3.6), (25, 1, look_at(-.5, 1.45, -1.5, .4, 1.0, 1.4, 800), 3.4)], fade=.35)
def _(c):
    f = c.T; lamp(c); c.post(memfx)
    sitbed(c, eyes='half' if f < T(24) else 'closed', mouth=say(c, (24, .6, 1)), tilt=.1, look=(3, 0))
    wx, wz, _, ww, wd = way(c, (22, 0, .1, 1.6), (22, .6, 1.3, .7), (23, 1, 1.3, .7), (24, .2, 2.4, .7))
    f < T(24, .2) and M(c, 'wan', wx, wz, walk=ww, flip=has(c, 23, 0, 1), armR=-1.6*has(c, 23, 0, 1), eR=-.2, eyes='open', mouth=say(c, (23, 0, 1)), look=(-3, 0))
    if f > T(25):
        k = ease(c.at(25, .45)/.3); M(c, 'shen', 1.45, .6+.1*k, flip=True, lean=-.25*k, handR=people.hold('bowl'), armR=-.9, eR=-.5, eyes='open' if k < .5 else 'wide', look=(-3, 0), mouth='flat')
# ===== 10 回忆：她在梁上等了七宿 =====
@tk(26, 0, 27, 1, 'XW', XWD, [(26, 0, look_at(1.0, 1.3, -1.35, -.45, 2.55, 2.2, 900), 3.9), (27, 1, look_at(.9, 1.35, -1.1, -.42, 2.6, 2.2, 940), 3.7)])
def _(c):
    f = c.T; c.post(memfx); n = 1+min(6, int((f-T(26))/((T(28)-T(26))/7)))
    lamp(c, n % 2 == 0 and False)
    M(c, 'shen', SHX, SHZ, y=BM1, hy=30, flip=True, eyes='half' if n < 7 else 'open', look=(-3, 3), mouth='flat', armR=-.4, armL=-.9, eL=-.7, tilt=.04*math.sin(c.t*.7))
    c.post(lambda V: counter(V, n, 7, '第几晚'))
# ===== 11 穿越前：床头的小音箱 =====
@tk(28, 0, 29, 1, 'XD', XDL, [(28, 0, look_at(1.3, .9, 1.2, .1, .65, 2.55, 1150), 1.4), (29, 1, look_at(1.15, .85, 1.45, .1, .65, 2.55, 1250), 1.2)], fade=.35)
def _(c):
    c.post(memfx); s = c.t; c.F(lambda F, J: gl_(F, J, .15, .76, 2.55, .2, .5+.2*math.sin(s*2), (255, 220, 120)))
# ===== 12 「小爱同学，关灯。」她一低头把灯吹了 =====
@tk(30, 0, 31, 1, 'XW', XWL, [(30, 0, SIDE(.1, 1.15, 1050), 2.4), (31, 1, SIDE(.25, 1.1, 1100), 2.3)], fade=.3)
def _(c):
    f = c.T; blow = c.at(31, .45); lamp(c, blow < 0); stool(c, *KA); quiltover(c)
    lying(c, eyes='half', mouth=say(c, (30, 0, 1)), look=(0, -2))
    M(c, 'shen', KA[0], KA[1], chair=True, lean=.35*ease(c.at(31, .1)/.35), eyes='half', mouth='o' if 0 < c.at(31, .3) < .4 else 'flat', look=(3, 1))
    chain(c, FOOT, (KA[0]+.05, .06, KA[1]), .1); bar(c, 100, KA[0], KA[1], 1.95)
    0 < blow < 1.5 and c.F(lambda F, J: [F.dot(*(J(LX2+.02*math.sin(i+blow*3), .9+blow*.25*(i/5), LZ2)[0]), J(LX2, 1, LZ2)[1]*.025*(1+i*.3), (200, 200, 205), .25*(1-blow/1.5), False) for i in range(5)])
# ===== 13 屋里一黑：「前六晚，灯都是我吹的」 =====
@tk(32, 0, 34, 1, 'XW', XWD, [(32, 0, SIDE(.25, 1.1, 1100), 2.3), (34, 1, SIDE(.45, 1.05, 1180), 2.1)])
def _(c):
    f = c.T; lamp(c, False); stool(c, *KA); quiltover(c)
    lying(c, eyes='open', mouth='flat', look=(-2, 0) if f > T(33) else (0, -2))
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='half', mouth=say(c, (34, 0, 1), e='frown'), look=(3, 1), tilt=-.06*has(c, 34, .5, 1))
    chain(c, FOOT, (KA[0]+.05, .06, KA[1]), .1); bar(c, 100, KA[0], KA[1], 1.95)
# ===== 14 回忆·第三晚：她在梁上掰着指头数 =====
@tk(35, 0, 37, 1, 'XW', XWD, [(35, 0, look_at(.6, 1.6, .2, -.4, 2.9, 2.1, 1050), 2.3), (37, 1, look_at(.55, 1.5, .3, -.35, 2.8, 2.1, 1100), 2.2)], fade=.35)
def _(c):
    f = c.T; c.post(memfx); n = 0 if f < T(36, .3) else min(7, 1+int((f-T(36, .3))/((T(37, .5)-T(36, .3))/7)))
    jump = c.at(37, .5)
    if jump < 0:
        M(c, 'shen', SHX, SHZ, y=BM1, hy=30, flip=True, eyes='half', look=(-3, 3), mouth='flat', armR=-1.2 if n else -.4, eR=-.6, handR=people.fing(min(5, n)) if n else None, armL=-1.2 if n > 5 else -.8, eL=-.6, handL=people.fing(n-5) if n > 5 else None)
    else:
        u = min(1, jump/.6); M(c, 'shen', SHX+.3*u, SHZ, y=BM1*(1-ease(u)), flip=True, hy=20*(1-u), eyes='open', mouth='frown', armR=-.6)
    n and c.post(lambda V: lib6.txt(V, str(n), 1500, 300, 160, 1., '#7a2c20'))
# ===== 15 「你最后那声，听着有点委屈。」 =====
@tk(38, 0, 38, 1, 'XW', XWD, [(38, 0, SIDE(.45, 1.05, 1180), 2.1), (38, 1, SIDE(.55, 1.0, 1220), 2.0)], fade=.3)
def _(c):
    lamp(c, False); stool(c, *KA); quiltover(c); lying(c, eyes='half', mouth='flat', look=(-2, 0))
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='half', mouth=say(c, (38, 0, 1)), look=(3, 1), lean=.1)
    chain(c, FOOT, (KA[0]+.05, .06, KA[1]), .1); bar(c, 100, KA[0], KA[1], 1.95)
# ===== 16 你点上灯，跟她解释小爱是件会说话的法器 =====
@tk(39, 0, 39, 1, 'XW', XWL, [(39, 0, SIDE(.2, 1.15, 1050), 2.4), (39, 1, SIDE(.1, 1.2, 1000), 2.5)])
def _(c):
    f = c.T; lamp(c); stool(c, *KA)
    sitbed(c, eyes='open', mouth=say(c, (39, .3, 1)), armR=-1.3+.3*math.sin(c.t*5)*has(c, 39, .3, 1), eR=-.6, fR='palm', look=(3, 0))
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='open', mouth='flat', look=(-3, 0), tilt=.05*math.sin(c.t*.9))
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1); bar(c, 100, KA[0], KA[1], 1.95)
# ===== 17 蒙头装睡；她隔着被子拍你的右脚；上个月你还磨牙 =====
@tk(40, 0, 44, 1, 'XW', XWL, [(40, 0, SIDE(.1, 1.2, 1000), 2.5), (41, 0, look_at(.7, .9, 1.4, -1.1, .55, 2.0, 1050), 1.9), (43, 1, look_at(.6, .95, 1.5, -1.0, .6, 2.1, 1100), 1.8), (44, 1, SIDE(.2, 1.15, 1050), 2.4)])
def _(c):
    f = c.T; lamp(c); zf = 1.75+.25*ease(c.at(44, .3)/.4)
    stool(c, *KA); quiltover(c, 1.95, 3.45, .76); lying(c, zf, eyes='closed', mouth='flat')
    x, z, _, w, d = way(c, (40, .3, KA[0], KA[1]), (40, .7, -.4, 1.75), (44, .6, -.4, 1.75), (44, .95, KA[0], KA[1]))
    sit_ = T(40, .3) > f or f > T(44, .95)
    M(c, 'shen', x, z, walk=w, flip=False, chair=sit_, armR=-1.0*has(c, 40, .7, 1)+(-.2*math.sin(c.t*14))*has(c, 40, .75, 1), eR=-.4, eyes='half', mouth=say(c, (41, 0, 1), (43, 0, 1)), look=(-3, 2) if not sit_ else (3, 0))
    chain(c, FOOT, (x+.05, .06, z), .1); bar(c, 100, x, z, 1.95 if sit_ else 2.15)
# ===== 18 坐起来，花五格换个准话：进屋先敲门，不许走窗户 =====
@tk(45, 0, 49, 1, 'XW', XWL, [(45, 0, SIDE(.2, 1.15, 1050), 2.4), (46, .5, SIDE(.35, 1.2, 1120), 2.2), (47, .3, look_at(1.0, 1.3, 1.2, -.6, 1.1, 3.0, 950), 2.6), (49, 1, SIDE(.3, 1.2, 1100), 2.3)])
def _(c):
    f = c.T; lamp(c); stool(c, *KA)
    sitbed(c, eyes='open', mouth=say(c, (46, 0, 1)), armR=-1.6*has(c, 46, 0, .6), eR=-.3, handR=people.fing(1) if has(c, 46, 0, .6) else None, look=(3, 0))
    turn = f > T(49)
    M(c, 'shen', KA[0], KA[1], chair=True, flip=turn, eyes='half', look=(4, -1) if has(c, 47, .3, 1) else (3, 0), mouth='flat', armR=-1.0*turn+.15*math.sin(c.t*5)*turn, eR=-1.0*turn)
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1)
    drain(c, KA[0], KA[1], T(45, .45), 100, 95, .8, y=1.95)
# ===== 19 「那件法器除了关灯，还能干什么？」 =====
@tk(50, 0, 51, 1, 'XW', XWL, [(50, 0, SIDE(.3, 1.2, 1100), 2.3), (51, 1, SIDE(.45, 1.15, 1180), 2.1)])
def _(c):
    f = c.T; lamp(c); stool(c, *KA)
    sitbed(c, eyes='half' if f > T(51) else 'open', mouth=say(c, (51, 0, 1)), look=(0, 2) if f > T(51) else (3, 0), tilt=.06)
    M(c, 'shen', KA[0], KA[1], chair=True, flip=f < T(50, .5), eyes='open', look=(3, 0), mouth=say(c, (50, 0, 1)), armR=-.9, eR=-1.0)
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1); bar(c, 95, KA[0], KA[1], 1.95)
# ===== 20 穿越前：喊一声小爱，它就应一声「我在」 =====
@tk(52, 0, 53, 1, 'XD', XDL, [(52, 0, look_at(1.15, .85, 1.45, .1, .65, 2.55, 1250), 1.2), (53, 1, look_at(1.25, .9, 1.3, .1, .65, 2.55, 1150), 1.35)], fade=.35)
def _(c):
    c.post(memfx); s = c.at(52, .55); k = math.exp(-max(0, s)*2) if s > 0 else 0
    c.F(lambda F, J: gl_(F, J, .15, .76, 2.55, .2+.15*k, .45+.6*k, (255, 220, 120)))
# ===== 21 「你来了这么久，还没听谁应过你一声。」 =====
@tk(54, 0, 54, 1, 'XW', XWL, [(54, 0, SIDE(.45, 1.15, 1180), 2.1), (54, 1, SIDE(.55, 1.1, 1250), 2.0)], fade=.35)
def _(c):
    lamp(c); stool(c, *KA); sitbed(c, eyes='half', mouth='flat', look=(0, 2), tilt=.08)
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='open', look=(3, 0), mouth='flat', armR=-.9, eR=-1.0)
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1); bar(c, 95, KA[0], KA[1], 1.95)
# ===== 22 「你喊我试试。」五根手指一根根收回去；「我在。」 =====
@tk(55, 0, 62, 1, 'XW', XWL, [(55, 0, SIDE(.4, 1.15, 1150), 2.2), (57, 0, SIDE(.35, 1.2, 1100), 2.3), (60, 0, SIDE(.4, 1.2, 1150), 2.2), (61, .3, SIDE(.7, 1.15, 1300), 1.9), (62, 1, SIDE(.8, 1.15, 1400), 1.8)])
def _(c):
    f = c.T; lamp(c); stool(c, *KA)
    sitbed(c, eyes='open', mouth=say(c, (57, 0, .35), (60, 0, 1), (61, 0, .2)), look=(3, 0))
    n = 5 if f < T(60) else max(0, 5-int((f-T(60))/((T(61, .5)-T(60))/5)))
    lean = ease(c.at(61, .5)/.5)
    M(c, 'shen', KA[0]-.25*lean, KA[1]+.1*lean, chair=lean < .5, eyes='happy' if has(c, 57, .35, 1) or has(c, 58, 0, 1) else 'half' if lean < .5 else 'closed', mouth=say(c, (56, 0, 1), (58, 0, 1), (62, 0, 1), e='smile' if f > T(57, .35) else 'flat'),
      armR=-1.4*(has(c, 57, .5, 1) or has(c, 58, 0, 1) or has(c, 59, 0, 1) or has(c, 60, 0, 1)), eR=-.5, handR=people.fing(n) if n and f > T(57, .5) else None, lean=.3*lean, look=(3, 0))
    sl = c.at(55, .3)
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1)
    0 < sl < .6 and c.F(lambda F, J: gl_(F, J, KA[0]+.1, .8-.7*sl/.6, KA[1], .1, .4, (220, 230, 240)))
    bar(c, 95, KA[0], KA[1], 1.95)
# ===== 23 头顶刚花掉的五格，一格一格长回来；拽住袖口：再喊一遍 =====
@tk(63, 0, 67, 1, 'XW', XWL, [(63, 0, look_at(.5, 1.6, 2.1, -.35, 1.85, 2.6, 1200), 1.2), (64, 0, SIDE(.5, 1.15, 1200), 2.1), (67, 1, SIDE(.6, 1.1, 1300), 1.95)])
def _(c):
    f = c.T; lamp(c); stool(c, *KA)
    turn = has(c, 64, 0, .5)
    sitbed(c, eyes='open', flip=turn, mouth=say(c, (66, 0, 1)), look=(3, 0) if not turn else (-3, 0), armR=-.7*has(c, 64, .3, 1), eR=-.2)
    M(c, 'shen', KA[0]-.2, KA[1]+.08, chair=True, eyes='half', mouth=say(c, (65, 0, 1), (67, 0, 1), e='smile'), armR=-1.3*has(c, 64, .3, 1.01) if f < T(67) else -.3, eR=-.1, look=(3, 0), lean=.15)
    chain(c, (-1.0, .5, 2.6), (KA[0]-.15, .06, KA[1]+.08), .1)
    n = 95+min(5, max(0, int(c.at(63, .35)/((T(63, .95)-T(63, .35))/5))))
    bar(c, n, KA[0]-.2, KA[1]+.08, 1.95)
    s = c.at(63, .35); 0 < s and n < 100 and c.F(lambda F, J: gl_(F, J, KA[0]-.2, 1.97, KA[1]+.08, .25, .5, GOLD))
# ===== 24 头遍鸡叫，万小山推门进来；两个问题 =====
@tk(68, 0, 71, 1, 'XWO', XWDAWN, [(68, 0, look_at(-.6, 1.5, -1.8, .3, 1.0, 1.4, 760), 3.6), (71, 1, look_at(-.5, 1.45, -1.5, .1, 1.0, 1.6, 820), 3.3)], fade=.4)
def _(c):
    f = c.T; lamp(c, False); stool(c, *KA)
    sitbed(c, eyes='wide' if f > T(68, .5) else 'closed', mouth='flat', armR=-1.6*has(c, 69, 0, 1), eR=-.4, look=(3, 0))
    wx, wz, _, ww, _ = way(c, (68, .3, 2.4, .6), (68, .9, 1.1, .7))
    M(c, 'wan', wx, wz, walk=ww, flip=True, eyes='wide' if f > T(69) else 'open', mouth='o' if f > T(69, .5) else 'flat', look=(-3, 0))
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='half', mouth=say(c, (71, 0, 1)), look=(3, 0), armR=-.9*has(c, 71, 0, 1), eR=-.3)
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1+.25*has(c, 69, 0, 1)); bar(c, 100, KA[0], KA[1], 1.95)
# ===== 25 万小山指你，你举手；「那么高你都能把人哄下来？」 =====
@tk(72, 0, 76, 1, 'XWO', XWDAWN, [(72, 0, look_at(1.3, 1.3, -.7, -.4, 1.2, 2.2, 850), 3.4), (75, 0, look_at(1.3, 1.1, -.6, -.4, 1.9, 2.2, 820), 3.5), (76, 1, look_at(1.2, 1.15, -.4, -.4, 2.0, 2.2, 850), 3.3)])
def _(c):
    f = c.T; lamp(c, False); stool(c, *KA)
    sitbed(c, eyes='half' if has(c, 73, 0, 1) else 'open', mouth=say(c, (74, 0, 1)), armR=-2.6 if has(c, 73, .3, 1) or has(c, 74, .3, 1) else -.3, eR=-.1, look=(3, -3) if has(c, 74, .3, 1) else (3, 0))
    M(c, 'wan', 1.0, .8, flip=True, eyes='open' if f < T(75) else 'wide', mouth=say(c, (76, 0, 1)), armR=-1.5*has(c, 72, .3, 1), eR=-.1, look=(-3, -4) if f > T(75) else (-3, 0), tilt=-.15*(f > T(75)))
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='happy' if f > T(76) else 'half', mouth='smile' if f > T(76) else 'flat', look=(3, 0))
    chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]), .1); bar(c, 100, KA[0], KA[1], 1.95)
# ===== 26 太阳一出来，锁开了 =====
@tk(77, 0, 77, 1, 'XW', XWDAWN, [(77, 0, look_at(.6, .55, 1.5, -.6, .3, 2.6, 1100), 1.4), (77, 1, look_at(.55, .55, 1.6, -.6, .3, 2.6, 1150), 1.35)])
def _(c):
    f = c.T; lamp(c, False); stool(c, *KA); sitbed(c, eyes='open', look=(2, 2))
    M(c, 'shen', KA[0], KA[1], chair=True, eyes='half', look=(-1, 2), mouth='flat')
    op = c.at(77, .5) > 0
    cuff(c, KA[0]+.05, .06, KA[1], 1., 1. if op else 0.); chain(c, (-1.0, .5, 2.6), (KA[0]+.05, .06, KA[1]) if not op else (KA[0]+.2, .015, KA[1]-.15), .1)
    s = c.at(77, .5); 0 < s < .5 and c.F(lambda F, J: burst(F, J, KA[0]+.05, .1, KA[1], s/.5, 1, .25, 8, (255, 230, 170)))
    c.F(lambda F, J: gl_(F, J, .95, 1.5, ZB-.1, .9, .35, (180, 220, 255)))
# ===== 27 当天晚上：门外轻轻三声，房梁空的；「进来吧，师姐」 =====
@tk(78, 0, 81, 1, 'XW', XWL, [(78, 0, SIDE(.2, 1.15, 1000), 2.5), (79, .3, look_at(1.0, 1.3, -1.35, -.45, 2.55, 2.2, 900), 3.9), (80, 1, look_at(.95, 1.25, -1.2, -.6, 1.6, 2.2, 900), 3.7), (81, 1, look_at(.95, 1.25, -1.2, -.4, 1.4, 1.6, 900), 3.4)], fade=.4)
def _(c):
    f = c.T; lamp(c)
    sitbed(c, eyes='open', mouth=say(c, (81, 0, 1)), look=(0, -4) if has(c, 79, .2, 1) else (4, 0))
    for k in range(3):
        s = c.at(78, .55+.1*k); 0 < s < .3 and c.F(lambda F, J, s=s: gl_(F, J, X-.05, 1.3, .6, .25, .4*(1-s/.3), (230, 230, 230)))
# ===== 28 她走到床边，咣当一声；碗先推出来，万小山后爬出来 =====
@tk(82, 0, 90, 1, 'XWO', XWL, [(82, 0, look_at(1.3, 1.4, -.9, -.6, .8, 2.2, 720), 3.9), (84, 0, look_at(1.1, 1.2, -.3, -.6, .9, 2.2, 820), 3.0), (86, 0, look_at(.9, .7, .6, -.7, .4, 2.3, 950), 2.2), (87, .5, look_at(1.1, 1.2, .2, -.5, .9, 2.2, 880), 2.6), (90, 1, look_at(1.15, 1.25, .1, -.5, 1.0, 2.2, 860), 2.7)], fade=.3)
def _(c):
    f = c.T; lamp(c); x, z, _, w, d = way(c, (82, 0, 1.6, .6), (82, .7, -.25, 2.3))
    sitbed(c, eyes='wide' if f > T(83) else 'open', mouth='flat', look=(3, 0))
    M(c, 'shen', x, z, walk=w, flip=True, eyes='half' if f < T(84) else 'angry', mouth=say(c, (85, 0, 1)), handR=people.hilt if f > T(84, .2) else None, armR=-.4 if f > T(84, .2) else -.2, eR=-.6, look=(-3, 2) if f > T(83) else (-3, 0))
    bar(c, 100, x, z, 2.15)
    bx = -.82+.4*ease(c.at(86, .05)/.4)
    c.P('bowl', bx, 2.05, 1.2, fl=0, key=-.05)
    s = c.at(83, .3); 0 < s < .35 and c.F(lambda F, J: burst(F, J, -.8, .1, 2.0, s/.35, 1, .2, 6, (230, 230, 230)))
    if f > T(86, .4):
        u = ease(c.at(86, .4)/1.2); up = ease(c.at(87, 0)/.5)
        if up < 1: M(c, 'wan', -.9+.8*u, 1.9, y=.12, rot=-1.57*(1-up), eyes='open', mouth='flat', look=(3, 0))
        else: M(c, 'wan', -.1, 1.9, flip=False, eyes='open', mouth=say(c, (87, 0, 1), (88, 0, 1), (89, 0, 1), (90, 0, 1)), armR=-1.5*has(c, 90, 0, 1), eR=-.1, look=(-3, 0) if has(c, 90, 0, 1) else (3, 0), sweat=1)
SH.sort(key=lambda s: s['t0'])
frame = lib6.frame
import kit3
if not os.environ.get('OLD'): kit3.install(lib6, sys.modules[__name__])
if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'at':
        I = []; ts = [float(x) for x in sys.argv[3:]]
        for t in ts: q = cv2.resize(frame(t), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(q, f"{t:.1f}", (560, 30), 0, .7, (0, 0, 255), 2); I.append(q)
        while len(I) % 2: I.append(np.zeros((360, 640, 3), np.uint8))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[k:k+2]) for k in range(0, len(I), 2)]), [1, 88])
    if a == 'mid': # 每个镜头抽一帧拼接触表
        I = []
        for i, s in enumerate(SH):
            t = s['t0']+(s['t1']-s['t0'])*float(sys.argv[3]); q = cv2.resize(frame(t), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(q, f"{i+1}  {t:.1f}s", (430, 30), 0, .7, (0, 0, 255), 2); I.append(q)
        while len(I) % 4: I.append(np.zeros((360, 640, 3), np.uint8))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[k:k+4]) for k in range(0, len(I), 4)]), [1, 85])
    if a == 'one':
        for t in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}_{float(t):05.2f}.jpg', frame(float(t)), [1, 92])
    if a == 'seg':
        from world import film
        n0, n1 = int(sys.argv[2]), int(sys.argv[3]); film(sys.argv[4]+'.mp4', lambda i: frame((n0+i)/25), n1-n0)
