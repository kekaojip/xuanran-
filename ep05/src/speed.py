from kit import *
import film
from film import SH
out=[]
for i,s in enumerate(SH):
    sec=s['t1']-s['t0']; n=int(sec*25); v=[]
    def P(c): return [proj(c,x,1.2,z) for x,z in ((-1.5,7.6),(1.5,7.6),(0,12))] if s['set']!='HL' else [proj(c,x,1.,3.) for x in (-.6,.6)]
    for k in range(n-1):
        a,b=P(track(s,s['t0']+k/25)[0]),P(track(s,s['t0']+(k+1)/25)[0]); v.append(max(math.hypot(p[0]-q[0],p[1]-q[1]) for p,q in zip(a,b)))
    v=np.array(v); k=int(v.argmax()); fast=(v>11).sum(); print(i,s['b'],s['set'],'最快',round(v.max(),1),'px/帧 @',round(s['t0']+k/25,1),'超11的帧',fast)
