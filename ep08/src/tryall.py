import sys,cv2,numpy as np,film,lib6,kit,traceback
k=int(sys.argv[1]); I=[]
for n,s in list(enumerate(kit.SH))[k::2]:
    for u in (.35,.8):
        t=s['t0']+(s['t1']-s['t0'])*u
        try: q=cv2.resize(lib6.frame(t),(480,270),interpolation=cv2.INTER_AREA).copy()
        except Exception: print('出错',n,s['b'],s['set'],u); traceback.print_exc(); q=np.zeros((270,480,3),np.uint8)
        cv2.putText(q,f"{n} {s['set']} {t:.0f}",(330,20),0,.5,(0,0,255),1); I.append(q)
while len(I)%5: I.append(I[0]*0)
cv2.imwrite(f'all{k}.jpg',np.vstack([np.hstack(I[j:j+5]) for j in range(0,len(I),5)]))
