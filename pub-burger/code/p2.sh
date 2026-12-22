P=../b3.11/bin/python
( CUT=V WPX=1.1 $P film2.py -- still 720 16 v2 0
  CUT=A PASS=fil WPX=.9 $P film2.py -- seq 360 6 a_fil 150 340 2
  CUT=A PASS=forme $P film2.py -- seq 360 6 a_forme 310 352 2
  CUT=A PASS=matiere $P film2.py -- seq 360 6 a_mat 338 390 2
  CUT=C $P film2.py -- seq 360 8 c 198 348 2 ) > q1.log 2>&1 &
CUT=A $P film2.py -- seq 360 8 a 0 420 2 > q2.log 2>&1 &
wait; echo FINI > etat2
