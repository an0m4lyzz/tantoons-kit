#!/bin/bash
# Ep7 final: main chunks + the two crimson Victor halves (alt pass) through the 65-degree split mask, + soundtrack
set -e; cd /home/claude/ep7
OUT=${1:-"/home/claude/Tantoons Ep7 Booth B FINAL.mp4"}
ls final/c_*.mp4 | grep -v tmp | sort | sed "s|^|file '$(pwd)/|; s|$|'|" > /tmp/ep7f_list.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/ep7f_list.txt -c copy /tmp/ep7f_main.mp4
python3 mix_ep7.py /tmp/ep7f_mix.wav > /dev/null
ffmpeg -v error -y -i /tmp/ep7f_main.mp4 -i final_alt/c_0954.mp4 -i final_alt/c_1653.mp4 -loop 1 -framerate 30 -i split_mask.png -i /tmp/ep7f_mix.wav -filter_complex "
[3:v]format=gray,split=2[m1][m2];
[1:v]format=rgba[a1];[a1]trim=start_frame=2:end_frame=71,setpts=PTS-STARTPTS[a1t];[m1]trim=end_frame=69,setpts=PTS-STARTPTS[mk1];[a1t][mk1]alphamerge,trim=end_frame=69,setpts=PTS+956/30/TB[o1];
[2:v]format=rgba[a2];[a2]trim=start_frame=2:end_frame=49,setpts=PTS-STARTPTS[a2t];[m2]trim=end_frame=47,setpts=PTS-STARTPTS[mk2];[a2t][mk2]alphamerge,trim=end_frame=47,setpts=PTS+1655/30/TB[o2];
[0:v][o1]overlay=eof_action=pass:repeatlast=0[v1];[v1][o2]overlay=eof_action=pass:repeatlast=0,tpad=stop_mode=clone:stop_duration=0.2,format=yuv420p[v];
[4:a]apad=pad_dur=0.2[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 17 -profile:v high -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$OUT"
ffprobe -v error -show_entries format=duration:stream=width,height,codec_name,r_frame_rate -of compact "$OUT"
