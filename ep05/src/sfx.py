"""第5集《第二刀》音效和环境声，全部按句号定位 T(第几句, 句内比例)，配音回来后只要改 beats.json 的结束秒重跑"""
import os
import json, re, sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
rng = np.random.default_rng(11)
E_=[b['end'] for b in json.load(open(os.environ.get('BEATS','beats.json')))['shots']]; TOTAL=E_[-1]
def T(b,f=0.): a=E_[b-1] if b else 0.; return a+(E_[b]-a)*f

def t(d): return np.arange(int(d*SR))/SR
def env(d, a=.005, r=.3): x = t(d); return np.minimum(1, x/a)*np.exp(-x/r)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'lowpass', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'highpass', fs=SR, output='sos'), x)
def fade(x, a=.3, b=.3):
    n = len(x); e = np.ones(n); na, nb = int(a*SR), int(b*SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nb: e[-nb:] *= np.linspace(1, 0, nb)
    return x*e
def verb(x, mix=.25):
    y = x.copy()
    for dt, g in [(.031, .5), (.047, .4), (.073, .3), (.109, .22), (.151, .15), (.211, .1)]:
        n = int(dt*SR); y[n:] += x[:-n]*g*mix*2
    return y
def norm(x, peak=.9): m = np.abs(x).max() or 1; return x/m*peak

# ---------- 音色 ----------
def ding(f=1320, d=.9, bright=1.0):
    x = t(d); y = (np.sin(2*np.pi*f*x) + .45*np.sin(2*np.pi*2*f*x)*bright + .2*np.sin(2*np.pi*3.01*f*x)*bright)*env(d, .002, .28)
    return verb(y, .3)
def sparkle(d=.7, n=9, lo=2400, hi=5200):
    y = np.zeros(int(d*SR))
    for i in range(n):
        f = rng.uniform(lo, hi); s = int(rng.uniform(0, d-.15)*SR); b = np.sin(2*np.pi*f*t(.12))*env(.12, .001, .03)
        y[s:s+len(b)] += b*rng.uniform(.3, .7)
    return verb(y, .4)
def pop(f0=700, f1=280, d=.09):
    x = t(d); ph = 2*np.pi*np.cumsum(np.linspace(f0, f1, len(x)))/SR; return np.sin(ph)*env(d, .001, .03)
def whoosh(d=.6, lo=300, hi=3000, rise=.5):
    n = rng.standard_normal(int(d*SR)); x = t(d); e = np.sin(np.pi*np.clip(x/d, 0, 1))**2
    a = bp(n, lo, hi); b = bp(n, hi*.6, min(hi*2, 20000)); m = np.clip(x/(d*rise), 0, 1); return (a*(1-m) + b*m)*e
def thud(d=.35, f=62):
    x = t(d); return np.sin(2*np.pi*(f + 30*np.exp(-x*25))*x)*env(d, .002, .09) + lp(rng.standard_normal(len(x)), 220)*env(d, .001, .05)*.8
def tick(): x = t(.05); return (np.sin(2*np.pi*3200*x) + .5*np.sin(2*np.pi*5100*x))*env(.05, .0005, .008)
def scribble(d=.8, rate=7):
    n = rng.standard_normal(int(d*SR)); x = t(d); am = np.abs(np.sin(2*np.pi*rate*x + 2*np.sin(2*np.pi*3*x))); return bp(n, 1800, 5000)*am*.7*np.minimum(1, (d-x)/.05)
def dirt(d=1.6):  # 木棍在土里划
    n = rng.standard_normal(int(d*SR)); x = t(d); am = np.abs(np.sin(2*np.pi*2.2*x + 1.5*np.sin(2*np.pi*.9*x)))**1.5
    return (bp(n, 500, 2200)*.8 + bp(n, 2500, 5000)*.3)*am*np.minimum(1, (d-x)/.1)
def timestop(d=.7):
    x = t(d); ph = 2*np.pi*np.cumsum(np.geomspace(900, 90, len(x)))/SR; return verb(np.sin(ph)*np.exp(-x*2.5) + whoosh(d, 200, 1200)*.5, .5)
def zap(d=1.4):
    x = t(d); ph = 2*np.pi*np.cumsum(np.geomspace(300, 2400, len(x)))/SR
    tone = np.sin(ph)*np.sin(np.pi*np.clip(x/d, 0, 1))*.5
    sh = sum(np.sin(2*np.pi*f*x + rng.uniform(0, 6)) for f in [1760, 2217, 2637, 3520])*.15*np.exp(-((x-.5)/.35)**2)
    return verb(tone + sh + whoosh(d, 600, 6000)*.6, .5)
def drain(d=.9):  # 好感被花掉：一串向下滑落的亮音 + 吸气似的风声
    x = t(d); y = np.zeros(len(x))
    for i in range(10):
        s = int(i*d/12*SR); f = 3200*(.86**i); b = np.sin(2*np.pi*f*t(.14))*env(.14, .001, .04)
        y[s:s+len(b)] += b*(1 - i/14)
    ph = 2*np.pi*np.cumsum(np.geomspace(1400, 180, len(x)))/SR
    return verb(y*.6 + np.sin(ph)*np.exp(-x*3)*.35 + whoosh(d, 300, 2500, .2)*.4, .45)
def glowhum(d, f=440):  # 头顶条发光时的嗡鸣，跟着画面一闪一闪
    x = t(d); am = .55 + .45*np.sin(2*np.pi*(6/(2*np.pi))*x*2*np.pi/1)  # 画面 sin(T*6)
    am = .55 + .45*np.sin(6*x)
    y = (np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*f*1.5*x) + .25*np.sin(2*np.pi*f*2.01*x))*am
    return fade(y, .25, .35)
