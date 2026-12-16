#!/bin/bash
cd "$(dirname "$0")"
ANIM2=1 DROPS=1 FS=41 FE=45 NOISE=0.004 blender -b --factory-startup --python-exit-code 1 -P can.py -- $PWD/hero/f_ 256 100 > heroA2.log 2>&1
ANIM2=1 DROPS=1 FS=46 FE=78 NOISE=0.008 blender -b --factory-startup --python-exit-code 1 -P can.py -- $PWD/hero/f_ 96 100 > heroB.log 2>&1
echo DONE > hero_done.txt
