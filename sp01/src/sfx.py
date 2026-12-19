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
# ================= 第8集 =================
def bar_pop(at,g=.22): put(pop(700,1100,.08),at,g); put(ding(1568,.5,.3),at+.02,g*.6)
def cell(at,g=.3): put(ding(1760,.35,.4),at,g)
def kfly(at,d=.5,g=.6): put(whoosh(d,900,7500,.5),at,g); R_('挥动',at,.4,.9)
def khit(at,g=1.): R_('刀砍木头',at,g); R_('木头_中',at,.5)
# 冷开场 沈家
R_('瓷碗',T(0,.1),.25); R_('瓷碗',T(3,.6),.3); put(rustle(.4),T(4,.4),.5); bar_pop(T(5,.5),.2); bar_pop(T(5,.55),.2); put(up(),T(7,.3),.2); put(low_sting(),T(7,.4),.2)
put(day_card(),T(8)-.1,.18); put(whoosh(.8,200,2000,.8),T(8,.0),.3)
# 通铺：三个数、碗
[put(pop(500+90*i,800+90*i,.1),T(12,.1)+i*.6,.25) for i in range(3)]; put(ding(784,.8,.3),T(14,.2),.25); put(heartbeat(),T(14,.3),.35)
[put(knock(1.6),T(17,.2)+i*.22,.2) for i in range(4)]; R_('碎裂',T(19,.3),.5); R_('瓷碗',T(20,.6),.5); R_('瓷碗',T(20,.75),.35)
# 后山师兄
walkto(22,0,23,.2,.4,.3,step); bar_pop(T(23,.45))
# 山门
put(wind(1.5)*.5,T(26),.25); walkto(26,0,26,.8,.36,.3,stonestep); [bar_pop(T(27,.25+.08*i),.12) for i in range(6)]; bar_pop(T(28,.1),.3); put(ding(988,.6),T(28,.15),.2)
# 告示
put(paper(.4),T(35,.3),.45); [put(pop(500,700,.08),T(36+i if i<4 else 39,.1),.2) for i in range(5)]; walkto(40,0,40,.7,.36,.32,stonestep); R_('纸',T(43,.4),.5); put(thud(.2,120),T(43,.5),.5)
walkto(44,0,44,.7,.2,.38,stonestep); put(breath(.6),T(45,.1),.3)
# 买卖簿
put(paper(.4),T(48,.4),.5); put(scribble(1.),T(50,.4),.4); put(scribble(.6),T(52,.2),.6)
# 十一个师兄
walkto(56,.1,57,.5,.24,.4,stonestep)
# 飞刀
th1=T(60,.55); kfly(th1,.7,.5); R_('铁器_轻',th1+.95,.6); put(clink(1200),th1+1.0,.3)
th2=T(65,.05); kfly(th2,1.0,.7); R_('木头_中',th2+1.05,.3); put(murmur(1.2,200,900)*.6,th2+1.2,.3)
walkto(66,0,66,.25,.3,.36,stonestep); walkto(67,.2,67,.9,.3,.36,stonestep); R_('铁器_轻',T(67,.25),.3)
R_('铁器_轻',T(69,.75),.5); put(clink(2200),T(69,.8),.4); put(sparkle(.5,6),T(69,.8),.2)
# 陈师兄 茶
R_('瓷碗',T(71,.2),.2); put(rustle(.3),T(75,.1),.4); R_('喝水',T(84,.3),.4); R_('喝水',T(85,.4),.35); R_('瓷碗',T(86,.4),.4)
# 半步路：整条亮 / 只亮末格
put(drone(T(94,.4)-T(89),52),T(89),.2); put(glowhum(1.2,330),T(91,.0),.2); put(drain(1.),T(91,.4),.6)
cell(T(94,.6),.35); cell(T(97),.3); cell(T(98),.3); cell(T(99),.35); put(drain(.9),T(99,.45),.45); put(chime_ok(),T(99,.5),.2)
R_('喝水',T(100,.6),.3); put(paper(.3),T(102,.0),.3)
# 行功
put(glowhum(T(111,.9)-T(107),220),T(107),.16); put(whoosh(1.2,200,1500,.8),T(108,.1),.3); put(sparkle(.6,8),T(109,.5),.2)
put(glowhum(2.,262),T(113,.2),.12)
# 第66天 韩立
put(day_card(),T(114)-.1,.14); walkto(114,.1,114,.8,.36,.32,stonestep); put(hum(1.2,480),T(117,.1),.1); R_('钱币灵石',T(118,.3),.4); put(paper(.3),T(123,.2),.3)
# 第67天 突破 母刀 子刀
put(day_card(),T(124)-.1,.14); R_('开门',T(124,.1),.4); put(glowhum(1.5,330),T(125,.0),.25); put(seal_break(),T(125,.5),.35); put(chime_ok(),T(125,.6),.2)
tk_=T(126,.25); kfly(tk_,.5,.6); khit(tk_+.5,1.)
t2_=T(127,.45); kfly(t2_,.6,.45); put(snapb(),t2_+.15,.7); put(whoosh(.5,800,6000,.5),t2_+.5,.4); R_('铁器_轻',t2_+1.4,.3)
# 晚饭 名单
put(day_card()*0,0); R_('瓷碗',T(131,.3),.25); R_('瓷碗',T(133,.2),.35); R_('瓷碗',T(133,.4),.3); walkto(132,.1,132,.9,.36,.3,stonestep); put(paper(.4),T(134,.6),.5)
[put(scribble(.25),T(137,.25)+i*.35,.5) for i in range(3)]; put(low_sting(),T(139,.3),.25)
R_('开门',T(142,.1),.4); put(low_sting(),T(144,.2),.2); put(heartbeat(),T(149,.1),.35)
# 第68天 金条 洞府
put(day_card(),T(150)-.1,.14); put(glowhum(1.6,523),T(151,.0),.25); put(sparkle(.9,12),T(151,.1),.3); put(ding(1047,1.4,.6),T(152,.0),.3)
put(bubbles(T(157)-T(153)),T(153),.15); walkto(153,.2,154,.3,.36,.3,stonestep); walkto(158,0,158,.3,.36,.3,stonestep); put(rustle(.5),T(161,.2),.5)
[cell(T(164,.35)+i*.12,.25) for i in range(5)]; put(drain(.9),T(166,.2),.5)
put(whoosh(.7,600,4000,.6),T(169,.3),.4); put(paper(.3),T(169,.9),.4); [put(pop(500,760,.12),T(b,.05),.22) for b in (172,173)]
# 沈家
R_('开门',T(175,.05),.35); walkto(175,0,175,.5,.36,.3); R_('瓷碗',T(178,.1),.6); R_('铁器_轻',T(178,.12),.2); put(paper(.3),T(181,.1),.4); put(low_sting(),T(182,.2),.2)
# 杂役院问话
walkto(187,.0,187,.4,.36,.3,stonestep); put(paper(.3),T(190,.3),.35); put(low_sting(),T(193,.1),.2); [put(pop(500+80*i,760+80*i,.1),T(196+i,.05),.22) for i in range(3)]
# 院外 巡山
put(murmur(T(210)-T(208),250,1300)*.7,T(208),.25); walkto(210,.1,211,.5,.25,.4,stonestep); put(thud(.3,120),T(213,.1),.4); put(rustle(.4),T(213,.2),.5); R_('关门',T(217,.1),.5)
# 传功阁
R_('开门',T(219,.0),.3); walkto(223,0,223,.7,.36,.3,step); R_('木头_中',T(233,.3),.45); R_('翻书',T(220,.2),.3)
put(memory_in(.6),T(225,-.05),.18); put(low_sting(),T(225,.1),.25); R_('木头_重',T(238,.2),.4)
# 回杂役院
walkto(240,0,247,0,.4,.3,stonestep); bar_pop(T(248,.0),.18); bar_pop(T(248,.05),.18)
# 万小山 交情
walkto(250,.3,250,.9,.3,.3,stonestep)
# 蒙太奇
put(day_card(),T(255)-.1,.14); put(crackle(T(258)-T(255),14),T(255),.2); R_('钱币灵石',T(256,.1),.3)
put(day_card(),T(258)-.1,.14); h_=T(260,.25); R_('挥动',h_-.2,.6); R_('铁器_重',h_,1.); put(boom(),h_,.5); [R_('脚步_石板',h_+.08*i,.4) for i in range(7)]
put(day_card(),T(263)-.1,.14); put(rustle(.4),T(266,.2),.4); R_('门闩',T(266,.3),.4)
put(day_card(),T(267)-.1,.14); put(wind(2.)*.6,T(267),.2); kfly(T(269,.1),.3,.5); put(snapb()*.5,T(269,.4),.4); put(clink(2400),T(269,.7),.3); put(clink(2600),T(269,.75),.3)
put(crickets(T(274)-T(270))*.5,T(270),.15); R_('翻书',T(271,.1),.35); put(scribble(.8),T(272,.3),.4)
# 第92天 小比
put(day_card(),T(274)-.1,.16); put(whoosh(1.4,150,1500,.9),T(274,.0),.4); put(murmur(4.,300,1500),T(274,.2),.3)
walkto(278,.1,278,1,.18,.3,stonestep)
for _w,b,_x,_z in (('q',282,0,0),('z',283,0,0),('c',284,0,0),('s',286,0,0),('h',287,0,0),('l',288,0,0),('sc',289,0,0)): walkto(b,.1,b,.8,.34,.25,stonestep)
for i,f in enumerate(np.linspace(0,1,10)): bar_pop(T(299,.1)+f*4.2,.18-.012*i)
put(sparkle(4.5,60,1800,5200),T(299,.1),.35); put(glowhum(5.,392),T(299,.1),.15); put(ding(784,1.4,.3),T(301,.0),.25)
R_('瓷碗',T(302,.65),.25); bar_pop(T(304,.1),.3); put(breath(.6),T(305,.0),.2)
walkto(307,.2,308,.0,.2,.3,stonestep); walkto(309,.1,312,.8,.4,.3,stonestep)
bar_pop(T(313,.0),.3); put(shing(),T(314,.4),.6); put(glowhum(2.,440),T(314,.5),.15); R_('腰带皮革',T(315,.2),.4); put(shing(),T(315,.3),.55); put(shing(),T(315,.45),.45)
put(low_sting(),T(317,.3),.3); put(drone(TOTAL-T(318),48),T(318),.22); R_('布料',T(321,.6),.3); put(sparkle(.6,6,900,2000),T(322,.5),.2); put(heartbeat(),T(325,.3),.4); put(heartbeat(),T(326,.2),.45)
def am(a,b,f,g=1.): d=b-a; d>.2 and put(fade(f(d),.25,.25),a,g,amb)
out_=lambda d:wind(d)*.6+birds(d,1.1)*.5; room=lambda d:roomtone(d)+birds(d,.5)*.12; night=lambda d:roomtone(d)+crickets(d)*.5; cave=lambda d:wind(d,80,500)*.5+bubbles(d)*.15+birds(d,.4)*.2
crowd=lambda d:murmur(d,250,1400)*.9+wind(d)*.4
for a,b,f in ((0,8,room),(8,22,room),(22,48,out_),(48,56,night),(56,131,out_),(131,142,night),(142,150,night),(150,175,cave),(175,187,room),(187,219,out_),(219,240,room),(240,255,out_),(255,258,room),(258,270,out_),(270,274,night),(274,327,crowd)): am(T(a)-.1,(T(b) if b<327 else TOTAL)+.1,f)
def save(n,x,p): x=norm(x[:int(TOTAL*SR)],p); x=np.stack([x,x],1); w=wave.open(n,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
save('sfx.wav',np.tanh(sfx*1.1),.9); save('amb.wav',amb,.9); print('ok',TOTAL)
