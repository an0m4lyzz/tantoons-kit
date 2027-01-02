# the whole film in real 4K, 10 pieces of 4.3 s, two at a time; finished pieces are skipped
mkdir -p k4; export OMP_NUM_THREADS=1
one(){ i=$1; a=$(python3 -c "print($i*4.3)"); b=$(python3 -c "print(min(43.1,($i+1)*4.3))"); [ -f k4/c$i.mp4 ] || { python3 film.py film k4/t$i.mp4 $a $b 60 2160 && mv k4/t$i.mp4 k4/c$i.mp4; }; }
export -f one; seq 0 10 | xargs -P2 -I{} bash -c 'one {}'
