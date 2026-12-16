cd "$(dirname "$0")"
export NODE_PATH=$(npm root -g)
for k in 0 1 2 3; do node render.js chunk $k 4 > out/log_$k.txt 2>&1 & done; wait
printf "file 'chunk_0.mp4'\nfile 'chunk_1.mp4'\nfile 'chunk_2.mp4'\nfile 'chunk_3.mp4'\n" > out/list.txt
ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -c copy out/video_v1.mp4
echo DONE
