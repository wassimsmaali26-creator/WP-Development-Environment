# version sobre 45 s : finition des vues, montage 1440p, son
S=/tmp/claude-0/s/569028874983/scratchpad; cd $S/burger; P=../rvenv/bin/python
printf "%s\n" "forme0 0 85" "forme1 24 85" "matiere0 0 85" "matiere1 24 85" "lumiere0 0 85" "lumiere1 24 85" "camera0 0 1" "camera1 24 85" | xargs -P 4 -L 1 $P postx.py
for r in "forme0 0 84" "forme1 24 84" "matiere0 0 84" "matiere1 24 84" "lumiere0 0 84" "lumiere1 24 84" "camera0 0 0" "camera1 24 84"; do set -- $r; for k in $(seq $2 $3); do f=$S/making/B/F2/x/$1/$(printf %04d $k).jpg; [ -f $f ] || echo MANQUE $f; done; done
echo "finition $(date +%H:%M)"; [ -n "$SEUL" ] && exit
cd $S/making; rm -rf outJ; mkdir -p outJ
for k in 0 1 2 3; do { SUB=4 OUT=outJ node r8.js c $k 4 > outJ/l$k 2>&1 && ! grep -q ERR outJ/l$k && touch outJ/ok$k; } & done; wait
[ "$(ls outJ/ok? 2>/dev/null | wc -l)" = 4 ] || { echo MORCEAU MANQUANT; cat outJ/l?; exit 1; }; echo "montage $(date +%H:%M)"
bash encode10.sh mix9.wav final10.mp4; echo "fin $(date +%H:%M)"
