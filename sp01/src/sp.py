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
def hud_sp(t): return '番外' if t >= T(1) else ''
lib6.hudof = hud_sp; lib6.POPS = []
def M(c, who, x, z, **o): c.M(who, x, z, **dict(dict(eyes='open', mouth='flat'), **o))
def jolt(c, t0, amp, k=8.):
    s = c.T-t0; 0 <= s < .6 and c.post(lambda V: V.out.__setitem__(slice(None), cv2.warpAffine(V.out, np.float32([[1, 0, amp*math.exp(-s*k)*math.sin(int(c.T*25)*2.4)], [0, 1, amp*.8*math.exp(-s*k)*math.sin(int(c.T*25)*3.1+1)]]), (1920, 1080), borderMode=cv2.BORDER_REFLECT)))
SHX, SHZ = -.25, 2.05  # 沈师姐蹲在屋中那根梁上（梁面 BM1），离屋脊近，头不顶瓦
YX, YZ = -.5, 2.45    # 你跪在床边，朝左掀着床单说话
CH = T(1, .53)       # 「噌」：拔剑那一下
# ================= 第一镜：床尾说话 → 噌 → 镜头抬起来，梁上蹲着沈师姐 =================
@tk(0, 0, 3, 1, 'XW', XWL, [(0, 0, look_at(.55, .5, 1.05, -1.0, .45, 2.75, 1150), 2.1),
                           (1, .55, look_at(.56, .52, 1.02, -1.0, .47, 2.75, 1150), 2.1),
                           (2, .35, look_at(.9, 1.05, -.6, -.5, 2.3, 2.3, 860), 3.3),
                           (3, 0, look_at(.85, 1.1, -.5, -.48, 2.35, 2.28, 880), 3.2),
                           (3, 1, look_at(.75, 1.15, -.3, -.45, 2.45, 2.25, 900), 3.0)], every=.3)
def _(c):
    f = c.T; up = f > CH+.12
    M(c, 'you', YX, YZ, flip=True, hy=30 if not up else 22, lean=.6 if not up else .05, armR=-.75 if not up else -.35, eR=-.2, armL=-.5 if not up else -.2, tilt=.15 if not up else 0,
      eyes='open' if not up else 'wide', look=(-3, 3) if not up else (1, -4), mouth=say(c, (0, 0, 1), e='flat') if not up else 'o', brow=-.5*up)
    drawn = f > CH+.18
    hand = lib6.jian(20) if drawn else people.drawk(0. if f < CH else min(1, (f-CH)/.18))
    M(c, 'shen', SHX, SHZ, y=BM1, hy=30, flip=True, armR=-1.0 if drawn else -.25, eR=-.2 if drawn else -.4, handR=hand, armL=-.9, eL=-.7,
      eyes='half', look=(-3, 3), mouth=say(c, (3, 0, 1), e='flat'), lean=.06)
    c.B(100, SHX, SHZ, y=BM1+1.92)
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
    if a == 'one':
        for t in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}_{float(t):05.2f}.jpg', frame(float(t)), [1, 92])
    if a == 'seg':
        from world import film
        n0, n1 = int(sys.argv[2]), int(sys.argv[3]); film(sys.argv[4]+'.mp4', lambda i: frame((n0+i)/25), n1-n0)
