# 番外：标尺图、开头四张、每个镜头一帧的接触表
set -e
python3 setxw.py 尺 && cp 标尺图.jpg "$OUT/"
python3 sp.py at "$OUT/开头四张.jpg" 1.5 3.7 5.4 7.4
python3 sp.py mid "$OUT/接触表_中间.jpg" .6
ls -la "$OUT"
# 0911
