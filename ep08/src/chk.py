import sys; sys.argv=[sys.argv[0],'x']+sys.argv[1:]
import film,cv2,numpy as np
# 每个镜头按几个比例抽帧：chk.py 文件 起镜 止镜 比例…
fn,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); I=[]
for s in film.SH[a:b]:
    d=s['t1']-s['t0']; n=max(2,round(d/2.6)) if len(sys.argv)<6 else int(sys.argv[5])
    for k in range(n): t=s['t0']+d*(k+.5)/n; q=cv2.resize(film.frame(t),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{s['b']}:{t:.1f}",(500,30),0,.7,(0,0,255),2); I.append(q)
while len(I)%3: I.append(np.zeros((360,640,3),np.uint8))
cv2.imwrite(fn,np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]),[1,84])
