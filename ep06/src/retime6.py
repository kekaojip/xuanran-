import json,subprocess,wave,numpy as np
SR=48000; L=json.load(open('vo/align.json'))['lines']; old=json.load(open('vo/beats_old.json')); B=old['shots']
x=np.frombuffer(subprocess.run('ffmpeg -v error -i vo/in.wav -af highpass=f=75 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32).copy()
add={2:.35,8:.45,11:.2,13:.35,20:.3,23:.1,26:.2,32:.6,36:.15,43:.4,50:.25,53:.15,58:.55,59:.35,60:.4,65:.45,68:.45,74:.45,84:.45,86:.65,95:.25,96:.1,101:.15,102:.25}; hold={}
G=lambda k:L[k+1][0]-L[k][1]; nl=len(L); LEAD=.10; t=.35; S=[];place=[];ends=[];k=0
for i,b in enumerate(B):
    if b['line']:
        assert b['line']==L[k][2],(i,b['line'],L[k]); t+=add.get(i,0); S.append(t-LEAD if i else 0.); place.append(t); t+=L[k][1]-L[k][0]; ends.append(t); t+=min(G(k),.17+.36*G(k)) if k<nl-1 else 0; k+=1
    else: S.append(t-LEAD); t+=hold[i]
TOTAL=round((t+1.1)*25)/25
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
