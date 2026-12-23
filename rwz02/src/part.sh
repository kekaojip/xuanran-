# part.sh 第几份 共几份：渲这一份，分成小段，两个进程各领一半
set -e
[ -f r3.so ] || gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
[ -f pt.so ] || { g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so; g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so; }
export OMP_NUM_THREADS=$(( ($(nproc)+2)/2 ))
N=$(python3 -c "import json;print(round(json.load(open('beats.json'))['shots'][-1]['end']*25))"); P=$1; M=$2; if [ -f cuts.txt ]; then A=$(sed -n "$((P+1))p" cuts.txt); B=$(sed -n "$((P+2))p" cuts.txt); else A=$((N*P/M)); B=$((N*(P+1)/M)); fi; H=$(((A+B)/2)); mkdir -p seg
python3 film.py seg $A $H seg/$(printf %02d $((P*2))) & x=$!
python3 film.py seg $H $B seg/$(printf %02d $((P*2+1))) & y=$!
wait $x; wait $y; ls -la seg
