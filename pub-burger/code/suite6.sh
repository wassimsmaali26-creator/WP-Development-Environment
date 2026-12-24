# apres le rendu des exemples : finition des cartes, puis tout le montage 1440p (environ 6 min) et le son
S=/tmp/claude-0/s/569028874983/scratchpad; cd $S/burger; P=../rvenv/bin/python
$P postex.py e/fil 0 16 2>/dev/null & $P postex.py e/forme 6 32 2>/dev/null & $P postex.py e/matiere 107 132 2>/dev/null & $P postex.py e/forme 100 117 2>/dev/null & wait
$P postex.py e/beau 200 216 2>/dev/null & $P postex.py e/beau 216 233 2>/dev/null & $P postex.py e/beau 300 318 2>/dev/null & $P postex.py e/beau 318 336 2>/dev/null & wait
for r in "fil 0 15" "forme 7 31" "forme 100 115" "matiere 107 131" "beau 200 231" "beau 300 335"; do set -- $r; for k in $(seq $2 $3); do f=$S/making/B/F2/e/$1/$(printf %04d $k).jpg; [ -f $f ] || echo MANQUE $f; done; done
echo "finition $(date +%H:%M)"
cd $S/making; rm -rf outH; mkdir -p outH
for k in 0 1 2 3; do { SUB=4 OUT=outH node r6.js c $k 4 > outH/l$k 2>&1 && ! grep -q ERR outH/l$k && touch outH/ok$k; } & done; wait
[ "$(ls outH/ok? 2>/dev/null | wc -l)" = 4 ] || { echo MORCEAU MANQUANT; cat outH/l?; exit 1; }; echo "montage $(date +%H:%M)"
bash encode8.sh mix8.wav final8.mp4; echo "fin $(date +%H:%M)"
