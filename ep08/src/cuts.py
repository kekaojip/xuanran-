# 按难度切 20 份：演武坪（人群+好感条）每帧约慢 3.5 倍，切细一点
import json; B=json.load(open('beats.json'))['shots']; N=round(B[-1]['end']*25); st=round(B[273]['end']*25)
w=[3.5 if i>=st else 1. for i in range(N)]; tot=sum(w); cut=[0]; acc=0
for i in range(N):
    acc+=w[i]
    if acc>=tot*len(cut)/20 and len(cut)<20: cut.append(i+1)
cut.append(N); open('cuts.txt','w').write('\n'.join(map(str,cut))+'\n'); print(cut)
