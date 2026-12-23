set -e
# 没有配音时：音效为主，响度 -18；有 voice.flac 时人声为主，-15
ls seg/??.mp4 | sed "s/.*/file '&'/" > a.txt; ls seg/??_clean.mp4 | sed "s/.*/file '&'/" > b.txt
python3 sfx9.py; E=$(python3 -c "import json;print(json.load(open('beats.json'))['shots'][-1]['end'])")
if [ -f voice.flac ]; then
ffmpeg -v error -y -i voice.flac -i sfx.wav -i amb.wav -filter_complex "[0]aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=3,asplit=2[v][k];[1]aresample=48000,volume=-7.5dB,apad=pad_dur=3[a];[2]aresample=48000,volume=-22dB,apad=pad_dur=3[b];[a][b]amix=2:normalize=0[e];[e][k]sidechaincompress=threshold=0.05:ratio=2.8:attack=20:release=200[d];[v][d]amix=2:normalize=0:duration=longest,alimiter=limit=.95,loudnorm=I=-15:TP=-1.5,atrim=0:$E" -ar 48000 -ac 2 mix.wav
else
ffmpeg -v error -y -i sfx.wav -i amb.wav -filter_complex "[0]volume=-3dB[a];[1]volume=-11dB[b];[a][b]amix=2:normalize=0,apad=pad_dur=3,alimiter=limit=.95,loudnorm=I=-18:TP=-1.5,atrim=0:$E" -ar 48000 -ac 2 mix.wav
fi
mkdir -p ../../out
for v in film film_clean; do L=$([ $v = film ] && echo a.txt || echo b.txt)
ffmpeg -v error -y -f concat -safe 0 -i $L -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $v.mp4; cp $v.mp4 ../../out/; done
cp sfx.wav amb.wav voice.srt ../voice.txt ../../out/ 2>/dev/null || true
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of compact film.mp4; ls -la *.mp4
