# apres le rendu du vol : finition, montage 1440p, son, verification. Reprend ou il en etait.
S=/tmp/claude-0/s/569028874983/scratchpad; cd $S/burger; [ -f F/finiv ] || { echo VOL PAS FINI; exit 1; }
if [ "$(ls $S/making/B/F2/v 2>/dev/null | wc -l)" -lt 150 ]; then i=0; for r in "0 38" "38 76" "76 113" "113 150"; do ../rvenv/bin/python post.py v $r > F/pv$i.log 2>&1 & i=$((i+1)); done; wait; fi
n=$(ls $S/making/B/F2/v | wc -l); echo "finition $n/150 $(date +%H:%M)"; [ "$n" = 150 ] || { tail -3 F/pv*.log; exit 1; }
cd $S/making; mkdir -p outG
for k in 0 1 2 3; do [ -f outG/ok$k ] || { SUB=4 OUT=outG node r5.js c $k 4 > outG/l$k 2>&1 && ! grep -q ERR outG/l$k && touch outG/ok$k; } & done; wait
[ "$(ls outG/ok? | wc -l)" = 4 ] || { echo MORCEAU MANQUANT; cat outG/l?; exit 1; }; echo "montage $(date +%H:%M)"
bash encode5.sh ${1:-mix5.wav} final5.mp4; echo "fin $(date +%H:%M)"
