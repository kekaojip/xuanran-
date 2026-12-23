"""第7集《买万小山的命》音效和环境声，全部按句号定位 T(第几句, 句内比例)，配音回来后只要改 beats.json 的结束秒重跑"""
import os
import json, re, sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
rng = np.random.default_rng(11)
E_=[b['end'] for b in json.load(open(os.environ.get('BEATS','beats.json')))['shots']]; TOTAL=E_[-1]
_MP=[tuple(zip(*b.get('map',[[0,0],[1,1]]))) for b in json.load(open('beats.json'))['shots']]
def T(b,f=0.): a=E_[b-1] if b else 0.; f=float(np.interp(f,*_MP[b])) if 0<f<1 else f; return a+(E_[b]-a)*f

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
def walkto(b0,f0,b1,f1,ev=.3,g=.3,k=step,g1=None): st(T(b0,f0),T(b1,f1),ev,g,k,g1)

def boom(): y=thud(.7,48)*1.1; n=int(.35*SR); q=t(.35); y[:n]+=bp(rng.standard_normal(n),180,2600)*np.exp(-q*16)*1.1; return verb(y,.3)
def paper(d=.3): return rustle(d)
def coins(b,f,n,dt=.09,g=.3): [put(clink(1500+90*i),T(b,f)+i*dt,g) for i in range(n)]
# 能用真录的换成真录的，音量跟原来合成的对齐
import realsfx
def _r(n,old,k=1.,rate=1.):
    p=float(np.abs(old).max())*k
    def f(*a,**q): y=realsfx.snd(n); y=np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y); return y*p
    return f
_th=thud; _d=_r('软东西落地',_th(.3,80)); _sh=shing; _kn=_r('拔刀',_sh(),.7)
step=_r('脚步_泥地',step(),1.1); _ss=stonestep; stonestep=_r('脚步_石板',_ss(),1.2); rustle=_r('衣服摩擦',rustle(),1.2); paper=_r('纸',paper(),1.2); plank=_r('木板震',plank()); knock=_r('木头_中',knock()); slap=_r('拳打中_轻',slap())
def thud(d=.35,f=62): return _th(d,f) if f<70 else _d()
def shing(): return mix(_sh()*.75,_kn())
def swish(d=.35): return mix(whoosh(d,1500,7000,.3)*.9,rustle()*.4)
def st(a,b,ev=.36,g=.4,kind=None,g1=None): steps(sfx,a,b,ev,g,kind=kind or stonestep,g1=g1)
def walkto(b0,f0,b1,f1,ev=.3,g=.3,k=None,g1=None): st(T(b0,f0),T(b1,f1),ev,g,k or step,g1)
R_=lambda n,at,g=1.,rate=1.: put((lambda y:np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y))(realsfx.snd(n)),at,g)
R=realsfx.snd if 'realsfx' in globals() else __import__('realsfx').snd
def P(n,at,g=.6,rate=1.):
    x=np.asarray(R(n),float); x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x); put(x,at,g)
