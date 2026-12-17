"""先把所有贴图画好，免得两个进程抢着画同一张"""
from kit import *
import film
for k in SETS3: w,S=SETS3[k][0](); film.handg(S); film.extra(S); hlthings(S); SETS3[k][1](w,S,look_at(0,1.5,0,0,1.5,5)); print(k,flush=True)
film.kit_step(); film.glowt(); film.render_mem()
