set -e
# 只换开头：新开头 + 定版成片（out 分支 588188f）从第 1142 帧（45.68 秒）起原样接上
ls seg/??.mp4 | sed "s/.*/file '&'/" > a.txt; ls seg/??_clean.mp4 | sed "s/.*/file '&'/" > b.txt
python3 sfx_open.py
OE=$(python3 -c "import json;print(json.load(open('beats.json'))['shots'][-1]['end'])")
ffmpeg -v error -y -i voice.flac -i sfx.wav -i amb.wav -filter_complex "[0]aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=3,asplit=2[v][k];[1]aresample=48000,volume=-7.5dB,apad=pad_dur=3[a];[2]aresample=48000,volume=-22dB,apad=pad_dur=3[b];[a][b]amix=2:normalize=0[e];[e][k]sidechaincompress=threshold=0.05:ratio=2.8:attack=20:release=200[d];[v][d]amix=2:normalize=0:duration=longest,alimiter=limit=.95,loudnorm=I=-15:TP=-1.5,atrim=0:$OE" -ar 48000 -ac 2 open_a.wav
git fetch -q origin out; git show 588188f:film.mp4.0 >/dev/null
mkdir -p old; for f in film film_clean; do for i in 0 1 2 3 4; do git show 588188f:$f.mp4.$i > old/$f.mp4.$i 2>/dev/null || rm -f old/$f.mp4.$i; done; cat old/$f.mp4.? > old/$f.mp4; done
ffmpeg -v error -y -ss 45.68 -i old/film.mp4 -vn -ac 2 -ar 48000 body_a.wav
ffmpeg -v error -y -i open_a.wav -i body_a.wav -filter_complex "[0][1]concat=n=2:v=0:a=1" -ar 48000 mix.wav
for v in film film_clean; do
  L=$([ $v = film ] && echo a.txt || echo b.txt)
  ffmpeg -v error -y -f concat -safe 0 -i $L -c copy -an open_$v.mp4
  ffmpeg -v error -y -ss 45.68 -i old/$v.mp4 -an -c:v libx264 -preset veryfast -crf 20 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -r 25 body_$v.mp4
  printf "file 'open_$v.mp4'\nfile 'body_$v.mp4'\n" > c_$v.txt
  ffmpeg -v error -y -f concat -safe 0 -i c_$v.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $v.mp4
done
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of compact film.mp4; ls -la *.mp4
mkdir -p ../../out; for f in film film_clean; do split -b 80m -d -a 1 $f.mp4 ../../out/$f.mp4.; done; cp ../voice.srt ../../out/