def fuhum(d, f=330):
    x = t(d); y = (np.sin(2*np.pi*f*x) + .4*np.sin(2*np.pi*f*2.003*x) + .2*np.sin(2*np.pi*f*3.01*x))*(.75 + .25*np.sin(5*x))
    return fade(lp(y, 2500), .4, .4)
def dimdown(d=1.6):
    x = t(d); ph = 2*np.pi*np.cumsum(np.geomspace(660, 220, len(x)))/SR
    return verb((np.sin(ph) + .3*np.sin(2*ph))*np.exp(-x*1.6), .5)
def step(f=900): x = t(.18); return lp(rng.standard_normal(len(x)), f)*env(.18, .002, .04)*.8 + bp(rng.standard_normal(len(x)), 2000, 6000)*env(.18, .001, .02)*.3
def stonestep(): x = t(.16); return bp(rng.standard_normal(len(x)), 300, 2500)*env(.16, .001, .03) + np.sin(2*np.pi*140*x)*env(.16, .001, .03)*.4
def steps(buf, a, b, every=.36, gain=.5, kind=step, g1=None):
    k = 0; s = a
    while s < b:
        g = gain if g1 is None else gain + (g1-gain)*(s-a)/max(.01, b-a)
        put0(buf, kind() if kind is not step else step(rng.uniform(700, 1100)), s, g*rng.uniform(.8, 1.1)); s += every*rng.uniform(.92, 1.08); k += 1
def heartbeat():
    a = thud(.3, 55); y = np.zeros(int(.7*SR)); y[:len(a)] += a; y[int(.22*SR):int(.22*SR)+len(a)] += a*.7; return y
def drone(d, f=55):
    x = t(d); return (np.sin(2*np.pi*f*x) + .6*np.sin(2*np.pi*f*1.498*x) + .25*np.sin(2*np.pi*f*2*x*(1+.002*np.sin(x))))*np.minimum(1, x/1.2)*np.minimum(1, (d-x)/.8)
