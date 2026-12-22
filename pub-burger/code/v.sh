until [ "$(ls c 2>/dev/null | wc -l)" -ge 75 ]; do sleep 5; done
CUT=V WPX=1.1 ../b3.11/bin/python film2.py -- still 720 16 v2 0 > q3.log 2>&1
