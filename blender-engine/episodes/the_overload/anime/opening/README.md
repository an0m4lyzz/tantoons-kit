# The Overload, new opening (0.0 to 5.6 s)

Movement, body and fall made new after the owner's review of the storyboard on 31 Dec 2026. The rest of the film still has the old movement.

- `cast.py`: Brant's new body. Deltoid, biceps, triceps, elbow point, two forearm muscles, V-shaped torso, quads and calves, jacket and hair that follow the air.
- `rag.py`: the throw is simulated (15 weights, gravity 9.81). The bench stops the shoulders and the legs go on over the top.
- `open1_cast.py`: poses, faces, Krag, cameras, effects.
- `anatomy.py`, `human.py`: every pose is brought inside human joint limits. `open1.py film` refuses to render while a fault is open. First pass: 60 faults for Brant. Now: 3, all inside the exploding bench at 3.77 s.
- `jump.py`: lists every joint that jumps from one frame to the next. Only the hits may appear.

```bash
cp -r ../../engine /tmp/ov && cp *.py ../../../../move-library/{movelib.py,moves.npz} /tmp/ov && cd /tmp/ov
gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp cel.c -o cel.so -lm
python3 open1.py strip sheet.jpg 0 5.6 .1 14
python3 open1.py film out.mp4 0 5.6 60 1080      # picture only. Add cap.ass and audio/mix.wav with ffmpeg
```
