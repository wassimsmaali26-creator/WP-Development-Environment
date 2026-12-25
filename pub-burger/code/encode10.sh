# encode5.sh SON SORTIE : assemble les 4 morceaux avec le son (rejouable quand la voix change)
cd /tmp/claude-0/s/569028874983/scratchpad/making; for k in 0 1 2 3; do echo "file 'outJ/c0$k.mp4'"; done > lJ.txt
ffmpeg -v error -y -f concat -safe 0 -i lJ.txt -i $1 -vf "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p" -af "aresample=192000,alimiter=limit=0.72:level=disabled:attack=1.5:release=50,aresample=48000" -c:v libx264 -preset slow -crf 17.5 -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 320k -movflags +faststart -t 45 $2
ffprobe -v error -show_entries stream=width,height,nb_frames,duration,color_space -show_entries format=size -of compact $2
ffmpeg -hide_banner -nostats -i $2 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
ffmpeg -hide_banner -nostats -i $2 -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0005:d=0.4" -an -f null - 2>&1 | grep -E "black_start|freeze_(start|end)"
ffmpeg -v error -y -i $2 -vf "fps=2,scale=216:-1,tile=13x7" -frames:v 1 -q:v 3 cs_final10.jpg
