#!/bin/bash
# usage: sheet.sh out.jpg t1 t2 ... (max 12)
cd "$(dirname "$0")";out=$1;shift;rm -f probe/p*.png
NODE_PATH=$(npm root -g) node render.js probe "$@" >/dev/null && python3 - "$out" "$@" <<'P'
import sys,glob
from PIL import Image,ImageDraw
out=sys.argv[1];ts=sys.argv[2:];fs=sorted(glob.glob('probe/p*.png'))
w,h=270,480;cols=6;rows=(len(fs)+cols-1)//cols
c=Image.new('RGB',(w*cols,h*rows),'black')
for i,f in enumerate(fs):
  im=Image.open(f).convert('RGB').resize((w,h));d=ImageDraw.Draw(im);d.text((6,6),ts[i],fill='yellow');c.paste(im,((i%cols)*w,(i//cols)*h))
c.save(out,quality=88)
P
