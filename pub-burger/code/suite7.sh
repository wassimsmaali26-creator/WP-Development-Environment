# montage 1440p avec le verre clair et la typo burger, puis le son
cd /tmp/claude-0/s/569028874983/scratchpad/making; rm -rf outI; mkdir -p outI
for k in 0 1 2 3; do { SUB=4 OUT=outI node r7.js c $k 4 > outI/l$k 2>&1 && ! grep -q ERR outI/l$k && touch outI/ok$k; } & done; wait
[ "$(ls outI/ok? 2>/dev/null | wc -l)" = 4 ] || { echo MORCEAU MANQUANT; cat outI/l?; exit 1; }; echo "montage $(date +%H:%M)"
bash encode9.sh mix8.wav final9.mp4; echo "fin $(date +%H:%M)"