def rustle(d=.4):
    n = rng.standard_normal(int(d*SR)); x = t(d); return bp(n, 900, 5000)*np.sin(np.pi*np.clip(x/d, 0, 1))**1.5*(.6 + .4*np.abs(np.sin(2*np.pi*9*x)))
def swish(d=.35): return whoosh(d, 1500, 7000, .3)*.9 + rustle(d)*.4
def clack(): x = t(.25); return verb(np.sin(2*np.pi*(420 + 300*np.exp(-x*60))*x)*env(.25, .0005, .03) + bp(rng.standard_normal(len(x)), 1200, 4000)*env(.25, .0003, .012), .25)
def plank(): x = t(.4); return verb(np.sin(2*np.pi*(180 + 80*np.exp(-x*40))*x)*env(.4, .001, .07) + bp(rng.standard_normal(len(x)), 600, 2500)*env(.4, .0005, .02)*.8, .3)
def chime_ok():  # 打勾
    a = ding(1047, .5, .5); b = ding(1568, .9, .6); y = np.zeros(len(b) + int(.1*SR)); y[:len(a)] += a; y[int(.1*SR):] += b; return y
def low_sting(): x = t(1.4); return verb(np.sin(2*np.pi*73*x)*env(1.4, .01, .5) + np.sin(2*np.pi*110*x)*env(1.4, .01, .35)*.5 + lp(rng.standard_normal(len(x)), 300)*env(1.4, .001, .1)*.6, .5)
def breath(d=.9):
    n = rng.standard_normal(int(d*SR)); x = t(d); return bp(n, 400, 2400)*np.sin(np.pi*np.clip(x/d, 0, 1))**2*.5
def memory_in(d=1.0):  # 进回忆：倒卷的亮片
    s = sparkle(d, 12, 1800, 4200)[::-1]; return s + whoosh(d, 400, 3000, .8)*.5

# ---------- 环境声 ----------
def crickets(d):
    x = t(d); y = np.zeros(len(x))
    for f, rate, ph in [(4300, 3.1, 0), (4700, 2.6, 1.3), (5200, 3.7, 2.2)]:
        gate = (np.sin(2*np.pi*rate*x + ph) > .55).astype(float); chirp = (np.sin(2*np.pi*42*x) > 0).astype(float)
        y += np.sin(2*np.pi*f*x)*gate*chirp*.3
    wind = lp(rng.standard_normal(len(x)), 500)*(.5 + .5*np.sin(2*np.pi*.07*x))
    return fade(lp(y, 7000) + wind*.6, .6, .6)
def murmur(d, lo=250, hi=1400):
    n = rng.standard_normal(int(d*SR)); y = bp(n, lo, hi); x = t(d); am = .6 + .4*np.sin(2*np.pi*.4*x)*np.sin(2*np.pi*.13*x + 1)
    return fade(y*am, .5, .5)
def birds(d, density=1.2, lo=2600, hi=4600):
    y = np.zeros(int(d*SR)); s = rng.uniform(0, .8)
    while s < d - .5:
        n = rng.integers(2, 5); f0 = rng.uniform(lo, hi)
        for j in range(n):
            dd = rng.uniform(.05, .11); x = t(dd); f = f0*(1 + .25*np.sin(np.pi*x/dd))*rng.uniform(.95, 1.05)
            ph = 2*np.pi*np.cumsum(f)/SR; b = np.sin(ph)*np.sin(np.pi*x/dd)
            i0 = int((s + j*rng.uniform(.09, .15))*SR); y[i0:i0+len(b)] += b[:max(0, len(y)-i0)]*rng.uniform(.3, .7)
        s += rng.exponential(1/density) + .3
    return fade(verb(y, .5), .4, .4)
def wind(d, lo=120, hi=900):
    x = t(d); n = rng.standard_normal(len(x)); return fade(bp(n, lo, hi)*(.45 + .35*np.sin(2*np.pi*.11*x) + .2*np.sin(2*np.pi*.29*x + 1)), .8, .8)
