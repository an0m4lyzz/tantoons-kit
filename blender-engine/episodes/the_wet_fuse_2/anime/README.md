# The Wet Fuse, made new (42.0 s, 1080x1920, 60 fps)

Same story, props, lines and shot times as `BRIEF_the_wet_fuse.md`. New: every movement, 57 cameras, effects, faces, the sound of every contact.

| File | What |
|---|---|
| `hero.py` | light, one way to draw a picture, `mover` (planted feet), `sprint` (a real run) |
| `a_cast.py` | 0 to 5.1 s: two blasts, the clue, the knee slide, the hook |
| `b_cast.py` | 5.1 to 16.2 s: jets, three bombs, the chain in the air, the tumble, the post, the dive |
| `c_cast.py` | 16.2 to 36.8 s: everything under water, up to the uppercut |
| `d_cast.py` | 36.8 to 42 s: both falls (simulated) and the landing; the close-ups at 31.2 s |
| `cams.py`, `fxf.py`, `faces_.py`, `film.py` | cameras, effects, faces, ink pictures |
| `timing.py` | wind-up, hit-stop, camera recoil and trembling of every blow (film clock and body clock) |
| `beats.py` | prints the frames of wind-up, strike and hit-stop of every blow |
| `poses.py`, `oldposes.py`, `fxw.py`, `talk.py` | taken over from the first version |
| `bench.py`, `t2.py x`, `jump.py`, `steps.py` | plain look, joint check, sudden jumps, every step for the sound |

```bash
gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp cel.c -o cel.so -lm
(cd audio && python3 build_voice.py) && python3 caps.py && python3 steps.py && (cd audio && python3 mix.py)
python3 film.py strip sheet.jpg 0 42 .25 16 150      # look at it
python3 film.py film out.mp4 0 42 60 1080            # picture only, then join audio/mix.wav and cap.ass with ffmpeg
```
