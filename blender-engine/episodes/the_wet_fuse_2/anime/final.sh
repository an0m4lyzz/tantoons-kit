cd /root/wf2
for i in $(seq 0 11); do echo "file c$i.mp4"; done > full/l.txt
ffmpeg -v error -y -f concat -i full/l.txt -i audio/mix.wav -vf "ass=cap.ass:fontsdir=.,format=yuv420p" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 13 -maxrate 40M -bufsize 60M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 320k -movflags +faststart -t 42 "/home/claude/out/The Wet Fuse.mp4"
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,width,height,r_frame_rate -of csv "/home/claude/out/The Wet Fuse.mp4"; ls -la /home/claude/out
