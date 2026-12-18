#!/bin/bash
cd "$(dirname "$0")"
python3 - <<'P'
s=open('scenes_src.js').read();lib=open('phone_lib.js').read()
open('scenes.js','w').write(s.replace('//@PHONE',lib))
P
