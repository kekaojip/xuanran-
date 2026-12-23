import re,json
L=[l.strip() for l in open('voice.txt') if l.strip()]
GAP={2:.4,4:.4,10:.6,12:.6,15:.5,18:.6,23:.5,28:1.3,33:.8,36:.5,38:.4,39:.8,41:.7,44:1.1,45:.6,47:2.8}
def cut(P): # 断句：条数最少，长短最匀
    from itertools import combinations
    n=len(P)
    for k in range(n):
        B=[]
        for c in combinations(range(1,n),k):
            q=(0,)+c+(n,); X=[''.join(P[i:j]) for i,j in zip(q,q[1:])]
            if max(len(x.rstrip('，')) for x in X)<=19: B.append((sum(len(x)**2 for x in X),-len(X[0]),X))
        if B: return min(B)[2]
    raise Exception(P)
t=.6; S=[]; Q=[]
for i,l in enumerate(L):
    n=len(re.sub(r'\W','',l)); d=n/5.35+.08*l.count("，"); P=re.split(r'(?<=[，？])',l.rstrip('。')); C=cut(P)
    a=t
    for c in C: m=len(re.sub(r'\W','',c)); b=a+d*m/n; Q.append([round(a,2),round(b+(.12 if c is C[-1] else 0),2),c.rstrip('，')]); a=b
    t+=d+.22+GAP.get(i,0); S.append(dict(end=round(t*25)/25,line=l))
S[0]['end']=S[0]['end']
json.dump(dict(shots=S),open('beats.json','w'),ensure_ascii=False,indent=0); json.dump(dict(cues=Q,seconds=S[-1]['end']),open('story.json','w'),ensure_ascii=False,indent=0)
f=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,round(x%1*1000)%1000); open('voice.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{c}\n' for i,(a,b,c) in enumerate(Q)))
for i,s in enumerate(S): print(i,round((S[i-1]['end'] if i else 0),1),s['line'][:22])
print(S[-1]['end'],max(len(q[2]) for q in Q))
