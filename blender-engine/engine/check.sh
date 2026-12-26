cd "$(dirname "$0")"; V="deliver/The Equalizer.mp4"; ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration -of csv "$V"; ffmpeg -hide_banner -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" | tail -2
ffmpeg -hide_banner -i "$V" -vf "scale=270:-2,blackdetect=d=0.01:pix_th=0.06,freezedetect=n=0.0004:d=0.12" -af silencedetect=n=-70dB:d=0.2 -f null - 2>&1 | tr "\r" "\n" | grep -E "black_start|freeze_|silence_"
python3 check.py
