# 配音对稿：按听写的字时间找出每句起止，在句缝最安静处加停顿（只加不剪），重写 beats/story/voice
import json,re,difflib,wave,numpy as np
SR=48000; L=[l.strip() for l in open('../voice.txt') if l.strip()]
w=wave.open('../voice_raw.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
cl=lambda s:re.sub(r'[^\u4e00-\u9fff0-9]','',s.replace('+','加').replace('92','九十二'))
H=[]
for s in json.load(open('../asr.json')):
    for t,a,b in s['w']:
        t=cl(t)
        for k,c in enumerate(t): H.append((c,a+(b-a)*k/len(t),a+(b-a)*(k+1)/len(t)))
S=[];own=[]
for i,l in enumerate(L):
    for c in cl(l): S.append(c); own.append(i)
m=difflib.SequenceMatcher(None,S,[h[0] for h in H],autojunk=False); M={}
for a,b,n in m.get_matching_blocks():
    for k in range(n): M[a+k]=b+k
K=sorted(M); print('字数',len(S),'听写',len(H),'对上',len(K))
ts=lambda j,e: np.interp(j,K,[H[M[k]][1+e] for k in K])
fi=[own.index(i) for i in range(len(L))]; la=[len(own)-1-own[::-1].index(i) for i in range(len(L))]
h=480; n=len(x)//h; E=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)); E=np.convolve(E,[.25,.5,.25],'same'); db=20*np.log10(E+1e-6)
cut=[0.]
for i in range(1,len(L)):
    a,b=ts(la[i-1],1),ts(fi[i],0); mid=(a+b)/2; lo,hi=int(max(0,min(a,mid)-.16)*100),int((max(b,mid)+.16)*100); q=np.arange(lo,min(n,hi)); c=q[np.argmin(db[q]+np.abs(q/100-mid)*18)]
    thr=max(db[c]+4,-52) # 取这段安静的中间
    u=v=c
    while u>0 and db[u-1]<thr: u-=1
    while v<n-1 and db[v+1]<thr: v+=1
    cut.append(((u+v)/2+.5)/100); print(i,L[i][:10],round(cut[-1],2),'dB',round(float(db[c]),1),'静',v-u+1)
cut[3]=4.895 # 「包括天道」「雷都」连着念，手工定在「道」收尾和「雷」起音之间
cut.append(len(x)/SR)
def edge(a,b): # 句内有声的起止
    q=np.arange(int(a*100),min(n,int(b*100))); g=q[db[q]>-42]; return (g[0]/100,(g[-1]+1)/100)
ns=dict(l.split('=',1) for l in [])
src=open('timing.py').read(); PRE=eval(re.search(r'^PRE=(\{.*?\})',src,re.M).group(1)); POST=eval(re.search(r'^POST=(\{.*?\})',src,re.M).group(1))
PRE={k+3:v for k,v in PRE.items()}; POST={k+3:v for k,v in POST.items()}; PRE[0]=.25; POST.update({0:.25,1:.30,2:1.0})
out=[]; t=0.; ends=[]; C=[]; f=int(.004*SR)
nf=x[int(.02*SR):int(.25*SR)]; print('底噪',round(20*np.log10(np.sqrt((nf**2).mean())+1e-9),1))
P=np.concatenate([nf,nf[::-1]]); noise=lambda d: np.tile(P,int(d*SR/len(P))+2)[:int(d*SR)]
for i,l in enumerate(L):
    a,b=edge(cut[i],cut[i+1]); pre=a-cut[i]; post=cut[i+1]-b; ip=max(0,PRE.get(i,.08)-pre); io=max(0,POST.get(i,.10)-post)
    seg=x[int(cut[i]*SR):int(cut[i+1]*SR)].copy()
    if ip>.01 or (i and io_>.01): seg[:f]*=np.linspace(0,1,f)
    if io>.01 : seg[-f:]*=np.linspace(1,0,f)
    if i==2: k=int(.075*SR); seg[-k:]*=np.linspace(1,0,k)**.7 # 道：自然收掉
    out+=[noise(ip),seg,noise(io)]; C.append([round(t+ip+pre,2),round(t+ip+pre+(b-a)+.08,2),l]); t+=ip+len(seg)/SR+io; ends.append(t); io_=io
T=np.ceil(t*25)/25; v=np.concatenate(out); v=np.pad(v,(0,max(0,int(T*SR)-len(v)))); ends=[round(e*25)/25 for e in ends]; ends[-1]=T
o=wave.open('voice.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes()); o.close()
for i in range(len(C)-1): C[i][1]=min(C[i][1],C[i+1][0])
json.dump(dict(shots=[dict(end=e,line=l) for e,l in zip(ends,L)]),open('beats.json','w'),ensure_ascii=False); json.dump(dict(cues=C,seconds=T),open('story.json','w'),ensure_ascii=False)
F=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,round(x%1*1000)%1000)
open('voice.srt','w').write('\n'.join(f'{i+1}\n{F(a)} --> {F(b)}\n{c.rstrip("。，")}\n' for i,(a,b,c) in enumerate(C)))
print('总长',T,'加了',round(T-len(x)/SR,2)); p=0
for e,l in zip(ends,L): print(round(e-p,2),l[:12],end=' | '); p=e