def roomtone(d): return fade(lp(rng.standard_normal(int(d*SR)), 260)*.6, .4, .4)

# ---------- 第3集加的音色：门吱呀、嚼饭、火盆、挖土、指尖火、封印破开、扫地、换天卡片 ----------
# 不同长度的声音相加一律用 mix() 补齐，直接用 + 会报 broadcast 错
def mix(*xs):
    y = np.zeros(max(len(x) for x in xs))
    for x in xs: y[:len(x)] += x
    return y
def creak(d=.7, f0=180, f1=320):
    x = t(d); ph = 2*np.pi*np.cumsum(f0 + (f1-f0)*np.clip(x/d, 0, 1) + 25*np.sin(2*np.pi*13*x))/SR
    saw = 2*((ph/(2*np.pi)) % 1) - 1; am = np.abs(np.sin(2*np.pi*9*x))**.5*np.sin(np.pi*np.clip(x/d, 0, 1))
    return verb(bp(saw*am, 300, 2400)*.8, .3)
def munch(d=1.2, rate=7):
    y = np.zeros(int(d*SR)); s = 0
    while s < d - .1:
        n = rng.standard_normal(int(.07*SR)); b = bp(n, 600, 3200)*env(.07, .002, .02)
        i0 = int(s*SR); y[i0:i0+len(b)] += b*rng.uniform(.5, 1); s += 1/rate*rng.uniform(.8, 1.2)
    return y
def crackle(d, dens=18):
    y = np.zeros(int(d*SR))
    for _ in range(int(d*dens)):
        i0 = rng.integers(0, max(1, len(y)-400)); n = rng.standard_normal(300)*np.exp(-np.arange(300)/40)
        y[i0:i0+300] += hp(n, 1500)*rng.uniform(.2, 1)
    return fade(y + lp(rng.standard_normal(len(y)), 400)*.25, .3, .3)
def buzz(d=.45):
    x = t(d); sq = np.sign(np.sin(2*np.pi*140*x)) + .5*np.sign(np.sin(2*np.pi*147*x)); return lp(sq, 1800)*env(d, .005, .25)*.5
def gulp(): x = t(.22); ph = 2*np.pi*np.cumsum(np.geomspace(500, 160, len(x)))/SR; return np.sin(ph)*env(.22, .004, .07)
def dig(d=1.0, rate=3):
    y = np.zeros(int(d*SR)); s = .05
    while s < d - .2:
        b = mix(dirt(.22)*.8, thud(.2, 90)*.3); i0 = int(s*SR); y[i0:i0+len(b)] += b[:len(y)-i0]; s += 1/rate
    return y
def fireburst(d=1.2):
    x = t(d); n = rng.standard_normal(len(x)); body = lp(n, 900)*np.exp(-x*2.2)*np.minimum(1, x/.03)
    return verb(mix(body*.9, crackle(d, 30)*.4, whoosh(d, 200, 1500, .2)*.5), .35)
def bubbles(d):
    y = np.zeros(int(d*SR)); s = 0
    while s < d - .1:
        f = rng.uniform(180, 420); b = np.sin(2*np.pi*np.cumsum(np.linspace(f, f*1.8, int(.06*SR)))/SR)*env(.06, .003, .02)
        i0 = int(s*SR); y[i0:i0+len(b)] += b*rng.uniform(.3, .8); s += rng.exponential(.12)
    return fade(lp(y, 1200) + lp(rng.standard_normal(len(y)), 300)*.3, .3, .3)
def plop(): return mix(pop(260, 120, .12)*1.2, lp(rng.standard_normal(int(.12*SR)), 700)*env(.12, .002, .03)*.6)
def clink(f=2600): return ding(f, .35, .6)*.7
def seal_break(): return verb(mix(sparkle(.8, 14, 2000, 5000), thud(.35, 80)*.6, whoosh(.5, 800, 6000, .2)*.5), .4)
def broom(d, rate=2.2):
    x = t(d); n = rng.standard_normal(len(x)); am = np.abs(np.sin(np.pi*rate*x))**2; return fade(bp(n, 1800, 7000)*am*.6, .1, .2)
