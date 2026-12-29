# Bodies that move like bodies

Stills hide it, motion shows it: a wrist folded back on itself, a boot folded up against the shin, a thigh passing through another thigh, an elbow that flips over in one frame. The first Wet Fuse had 133 of these. Measure them, do not guess.

## The tools
| File | What it does |
|---|---|
| `anatomy.py` | Measures every joint of both fighters in every frame against the range of a fit adult, plus limbs inside bodies, balance, twitches and joints that flip over |
| `human.py` | Goes into the episode's engine. The last step before a pose is drawn: elbows swivel, forearms roll, wrists and ankles stop, a planted heel lifts, the neck stops before the bone |
| `alive.py` | Goes into the engine too. What a body does while it holds a pose: weight rolling, breath, pedalling in the air, drifting in water. Fades out before every strike |
| `footsteps()` in `the_wet_fuse_2/engine/shots.py` | Real footfalls. A planted boot does not move; one leg swings at a time |

```bash
python3 anatomy.py ../episodes/<name>                 # whole film, about 5 minutes on 2 cores
python3 anatomy.py ../episodes/<name> --from 8 --to 12 --step 3
```

## Put `human.py` into an episode
1. Copy it into `engine/`.
2. `rig.py`, in `body()`: `FM=R@(RZ(fy)@RX(fp) if p.get('FM'+L) is None else p['FM'+L])`.
3. `show.py`: `from human import human`, and in `setf`, right after `sockets(...)`: `human(p,CFG[nm],floor,(nm,frame))`. `floor` is the height of the ground or `None` in the air. Feet pushed against a wall: `S['C']['stand']='LR'`.
4. When the poses are done: `python3 human.py`. It looks at the whole film once and writes `joints.npz`, so elbows and knees swing along arcs. **Run it again after every change to a pose or a cut.**

## Put `alive.py` into an episode
`show.py`: `from alive import alive`, and in `setf` before `plant(...)`: `p=S[nm]=alive(nm,t,p)`. Fill in `LIFE`: who, from, to, kind, amount. End each stretch before the next strike or contact. A hold longer than about 0.35 s without it looks like a statue.

## Rules it taught us
- Give the hand its place and let the elbow find its own. Do not force both.
- Two bodies chained face to face: his knees outside, hers between them (`strd()`), chests opened 25-30 degrees to the camera.
- A new stance needs a step: lift one foot, land it, then the other. About 0.15 s each. Never swap both feet at once.
- A run is only as fast as its strides: metres per second = stride length x steps per second. If the body is slower than the legs, it skates.
- Someone hanging holds on to something.
- Hips lead, chest one frame later, hands two or three, head three. The delay is gone just before a strike, so the fist still lands on its frame (`pk` in `show.py`).

What is left after all this should be a few degrees over the limit for one or two frames of a fast move. Look at those frames and decide.
