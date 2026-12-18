import json,subprocess,wave,numpy as np
SR=48000; L=json.load(open('vo/align.json'))['lines']; old=json.load(open('vo/beats_old.json')); B=old['shots']
x=np.frombuffer(subprocess.run('ffmpeg -v error -i vo/in.wav -af highpass=f=75 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32).copy()
add={4:.2,10:.25,16:.25,19:.25,26:.35,30:.35,33:.35,35:.15,36:.35,40:.6,44:.2,46:.15,52:.25,54:.15,55:.1,57:.35,59:.15,61:.2,65:.2,68:.15,70:.15,71:.1,74:.1,77:.2,79:.35,80:.1,82:.1,83:.1,85:.1,87:.35,88:.7,93:.15,98:.4,100:.55,104:.55,107:.15,109:.15,110:.2}; hold={}
G=lambda k:L[k+1][0]-L[k][1]; nl=len(L); LEAD=.10; t=.35; S=[];place=[];ends=[];k=0
for i,b in enumerate(B):
    if b['line']:
        assert b['line']==L[k][2],(i,b['line'],L[k]); t+=add.get(i,0); S.append(t-LEAD if i else 0.); place.append(t); t+=L[k][1]-L[k][0]; ends.append(t); t+=min(G(k),.17+.36*G(k)) if k<nl-1 else 0; k+=1
    else: S.append(t-LEAD); t+=hold[i]
TOTAL=round((t+1.6)*25)/25
for i in range(len(B)): B[i]['end']=round((S[i+1] if i<len(B)-1 else TOTAL)*25)/25
json.dump(old,open('beats.json','w'),ensure_ascii=False,indent=1); v=np.zeros(int(TOTAL*SR)+SR,np.float32)
for k,t0 in enumerate(place):
    a=max(0,L[k][0]-min(.07,G(k-1)/2 if k else .07)); b=L[k][1]+(min(.14,G(k)/2) if k<nl-1 else .3); s=x[int(a*SR):int(b*SR)].copy(); f=int(.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); p=int((t0-(L[k][0]-a))*SR); v[p:p+len(s)]+=s
o=wave.open('voice.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(v[:int(TOTAL*SR)],-1,1)*32767).astype(np.int16).tobytes()); o.close()
st=json.load(open('vo/story_old.json')); cu=[]
for k,t0 in enumerate(place): n=place[k+1]-.04 if k<nl-1 else TOTAL-.3; e=min(ends[k]+.3,n); e=n if n-e<.35 and k<nl-1 else e; cu.append([round((t0-.04)*25)/25,round(e*25)/25,L[k][2]])
st['cues']=cu; st['seconds']=TOTAL; json.dump(st,open('story.json','w'),ensure_ascii=False)
F=lambda s:f'{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(round(s%1*1000)):03d}'
open('voice.srt','w').write('\n'.join(f'{i+1}\n{F(a)} --> {F(b)}\n{c}\n' for i,(a,b,c) in enumerate(cu))); print('总长',TOTAL,TOTAL*25)