def beads(): y = np.zeros(int(.3*SR)); [y.__setitem__(slice(int(i*.05*SR), int(i*.05*SR)+int(.04*SR)), tick()[:int(.04*SR)]*.5) for i in range(4)]; return lp(y, 4000)
def day_card():
    y = np.zeros(int(1.2*SR)); w = whoosh(.6, 400, 4000)*.5; y[:len(w)] += w; d = ding(1568, .9, .6); y[int(.25*SR):int(.25*SR)+len(d)] += d[:len(y)-int(.25*SR)]; return y


def slide(d=.5): # 刀一寸寸往外走
    x=t(d); n=rng.standard_normal(len(x)); return bp(n,2600,8200)*np.sin(np.pi*np.clip(x/d,0,1))**.6*(.5+.5*np.abs(np.sin(2*np.pi*21*x)))*.35+np.sin(2*np.pi*3100*x)*.05*np.sin(np.pi*np.clip(x/d,0,1))
def shing(): # 出鞘
    x=t(1.3); n=rng.standard_normal(len(x)); return verb(bp(n,3000,9500)*env(1.3,.02,.10)*.8+sum(np.sin(2*np.pi*f*x)*a for f,a in ((2730,.35),(4110,.25),(5870,.16),(7600,.1)))*env(1.3,.03,.35),.4)
def grip(d=.5): return creak(d,90,130)*.6
def slap(): return mix(thud(.3,110),bp(rng.standard_normal(int(.08*SR)),500,4000)*env(.08,.001,.02))
N=int(TOTAL*SR)+SR; sfx=np.zeros(N); amb=np.zeros(N)
def put0(buf,s,at,g=1.): a=max(0,int(at*SR)); e=min(N,a+len(s)); e>a and buf.__setitem__(slice(a,e),buf[a:e]+s[:e-a]*g)
def put(s,at,g=1.,buf=None):
    buf=sfx if buf is None else buf; a=max(0,int(at*SR)); e=min(N,a+len(s))
    if e>a: buf[a:e]+=s[:e-a]*g
def st(a,b,ev=.36,g=.4,kind=stonestep,g1=None): steps(sfx,a,b,ev,g,kind=kind,g1=g1)

def knock(p=1.): # 竹刀敲在木剑上
    d=.32; x=t(d); return verb((np.sin(2*np.pi*(980*p+500*np.exp(-x*70))*x)+.5*np.sin(2*np.pi*1730*p*x))*env(d,.0005,.035)+bp(rng.standard_normal(len(x)),1500,6500)*env(d,.0003,.010)*.9,.22)
def hum(d,f=520): # 木剑悬着的轻鸣
    x=t(d); return fade((np.sin(2*np.pi*f*x+1.5*np.sin(2*np.pi*5*x))+.4*np.sin(2*np.pi*f*1.5*x))*(.7+.3*np.sin(2*np.pi*3.1*x)),.15,.25)
