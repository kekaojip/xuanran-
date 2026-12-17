import cv2,numpy as np,sys,glob
for s in sorted(glob.glob('outb/s??.ok')):
    b=int(s[6:8]); 
    if len(sys.argv)>1 and b<int(sys.argv[1]): continue
    c=cv2.VideoCapture(s[:-3]+'.mp4'); p=None; d=[]
    while 1:
        ok,f=c.read()
        if not ok: break
        g=cv2.cvtColor(cv2.resize(f,(480,270)),cv2.COLOR_BGR2GRAY)
        if p is not None: d.append(float(cv2.absdiff(g,p).mean()))
        p=g
    d=np.array(d+[0]); r=[]; i=0
    while i<len(d):
        if d[i]>19:
            j=i
            while j<len(d) and d[j]>19: j+=1
            r.append((round((b*346+i)/25,1),j-i,round(d[i:j].max()))); i=j
        i+=1
    print(b,r)
