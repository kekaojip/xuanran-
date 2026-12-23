# 按配音重排：小句的真实起止 → beats.json（带句内对照表 map）、story.json、voice.srt、vo/voice.wav、mouth.npz
import json,re,wave,subprocess,numpy as np
SR=48000; A=json.load(open('vo/align.json'))['clauses']; C=[[] for _ in range(48)]
for i,s,a,b in A: C[i].append([s,a,b])
def fix(i,t): 
    assert len(C[i])==len(t),i
    for c,(a,b) in zip(C[i],t): c[1],c[2]=a,b
fix(8,[(40.82,41.69),(41.86,43.44),(43.63,44.80)]); fix(9,[(45.06,46.01),(46.31,47.45),(47.64,48.50),(48.78,49.21),(49.34,50.16)]); fix(10,[(50.42,51.60),(51.79,52.88)])
fix(11,[(53.19,54.53),(54.75,55.82),(56.08,57.18),(57.47,57.95)]); fix(12,[(58.23,59.10),(59.13,60.38),(60.56,60.87),(61.08,62.44)])
fix(30,[(137.98,138.98),(139.07,139.82),(140.0,140.58)]); fix(31,[(140.72,141.57),(141.79,143.09)]); C[32][0][1]=143.62
L=[l.strip() for l in open('vo/voice.txt') if l.strip()]
# 换场、要紧的地方多停一会儿
GAP={2:.25,4:.35,10:.5,12:.55,13:.25,15:.25,18:.5,23:.4,28:1.1,33:.7,36:.45,38:.15,39:.7,41:.6,44:.95,45:.55,46:.2}
t=.55; off=[]; S=[]
for i in range(48): off.append(t-C[i][0][1]); g=(C[i+1][0][1]-C[i][-1][2]) if i<47 else 0; t+=C[i][-1][2]-C[i][0][1]+g+GAP.get(i,0); S.append(t-.08)
TOTAL=round((t+2.9)*25)/25; S[-1]=TOTAL; S=[round(x*25)/25 for x in S]
N=[[(s,a+off[i],b+off[i]) for s,a,b in C[i]] for i in range(48)]
# 旧稿每个小句在旧时间里占的比例 ↔ 新稿对应的小句
OL=[l.strip() for l in open('vo/voice_old.txt') if l.strip()]; OB=[b['end'] for b in json.load(open('vo/beats_old.json'))['shots']]
PAIR={1:[(0,0),(1,1),(2,2),(4,3)],3:[(0,0),(2,1),(3,2)],12:[(0,0),(1,1),(2,2)],13:[(0,0)],17:[(0,0),(1,2),(2,3),(3,4),(4,5)],19:[(0,0),(2,1),(4,2)],46:[(0,0),(2,1)]}
OG={2:.4,4:.4,10:.6,12:.6,15:.5,18:.6,23:.5,28:1.3,33:.8,36:.5,38:.4,39:.8,41:.7,44:1.1,45:.6,47:2.8}
sh=[]
for i in range(48):
    P=re.findall(r'[^，。？]+',OL[i]); a=OB[i-1] if i else .0; lead=.6 if i==0 else 0.; b=OB[i]; n=[len(x) for x in P]; sp=b-a-lead-.22-OG.get(i,0); cum=np.cumsum([0]+n)/sum(n)*sp+lead
    na=S[i-1] if i else 0.; d=S[i]-na; pr=PAIR.get(i,[(k,k) for k in range(min(len(P),len(N[i])))]); m=[(0.,0.)]
    for o,k in pr:
        of,nf=cum[o]/(b-a),(N[i][k][1]-na)/d
        if of>m[-1][0]+.02 and nf>m[-1][1]+.01: m.append((of,nf))
    of,nf=cum[-1]/(b-a),(N[i][-1][2]-na)/d
    if of<.985 and nf<.985 and of>m[-1][0]+.02 and nf>m[-1][1]+.01: m.append((of,nf))
    m.append((1.,1.)); sh.append(dict(end=S[i],line=L[i],map=[[round(float(x),4),round(float(y),4)] for x,y in m]))
json.dump(dict(shots=sh),open('beats.json','w'),ensure_ascii=False,indent=0)
# 字幕：小句拼到 19 字以内，断在真的停顿上
from itertools import combinations
Q=[]
for i in range(48):
    P=N[i]; n=len(P); best=None
    for k in range(n):
        for c in combinations(range(1,n),k):
            q=(0,)+c+(n,); X=['，'.join(p[0] for p in P[u:v]) for u,v in zip(q,q[1:])]
            if max(map(len,X))<=19:
                s=(sum(len(x)**2 for x in X),q,X)
                if best is None or s<best: best=s
        if best: break
    _,q,X=best
    if i==16: q=(0,2,5); X=['，'.join(p[0] for p in P[u:v]) for u,v in zip(q,q[1:])]; X[0]='韩立说，向师兄？'
    for x,u,v in zip(X,q,q[1:]):
        if '？' in L[i]: x=(x+'？') if L[i].endswith('？') and v==n else x.replace('向师兄，','向师兄？')
        Q.append([P[u][1]-.05,P[v-1][2],x])
for k,(a,b,x) in enumerate(Q): nx=Q[k+1][0] if k<len(Q)-1 else TOTAL-.7; Q[k]=[round(a,2),round(min(nx,b+.45) if nx-b>.6 else nx,2),x]
json.dump(dict(cues=Q,seconds=TOTAL),open('story.json','w'),ensure_ascii=False,indent=0)
f=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,round(x%1*1000)%1000); open('voice.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{c}\n' for i,(a,b,c) in enumerate(Q)))
# 原配音只在句子之间加停顿
x=np.frombuffer(subprocess.run('ffmpeg -v error -i pei.mp3 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32); v=np.zeros(int(TOTAL*SR)+SR,np.float32)
for i in range(48):
    a=C[i][0][1]-(min(.12,(C[i][0][1]-C[i-1][-1][2])/2) if i else .2); b=C[i][-1][2]+(min(.16,(C[i+1][0][1]-C[i][-1][2])/2) if i<47 else .25); s=x[int(a*SR):int(b*SR)].copy(); h=int(.01*SR); s[:h]*=np.linspace(0,1,h); s[-h:]*=np.linspace(1,0,h); p=int((a+off[i])*SR); v[p:p+len(s)]+=s
w=wave.open('vo/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(v[:int(TOTAL*SR)],-1,1)*32767).astype(np.int16).tobytes()); w.close()
# 云上分段的切点跟着挪
def warp(T):
    i=next(k for k in range(48) if T<=OB[k]+1e-6); a=OB[i-1] if i else 0; f=(T-a)/(OB[i]-a); m=sh[i]['map']; na=S[i-1] if i else 0; return na+(S[i]-na)*float(np.interp(f,*zip(*m)))
c=[int(k) for k in open('vo/cuts_old.txt').read().split()]; open('cuts.txt','w').write('\n'.join(str(round(warp(k/25)*25)) for k in c)+'\n')
print(TOTAL,TOTAL*25,len(Q),max(len(q[2]) for q in Q)); 
for i in range(48): a=OB[i-1] if i else 0; na=S[i-1] if i else 0; print(i,round(OB[i]-a,1),'→',round(S[i]-na,1),end='; ')
