# -*- coding: utf-8 -*-
"""古建小饰件：鸱吻、脊兽、卷云纹"""
from ink import *
r=np.random.RandomState(9)
WD=dict(l='#4b2c22',a='#8d5a40',b='#6d4231',c='#b98a63') # 木头：线、亮、暗、高光
TL=dict(a='#6f8d8c',b='#4d6b6e',l='#23393e',h='#b9cfc4') # 青瓦
def lerp(a,b,n): return np.asarray(a)+(np.asarray(b)-np.asarray(a))*np.linspace(0,1,n)[:,None]
def beast(g,p,h,c,lc,fl=1): # 脊兽小影子
    T=lambda x,y:(p[0]+fl*x*h,p[1]+y*h); g.shp(cr('-.3,0! -.34,-.5 -.16,-.75 -.2,-1 .02,-.92 .3,-.8 .22,-.62 .3,-.3 .34,0!',2,True,T),c,1.1,lc); g.ln(cr('-.3,-.3 -.5,-.6 -.42,-.95',2,T=T),1.4,lc,.95,.1,.5)
def chiwen(g,p,h,fl,c,lc): # 鸱吻：尾巴卷上去
    T=lambda x,y:(p[0]+fl*x*h,p[1]+y*h)
    g.shp(cr('-.10,.05! .42,.05! .40,-.22 .52,-.48 .42,-.82 .12,-1.0 -.18,-.92 -.26,-.72 -.10,-.62 .04,-.74 .12,-.62 .02,-.46 -.14,-.34 -.28,-.22 -.22,-.06',2,True,T),c,1.7,lc)
    for q in ('.30,-.04 .28,-.3 .38,-.5 .28,-.76','.18,-.06 .16,-.26 .26,-.46 .20,-.64','.06,-.08 .04,-.22 .12,-.36','-.12,-.14 -.02,-.2 .04,-.16'): g.ln(cr(q,2,T=T),1,lc,.8)
    g.fill(np.array([T(-.1+.03*math.cos(t),-.24+.03*math.sin(t)) for t in np.linspace(0,6.28,9)]),lc)
def cloudscroll(g,x,y,s,c,w=1.3,fl=1):
    T=lambda a,b:(x+fl*a*s,y+b*s); g.ln(cr('-1,.2 -.5,.1 -.2,-.3 .2,-.35 .4,0 .15,.22 -.05,.05 .08,-.08',2,T=T),w,c,.9,.2,.3); g.ln(cr('.4,0 .7,.2 1.1,.1',2,T=T),w*.8,c,.9,.1,.6)
