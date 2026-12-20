#!/bin/bash
# Ep8 assemble: main chunks + Board 2 (bottom) half of the 12B stacked split from the ALT pass, + soundtrack.
# usage: assemble_ep8.sh <main_dir> <alt_dir> <mask.png> <out.mp4>
set -e; cd /home/claude/ep8
M=$1; A=$2; MASK=$3; OUT=$4
ls "$(realpath $M)"/c_*.mp4 | grep -v tmp | sort | sed "s|^|file '|; s|$|'|" > /tmp/ep8_list.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/ep8_list.txt -c copy /tmp/ep8_main.mp4
python3 mix_ep8.py /tmp/ep8_mix.wav > /dev/null
# split frames 1527..1611 (85 frames); the ALT chunk starts at frame 1525
ffmpeg -v error -y -i /tmp/ep8_main.mp4 -i $A/c_1525.mp4 -loop 1 -framerate 30 -i $MASK -i /tmp/ep8_mix.wav -filter_complex "
[2:v]format=gray,trim=end_frame=85,setpts=PTS-STARTPTS[mk];
[1:v]format=rgba,trim=start_frame=2:end_frame=87,setpts=PTS-STARTPTS[at];
[at][mk]alphamerge,trim=end_frame=85,setpts=PTS+1527/30/TB[o];
[0:v][o]overlay=eof_action=pass:repeatlast=0,format=yuv420p[v];
[3:a]anull[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 17 -profile:v high -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$OUT"
ffprobe -v error -show_entries format=duration:stream=width,height,codec_name,r_frame_rate -of compact "$OUT"
