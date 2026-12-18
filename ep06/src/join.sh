set -e
ls seg/??.mp4 | sed "s/.*/file '&'/" > a.txt; ls seg/??_clean.mp4 | sed "s/.*/file '&'/" > b.txt
python3 sfx.py
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 voice.flac) # 三轨都垫 3 秒再裁回原长，不然压低环节会吃掉片尾
# 有配音：音效和环境声跟着人声自动压低
ffmpeg -v error -y -i voice.flac -i sfx.wav -i amb.wav -filter_complex "[0]aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=3,asplit=2[v][k];[1]aresample=48000,volume=-7.5dB,apad=pad_dur=3[a];[2]aresample=48000,volume=-22dB,apad=pad_dur=3[b];[a][b]amix=2:normalize=0[e];[e][k]sidechaincompress=threshold=0.05:ratio=2.8:attack=20:release=200[d];[v][d]amix=2:normalize=0:duration=longest,alimiter=limit=.95,loudnorm=I=-15:TP=-1.5,atrim=0:$D,afade=t=out:st=$(python3 -c "print($D-0.8)"):d=0.8" -ar 48000 mix.wav
ffmpeg -v error -y -f concat -safe 0 -i a.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film.mp4
ffmpeg -v error -y -f concat -safe 0 -i b.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film_clean.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of compact film.mp4; ls -la *.mp4
mkdir -p ../../out; for f in film film_clean; do split -b 80m -d -a 1 $f.mp4 ../../out/$f.mp4.; done; cp ../voice.srt ../../out/ # 单文件上限 100MB，切块存，取回来 cat 起来
