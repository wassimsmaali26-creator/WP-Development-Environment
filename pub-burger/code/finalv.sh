export NET=1 VOL=1 CUT=A PASS=beau LIMITE=$(( $(date +%s) + ${1:-6500} )); mkdir -p F/v
for k in 1 2 3; do ../b3.11/bin/python film3.py -- liste 1080 16 F/v lv.json >> F/v.log 2>&1; e=$?; [ $e = 0 ] && { echo VOL FINI | tee F/finiv; exit; }; [ $e = 7 ] && { echo PAUSE; exit; }; sleep 3; done; echo ECHEC
