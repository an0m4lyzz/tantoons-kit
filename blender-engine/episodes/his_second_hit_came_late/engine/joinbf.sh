# joins a finished stretch: joinbf.sh <pieces dir> <start s> <end s> <out.mp4>
D=$1;A=$2;B=$3;O=$4;L=$(python3 -c "print($B-$A)")
ls $D/p????.mkv | sed "s/.*/file '&'/" > $D/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/l.txt -ss $A -i audio/mix.wav -t $L -vf "setpts=PTS+$A/TB,ass=cap.ass:fontsdir=.,setpts=PTS-$A/TB,format=yuv420p" -af "volume=-0.25dB,afade=t=in:d=0.05,afade=t=out:st=$(python3 -c "print($L-.25)"):d=0.25" -c:v libx264 -preset slow -crf 15 -profile:v high -r 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart $O
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,nb_read_frames,duration -of csv $O; ls -la $O
ffmpeg -hide_banner -i $O -vf "freezedetect=n=-60dB:d=0.12,blackdetect=d=0.05" -af "ebur128=peak=true" -f null - 2>&1 | grep -E "freeze_|black_|I:|Peak:" | grep -v TARGET
