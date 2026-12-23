import json,re
L=[l.strip() for l in open('../voice.txt') if l.strip()]
PRE={5:.3,8:.25,13:.2,14:.3,17:.35,20:.3,24:.35,27:.2,33:.4,35:.9,37:.6}
POST={1:.45,3:.1,7:.2,12:.55,13:.25,14:.3,15:.35,16:.35,18:.7,19:.45,23:.4,25:.3,26:.3,27:.35,28:.45,30:.7,32:.25,33:.2,34:1.5,35:.45,36:.75,38:.3,39:2.4}
OFF=3; PRE={k+OFF:v for k,v in PRE.items()}; POST={k+OFF:v for k,v in POST.items()}; PRE[0]=.25; POST.update({0:.25,1:.35,2:.95})
t=0;S=[];C=[]
for i,l in enumerate(L):
    n=len(re.sub('[，。！？“”、]','',l)); p=len(re.findall('[，。！？]',l))-1
    a=t+PRE.get(i,.06); b=a+n/5.6+.15*max(0,p)+.12; C.append([round(a,2),round(b+.1,2),l]); t=round((b+POST.get(i,.12))*25)/25; S.append(dict(end=t,line=l))
json.dump(dict(shots=S),open('beats.json','w'),ensure_ascii=False); json.dump(dict(cues=C,seconds=t),open('story.json','w'),ensure_ascii=False); print(t)
F=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,round(x%1*1000)%1000)
open('voice.srt','w').write('\n'.join(f'{i+1}\n{F(a)} --> {F(b)}\n{c.rstrip("。，")}\n' for i,(a,b,c) in enumerate(C)))
