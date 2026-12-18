"""第7集《买万小山的命》音效和环境声，全部按句号定位 T(第几句, 句内比例)，配音回来后只要改 beats.json 的结束秒重跑"""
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
# 一
R_('挥动',.03,.9,.55); R_('拔刀',.02,.35); R_('纸',.10,.35); R_('木板震',.46,1.,.85); R_('木头_重',.46,1.); R_('刀砍木头',.45,.8); R_('铁器_轻',.48,.22); R_('布料',.36,.5); put(low_sting(),T(0,.62),.16)
z_=T(1,.18); R_('身体倒地',z_,1.); R_('木头_中',z_,.75,.8); d_=T(1,.45); R_('软东西落地',d_+.39,.75); R_('软东西落地',d_+.575,.4); R_('软东西落地',d_+.74,.2)
[R_('脚步_泥地',t_,.5) for t_ in np.arange(T(1,.95)+.05,T(2,.45),.33)]; R_('挥动',T(4,.1),.28,.5)
for i in range(3): t_=T(4,.55)+i*.5; R_('布料',t_,.55); R_('挥动',t_+.05,.4,.8); R_('衣服摩擦',t_+.25,.28); put(pop(420+80*i,640+80*i,.1),t_+.2,.2)
[R_('脚步_泥地',t_,.45) for t_ in np.arange(T(6)-.05,T(6,.16),.2)]; coins(6,.35,6,(T(6,1)-T(6))*.07,.30); R_('钱币灵石',T(6,.33),.4); R_('衣服摩擦',T(7,.06),.4); put(pop(520,760,.12),T(9,.5),.2)
put(scribble(1.4),T(10,.15),.55); [put(paper(.25),T(10,.1+.3*i),.38) for i in range(3)]; [put(ding(392+60*i,1.,.2),T(*q),.24) for i,q in enumerate(((12,.05),(13,.1),(15,.05)))]; put(heartbeat(),T(15,.6),.35)
[put(pop(420+80*i,640+80*i,.1),T(16,.15+.12*i),.28) for i in range(3)]; [put(paper(.3),T(18,.12+.10*i),.4) for i in range(3)]; put(breath(.6),T(19,.3),.35); put(paper(.35),T(21,.1),.5); put(paper(.25),T(22,.1),.35); put(clink(900),T(23,.1),.5); put(whoosh(.5,300,2600),T(24,.02),.35); put(ding(523,1.6,.3),T(24,.4),.3); put(memory_in(.7),T(25)-.2,.2); put(low_sting(),T(25,.3),.25)
# 二
put(clink(800),T(28,.6),.4); put(low_sting(),T(28,.1),.16); put(memory_in(.7),T(30),.16); walkto(30,0,31,.4,.42,.36); put(grip(.5),T(31,.7),.4); walkto(32,0,32,1,.42,.34); put(paper(.35),T(33,.12),.45); put(paper(.25),T(33,.7),.4); put(low_sting(),T(35,.3),.26); put(grip(.4),T(35,.6),.35)
put(rustle(.35),T(36,.25),.5); put(memory_in(.4),T(37),.12); [put(x,T(37,.02)+.22+i*1.15+d,g) for i in range(2) for x,d,g in ((whoosh(.4,300,3000,.7),0,.3),(thud(.25,90),.4,.3))]; [put(stonestep(),T(39,.1)+i*.3,.4) for i in range(4)]
# 三
put(wind(1.2)*.6,T(40),.3); walkto(41,.35,42,.95,.46,.22,stonestep); put(creak(.35,300,420),T(42,.9),.16); put(bubbles(1.6),T(40,.4),.14)
put(up(),T(44,.3),.22); put(heartbeat(),T(45,.1),.6); put(heartbeat(),T(45,.9),.5); put(paper(.3),T(47),.35); put(scribble(.4),T(48,.1),.3); put(scribble(.5),T(49,.15),.6); put(memory_in(.6),T(49,.48),.2); put(drone(T(52)-T(50)),T(50),.28); put(heartbeat(),T(50,.5),.5); put(heartbeat(),T(51,.5),.6)
put(bubbles(T(54)-T(52,.4)),T(52,.4),.30); put(low_sting(),T(53,.75),.35); put(clack(),T(54,.15),.4); put(plop(),T(54,.5),.5); put(rustle(.3),T(55,.06),.6); put(creak(.3,200,300),T(55,.1),.35); put(shing(),T(56,.0),.6); put(whoosh(.35,900,8000,.5),T(56,.05),1.); put(swish(.3),T(56,.6),.45); put(whoosh(.8,400,3500,.7),T(57,.0),.35)
put(zap(T(58)-T(57)),T(57),.16); [put(rustle(.2),T(57,f),.35) for f in (.28,.52,.74)]; put(sparkle(.6,7,1200,2600),T(57,.72),.3); put(hum(T(60)-T(58),430),T(58),.07); put(swish(.35),T(59,.06),.7); put(glowhum(T(61)-T(59,.25),220),T(59,.25),.22); put(whoosh(1.,200,2600,.8),T(59,.2),.6)
for f in (.16,.58): put(whoosh(.2,900,7000,.6),T(60,f)-.14,.5); put(boom(),T(60,f),.65); put(ding(330,1.2,.8),T(60,f),.45)
put(hum(T(65)-T(61),430),T(61),.07); walkto(63,.0,64,.05,.3,.36,stonestep); put(pop(600,900,.1),T(64,.2),.25); put(ding(660,.8),T(64,.35),.2)
put(shing(),T(65,.1),.6); put(whoosh(.35,700,7000,.5),T(65,.2),.7); put(timestop(.9),T(65,.42),.5); put(drone(T(69)-T(65,.5),48),T(65,.5),.4); [put(heartbeat(),T(b,f),.55) for b,f in ((66,.0),(66,.5),(67,.0))]; put(whoosh(.9,300,4200,.7),T(66,.0),.6); put(hum(1.4,560),T(66,.1),.16); put(shing(),T(67,.2),.75); put(slide(1.),T(67,.3),.5)
put(snapb(),T(68,.14),1.2); put(boom(),T(68,.15),.8); [put(knock(1.4+.2*i),T(68,.22)+i*.11,.35) for i in range(5)]; put(whoosh(.25,900,8000,.5),T(69,.0),.8); put(swish(.2),T(69,.2),.5); put(thud(.4,110),T(69,.38),1.1); put(plank(),T(69,.38),.8); [put(tick(),T(70,.05)+i*.07,.3) for i in range(20)]; put(creak(.8,240,420),T(70,.2),.35)
put(fireburst(1.),T(71,.10),.6); put(crackle(T(80,.75)-T(71,.4),26),T(71,.4),.16); walkto(72,.02,72,.35,.2,.4,stonestep); put(low_sting(),T(73,.05),.25); put(pop(300,900,.16),T(74,.7),.45); put(memory_in(.5),T(75),.2); put(memory_in(.4),T(76,.0),.14); [put(tick(),T(76,.4)+i*.12,.3) for i in range(5)]
# 四
put(up(),T(77,.08),.2); put(drone(T(80)-T(77),50),T(77),.3); [put(heartbeat(),T(b,f),.55) for b,f in ((77,.3),(77,.9),(78,.5),(79,-.12))]; put(drain(.9),T(79,.12),.8); put(timestop(.6),T(79,.1),.3); walkto(79,.55,79,.9,.25,.5,stonestep); put(rustle(.35),T(80,.05),.7); put(thud(.3,80),T(80,.25),.7)
put(fireburst(1.1),T(80,.74),1.); put(whoosh(.8,300,5000,.5),T(80,.76),.9); put(whoosh(.35,800,6500,.5),T(81,.42),.7); put(boom(),T(82,.02),.8); put(fireburst(1.4),T(82,.04),.6); put(crackle(T(83,.4)-T(82),30),T(82),.4)
# 五
put(seal_break(),T(83,.30),1.1); put(boom(),T(83,.30),.8); [put(clink(1800+260*i),T(83,.34)+i*.07,.35) for i in range(9)]; walkto(83,.28,83,.6,.15,.5,stonestep); put(whoosh(.3,900,7500,.5),T(83,.48),.9); put(glowhum(T(84,.62)-T(84,.14),330),T(84,.14),.22); put(shing(),T(84,.16),.8); [put(tick(),T(84,.28)+i*.16,.45) for i in range(6)]; put(seal_break(),T(84,.62),1.2); put(boom(),T(84,.62),.8); [put(clink(2000+240*i),T(84,.64)+i*.06,.32) for i in range(8)]
put(rustle(.35),T(85,.08),.7); put(paper(.3),T(85,.55),.6); put(ding(660,.8,.2),T(85,.62),.2); put(rustle(.35),T(86,.05),.7); put(slap(),T(86,.25),.7); [put(grip(.5),T(86,f),.5) for f in (.35,.7)]; put(rustle(.4),T(87,.45),.8); put(slap(),T(87,.50),.5); put(whoosh(.4,300,2600),T(87,.72),.5); [put(thud(.18,90),T(87,.76)+i*.16,.5) for i in range(3)]
put(fireburst(1.),T(88,-.06),1.); put(whoosh(.6,300,6000,.8),T(88,-.05),1.); b_=T(88,.34); put(boom(),b_,1.5); put(thud(1.,38),b_,1.4); put(fireburst(2.),b_,1.2); put(crackle(T(89,1)-b_,34),b_+.3,.5); put(glowhum(T(89,.4)-b_-.3,262),b_+.25,.28); [put(zap(.14),T(89,f),.3) for f in (.38,.50,.61)]; put(drain(.8),T(89,.55),.6); put(whoosh(1.1,200,1800,.8),T(89,.45),.7)
# 六
put(wind(2.4),T(90),.35); put(low_sting(),T(90,.5),.25); walkto(90,.3,91,.3,.15,.4,stonestep); walkto(90,.35,90,.95,.34,.22,stonestep); put(heartbeat(),T(91,.2),.5); put(crackle(1.6,10),T(91,.1),.25); walkto(92,.55,93,.1,.40,.3,stonestep); put(breath(.6),T(93,.1),.35)
put(paper(.35),T(93,.05),.45); put(drain(.6),T(93,.4),.35); put(pop(500,760,.12),T(94,.08),.3); put(low_sting(),T(95,.05),.32); put(heartbeat(),T(95,.3),.6); put(heartbeat(),T(95,.75),.6)
walkto(96,0,96,.28,.34,.3,stonestep); put(rustle(.5),T(96,.32),.7); put(paper(.3),T(96,.62),.4); put(breath(.6),T(96,.85),.35); put(pop(500,760,.12),T(98,.05),.3); put(clink(1500),T(98,.3),.3); put(memory_in(.6),T(99),.18)
coins(100,.15,6,.10,.34); [put(clink(1500+60*(i%9)),T(101,.05)+i*.055,.24) for i in range(22)]; put(whoosh(.4,400,3000),T(102,.1),.3); [put(paper(.25),T(102,f),.45) for f in (.45,.6)]; put(ding(1047,1.),T(103,.12),.25); walkto(104,.28,104,.56,.3,.36,stonestep); put(slide(.4),T(104,.55),.6); put(shing(),T(104,.67),.7); put(up(),T(104,.36),.25)
put(clink(800),T(105,.15),.4); put(clink(800),T(105,.62),.35); put(paper(.3),T(106,.05),.45); put(chime_ok(),T(106,.5),.3)
# 七
walkto(107,0,107,.75,.36,.3); walkto(107,.5,107,.92,.17,.34); [put(rustle(.3),T(108,f),.6) for f in (.0,.3,.6)]; put(pop(400,250,.12),T(109,.3),.16); put(breath(.9),T(110,.1),.7)
put(day_card(),T(111)-.1,.14); walkto(111,0,111,.38,.34,.24,stonestep); put(creak(.6,160,260),T(111,.36),.35); put(paper(.3),T(111,.5),.4); put(sparkle(.8,9),T(111,.55),.3); put(low_sting(),T(112,.0),.35); put(glowhum(T(116,.6)-T(112),392),T(112),.10); put(memory_in(.5),T(113,.08),.14); put(sparkle(.6,7),T(114,.0),.25); put(heartbeat(),T(115,.1),.5); put(paper(.3),T(116,.6),.45); put(fireburst(1.),T(117,.45),.35); put(crackle(1.2,24),T(117,.5),.3); put(drone(TOTAL-T(116)),T(116),.3); put(heartbeat(),T(117,.3),.5); put(heartbeat(),T(117,.75),.5); put(low_sting(),T(117,1)-1.2,.35)
def am(a,b,f,g=1.): d=b-a; d>.2 and put(fade(f(d),.25,.25),a,g,amb)
out_=lambda d:wind(d)*.6+birds(d,1.1)*.5; room=lambda d:roomtone(d)+birds(d,.5)*.12; night=lambda d:roomtone(d)+crickets(d)*.5; tea=lambda d:wind(d)*.5+birds(d,.8)*.4+murmur(d,250,1200)*.12+crackle(d,6)*.10; wall_=lambda d:wind(d)*.5+roomtone(d)*.5
for a,b,f in ((0,10,out_),(10,16,room),(16,19,out_),(19,30,room),(30,33,out_),(33,35,out_),(35,36,night),(36,40,out_),(40,55,tea),(55,59,out_),(59,83,wall_),(83,105,out_),(105,107,night),(107,111,out_),(111,118,night)): am(T(a)-.1,(T(b) if b<118 else TOTAL)+.1,f)
def save(n,x,p): x=norm(x[:int(TOTAL*SR)],p); x=np.stack([x,x],1); w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
save('sfx.wav',np.tanh(sfx*1.1),.9); save('amb.wav',amb,.9); print('ok',TOTAL)
