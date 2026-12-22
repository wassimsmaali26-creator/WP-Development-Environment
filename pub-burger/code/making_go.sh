wait_n(){ until [ "$(ls ../burger/a_fil2 | wc -l)" -ge 95 ]; do sleep 2; done; sleep 2; }
wait_n
(SUB=1 node r.js c 0 4 > g0.log 2>&1) & (SUB=1 node r.js c 1 4 > g1.log 2>&1) & wait
while pgrep -f "r.js c" >/dev/null; do sleep 2; done
rm -f l.txt; for k in 0 1 2 3; do echo "file 'out/c0$k.mp4'" >> l.txt; done
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -vf scale=720:-2 -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart apercu2.mp4; cat g?.log; ls -la apercu2.mp4
