# -*- coding: utf-8 -*-
"""《我就是神》定妆：圆头小人不改脸，只加三叶人的签名——头上一顶虫壳帽、两根长须，背上一节节的壳"""
import math,numpy as np,figs,people
from ink import mix
C=people.CAST;AN=dict(a=0.)
C['lai']=dict(cloth='#c9793c',light='#eab877',belt='#2f6f73',hair='#7a4326',tie='#7a4326')     # 莱德利基
C['en']=dict(cloth='#7d4a63',light='#b07f93',belt='#d9b25a',hair='#4b2f45',tie='#4b2f45')       # 恩斯，长子
C['bu']=dict(cloth='#5f8f7a',light='#9cc0a6',belt='#a8623a',hair='#35594e',tie='#35594e')       # 布恩
C['ye']=dict(cloth='#d9b45a',light='#f3dfa4',belt='#b4533c',hair='#8a6428',tie='#8a6428')       # 耶赛尔
C['min']=dict(cloth='#a08c74',light='#c9b89d',belt='#6b5a4a',hair='#5b4a40',tie='#5b4a40')      # 族人
def cap(col,crown=False): # 虫壳帽：盖住头发，一道道横纹，两根须子往后飘
    d,l=mix(col,'#22141a',.35),mix(col,'#ffe2b0',.42)
    def f(P,O,ink,G,E):
        a=AN['a']
        for x,s,k in((-6,-1,1.),(16,1,.8)):
            P(f'M{x} -44C{x+s*6} -70 {x-18+s*14} {-92+a:.1f} {x-46+s*26} {-96+a*2:.1f}Q{x-60+s*26} {-97+a*2.6:.1f} {x-64+s*26} {-86+a*2.6:.1f}',None,d,4.2)
            P(f'M{x} -46C{x+s*6} -70 {x-18+s*14} {-92+a:.1f} {x-46+s*26} {-96+a*2:.1f}',None,l,1.3,.8)
        P('M-50 12C-60 -30 -36 -62 2 -60C30 -58 46 -40 44 -20Q24 -30 6 -28Q-16 -27 -30 -14Q-36 -4 -36 12Q-42 24 -50 12Z',col,ink,2)
        P('M-50 12Q-42 24 -36 12Q-36 -4 -30 -14Q-16 -27 6 -28Q24 -30 44 -20L43 -25Q24 -36 4 -34Q-18 -33 -34 -19Q-43 -8 -44 13Z',l)
        P('M-6 -34Q-10 -48 -4 -59M14 -34Q18 -46 12 -58',None,d,2.6,.85);P('M-26 -28Q-34 -38 -30 -46M-40 -10Q-50 -16 -50 -22M32 -30Q38 -36 34 -44',None,d,2.2,.7)
        P('M-36 -40Q-24 -54 -10 -55',None,'#fff3d6',2.6,.55)
        if crown:P('M-2 -34L-6 -46L0 -42L4 -52L8 -42L14 -46L10 -34Z','#f2cf6a');O(4,-38,3.2,3.2,'#4fb0a8')
    return f
def shell(col): # 背上的壳：六节，压在身子后面
    d,l=mix(col,'#22141a',.35),mix(col,'#ffe2b0',.35)
    def f(P,O,ink,G,E):
        for i in range(6):
            y=-98+i*11.5;w=1-abs(i-2)*.09;x=-16-6*math.sin((i+1)/7*math.pi);P(f'M{x+12} {y-3}Q{x-20*w:.1f} {y-8} {x-32*w:.1f} {y+9}Q{x-37*w:.1f} {y+17} {x-43*w:.1f} {y+17}Q{x-26*w:.1f} {y+22} {x+12} {y+13}Z',col if i%2 else mix(col,l,.35));P(f'M{x+8} {y}Q{x-18*w:.1f} {y-4} {x-28*w:.1f} {y+9}',None,l,1.8,.8);P(f'M{x+10} {y+12.5}Q{x-16*w:.1f} {y+17} {x-36*w:.1f} {y+17.5}',None,d,1.6,.6)
    return f
def conch(P,O,ink,G,E): # 手里捧的海螺
    P('M-15 40Q-16 24 0 21Q15 20 20 32Q24 46 8 52Q-8 55 -15 40Z','#f7cdb0','#a85f45',1.6);P('M20 32Q30 34 36 44Q24 48 12 50Q22 44 20 32Z','#e59a78','#a85f45',1.6);P('M4 24Q14 26 13 35Q11 43 2 42Q-6 40 -4 33Q0 28 5 32',None,'#c9805c',2.4);P('M-10 30Q-4 24 3 24',None,'#fffaf0',2.2)
