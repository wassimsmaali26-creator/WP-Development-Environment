for k in 0 1 2 3; do node r.js c $k 4 & done; wait
for k in 0 1 2 3; do echo "file 'out/c0$k.mp4'"; done > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart v6.mp4; echo DONE
