# Motion Studio for Tantoons

What is useful from [Motion Studio 2](https://www.senyo-labs.xyz/motion-studio_v2) (senyo-labs / @seeconvm), rebuilt for our fight Shorts and our own engine. Their idea in one line: **most weak shots are badly staged, not badly rendered. So look at a shot four times, and do not move on while a look fails.**

This folder stands alone. It reads an episode and never changes it.

| File | What it is for |
|---|---|
| [`FOUR_PASSES.md`](FOUR_PASSES.md) | The way of working, with our own rules built in. Read before staging an episode |
| [`MOTION_NUMBERS.md`](MOTION_NUMBERS.md) | How many frames a wind-up, hit, launch and settle take at 60 fps |
| [`SHOT_IDEAS.md`](SHOT_IDEAS.md) | Their 20 prompts, each turned into a fight shot |
| [`TOOLBOX.md`](TOOLBOX.md) | Their 66 tools: use, maybe or skip for this channel, and why |
| `passes.py` | Any moment as sketch, black shapes, colour, light and final on one sheet |
| `shotcheck.py` | Measures every shot: fighter size, faces behind captions, heads under the YouTube buttons, fighters lost in the background |
| `motioncheck.py` | Pops, frozen moments, hits with no wind-up, loop. Works before the render and on a finished MP4 |
| [`ANATOMY.md`](ANATOMY.md) | How bodies stay believable, and the tools below |
| `anatomy.py` | Every joint in every frame against human limits, limbs inside bodies, balance, twitches |
| `human.py` | Joint governor for an episode's engine |
| `flicker.py` | Things that blink for one frame in calm moments: surfaces too close together, shading that flips |
| `alive.py` | Keeps held poses breathing, shifting and drifting |
| `feel.py` | Springs, late cloth, squash that keeps its volume, cocked fists. For use in `shots.py` |
| [`example/`](example) | A 5.6 s fight beat built this way, with what each look changed |

## Use it
```bash
cd blender-engine/motion-studio
python3 passes.py ../episodes/the_wet_fuse --t 1.5,8.4,22.3     # or --shot 3
python3 shotcheck.py ../episodes/the_wet_fuse                   # about 1 minute on 2 cores
python3 motioncheck.py ../episodes/the_wet_fuse --from 18 --to 26
python3 anatomy.py ../episodes/the_wet_fuse_2
```
Needs what the engine needs (`setup.sh`), nothing new. `shotcheck.py` needs `"cuts"` filled in in `episode.json`.

**Where it fits:** after the poses and cameras of an episode are in `shots.py` and before `render.py night`. `check.py`, `retention.py` and `qa.py` still run as before; these come earlier, when a fix costs a minute instead of a night.

## Tested on
The Wet Fuse and The Overload, and `passes.py` also on a fresh episode from `new_episode.py`. Linux only. A planted freeze and a planted jump were both caught.
On The Rail Grind's own folder it stops on Linux, because that folder carries the Windows stand-in for `cairocffi`.

What it said about The Wet Fuse, confirmed by eye:
- 0:31.2-0:34.2: Zara's head sits at the right edge, under the YouTube buttons, for the whole shot.
- 0:36.8-0:39.2: a second small-fighter shot (30 % high at most). Our rule allows one.
- 0:12.6-0:14.0: the wide shot is allowed, but the two bodies merge into one blob in black.
- No frozen moments, no pops.

The checks point at places to look. A close-up with a cropped head can be right.

## Where it comes from
Method, some checks and timing values, and the idea of `motion.py` and the spring are adapted from `seeconever/motion-studio-2`, MIT, see `LICENSE-motion-studio-2.txt`. A few timing notes come from their `anime-studio` and `motion-studio` (same author, MIT). The prompts are not copied here: `SHOT_IDEAS.md` keeps the technique of each in our own words. The originals are on their page. The clips on that page belong to the people who made them.