def reg(n,col,cr=False):people.LOOK[n]=dict(back=shell(col),faceExtra=cap(col,cr))
reg('lai','#c26f35',True);reg('en','#6d3f58');reg('bu','#4f7f6d');reg('ye','#c79b3f');reg('min','#8d7862')
def bug(g,x,y,h,o):
    """三叶虫，趴着，脸朝右：圆头壳、一节节的背、小尾巴，眼睛跟小人一样。up 抬头 a 须子 legs 脚步相位"""
    k=h/185*.60;tx=x+14;out=[];ink=people.INK;col='#c26f35';d,l=mix(col,'#22141a',.38),mix(col,'#ffe2b0',.45)
    def P(q,f=None,b=None,w=1,op=1):out.append(f'<path d="{q}" fill="{f or "none"}" stroke="{b or "none"}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    def O(x,y,a,b_,f):out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{a}" ry="{b_}" fill="{f}"/>')
    ph=o.get('legs',0.);a=o.get('a',0.);u=o.get('up',0.)
    for i in range(8):
        x0=-84+i*19;q=5*math.sin(ph+i*1.1);P(f'M{x0} -16L{x0+4+q:.1f} -2',None,ink,5)
    P('M-118 -14Q-140 -20 -150 -34M-116 -10Q-138 -8 -152 -14',None,d,4)
    for i in range(9):
        t=i/8;x=-112+i*17.5;hh=8+54*math.sin(math.pi*(.04+.60*t));P(f'M{x-6:.1f} -9Q{x-10:.1f} {-hh:.1f} {x+13:.1f} {-hh-9:.1f}Q{x+29:.1f} {-hh:.1f} {x+27:.1f} -9Z',col if i%2 else mix(col,l,.30));P(f'M{x-3:.1f} -14Q{x-6:.1f} {-hh+2:.1f} {x+12:.1f} {-hh-5:.1f}',None,l,2.4,.85);P(f'M{x+4:.1f} -10q-2 7 -8 9',None,d,4)
    out.append(f'<g transform="rotate({-u*57.3:.1f} 30 -20)">')
    P(f'M96 -58C112 {-84+a:.1f} 136 {-96+a:.1f} 160 {-92+a*2:.1f}M84 -66C92 {-96+a:.1f} 112 {-116+a:.1f} 136 {-118+a*2:.1f}',None,d,4.4)
    P('M26 -8C18 -58 44 -84 78 -80C112 -76 126 -46 120 -10Q74 2 26 -8Z',col);P('M26 -8Q74 2 120 -10L121 -19Q76 -8 25 -18Z',l);P('M36 -46Q46 -70 70 -72',None,'#fff3d6',4,.6)
    P('M44 -20C40 -48 60 -58 80 -57C102 -55 112 -40 110 -20Q78 -12 44 -20Z','#fbf4e4')
    if o.get('eyes','open')=='open':O(72,-36,4.6,8.4,ink);O(97,-36,4.6,8.4,ink)
    else:P('M66 -34h12M91 -34h12',None,ink,4)
    O(60,-26,7,4,'#f2a58f');O(106,-26,4.6,3.6,'#f2a58f');P('M80 -25q5 6 10 0',None,ink,3);out.append('</g>')
    g.add(f'<g transform="translate({tx} {y}) scale({k} {k})">'+''.join(out)+'</g>')
figs.DRAW['bug']=bug;figs.SIZE['bug']=.80
def body(t,**o):
    kn=o.pop('kneel',0);AN['a']=4*math.sin(t*2.3);b=figs.body(t,**o);b['ant']=round(AN['a'],1)
    if kn:R=b['rig'];R['hy']+=26*kn;R['fA']=(-13-31*kn,-1.*kn);R['fB']=(13+9*kn,0.)
    return b
if __name__=='__main__':
    import cv2
    A=[('lai',body(.5,mouth='smile')),('lai',body(.7,kneel=1,armR=-1.35,armL=-1.2,handR=conch,eyes='happy',mouth='smile',tilt=-.16)),('en',body(.4,eyes='angry',mouth='frown',fR='fist')),('bu',body(.6,mouth='grin',eyes='happy')),('ye',body(.9,mouth='smile')),('min',body(.2,mouth='o',eyes='wide')),('bug',dict(up=.1))]
    I=[]
    for k,o in A:q=figs.image(k,o,1.3);I.append(q[...,[2,1,0]]+(1-q[...,3:])*np.array([.72,.84,.90],np.float32))
    I.append(I[0]*0+np.array([.72,.84,.90],np.float32));cv2.imwrite('cast.jpg',(np.vstack([np.hstack(I[:4]),np.hstack(I[4:])])*255).clip(0,255).astype(np.uint8))
