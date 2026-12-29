# Timing in frames, at 60 fps

Starting points, not laws. Watch the result and change them.

| Moment | Frames | How it moves |
|---|---|---|
| Wind-up before a hit | 15-25 | slow in, keeps sinking until it fires |
| Dead calm right before the biggest hit | 8-14 | nothing but breath and dust. The scripted 0.35-0.45 s silence is the long version, once per film |
| Strike | 2-5 | almost all of the distance in the first 2 |
| Ink hit-stop | 2-3 | ours, only on the big ones |
| Launch | 4-8 to full speed | the body bends first, then leaves |
| Heavy thing starts (golem, hammer, gate) | 30-54 | slow in |
| Heavy thing stops | 18, then 2-4 % back | hard end, small settle |
| Settle after any fast move | 20-35 | hair and cloth stop last |
| Eyes to a new target | 3-5, head 12 later | |
| Blink | close 5, shut 5, open 7 | |
| Camera push | the whole shot, 3-8 % | nearly even |

**Not every move the same length.** If all moves take 0.3 s with the same curve, it looks generated. Each film needs one very short and one long move, and shots of different lengths.

## Weight
| Feels heavy | Feels light |
|---|---|
| starts slow, hard to stop | starts fast, stops fast |
| small overshoot, long settle | clear overshoot, quick settle |
| floor, dust, camera and neighbours react | nothing around it cares |

- The hips lead, the chest answers 1-2 frames later, hands 3, hair and cloth 4-6.
- Before a jump the body goes down. Before a throw the arm goes back. Skip it and there is no force.
- A landing gets an answer from the ground: dust, a dent, a shadow that closes.
- Squash keeps the volume: 20 % lower is about 12 % wider in both directions.
- The planted foot never slides. Move the body from the foot. `check.py` lists slides.
- Runs: hips lowest just after contact, highest while passing.

## In code (`feel.py`)
```python
from feel import *
y = .4 * spring(t - 22.2, **HEAVY)              # LIGHT 6 frames to arrive, BODY 10, HEAVY 20, GIANT 40
hand = late(lambda u: spring(u - 4.4, **BODY), t, 3)   # same move, 3 frames later
sx, sy, sz = squash(.2)                         # same volume
p = mixp(guard, cocked, coil(t, hit=34.6))      # cocked 11 frames, still sinking, gone on the hit
```
The springs are used in `example/`, not yet in a finished episode.

## Water, smoke, stone, cloth
- Big waves are slow, small ones fast. Foam only where water breaks.
- Smoke starts dense and quick, then wide, slow and pale.
- Copies differ in size, turn and age. Look for two identical stones side by side.
- Cloth hangs from somewhere. Find the points that hold it.

## Three questions for every shot
1. What moves first, and what follows it?
2. Which moment would people replay?
3. What is still alive while everything else rests?
