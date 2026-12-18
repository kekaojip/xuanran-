# ab.py new|old sheet 图 秒… | film 文件 起 止
import sys,os,subprocess,cv2,numpy as np,time
m,a,out,*r=sys.argv[1:]
if m=='old': os.environ['OLD']='1'
import film,lib6,world
if a=='sheet':
    I=[cv2.resize(lib6.frame(float(x)),(640,360),interpolation=cv2.INTER_AREA).copy() for x in r]
    while len(I)%4: I.append(I[-1]*0)
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]))
else:
    n0,n1=round(float(r[0])*25),round(float(r[1])*25); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE); t=time.time()
    for n in range(n0,n1): p.stdin.write(lib6.frame(n/25).tobytes())
    p.stdin.close(); p.wait(); print('每帧',(time.time()-t)/(n1-n0))