def chopw(): return swish(.24)
def snapb(): return mix(bp(rng.standard_normal(int(.14*SR)),700,5200)*env(.14,.0005,.022)*1.1,thud(.16,150)*.4) # 饼裂开
def up(): y=mix(ding(1047,.5,.4)*.6,np.concatenate([np.zeros(int(.09*SR)),ding(1568,.9,.5)])); return y # 牌子亮一下
import film
for q in film.POPS: put(up(),q,.22)
def walkto(b0,f0,b1,f1,ev=.3,g=.3,k=step,g1=None): st(T(b0,f0),T(b1,f1),ev,g,k,g1)
# 一 韩立
put(rustle(.4),T(0,.05),.3); [put(heartbeat(),T(0,.12)+i*.7,.14) for i in range(2)]; put(clink(1700),T(0,.45),.22); put(low_sting(),T(0,.82),.2)
put(memory_in(.7),T(1)-.4,.2); put(clink(1900),T(1,.28),.3); put(clack(),T(1,.30)+.5,.28); put(rustle(.3),T(2,.08),.2); put(clink(1700),T(2,.10)+.5,.3); put(pop(300,180,.1),T(2,.62),.3)
put(birds(1.2,2),T(3),.12); put(clack(),T(3,.16)+.45,.32); put(pop(520,760,.1),T(3,.55),.18); put(clack(),T(3,.60)+.45,.36); put(clink(2300),T(4,.3),.2)
walkto(5,0,5,.45,.32,.35); put(pop(320,160,.12),T(5,.62),.25)
put(fuhum(T(6,.55)-T(6),392),T(6),.14); put(sparkle(1.1,12),T(6,.45),.3); put(rustle(.3),T(7,.05),.3); put(memory_in(.7),T(7,.05)-.3,.2); walkto(7,.5,8,.35,.28,.28); put(low_sting(),T(8,.1),.3); put(grip(.4),T(8,.45),.3)
# 二 传功阁
walkto(9,0,9,.95,.30,.4,stonestep); put(swish(.3),T(10,.1),.25); put(whoosh(1.,200,1500,.6),T(11,.3),.16); [put(stonestep(),T(12,f),.75) for f in (.36,.66,.98)]
put(memory_in(.7),T(13)-.3,.2); put(swish(.25),T(13,.04)+.65,.4); put(thud(.4,70),T(13,.04)+1.0,.4); put(rustle(.3),T(14,.25),.35)
put(swish(.25),T(15,.4),.25); put(clack(),T(15,.76),.35); put(dirt(1.4),T(16,.1),.16)
walkto(17,0,17,.6,.22,.22,stonestep,.06); put(creak(.6,200,420),T(17,.3),.18); put(hum(T(20,1)-T(17,.62),430),T(17,.62),.10); put(sparkle(.6,6),T(17,.64),.25); put(rustle(.5),T(18,.12),.5); put(thud(.3,75),T(18,.35),.35)
[put(tick(),T(19)+.02+i*.11,.10) for i in range(16)]; put(pop(420,620,.1),T(19,.3),.22); put(rustle(.3),T(20,.05),.35)
put(hum(T(25,.5)-T(21),430),T(21),.06); put(ding(880,.9,.3),T(22,.04),.2); put(pop(),T(24,.2),.25); put(creak(.6,160,260),T(25,.35),.35); put(clack(),T(25,.58),.6); put(thud(.2,120),T(25,.58),.2)
put(whoosh(.5,500,4000,.4),T(26,.26),.35); put(sparkle(.9,10),T(26,.4),.32); put(hum(T(26,1)-T(26,.4),560),T(26,.4),.10)
[put(tick(),T(27)+i*(T(28)-T(27))/14,.35) for i in range(14)]; [put(whoosh(.35,700,5000),T(27)+i*.42,.2) for i in range(4)]
# 三 槐树
put(day_card(),T(28)-.05,.3); put(hum(T(28,1)-T(28),600),T(28),.11); [put(whoosh(.7,500,4200),T(28,f),.26) for f in (.1,.45,.75)]; put(ding(1320,.8),T(28,.88),.12)
walkto(29,.1,31,.5,.27,.34); put(munch(T(31,.1)-T(29,.5),5),T(29,.5),.26); [put(swish(.22),T(30,f),.22) for f in (.1,.4,.7)]; put(gulp(),T(31,.12),.45); put(rustle(.25),T(31,.62),.3)
walkto(32,0,32,.25,.28,.3); put(creak(.5,200,330),T(32,.38),.3); put(creak(.3,260,360),T(33,.05),.25); put(dirt(.6),T(33,.5),.25); put(pop(520,760,.1),T(34,.1),.2); walkto(34,.42,34,1,.26,.3)
n=9; a0=T(35,.35); d=(T(36,.80)-a0)/n
for i in range(n): put(chopw(),a0+(i+.42)*d,.3); put(knock(.94+.02*(i%4)),a0+(i+.6)*d,.5)
put(chopw(),T(36,.80)+.35,.22); 
def tenth(u0): # 剑慢了，刀拐过去
    return T(37,.02)+u0*1.75
