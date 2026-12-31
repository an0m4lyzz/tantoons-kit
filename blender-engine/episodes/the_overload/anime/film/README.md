# The Overload, the whole film in the new style (0 to 40 s)

0.0 to 5.6 s: `open1.py`, `open1_cast.py`. 5.6 to 40.0 s: `film2.py` with

- `film2_core.py`: foot planner, reaction of a body to a blow, the eleven kinds of punch.
- `film2_cast.py`: every blow with its time and place, and all of Krag.
- `film2_brant.py`: all of Brant. His distance is solved from each contact.
- `film2_shots.py`: 36 cameras, effects, faces, the simulated launch through the roof.
- `clearance.py` (does an arm pass through the other body), `seams.py` (joins between the parts, and the loop), `steps.py` (writes every step to `audio/steps.json` for the sound).

- `cast.py`: Brant's new body. Deltoid, biceps, triceps, elbow point, two forearm muscles, V-shaped torso, quads and calves, jacket and hair that follow the air.
- `rag.py`: the throw is simulated (15 weights, gravity 9.81). The bench stops the shoulders and the legs go on over the top.
- `open1_cast.py`: poses, faces, Krag, cameras, effects.
- `rag.py` now has weak muscles (`tone`), so he folds round the blow instead of flying stretched out.
- `anatomy.py`, `human.py`: every pose is brought inside human joint limits, and the roll of the forearms runs on one soft curve. `open1.py film` refuses to render while a fault is open. Both fighters: 0 faults, nothing allowed, checked straight through the camera cuts.
- `mix.py`: the sound mix with every hit, step and landing at its new time.
- `jump.py`: lists every joint that jumps from one frame to the next. Only the hits may appear.

```bash
cp -r ../../engine /tmp/ov && cp mix.py steps.json /tmp/ov/audio/ && cp *.py ../../../../move-library/{movelib.py,moves.npz} /tmp/ov && rm /tmp/ov/mix.py && cd /tmp/ov
gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp cel.c -o cel.so -lm
python3 film2.py check                             # both fighters, 5.6 to 40 s
python3 film2.py bench acting.jpg 20 25 .15 8      # side view, no effects
python3 film2.py strip sheet.jpg 0 40 .25 16       # through the film cameras
python3 film2.py film out.mp4 0 40 60 1080         # picture only. (cd audio && python3 mix.py) makes audio/mix.wav. Join it and cap.ass with ffmpeg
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

## Fifth pass, 1 Jan 2027: the rest of the film
All 24 blows, both big swings, the grab, the wrist break, the spin, the shove, the coil, the uppercut and the landing are new, at the times of the brief. What the checker still lists after 5.6 s, looked at frame by frame and kept: arms 1 to 6 degrees a frame over the limit at the moment of a hit, Krag's arms thrown apart at 26.7 s, Krag off balance while he is beaten back (24 to 32 s), one long push-off at 39.8 s.
