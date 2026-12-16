#!/bin/bash
cd "$(dirname "$0")"
LOOK2=1 FLAGW=0.16 PMUL=1.8 SUNP=10 FORCEVT=Filmic SPIN4=1 OIDN=1 NOISE=0.01 /tmp/claude-0/s/210313266078/scratchpad/bpyenv/bin/python can_fx.py -- $PWD/s4_final/f_ 64 100 > s4_final.log 2>&1
echo DONE > s4_final_done.txt
