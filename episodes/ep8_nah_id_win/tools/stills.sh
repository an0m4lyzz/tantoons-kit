#!/bin/bash
# usage: stills.sh outdir frame...   (renders 0.4-scale stills from /tmp/b10, 2 in parallel, then a contact sheet)
out=$1; shift; mkdir -p $out; cd /home/claude/kit/animated-shorts-kit/code
for f in "$@"; do echo $f; done | xargs -P 2 -I{} sh -c "VIDEO=10_nahidwin npx remotion still /tmp/b10 Video $out/f{}.jpg --frame={} --scale=0.4 >/dev/null 2>&1"
cd $out && python3 - "$@" <<'PY'
import sys; from PIL import Image, ImageDraw
fs=sys.argv[1:]; ims=[Image.open(f'f{f}.jpg') for f in fs]; w,h=ims[0].size; cols=6; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h),'black'); d=ImageDraw.Draw(S)
for i,(f,im) in enumerate(zip(fs,ims)): S.paste(im,((i%cols)*w,(i//cols)*h)); d.text(((i%cols)*w+6,(i//cols)*h+6),f'{f} ({int(f)/30:.2f}s)',fill='yellow')
S.save('sheet.jpg',quality=85)
PY