put(swish(.45),tenth(.46),.22); put(swish(.2),tenth(.70),.3); put(knock(.9),tenth(.78),.6); put(pop(300,170,.12),tenth(.86),.2)
walkto(38,.12,38,.42,.25,.3); put(creak(.4,220,320),T(38,.5),.25); walkto(38,.72,39,.35,.25,.3); put(hum(T(40)-T(39),520),T(39),.08)
put(rustle(.25),T(40,.15),.25); put(chopw(),T(40,.15)+.48,.42); put(knock(1.),T(40,.15)+.66,.85); [put(slap(),T(41,.35)+i*.16,.16*(1-.25*i)) for i in range(3)]; put(pop(320,150,.16),T(42,.1),.28)
put(pop(520,700,.09),T(43,.6),.2); put(chopw(),T(44,.15)+.46,.4); put(knock(1.),T(44,.15)+.64,.8); put(pop(320,150,.16),T(44,.7),.28)
put(memory_in(.7),T(45)-.3,.2); put(shing(),T(45,.04)+1.0,.35); put(glowhum(T(49)-T(46),440),T(46),.07); put(ding(880,.9,.3),T(46,.05),.22); put(heartbeat(),T(47,.1),.4); put(heartbeat(),T(47,.1)+.8,.3)
put(drain(1.2),T(49,.12),.65); put(ding(392,1.2,.2),T(49,.15)+.8,.22)
hb=T(50,.30); put(whoosh(.35,900,6500,.3),hb-.24,.7); put(knock(.85),hb,1.); put(thud(.5,60),hb,.6); put(snapb(),hb+.03,.8); put(whoosh(.8,500,4000,.2),hb+.05,.45); put(plop(),hb+.5,.4); put(plop(),hb+.6,.35); put(mix(clack(),clink(1200)*.5),hb+1.15,.6); put(clack(),hb+1.32,.3)
walkto(52,0,52,.35,.22,.25); put(mix(clink(1300)*.4,clack()*.6),T(52,.15),.3); put(rustle(.3),T(52,.42),.35)
put(clack(),T(53,.34),.3); walkto(53,.55,53,.8,.24,.26); put(rustle(.35),T(53,.45),.25); put(rustle(.3),T(54,.1),.2); put(whoosh(1.2,200,1400,.7),T(54,.70),.2); put(hum(T(56)-T(55),520),T(55),.07); put(dirt(.6),T(55,.35),.22); put(chopw(),T(56,.1)+.05,.5); put(whoosh(.3,900,6000),T(56,.1)+.1,.3); put(sparkle(.6,7),T(56,.5),.22)
put(ding(392,1.2,.2),T(57,.2),.16); put(rustle(.4),T(57,.2),.22); put(broom(.8),T(58,.1),.2); put(chime_ok(),T(59,.45),.16)
put(fuhum(T(61,.5)-T(60),330),T(60),.12); walkto(60,.85,61,.85,.26,.3)
d=(T(62,1)-T(62))/7
for i in range(7): b=T(62)+i*d; put(knock(1.),b+.14*d,.28); put(chopw(),b+.5*d,.24); put(snapb(),b+.78*d,.7)
put(dirt(T(63,.95)-T(63,.28)),T(63,.28),.4); put(memory_in(.6),T(64)-.2,.16); [put(whoosh(.45,500,4000),T(64,f),.2) for f in (.2,.6)]; put(dirt(.8),T(65,.38),.4); put(ding(1568,1.,.5),T(65,.72),.3); put(heartbeat(),T(65,.05),.25)
# 四 最后一张
put(creak(.4,200,300),T(66,.05),.2); walkto(66,.35,66,.95,.28,.26); put(drone(T(69)-T(66,.3),55)*.16,T(66,.3)); put(chopw(),T(67,.35),.45); put(knock(1.),T(67,.35)+.16,.6); put(heartbeat(),T(68),.45); put(timestop(.6),T(68,.75),.35)
put(heartbeat(),T(69,.1),.4); put(swish(.35),T(69,.35),.4); put(low_sting(),T(69,.5),.35); walkto(70,0,70,1,.34,.35); put(fuhum(T(70,1)-T(70,.3),392),T(70,.3),.2)
put(heartbeat(),T(71,.05),.5); put(heartbeat(),T(71,.05)+.8,.45); put(whoosh(1.3,200,1600,.7),T(71,.3),.25); put(whoosh(1.2,500,5200,.8),T(72,.2),.42); put(hum(T(74,.15)-T(71),620),T(71),.10); put(whoosh(.4,900,6000),T(73,.05),.35); put(pop(560,420,.07),T(74,.15),.55); put(tick(),T(74,.15),.5); put(ding(1047,1.6,.4),T(74,.18),.22); put(creak(.4,160,120),T(73,.6),.2)
put(whoosh(.5,400,3000),T(75,.1),.2); put(sparkle(.6,5),T(75,.3),.14); put(rustle(.25),T(76,.2),.35); [put(swish(.22),T(77,.35)+i*.22,.32) for i in range(4)]; walkto(77,.35,77,.95,.24,.28); walkto(78,.08,78,.40,.24,.26); put(snapb(),T(78,.50),.7); put(rustle(.3),T(78,.66),.25)
# 五 山道、薄册
walkto(79,0,79,.85,.34,.32); put(munch(1.6,5),T(79,.2),.2); put(memory_in(.7),T(80)-.3,.18); put(swish(.3),T(81,.1),.3); put(clink(1900),T(81,.42),.35); [put(clink(2300+200*i),T(81,.52)+i*.12,.3) for i in range(2)]; put(ding(880,.9,.3),T(81,.04),.12)
put(rustle(.5),T(82,.45),.4); put(scribble(.5,4),T(83,.22),.6); put(heartbeat(),T(83,.6),.2); put(scribble(T(85,.92)-T(84,.55),5),T(84,.55),.42); put(scribble(T(86,.82)-T(86),5),T(86),.5); put(clack(),T(86,.95),.25); put(crackle(1.2,10),T(87)-.1,.35); put(ding(523,1.4,.2),T(87,.0),.14)
def am(a,b,f,g=1.): d=b-a; d>.2 and put(fade(f(d),.25,.25),a,g,amb)
morn=lambda d:wind(d)*.6+birds(d,1.1)*.55; hall=lambda d:roomtone(d)*1.1+murmur(d,200,700)*.06; room=lambda d:roomtone(d)+birds(d,.5)*.12; night=lambda d:roomtone(d)+crackle(d,6)*.12+crickets(d)*.3; wood=lambda d:crickets(d)+wind(d)*.6; eve=lambda d:wind(d)*.8+birds(d,.3,1800,3000)*.22+crickets(d)*.10
for a,b,f in ((0,1,room),(1,3,night),(3,9,room),(9,28,hall),(28,60,morn),(60,66,morn),(66,69,eve),(69,71,wood),(71,79,eve),(79,82,eve),(82,88,night)): am(T(a)-.1,(T(b) if b<88 else TOTAL)+.1,f)
def save(n,x,p): x=norm(x[:int(TOTAL*SR)],p); x=np.stack([x,x],1); w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
save('sfx.wav',np.tanh(sfx*1.1),.9); save('amb.wav',amb,.9); print('ok',TOTAL)
