export NET=1; P=../b3.11/bin/python; mkdir -p F/a F/c F/fil
r(){ for k in 1 2 3; do CUT=$1 PASS=$2 WPX=2.2 $P film3.py -- liste $3 $4 F/$5 $6 >> F/$7.log 2>&1 && break; sleep 3; done; }
r A beau 480 20 a lp.json petit
r A beau 1080 16 a la.json a
r C beau 1080 16 c lc.json c
r A fil 1080 8 fil lf.json fil
echo FINI > F/fini
