cd /tmp/claude-0/s/569028874983/scratchpad/making; GAIN=1 ../rvenv/bin/python mix11.py 2>&1 | grep -E "ecart|niveaux|Error|line" | tr '|' '\n' | awk '/->/{if($NF<6.5)print;next}{print}'
../rvenv/bin/python -I /root/.claude/skills/real-sound/scripts/master.py brut11.wav mix11.wav --lufs -14 --fade 0.01 ${MA:---no-comp} 2>&1 | tail -3; ../rvenv/bin/python -I voix2/mesure.py mix11.wav
