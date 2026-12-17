import json,subprocess,numpy as np
SR=48000; al=json.load(open('vo/align.json')); L=al['lines']; old=json.load(open('vo/beats_old.json')); B=old['shots']
x=np.frombuffer(subprocess.run('ffmpeg -v error -i vo/in.wav -af highpass=f=75 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32).copy()
b2l={}; k=0
for i,b in enumerate(B):
    if b['line']: assert b['line'].strip('。，')==L[k][2].strip('。，'),(i,b['line'],L[k][2]); b2l[i]=k; k+=1
sil=[i for i,b in enumerate(B) if not b['line']]; print('没台词的段',sil)
# 句前多停多久（换场、要看动作的地方）
add={i:0. for i in range(len(B))}
for b,v in {8:.25,9:.6,19:.7,39:.7,46:.75,54:.6,57:.2,58:.5,60:.75,63:.6,79:.7,84:.7,86:.75,23:1.25,48:.45,52:.35,83:.35,93:.3}.items(): add[b]=v
hold={68:2.6,74:2.9} # 没台词的两段
LEAD=.12; gap=lambda k:L[k+1][0]-L[k][1]
def plan():
    t=.35; S={}; ends={}; place=[]
    for i,b in enumerate(B):
        if i in b2l:
            k=b2l[i]; t+=add[i]; S[i]=t-LEAD if i else 0.; place.append((k,t)); t+=L[k][1]-L[k][0]; ends[k]=t; t+=gap(k) if k<91 else 0
        else: S[i]=t-LEAD; t+=hold[i]
    return S,ends,place,t
# 让三十五秒正好走完时，刚念完「拔出来了」
S,ends,_,_=plan(); need=S[65]+35.04-(ends[b2l[75]]-.30); print('还差',round(need,2))
w={66:.5,67:.6,68:1.4,69:.5,70:.8,71:.8,72:.7,73:.9,74:1.4,75:.6}; s_=sum(w.values())
for b,v in w.items():
    if b in hold: hold[b]+=need*v/s_
    else: add[b]+=need*v/s_
S,ends,place,t=plan(); print('核对',round(S[65]+35.04-ends[b2l[75]],2),{b:round(hold[b],2) for b in hold},{b:round(add[b],2) for b in w if b in add and b not in hold})
TOTAL=round((ends[91]+2.6)*25)/25; n=len(B)
for i in range(n): B[i]['end']=round((S[i+1] if i<n-1 else TOTAL)*25)/25
json.dump(old,open('vo/beats.json','w'),ensure_ascii=False,indent=1)
v=np.zeros(int(TOTAL*SR)+SR,np.float32)
for k,t0 in place:
    a=max(0,(L[k][0]-min(.08,(gap(k-1)/2 if k else .2)))); b=L[k][1]+(min(.16,gap(k)/2) if k<91 else .3); s=x[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); p=int((t0-(L[k][0]-a))*SR); v[p:p+len(s)]+=s
import wave; o=wave.open('vo/voice.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(v[:int(TOTAL*SR)],-1,1)*32767).astype(np.int16).tobytes()); o.close()
st=json.load(open('../out3/story.json')); cu=[]
for j,(k,t0) in enumerate(place):
    e=ends[k]+.30; e=min(e,place[j+1][1]-.04) if j<91 else e+.8; e=place[j+1][1]-.04 if j<91 and place[j+1][1]-e<.35 else e; cu.append([round((t0-.04)*25)/25,round(e*25)/25,st['cues'][k][2]])
st['cues']=cu; st['seconds']=TOTAL; json.dump(st,open('vo/story.json','w'),ensure_ascii=False)
F=lambda s:f'{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(round(s%1*1000)):03d}'
open('vo/voice.srt','w').write('\n'.join(f'{i+1}\n{F(a)} --> {F(b)}\n{c}\n' for i,(a,b,c) in enumerate(cu))); print('总长',TOTAL,TOTAL*25)
