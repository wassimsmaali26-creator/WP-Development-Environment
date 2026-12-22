R=/home/user/WP-Development-Environment; D=$R/pub-burger/secours; mkdir -p $D
for d in a c fil; do n=$(ls F/$d/ 2>/dev/null | grep -v tmp | wc -l); [ $n -gt 0 ] || continue; ls F/$d/ | grep -v tmp | sed 's/.jpg//' | tr '\n' ' ' > $D/$d.txt; ls F/$d/*.jpg | grep -v tmp | xargs cat | ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate 24 -i - -vf "scale=1080:1920" -c:v libx264 -crf 13 -preset medium -pix_fmt yuv420p $D/$d.mp4; done
cd $R; git add pub-burger/secours; git commit -qm "Pub burger : copie de secours du rendu en cours

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JzK4Rxtr2hyqseRHHZPwnj" && git push -q && [ -s $D/a.mp4 ] && echo sauve $(date +%H:%M)
