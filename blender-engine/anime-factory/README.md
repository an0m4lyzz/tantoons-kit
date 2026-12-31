# anime-factory

What we took from the "12 repos to make anime" post on X (seen 31 Dec 2026). All 12 repos exist and are the real projects. For this channel the useful part is one step we did not have: **watch the whole film as a storyboard, with the voice, before the long render.** That idea is Storyboarder's (wonderunit); the code here is our own.

| File | What it is for |
|---|---|
| `animatic.py` | The whole film as moving line drawings with sound, shot numbers, clock and spoken line. Also still boards, one panel per shot |
| [`example/`](example) | A 5.1 s fight beat built this way: first storyboard, fixed storyboard, finished clip, and what changed |
| `TOOLS_12.md` | The 12 repos: what they need, what the licence says, use or skip |

```bash
cd blender-engine/anime-factory
python3 animatic.py ../episodes/<name> storyboard.mp4                      # whole film, about 3 minutes on 2 cores
python3 animatic.py ../episodes/<name> hit.mp4 --from 18 --to 26           # one stretch
python3 animatic.py ../episodes/<name> --boards boards                     # still boards, under half a minute
python3 animatic.py ../episodes/<name> colour.mp4 --look colour            # or light, final
```
Sound: `audio/mix.wav` if it is there, otherwise `audio/voice.wav`, otherwise silent.

## Where it fits
After rough poses, cameras and the first voice take. Before smoothing, effects, score and the long render. The channel owner watches it on the phone and answers by shot number ("shot 21 too long"). Only an approved storyboard goes on.

## What to judge, and what not
- Judge: is the story clear without colour, is a shot too long or too short, who is where, does the hit land on the word.
- Do not judge: smoothness. It shows 15 pictures a second, the film has 60. Movement is checked with `kit/motion/` as before.
- Pale blue is an effect: you see what it covers. A yellow frame with HIT is an ink hit-stop.
- Before the film it lists every shot under half a second. Those may be right (a flash of an eye), but look at them.

## Tested on
His Second Hit Came Late (whole film, 49 shots) and The Wet Fuse 2 (a short stretch). Linux only. It needs an episode with an engine: it cannot draw a brief that has no poses yet.
