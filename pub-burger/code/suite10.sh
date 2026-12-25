# ne refait que les explications (17 a 33 s) puis les insere dans la video
S=/tmp/claude-0/s/569028874983/scratchpad; cd $S/making; rm -rf outK; mkdir -p outK
for k in 0 1 2 3; do { SUB=4 OUT=outK node r10.js c $k $((408+k*96)) $((504+k*96)) > outK/l$k 2>&1 && ! grep -q ERR outK/l$k && touch outK/ok$k; } & done; wait
[ "$(ls outK/ok? 2>/dev/null | wc -l)" = 4 ] || { echo MORCEAU MANQUANT; cat outK/l?; exit 1; }; echo "capture $(date +%H:%M)"
for k in 0 1 2 3; do echo "file 'outK/c0$k.mp4'"; done > lK.txt
ffmpeg -v error -y -f concat -safe 0 -i lJ.txt -f concat -safe 0 -i lK.txt -i ${1:-mix12.wav} -filter_complex "[0:v]split[a][b];[a]trim=end_frame=408,setpts=PTS-STARTPTS[x];[b]trim=start_frame=792,setpts=PTS-STARTPTS[z];[1:v]setpts=PTS-STARTPTS[y];[x][y][z]concat=n=3:v=1,scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 17.5 -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 320k -movflags +faststart -t 45 ${2:-final13.mp4} < /dev/null
echo "fin $(date +%H:%M)"; ffprobe -v error -show_entries stream=width,height,nb_frames,duration,color_space -show_entries format=size -of compact ${2:-final13.mp4}
ffmpeg -hide_banner -nostats -i ${2:-final13.mp4} -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0005:d=0.4" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_(start|end)|^ +(I|Peak):"
ffmpeg -v error -y -ss 16.5 -i ${2:-final13.mp4} -vf "fps=4,scale=200:-1,tile=17x4" -frames:v 1 -q:v 3 cs_final13.jpg