def SS(n,a,b,ev=.34,g=.3): [P(n,q,g) for q in np.arange(a,b,ev)]
AW=T(0,.32)
SS('脚步_石板',.05,.62,.13,.5); P('挥动',.62,.7,.7); put(whoosh(1.1,250,1800),.95,.6); P('身体倒地',AW+.34,1.); P('石头砸',AW+.36,.7,.8); P('布料',T(0,.60),.5); P('衣服摩擦',T(0,.72),.5)
put(low_sting(),T(1,.02),.45); put(fuhum(2.6,220),T(1,.04),.22); put(whoosh(.6,300,2200),T(1,.50),.3); P('石头砸',T(1,.76),.6,.9); P('石头砸',T(1,.86),.4,1.1)
put(ding(1320),T(2,.36),.35); put(sparkle(.6),T(2,.36),.3); SS('脚步_石板',T(2,.44),T(2,.60),.16,.4); put(ding(1047),T(2,.62),.35); put(sparkle(.6),T(2,.62),.3); SS('脚步_石板',T(2,.70),T(2,.99),.15,.4)
h=T(3,.40); put(fuhum(T(3,1)-T(3),180),T(3),.16); SS('脚步_泥地',T(3),h,.34,.4); put(zap(.9),h,.5); P('拳打中_重',h,.8,.8); P('身体倒地',h+.55,.9)
put(fuhum(1.4,220),T(4),.22); put(sparkle(1.,12)[::-1],T(4,.26),.35); P('布料',T(4,.48),.8,.8); put(whoosh(.5,300,2500),T(4,.47),.5); put(pop(500,300,.12),T(4,.50),.4); SS('脚步_石板',T(4,.66),T(4,1),.32,.35)
SS('脚步_泥地',T(5),T(5,.30),.36,.32); SS('脚步_泥地',T(5,.44),T(5,.60),.36,.32); SS('脚步_泥地',T(5,.8),T(6,.9),.36,.28); [P('刀划',T(5,f),.12,1.2) for f in (.2,.5,.8)]
P('布料',T(7,.06),.35); P('布料',T(7,.64),.4); put(low_sting(),T(8,.02),.6); put(drone(T(8,1)-T(8)),T(8),.30); put(fuhum(T(8,1)-T(8),165),T(8),.22)
put(pop(400,250,.12),T(9,.62),.2); SS('脚步_泥地',T(10,.05),T(10,.85),.36,.35); put(fuhum(3.2,165),T(10,.15),.12)
put(fuhum(T(11,.62)-T(11),180),T(11),.2); r0=T(11,.30); put(whoosh(.7,250,2400),r0-.2,.6); [P('身体倒地',r0+q,g_) for q,g_ in ((.28,.6),(.72,1.))]; P('石头砸',r0+.74,.5); b_=T(11,.62); put(seal_break(),b_-.05,.6); P('碎裂',b_,.7,.8); put(low_sting(),T(11,.72),.35); [P('布料',T(12,f),.6) for f in (.28,.38,.48)]; put(whoosh(.5,300,3000),T(12,.76),.6); put(pop(600,250,.12),T(12,.77),.4)
put(memory_in(.9),T(13)-.2,.3); put(wind(T(13,1)-T(13)+.4),T(13),.35)
P('开门',T(14,.0),.35); SS('脚步_木地板',T(14,.05),T(14,.78),.36,.4); P('纸',T(14,.5),.2); put(pop(500,760,.12),T(15,.45),.3); put(heartbeat(),T(15,.6),.4); P('布料',T(16,.08),.3)
put(fuhum(1.8,520),T(17,.05),.16); put(heartbeat(),T(17,.36),.6); put(low_sting(),T(17,.46),.75); put(drone(T(17,1)-T(17,.45)),T(17,.45),.32); [put(heartbeat(),T(17,f),.7) for f in (.62,.80)]; put(memory_in(.7),T(18,.24),.3); put(low_sting(),T(18,.72),.25)
put(sparkle(1.,14),T(19,.42),.4); [put(shing(),T(19,.42)+i*.33,.16) for i in range(3)]; put(fuhum(T(20,1)-T(19,.45),300),T(19,.45),.13); P('纸',T(20,.04),.5)
SS('脚步_石板',T(21),T(21,.95),.17,.42)
for i in range(5):
    t0=T(21,.22)+i*.52
    if t0+.42<T(22,.17): P('挥动',t0,.5,1.1); put(whoosh(.4,900,5000),t0,.35); P('石头砸',t0+.42,.45,1.1)
