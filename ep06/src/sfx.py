"""第6集《下一颗丹从哪来》音效和环境声，全部按句号定位 T(第几句, 句内比例)，配音回来后只要改 beats.json 的结束秒重跑"""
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
put(plop(),.44,.7); put(pop(300,1100,.2),.46,.5); put(fuhum(1.6,440),.46,.14); put(sparkle(1.2,12),.5,.35); R_('挥动',.45,.7,.6); R_('布料',.50,.7); R_('布料',.58,.4); R_('木头吱呀',.60,.35,1.2); R_('衣服摩擦',1.78,.4); R_('衣服摩擦',2.30,.4); R_('衣服摩擦',2.95,.5); R_('瓷碗',3.05,.22)
A_=T(1,.27); R_('开门',A_-.12,1.,1.25); R_('木板震',A_,.8); put(murmur(T(1,1)-A_,300,1800),A_+.1,.5)
[R_('脚步_石板' if k%2 else '脚步_泥地',A_+.05+k*.052,.22+.16*((k*7)%5)/5,.9+.04*(k%6)) for k in range(26)]; [R_('布料',A_+.15+k*.14,.3) for k in range(5)]
[(R_('挥动',T(1,.47)+k*.052,.18,.8),R_('软东西落地',T(1,.47)+k*.052+.32,.45,.9+.05*(k%5))) for k in range(21)]; R_('软东西落地',T(1,.84)+.33,1.); put(pop(500,300,.14),T(1,.84)+.35,.35)
walkto(2,.1,3,.75,.31,.32); put(ding(392,1.2,.2),T(3,.1),.18); put(paper(.4),T(4,.15),.4); put(pop(520,760,.1),T(4,.6),.18); put(swish(.3),T(5,.45),.35); put(clack(),T(5,.6),.25)
d=(T(6,.80)-T(6))/3
for i in range(3): b=T(6)+i*d; put(whoosh(.22,700,7500,.6),b+.22*d,.5); put(swish(.2),b+.36*d,.45); put(knock(.95+.06*i),b+.48*d,.85); put(whoosh(.3,900,6000,.2),b+.52*d,.35)
put(clack(),T(6,.84),.35); put(low_sting(),T(6,.88),.18)
put(clink(1800),T(7,.1),.3); put(gulp(),T(7,.42),.4); put(fuhum(T(7,1)-T(7,.5),330),T(7,.5),.2); put(sparkle(1.1,14),T(7,.6),.3); put(breath(1.),T(7,.6),.5)
# 二
put(day_card(),T(8)-.05,.28); put(hum(T(10,1)-T(8),600),T(8),.10)
for i in range(int((T(9)-T(8))/.62)): put(swish(.2),T(8)+i*.62+.2,.35); put(knock(1.+.04*(i%3)),T(8)+(i+.50)*.62,.5)
put(pop(700,1000,.12),T(9,.04),.2); put(rustle(.3),T(9,.3),.3); walkto(9,.35,10,.5,.28,.3); put(ding(1320,.9),T(10,.35),.16); put(whoosh(.6,400,3000,.5),T(9,.14),.2)
put(clink(1700),T(11,.1),.3); put(clack(),T(11,.45),.3); put(low_sting(),T(12,.4),.22)
# 三
put(creak(.5,180,320),T(13)-.1,.25); walkto(13,0,14,.2,.33,.36,stonestep); put(rustle(.35),T(14,.35),.55); put(pop(320,150,.16),T(14,.5),.25); put(memory_in(.7),T(16)-.25,.2); put(scribble(.8),T(16,.2),.3); put(memory_in(.4),T(16,.95),.1); put(paper(.3),T(17,.35),.4); put(scribble(.5),T(19,.5),.4); [put(pop(520+80*i,760+80*i,.1),T(19,.35+.2*i),.25) for i in range(2)]
# 四
walkto(20,0,21,.9,.36,.34); [walkto(21,max(0,-.15+.16*i),21,max(.3,-.15+.16*i+.5),.2,.14) for i in range(4)]; [put(pop(420+50*i,640+50*i,.1),T(22,.05+.11*i),.16) for i in range(7)]
walkto(23,0,23,.62,.17,.45,step); put(shing(),T(23,.72),.45); put(whoosh(.5,300,4000,.5),T(24,0),.4); put(whoosh(1.2,250,6500,.2),T(24,.18),1.); put(boom(),T(24,.18),.35); put(whoosh(1.1,300,5500,.85),T(25,-.02),.8); put(thud(.4,65),T(25,.62),.6); put(step(),T(25,.64),.5); put(sparkle(.6,6),T(25,.6),.2)
# 五
put(birds(1.4,2),T(26,.1),.15); put(rustle(.4),T(27,.12),.4); put(pop(320,160,.14),T(27,.4),.2); coins(28,.34,8,(T(28,1)-T(28))*.05,.26); put(paper(.3),T(29,.05),.35); put(whoosh(.4,400,3000),T(29,.22),.3)
put(paper(.3),T(30,.34),.35); coins(30,.40,9,(T(30,1)-T(30))*.035,.26); put(ding(1760,.8),T(30,.78),.2); put(chime_ok(),T(31),.35); [put(slap(),T(31)+i*.2,.2) for i in range(3)]
put(rustle(.3),T(32,.35),.35); put(clink(1600),T(33,.45),.45); put(heartbeat(),T(34,.1),.25); put(memory_in(.7),T(35)-.25,.2); put(clink(1800),T(35,.42),.35)
put(rustle(.25),T(36,.0),.35); walkto(36,.1,36,.85,.2,.42,stonestep); put(scribble(.5),T(38,.15),.4); put(scribble(.5),T(38,.55),.4); put(paper(.35),T(39),.4); [put(pop(480+70*i,700+70*i,.1),T(*q),.25) for i,q in enumerate(((38,.9),(39,.05),(39,.5)))]; put(chime_ok(),T(40,.4),.3); coins(41,.15,10,(T(41,1)-T(41))*.06,.24); put(paper(.3),T(42,.08),.35); put(scribble(.3),T(42,.32),.6); put(thud(.2,120),T(42,.4),.3); put(whoosh(.4,500,4000),T(42,.55),.25)
walkto(43,.05,43,.95,.21,.34); [put(rustle(.2),T(44,.18+.07*i),.3) for i in range(10)]; put(paper(.3),T(45,.45),.35); coins(45,.55,5,.07,.2); put(whoosh(.35,500,3500),T(46,.35),.3); coins(46,.5,4,.06,.22); put(clink(2300),T(47,.3),.5); put(pop(300,180,.12),T(48,.5),.2); [put(pop(520+90*j,740+90*j,.1),T(49,.1+.22*j),.28) for j in range(3)]; put(chime_ok(),T(49,.75),.3)
put(clink(1600),T(50,.35),.4); put(clink(2100),T(51,.33),.6); put(up(),T(51,.35),.3); put(sparkle(.7,8),T(51,.35),.25); put(ding(880,1.,.3),T(52,.15),.25)
walkto(53,.15,53,.72,.19,.36); put(paper(.3),T(53,.9),.4); put(scribble(.6),T(54,.25),.3); put(paper(.4),T(55,.15),.5); [put(pop(500+80*i,720+80*i,.1),T(55,.3+.1*i),.2) for i in range(3)]; put(clink(1900),T(56,.4),.25); put(chime_ok(),T(57,.1),.28)
# 六
put(day_card(),T(58)-.05,.26); walkto(58,.05,58,.65,.28,.34); put(day_card(),T(59)-.05,.26); walkto(59,0,59,.7,.1,.3); put(murmur(T(59,1)-T(59),300,1300),T(59),.14); put(day_card(),T(60)-.05,.26); walkto(60,0,60,.85,.33,.3); [put(rustle(.25),T(61,f),.45) for f in (.45,.70)]; put(clink(1700),T(62,.15),.4); put(slap(),T(62,.45),.35); put(clink(1500),T(62,.72),.3); put(pop(300,180,.12),T(63,.3),.18); walkto(64,.45,64,1,.33,.28)
# 七
put(day_card(),T(65)-.05,.26); walkto(65,.05,65,.85,.33,.4,stonestep); put(heartbeat(),T(66,.5),.25); walkto(67,.05,67,.4,.28,.36,stonestep); put(creak(.6,150,260),T(67,.42),.5); put(thud(.4,70),T(67,.62),.9); put(heartbeat(),T(67,.8),.4)
put(shing(),T(68,.22),.7); put(sparkle(.6,6),T(68,.4),.3); put(pop(600,900,.1),T(70,.12),.22); put(pop(400,180,.15),T(70,.62),.3); put(clack(),T(71,.45),.3); put(paper(.3),T(72),.35); put(scribble(.5),T(72,.3),.35); walkto(73,.35,73,1,.33,.36,stonestep); put(creak(.5,170,280),T(73,.55),.3)
# 八
put(day_card(),T(74)-.05,.2); walkto(74,0,74,.5,.24,.36); put(thud(.3,90),T(74,.64),.3); put(paper(.3),T(75,.1),.35); put(scribble(.7),T(75,.05),.35); put(paper(.2),T(75,.5),.3); coins(76,.15,6,.07,.24); put(whoosh(.35,500,3500),T(76,.45),.3); put(chime_ok(),T(76,.65),.2)
[put(paper(.28),T(77,f),.5) for f in (.1,.5)]; [put(paper(.18),T(78,.05+.16*i),.4) for i in range(5)]; put(whoosh(.3,500,3500),T(79,.55),.25); put(clack(),T(79,.75),.3); put(whoosh(1.,200,1800,.6),T(81)-.15,.25); [put(pop(420+90*i,640+90*i,.1),T(81,.10+.15*i),.28) for i in range(5)]; put(pop(400,700,.14),T(82,.05),.2)
[put(plop(),T(83,f),.2) for f in (.05,.5)]; put(munch(T(83,.9)-T(83),5),T(83),.2); put(clink(900),T(83,.85),.3); [put(paper(.2),T(84,.12+.12*i),.4) for i in range(5)]
put(whoosh(1.2,200,1500,.6),T(85),.3); put(fuhum(T(85,1)-T(85),330),T(85),.2); put(sparkle(1.2,12),T(85,.2),.25); put(breath(1.2),T(85,.1),.5)
# 九
put(day_card(),T(86)-.05,.28); walkto(86,0,86,1,.36,.3,stonestep); put(scribble(.8),T(86,.2),.2); put(ding(1320,.9),T(88,.35),.22); walkto(88,.1,88,.55,.33,.3,stonestep); put(memory_in(.6),T(89,.05),.2); [put(knock(.6),T(89,.12)+.1+i*.35,.4) for i in range(3)]; put(memory_in(.4),T(90)-.1,.14); [put(knock(.6),T(90,.04)+.1+i*.35,.4) for i in range(3)]
put(rustle(.3),T(91,.1),.3); put(memory_in(.6),T(91,.42),.16); put(fuhum(1.6,330),T(91,.5),.12); put(pop(400,250,.12),T(93,.1),.22); put(pop(400,250,.12),T(93,.5),.2); walkto(94,.3,94,.8,.3,.28,stonestep)
put(low_sting(),T(95,.1),.2); walkto(95,.62,96,.1,.33,.3,stonestep); put(paper(.35),T(96,.4),.5); put(paper(.25),T(97,.35),.35); put(pop(520,740,.1),T(98,.4),.16); put(scribble(T(100,.98)-T(100,.35),6),T(100,.35),.7); put(whoosh(.35,400,3000),T(101,.05),.2); put(paper(.5),T(101,.30),.8); put(thud(.25,110),T(101,.55),.3); put(heartbeat(),T(102,.05),.4); put(ding(1568,1.2,.5),T(102,.9),.25); put(low_sting(),T(102,1)-.9,.3)
def am(a,b,f,g=1.): d=b-a; d>.2 and put(fade(f(d),.25,.25),a,g,amb)
morn=lambda d:wind(d)*.6+birds(d,1.1)*.55; hall=lambda d:roomtone(d)*1.1+murmur(d,200,700)*.06; room=lambda d:roomtone(d)+birds(d,.5)*.12; night=lambda d:roomtone(d)+crackle(d,6)*.12+crickets(d)*.3; wood=lambda d:crickets(d)+wind(d)*.6; eve=lambda d:wind(d)*.8+birds(d,.3,1800,3000)*.22+crickets(d)*.10
out_=lambda d:wind(d)*.6+birds(d,1.1)*.5; crowd=lambda d:wind(d)*.4+birds(d,.8)*.3+murmur(d,250,1200)*.22; lu_=lambda d:roomtone(d)+crackle(d,9)*.35; room=lambda d:roomtone(d)+birds(d,.5)*.12; night=lambda d:roomtone(d)+crackle(d,6)*.12+crickets(d)*.3; hall=lambda d:roomtone(d)+murmur(d,250,1300)*.5+crackle(d,6)*.15
for a,b,f in ((0,1,night),(1,2,crowd),(2,7,out_),(7,8,night),(8,13,out_),(13,20,lu_),(20,36,out_),(36,43,lu_),(43,58,out_),(58,60,crowd),(60,65,out_),(65,74,room),(74,81,night),(81,82,out_),(82,83,night),(83,85,hall),(85,86,room),(86,103,crowd)): am(T(a)-.1,(T(b) if b<103 else TOTAL)+.1,f)
def save(n,x,p): x=norm(x[:int(TOTAL*SR)],p); x=np.stack([x,x],1); w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
save('sfx.wav',np.tanh(sfx*1.1),.9); save('amb.wav',amb,.9); print('ok',TOTAL)
