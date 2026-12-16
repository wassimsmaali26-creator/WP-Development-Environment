#!/bin/bash
cd "$(dirname "$0")"
FORCEVT=Filmic SPIN4=1 DROPS=1 OIDN=1 NOISE=0.02 /tmp/claude-0/s/210313266078/scratchpad/bpyenv/bin/python can_fx.py -- $PWD/s4_d/f_ 24 40 > s4_d.log 2>&1
echo DONE > s4_done.txt
