# copie de secours reguliere sur la branche, au cas ou la machine s'arrete
R=/home/user/WP-Development-Environment; D=$R/pub-burger/secours; mkdir -p $D; cd /tmp/claude-0/s/569028874983/scratchpad/burger
while true; do sleep 1500; for d in a c fil; do n=$(ls F/$d/*[0-9].jpg 2>/dev/null | wc -l); [ $n -gt 0 ] || continue; ls F/$d/ | grep -v tmp | sed 's/.jpg//' | tr '\n' ' ' > $D/$d.txt; ffmpeg -v error -y -framerate 24 -pattern_type glob -i "F/$d/[0-9][0-9][0-9][0-9].jpg" -vf "scale=1080:1920" -c:v libx264 -crf 13 -preset medium -pix_fmt yuv420p $D/$d.mp4; done
cd $R; git add pub-burger/secours; git commit -qm "Pub burger : copie de secours du rendu en cours

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JzK4Rxtr2hyqseRHHZPwnj" && git push -q; cd - >/dev/null; [ -f F/fini ] && break; done
