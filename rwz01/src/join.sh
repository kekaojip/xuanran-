set -e
ls seg/??.mp4 | sed "s/.*/file '&'/" > a.txt; ls seg/??_clean.mp4 | sed "s/.*/file '&'/" > b.txt
python3 sfx_xz.py
OE=$(python3 -c "import json;print(json.load(open('beats.json'))['shots'][-1]['end'])")
# 没有配音：效果 -3dB、环境 -13dB，总响度 -18
ffmpeg -v error -y -i sfx.wav -i amb.wav -filter_complex "[0]volume=-3dB,apad=pad_dur=3[a];[1]volume=-13dB,apad=pad_dur=3[b];[a][b]amix=2:normalize=0,alimiter=limit=.95,loudnorm=I=-18:TP=-1.5,atrim=0:$OE" -ar 48000 -ac 2 mix.wav
for v in film film_clean; do L=$([ $v = film ] && echo a.txt || echo b.txt); ffmpeg -v error -y -f concat -safe 0 -i $L -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $v.mp4; done
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of compact film.mp4; ls -la *.mp4
mkdir -p ../../out; for f in film film_clean; do split -b 80m -d -a 1 $f.mp4 ../../out/$f.mp4.; done; cp ../voice.srt mix.wav ../../out/
