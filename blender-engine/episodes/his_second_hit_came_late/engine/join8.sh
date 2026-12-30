O=/home/claude/Second_Hit_v2_First_8s.mp4
ls /tmp/f8/p????.mkv | sed "s/.*/file '&'/" > /tmp/f8/l.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/f8/l.txt -i audio/mix.wav -t 8.2 -vf "ass=cap.ass:fontsdir=.,format=yuv420p" -af "volume=-0.25dB,afade=t=out:st=8.05:d=0.15" -c:v libx264 -preset slow -crf 15 -profile:v high -r 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart $O
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,nb_read_frames,duration -of csv $O; ls -la $O; ffmpeg -hide_banner -i $O -vf "freezedetect=n=-55dB:d=0.12,blackdetect=d=0.05" -af "ebur128=peak=true" -f null - 2>&1 | grep -E "freeze_|black_|I:|Peak:" | grep -v TARGET
