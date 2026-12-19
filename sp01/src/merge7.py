# 把补录的结尾接进原来的配音：第84句起换成新的21句，后面的旧句顺延7号，原第105句换成新录的「跑了」
import json,subprocess,wave,numpy as np
rd=lambda p:np.frombuffer(subprocess.run(f'ffmpeg -v error -i {p} -ac 1 -ar 24000 -f s16le -'.split(),capture_output=True).stdout,np.int16)
a=rd('vo_v1/in.wav'); b=rd('vo2/vo/in.wav'); off=len(a)/24000+1
w=wave.open('vo/in.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(np.concatenate([a,np.zeros(24000,np.int16),b]).tobytes()); w.close()
O=json.load(open('vo_v1/align.json'))['lines']; N=json.load(open('vo2/vo/align.json'))['lines']; n=lambda i:[N[i][0]+off,N[i][1]+off,N[i][2]]
gO=lambda k:O[k+1][0]-O[k][1] if k<len(O)-1 else .5; gN=lambda k:N[k+1][0]-N[k][1]
L=O[:84]+[n(i) for i in range(21)]+O[98:105]+[n(21)]+O[106:]; G=[gO(k) for k in range(84)]+[gN(i) for i in range(20)]+[gO(97)]+[gO(k) for k in range(98,105)]+[gO(105)]+[gO(k) for k in range(106,len(O))]
assert len(L)==len(G)==118; json.dump(dict(lines=L,gap=G),open('vo/align.json','w'),ensure_ascii=False); open('vo/voice.txt','w').write('\n'.join(l[2] for l in L)+'\n')
d=json.load(open('vo_v1/beats_old.json')); B=d['shots']; assert len(B)==111,len(B); mk=lambda l,b:dict(b,line=l[2]); B=B[:84]+[mk(L[i],B[84]) for i in range(84,105)]+B[98:]; B[112]=mk(L[112],B[112]); d['shots']=B; json.dump(d,open('vo/beats_old.json','w'),ensure_ascii=False,indent=1)
