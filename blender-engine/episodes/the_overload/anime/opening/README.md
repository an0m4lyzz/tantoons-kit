# The Overload, new opening (0.0 to 5.6 s)

Movement, body and fall made new after the owner's review of the storyboard on 31 Dec 2026. The rest of the film still has the old movement.

- `cast.py`: Brant's new body. Deltoid, biceps, triceps, elbow point, two forearm muscles, V-shaped torso, quads and calves, jacket and hair that follow the air.
- `rag.py`: the throw is simulated (15 weights, gravity 9.81). The bench stops the shoulders and the legs go on over the top.
- `open1_cast.py`: poses, faces, Krag, cameras, effects.
- `rag.py` now has weak muscles (`tone`), so he folds round the blow instead of flying stretched out.
- `anatomy.py`, `human.py`: every pose is brought inside human joint limits, and the roll of the forearms runs on one soft curve. `open1.py film` refuses to render while a fault is open. Both fighters: 0 faults, nothing allowed, checked straight through the camera cuts.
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

## Fourth pass, 1 Jan 2027: "mr big guy still has the twist thingy when he punched lil guy"
The old check skipped camera cuts, so it never reported Krag's forearm rolling 105 degrees at 2.60 s and 130 at 2.93 s. The table of the third pass describes the version before this one.

| Time | Was | Now |
|---|---|---|
| 0.0 to 1.1 | one punch held still for 0.4 s | four punches (0.00, 0.23, 0.48, 0.85), each one loads the next, the last bounces off |
| 1.9 to 2.6 | arm across his own face, standing still | stomp at 2.10, sinks, drags the fist back, other hand measures Brant |
| 2.6 to 2.9 | arm only, bent wrist, body outside the picture | hips, chest, fist. Low sweep, contact at 2.70, drives Brant 36 cm until his feet leave the floor |
| 2.9 to 3.43 | 0.8 s in the air | 0.53 s, flatter |
| 3.8 to 4.3 | hand inside his own knee, kneeling still | longer slide, hand free, camera pushes in |
| 4.6 to 4.9 | Krag waits to be hit | he grabs with the far hand and misses |
| hits | star only | one held ink picture at 0.85, 2.70 and 4.90 |

New tests in `anatomy.py`: `strikes` (order of power, speed at contact, wrist), forearm through the head, hand in the leg, frozen body, no skipping at cuts. On the old version they report 13 faults.
