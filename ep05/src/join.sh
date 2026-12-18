set -e
ls seg/??.mp4 | sed "s/.*/file '&'/" > a.txt; ls seg/??_clean.mp4 | sed "s/.*/file '&'/" > b.txt
python3 sfx.py
# 有配音：音效和环境声跟着人声自动压低
ffmpeg -v error -y -i voice.flac -i sfx.wav -i amb.wav -filter_complex "[0]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][k];[1]aresample=48000,volume=-9dB[a];[2]aresample=48000,volume=-24dB[b];[a][b]amix=2:normalize=0[e];[e][k]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=260[d];[v][d]amix=2:normalize=0:duration=longest,alimiter=limit=.95,loudnorm=I=-15:TP=-1.5" -ar 48000 mix.wav
ffmpeg -v error -y -f concat -safe 0 -i a.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film.mp4
ffmpeg -v error -y -f concat -safe 0 -i b.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film_clean.mp4
for f in film film_clean; do [ $(stat -c%s $f.mp4) -gt 95000000 ] && { ffmpeg -v error -y -i $f.mp4 -c:v libx264 -preset medium -b:v 3600k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p -c:a copy -movflags +faststart t.mp4; mv t.mp4 $f.mp4; }; done
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of compact film.mp4; ls -la *.mp4
mkdir -p ../../out; mv film.mp4 film_clean.mp4 ../../out/; cp ../voice.srt ../../out/
