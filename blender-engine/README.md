# Tantoons Blender engine

The full-Blender engine behind the Tantoons anime-fight Shorts (Ep 10 onwards). `engine/` is the newest version (Ep 15, "The Equalizer") and the starting point for every new episode. `episodes/` keeps the code of Ep 10-14 so their characters and sets can be reused.

## Rules that win
1. The episode brief from the channel owner: follow it as written (names, props, script).
2. `PRODUCTION_SPEC.txt`: permanent rules for every Short (60 fps, captions, hit-stops, tight ending, QA gate).
3. The older `tantoons-bible` skill only where it does not disagree with 1 and 2. Its Remotion-only and Mr. Boater rules do not apply to these episodes.

## Start a new episode
```bash
bash blender-engine/setup.sh            # once per workspace; then run the export line it prints
cp -r blender-engine/engine ~/epNN && cd ~/epNN
```
| Step | File | What to change |
|---|---|---|
| Voices | `audio/build_voice.py` | lines, speaker, start time, latest end. Raw takes are `audio/raw_*.mp3`; writes `voice.wav`, `words.json`, `segments.json`, `talk.json` (mouths) |
| Characters | `rig.py`, `faces.py`, `core.py` | outfits, hair, colours, faces. `rig.pose()` lists every pose control |
| Sets, props, effects | `world.py`, `tools.py`, `gfx.py`, `fxl.py`, `cosmos.py` | |
| Shots | `show.py` (cuts, light, camera shake, speed ramps), `shots1.py`, `shots2.py` | `scene(t)` returns who stands where, camera and light |
| Score and SFX | `audio/mix.py` | `M_(time, sound, level, pan)` music, `E_(...)` effects. All synthesised, nothing sampled |
| Captions | `caps.py` | the lines, with the one gold word in `[brackets]`; writes `cap.ass` |
| Finishing | `post.py` | flashes, ink hit-stops, speed lines, split screen, final encode |

```bash
(cd audio && python3 build_voice.py && python3 mix.py) && python3 caps.py
bash pv.sh 0-300:20 look.jpg 8            # quick preview sheet
HD=1 SPP=4 TH=2 $BPY main.py out 0-2339   # final frames, safe to stop and resume
python3 post.py "deliver/Episode.mp4"     # make the deliver/ folder first
```
About 6 s per frame on 2 CPU cores: a 45 s episode is about 2.3 h at 30 fps and 4.5 h at 60 fps.

## Render on a Windows laptop with an NVIDIA GPU
`laptop/` holds double-click files that render without Claude or a terminal. To build the folder: copy `laptop/` to `Tantoons/`, copy a finished episode folder (with `audio/mix.wav`, `cap.ass` and `episode.json`) to `Tantoons/episodes/ep15`, and zip it. `episode.json` lists the frame count and render passes.
- `GPU=1` uses an NVIDIA card if there is one, `GPU=force` stops if there is none, unset renders on the CPU as before.
- Use one device per episode: the grain can differ slightly between CPU and GPU frames.
- First Windows run, 27 Dec 2026, RTX 3060 Laptop: 300 frames of Ep 15 at 1.83 s per frame in gentle mode, so about 1 h 13 min for 78 s at 30 fps. Night mode is not timed yet.

## Not done yet
- **60 fps.** This engine still works in 30 fps frames: `t=f/30` in `main.py`, the frame tables, `NF` and `-r 30` in `post.py`, `caps.py`, and the mouth track in `build_voice.py`. Convert these first in the next episode.
- **QA gate**: pacing 2.5-3.2 words/s, 150 ms before cuts, silence under -60 dB, transcript diff, 4x4 `qa_sheet.png`, cover frame PNG with its timestamp. Still to be written.

## Notes
- Voices: ElevenLabs `eleven_v4`. Narrator Liam `TX3LPaxmHKxFdv7VOQHJ`, Jax Harry `SOYHLrjzK2X1ezoPC6cr`, Aurelius George `JBFqnCBsd6RMkjVDRZzb`. Keep the same narrator in every episode. Credit ElevenLabs in the description.
- ElevenLabs word times can be up to 0.3 s late. `audio/align.py` finds the real ones.
- Paths inside `episodes/` still point at the old workspace. They are for reference, not ready to run.
- Caption font: Lilita One (SIL Open Font License 1.1).
