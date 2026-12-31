# The Overload, new opening (0.0 to 5.6 s)

Movement, body and fall made new after the owner's review of the storyboard on 31 Dec 2026. The rest of the film still has the old movement.

- `cast.py`: Brant's new body. Deltoid, biceps, triceps, elbow point, two forearm muscles, V-shaped torso, quads and calves, jacket and hair that follow the air.
- `rag.py`: the throw is simulated (15 weights, gravity 9.81). The bench stops the shoulders and the legs go on over the top.
- `open1_cast.py`: poses, faces, Krag, cameras, effects.
- `rag.py` now has weak muscles (`tone`), so he folds round the blow instead of flying stretched out.
- `anatomy.py`, `human.py`: every pose is brought inside human joint limits, and the roll of the forearms runs on one soft curve. `open1.py film` refuses to render while a fault is open. Brant: 0 faults. Krag: 1, his right arm at 3.05 to 3.18 s, outside the picture.
- `mix_opening.py`: the sound mix with every hit, step and landing at its new time.
- `jump.py`: lists every joint that jumps from one frame to the next. Only the hits may appear.

```bash
cp -r ../../engine /tmp/ov && cp mix_opening.py /tmp/ov/audio/mix.py && cp *.py ../../../../move-library/{movelib.py,moves.npz} /tmp/ov && cd /tmp/ov
gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp cel.c -o cel.so -lm
python3 open1.py strip sheet.jpg 0 5.6 .1 14
python3 open1.py film out.mp4 0 5.6 60 1080      # picture only. (cd audio && python3 mix.py) makes audio/mix.wav. Join it and cap.ass with ffmpeg
```

## Third pass, 31 Dec 2026: "his whole arm twisted last second"
| Time | Was | Now |
|---|---|---|
| 5.08 to 5.35 | right forearm rolled 130 degrees in 0.08 s | at most 2 degrees of roll a frame, elbow stays by the ribs, fist by the chin |
| 4.62 to 4.90 | chest turned the wrong way, no wind-up | stays wound, then opens through the elbow |
| 4.90 | contact hidden behind Krag's shoulder | visible, and Brant rides the shoulder down |
| 3.0 to 3.7 | stretched like a swimmer, one arm straight up | folded, open hands, knees up |
| 5.27 to 5.32 | feet hovered while the hips fell | soles reach the floor at 5.32, dust and thump with them |
| 5.43 to 5.60 | both stood still | Brant rises, Krag lifts his fist |

Research and sources: `.claude/skills/anime-fight-motion/references/pro-fight-animation.md`
