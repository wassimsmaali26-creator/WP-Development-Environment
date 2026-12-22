until [ "$(ls ../burger/c2 2>/dev/null | wc -l)" -ge 34 ] && [ -s ../burger/pc/bureau0.jpg ] && ! pgrep -f "film2.py|pc.py" >/dev/null; do sleep 3; done; sleep 3
rm -rf out; for k in 0 1 2 3; do PAGE=index2.html SUB=1 node r2.js c $k 4 > h$k.log 2>&1 & done; wait
rm -f l2.txt; for k in 0 1 2 3; do echo "file 'out/c0$k.mp4'" >> l2.txt; done
ffmpeg -v error -y -f concat -i l2.txt -i mix2.wav -vf scale=720:-2 -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart apercu3.mp4; cat h?.log; ls -la apercu3.mp4
