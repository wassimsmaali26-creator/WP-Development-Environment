# rendu final des 4 exemples, reprend ou il en etait
cd /tmp/claude-0/s/569028874983/scratchpad/burger;export EX=1 NET=1 WPX=1.0 LIMITE=$(( $(date +%s) + ${1:-6000} ))
r(){ PASS=$1 ../b3.11/bin/python film3.py -- liste 900 $2 F/e/$1 ex/$1.json >> ex/$1.log 2>&1; echo "$1 $? $(date +%H:%M)"; }
r beau 16 & ( r fil 12; r forme 10; r matiere 12 ) & wait
