# two workers, six seconds a piece; a finished piece is never made twice
cd /root/wf2
w(){ for i in "$@"; do a=$(python3 -c "print($i*3.5)"); b=$(python3 -c "print($i*3.5+3.5)"); [ -f full/c$i.mp4 ] || { python3 film.py film full/t$i.mp4 $a $b 60 1080 && mv full/t$i.mp4 full/c$i.mp4; }; done; }
w 0 1 2 3 4 5 & w 11 10 9 8 7 6 & wait
