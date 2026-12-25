# rendu final « a eviter / a faire », reprend ou il en etait : finx.sh [secondes] [vues...]
cd /tmp/claude-0/s/569028874983/scratchpad/burger;export EX=1 EXF=ex3.py NET=1 LIMITE=$(( $(date +%s) + ${1:-6000} ));shift
v(){ p=beau;sp=20;case $1 in forme*)p=forme;sp=16;;esac; VUE=$1 PASS=$p ../b3.11/bin/python film3.py -- liste 900 $sp F/x/$1 ex3/$1.json > ex3/f_$1.log 2>&1; echo "$1 $? $(date +%H:%M)"; }
export -f v; printf "%s\n" ${@:-matiere1 matiere0 lumiere0 lumiere1 camera1 forme0 forme1 camera0} | xargs -P 3 -I{} bash -c "v {}"
