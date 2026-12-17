set -e
ls seg/??.mp4 | sed "s/.*/file '&'/" > a.txt; ls seg/??_clean.mp4 | sed "s/.*/file '&'/" > b.txt
python3 sfx.py
ffmpeg -v error -y -i sfx.wav -i amb.wav -filter_complex "[0]volume=-3dB[a];[1]volume=-13dB[b];[a][b]amix=2:normalize=0,alimiter=limit=.9,loudnorm=I=-18:TP=-1.5" -ar 48000 mix.wav
ffmpeg -v error -y -f concat -safe 0 -i a.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film.mp4
ffmpeg -v error -y -f concat -safe 0 -i b.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film_clean.mp4
for f in film film_clean; do [ $(stat -c%s $f.mp4) -gt 95000000 ] && { ffmpeg -v error -y -i $f.mp4 -c:v libx264 -preset medium -b:v 3600k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p -c:a copy -movflags +faststart t.mp4; mv t.mp4 $f.mp4; }; done
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of compact film.mp4; ls -la *.mp4
mkdir -p ../../out; mv film.mp4 film_clean.mp4 mix.wav ../../out/; cp ../voice.srt ../../out/
