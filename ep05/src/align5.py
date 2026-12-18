import subprocess,numpy as np,re,json
SR=16000; x=np.frombuffer(subprocess.run('ffmpeg -v error -i vo/in.wav -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,np.float32)
h=80; n=len(x)//h; e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)); e=np.convolve(e,np.ones(3)/3,'same'); db=20*np.log10(e+1e-7); D=h/SR
q=db<-38; P=[]; i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if (j-i)*D>=.07: P.append((i*D,j*D,float(db[i:j].min())))
        i=j
    i+=1
print('停顿',len(P),'开头',P[0],'结尾',P[-1],len(x)/SR)
L=[l.strip() for l in open('vo/voice.txt') if l.strip()]; U=[] # (行号, 子句, 字数, 行末?)
for i,l in enumerate(L):
    c=[s for s in re.split('[，。：？“”]',l) if s]
    for k,s in enumerate(c): U.append((i,s,len(s),k==len(c)-1))
st=P[0][1] if P[0][0]<.05 else 0.; en=P[-1][0] if P[-1][1]>len(x)/SR-.1 else len(x)/SR; Q=[p for p in P if p[0]>st+.05 and p[1]<en-.05]
S=[(0,st)]+[(a,b) for a,b,_ in Q]+[(en,en+1)]; m=len(S); N=len(U)
tot=en-st-sum(b-a for a,b in S[1:-1]); r=tot/sum(u[2] for u in U); print('每字秒',round(r,3),'子句',N)
r=.195
for it in range(4):
    INF=1e18; C=np.full((N+1,m),INF); B=np.zeros((N+1,m),int); C[0,0]=0
    for k in range(1,N+1):
        _,s,c,last=U[k-1]; exp=c*r+.06
        for j in range(k if 0 else 1,m):
            b=S[j][0]; lo=max(0,j-40); best=INF;bi=-1
            for i in range(lo,j):
                if C[k-1,i]>=INF: continue
                d=b-S[i][1]; 
                if d<=0: continue
                inner=sum(S[t][1]-S[t][0] for t in range(i+1,j)); d2=d-inner*.8
                v=C[k-1,i]+((d2-exp)/(.10+.07*exp))**2+sum(max(0,S[t][1]-S[t][0]-.10)*26 for t in range(i+1,j))
                if v<best: best=v;bi=i
            if bi>=0: pl=S[j][1]-S[j][0] if j<m-1 else .5; C[k,j]=best+(6*max(0,.32-pl) if last else 3*max(0,.16-pl)); B[k,j]=bi
    j=m-1; path=[j]
    for k in range(N,0,-1): j=B[k,j]; path.append(j)
    path=path[::-1]; dur=np.array([S[path[k+1]][0]-S[path[k]][1] for k in range(N)]); ch=np.array([u[2] for u in U]); r=float(np.median((dur-.06)/ch)); 
print('代价',C[N,m-1],'r',round(r,3))
T=[(S[path[k]][1],S[path[k+1]][0]) for k in range(N)]
out=[]
for i,l in enumerate(L): ks=[k for k in range(N) if U[k][0]==i]; out.append((T[ks[0]][0],T[ks[-1]][1],l))
z=(dur-.06)/ch/r
for k in range(N):
    if z[k]>1.35 or z[k]<.72: print('可疑',U[k][0],U[k][1],round(T[k][0],2),round(dur[k],2),round(z[k],2))
g=[out[i+1][0]-out[i][1] for i in range(len(L)-1)]; print('句间停顿',np.percentile(g,[5,25,50,75,95]).round(2)); 
json.dump(dict(lines=out,clauses=[(U[k][0],U[k][1],*T[k]) for k in range(N)]),open('vo/align.json','w'),ensure_ascii=False)
for i,(a,b,l) in enumerate(out): print(i,f'{a:.2f}-{b:.2f}',round((b-a)/len(l),3),round(g[i],2) if i<len(L)-1 else '',l[:14])
