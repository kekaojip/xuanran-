# -*- coding: utf-8 -*-
"""真录音效：put('脚步_石板', 秒, 音量)，同名的几个录音自动轮着用，不会每步都一个声。
样例是10秒样片 demo10.py 的整条音效：python3 realsfx.py → dsfx.wav、damb.wav"""
import glob,os,subprocess,wave,numpy as np
SR=48000; D=next(p for p in (os.environ.get('SOUNDS',''),'sounds','../sounds') if p and os.path.isdir(p)); _c={}; _n={}
N={'脚步_石板': 'step_stone', '脚步_木地板': 'step_wood', '脚步_草地': 'step_grass', '脚步_泥地': 'step_dirt', '挥动': 'swish', '拔刀': 'draw_knife', '刀划': 'slice', '刀砍木头': 'chop', '拳打中_重': 'punch_heavy', '拳打中_轻': 'punch_light', '身体倒地': 'body_fall', '软东西落地': 'soft_drop', '木头_重': 'wood_heavy', '木头_中': 'wood_mid', '木板震': 'plank', '铁器_重': 'metal_heavy', '铁器_轻': 'metal_light', '碎裂': 'shatter', '石头砸': 'rock', '瓷碗': 'bowl', '钟': 'bell', '布料': 'cloth', '衣服摩擦': 'rustle', '腰带皮革': 'leather', '翻书': 'book', '纸': 'paper', '钱币灵石': 'coins', '开门': 'door_open', '关门': 'door_close', '木头吱呀': 'creak', '门闩': 'latch', '铁锅': 'pot', '喝水': 'drink', '火': 'fire', '环境_户外': 'amb_outdoor', '环境_鸟叫': 'amb_birds'} # 中文名 → 文件名
def snd(n,k=None): # k 指定第几个，不写就轮换
    fs=sorted(glob.glob(f'{D}/{N[n]}_[0-9]*.ogg')); assert fs,'没有这个声音：'+n
    if k is None: k=_n.get(n,0); _n[n]=k+1
    f=fs[k%len(fs)]
    if f not in _c: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(); x=x[(np.abs(x)>.02*np.abs(x).max()).argmax():]; _c[f]=x/(np.abs(x).max()+1e-6) # 剪掉前面的空白，落点才准
    return _c[f]
class Track:
    def __init__(s,sec): s.sec=sec; s.x=np.zeros(int((sec+4)*SR),np.float32)
    def put(s,n,t,g=1.,rate=1.,k=None): # rate 小于 1 更低沉、更长
        x=snd(n,k) if isinstance(n,str) else n; x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x).astype(np.float32); a=max(0,int(t*SR)); x=x[:len(s.x)-a]; s.x[a:a+len(x)]+=x*g
    def steps(s,n,a,b,gap=.33,g=.5):
        for i in range(int((b-a)/gap)): s.put(n,a+.05+i*gap,g)
    def save(s,p): x=s.x[:int(s.sec*SR)]; x=x/max(1,np.abs(x).max()/.95); w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
if __name__=='__main__':
    from kit import T
    S=Track(10.4); A=Track(10.4); p=S.put
    p('挥动',.03,.9,.55); p('拔刀',.02,.35); p('纸',.10,.35); p('木板震',.46,1.,.85); p('木头_重',.46,1.); p('刀砍木头',.45,.8); p('铁器_轻',.48,.22); p('布料',.36,.5)
    z=T(1,.18); p('身体倒地',z,1.); p('木头_中',z,.75,.8); d=T(1,.45); p('软东西落地',d+.39,.75); p('软东西落地',d+.575,.4); p('软东西落地',d+.74,.2)
    S.steps('脚步_泥地',T(1,.95),T(2,.5)); p('挥动',T(4,.1),.28,.5)
    for i in range(3): t=T(4,.55)+i*.5; p('布料',t,.55); p('挥动',t+.05,.4,.8); p('衣服摩擦',t+.25,.28)
    A.put('环境_户外',0,.5); A.put('环境_鸟叫',0,.5); S.save('dsfx.wav'); A.save('damb.wav'); print('ok')