h=T(22,.17); put(whoosh(.35,250,1500),h-.32,.6); put(boom(),h,.8); P('石头砸',h,.9,.7); P('拳打中_重',h,.7,.6); P('布料',h+.2,.4)
SS('脚步_石板',T(23,.02),T(23,.25),.3,.3); put(clink(1760),T(24,.24),.4); P('衣服摩擦',T(24,.42),.35); SS('脚步_石板',T(25,.42),T(25,1),.34,.32)
put(fuhum(T(26,1)-T(26),180),T(26),.24); P('纸',T(26,.04),.5); put(fireburst(.9),T(26,.23),.3); put(whoosh(1.,600,5000),T(26,.24),.5); SS('脚步_石板',T(26,.5),T(26,.92),.3,.3); [put(zap(.6),T(26,.93+.02*i),.28) for i in range(3)]
put(day_card(),T(27)-.1,.10)
for q in (T(28,.24),T(28,.50),T(28,.93)): put(breath(.6),q-.35,.8); put(dimdown(1.4),q-.02,.38); put(thud(.5,50),q,.6); put(heartbeat(),q+.35,.35)
put(memory_in(.9),T(29)-.2,.3); P('开门',T(29,.03),.6); P('木头吱呀',T(29,.06),.4); SS('脚步_木地板',T(29,.10),T(29,.72),.38,.4); [put(breath(1.),T(29,f),.4) for f in (.3,.62)]; put(pop(500,760,.12),T(30,.16),.35); put(ding(880,.7),T(30,.42),.12); put(low_sting(),T(31,.0),.22); P('布料',T(31,.25),.3)
[P('布料',T(32,.86)+i*.55,.35,.9) for i in range(8)]; P('瓷碗',T(33,.55),.25); put(low_sting(),T(33,.70),.18)
[P('木头_重',T(34,f),.7) for f in (.06,.30)]; P('木板震',T(34,.06),.5); SS('脚步_木地板',T(34,.25),T(34,.64),.3,.35); P('钱币灵石',T(34,.80),.9); SS('脚步_木地板',T(34,.92),T(35,.2),.28,.3); P('布料',T(35,.12),.5)
SS('脚步_石板',T(36,.02),T(36,.88),.36,.4); P('纸',T(37,.10),.6); put(fuhum(T(38,.24)-T(37,.12),330),T(37,.12),.10); z=T(38,.24); put(zap(1.2),z,.7); [put(buzz(.45),q,.30) for q in np.arange(z,T(39,.48),.55)]
B=T(39,.50); put(drone(B-T(39)),T(39),.4); [put(heartbeat(),T(39,f),g_) for f,g_ in ((.10,.6),(.24,.75),(.36,.9),(.44,1.))]; put(boom(),B,1.1); P('拳打中_重',B,.9,.6); P('布料',B,.9,.6); put(low_sting(),B+.05,.8); put(whoosh(1.1,150,900),B+.1,.7); put(drone(T(41,.3)-B),B,.42)
[(put(whoosh(.35,200,1500),T(40,f)-.1,.5),put(low_sting(),T(40,f),.45)) for f in (.42,.94)]
f=T(41,.30); put(fireburst(1.2),T(41,.08),.5); put(boom(),f,.8); P('火',f,.9); put(fireburst(1.4),f,.7); put(crackle(2.4,30),f,.5); put(dimdown(1.4),T(41,.82),.3)
put(wind(T(44,1)-T(42)),T(42),.22); put(memory_in(.7),T(42,.26),.25); put(memory_in(.7),T(43,.04),.22); put(low_sting(),T(43,.35),.3); put(memory_in(.7),T(44,.01),.25); put(ding(587,1.4,.3),T(44,.62),.16)
P('衣服摩擦',T(45,.05),.5); P('布料',T(45,.22),.5); put(fireburst(.6),T(45,.30),.25); put(fireburst(1.2),T(45,.66),.5); put(crackle(TOTAL-T(45,.66),16),T(45,.66),.45); P('纸',T(46,.03),.4); P('纸',T(46,.51),.4)
for j in range(16): put(ding([523,587,659,784,880,1047][j%6]*(1+(j//6)),1.1,.35),T(47,.08)+.10*j*1.0+.05,.07+.02*(j%2))
put(sparkle(1.6,16),T(47,.12),.2); put(ding(523,2.2,.2),T(47,.82),.22)
def am(a,b,f,g=1.): d=b-a; d>.2 and put(fade(f(d),.25,.25),a,g,amb)
out_=lambda d:wind(d)*.7+birds(d,.7)*.35; room=lambda d:roomtone(d)+birds(d,.4)*.10; camp_=lambda d:wind(d)*.7+crackle(d,14)*.45+murmur(d,250,1200)*.10; inn=lambda d:roomtone(d)+murmur(d,250,1200)*.10; hollow=lambda d:roomtone(d)*.8+wind(d)*.4; sea=lambda d:wind(d,100,600)*1.1
for a,b,f in ((0,3,out_),(3,4,hollow),(4,5,out_),(5,11,camp_),(11,13,hollow),(13,14,hollow),(14,19,room),(19,26,out_),(26,27,sea),(27,29,hollow),(29,36,inn),(36,39,out_),(39,42,hollow),(42,45,hollow),(45,48,hollow)): am(T(a)-.1,(T(b) if b<48 else TOTAL)+.1,f)
def save(n,x,p): x=norm(x[:int(TOTAL*SR)],p); x=np.stack([x,x],1); w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
fo=np.ones(len(sfx)); e_=int(TOTAL*SR); fo[e_-int(.7*SR):e_]=np.linspace(1,0,int(.7*SR)); sfx*=fo; amb*=fo
save('sfx.wav',np.tanh(sfx*1.1),.9); save('amb.wav',amb,.9); print('ok',TOTAL)
