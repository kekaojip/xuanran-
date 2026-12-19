# 番外样帧：标尺图、全景、开头一镜的四张静帧和 8 秒无声小样
set -e
python3 setxw.py 尺 && cp 标尺图.jpg "$OUT/"
python3 setxw.py 全 && cp 全景.jpg "$OUT/"
python3 sp.py one "$OUT/开头" 1.5 3.7 5.4 7.4
python3 sp.py at "$OUT/开头四张.jpg" 1.5 3.7 5.4 7.4
python3 sp.py seg 0 206 v8 && cp v8.mp4 "$OUT/开头8秒_无声.mp4"
ls -la "$OUT"
# 0834
