# pose6.sh SON SORTIE : remet le son sur l'image deja encodee (image copiee, aucune perte)
ffmpeg -v error -y -i final5.mp4 -i $1 -map 0:v -map 1:a -c:v copy -af "aresample=192000,alimiter=limit=0.72:level=disabled:attack=1.5:release=50,aresample=48000" -c:a aac -b:a 320k -movflags +faststart -t 37 $2
