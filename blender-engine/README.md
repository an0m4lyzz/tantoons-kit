# Tantoons Blender engine

> **New episode? Start in [`kit/README.md`](kit/README.md).** One command sets up the newest engine with the brightness grade, big captions and the retention gate. Read [`kit/NEXT_VIDEO_RULES.md`](kit/NEXT_VIDEO_RULES.md) first.
>
> **Staging a shot?** [`motion-studio/README.md`](motion-studio/README.md): look at it as sketch, shape, colour, light and final, and measure it, before the long render.
>
> **Before the long render:** [`anime-factory/README.md`](anime-factory/README.md): the whole film as a storyboard with the voice, for a yes on the phone.
>
> **Need a kick, a fall, a dodge or a rock?** [`move-library/README.md`](move-library/README.md) has 204 ready moves for our fighters, [`rock-library/README.md`](rock-library/README.md) has 16 rocks.
>
> **Timing a hit, or checking a finished film?** [`anime-studio/README.md`](anime-studio/README.md): hits with a real freeze, and one command that makes all review sheets.

The engine behind the Tantoons anime-fight Shorts (Ep 10 onwards).

- **`engine60/` is the newest version (Ep 16, "The Heavy Crown") and the starting point for every new episode.** 60 fps, a Blender opening, a colour-matched fast cel engine for the rest, and the automatic QA gate.
- `engine/` is the older 30 fps, all-Blender version (Ep 15, "The Equalizer"). Keep it for its characters and sets.
- `episodes/` keeps the code of Ep 10-14 for the same reason.

## Rules that win
1. The episode brief from the channel owner: follow it as written (names, props, script).
2. `PRODUCTION_SPEC.txt`: permanent rules for every Short (60 fps, captions, hit-stops, tight ending, QA gate).
3. The older `tantoons-bible` skill only where it does not disagree with 1 and 2. Its Remotion-only and Mr. Boater rules do not apply to these episodes.

## Start a new episode
```bash
bash blender-engine/setup.sh                  # once per workspace; then run the export line it prints
cp -r blender-engine/engine60 ~/epNN && cd ~/epNN
```
| Step | File | What to change |
|---|---|---|
| Speed and length | `fps.py` | `FPS`, `DUR`. Nothing else in the project holds a frame rate |
| Voices | `audio/lines.py`, `audio/build_voice.py` | lines, speaker, start time, latest end, caption chunks. Raw takes are `audio/raw_*.mp3` with their word times in `.json` |
| Characters | `cast.py`, `rig.py`, `faces.py` | outfits, damage states, faces. `rig.pose()` lists every pose control |
| Sets, props, effects | `world.py`, `fx.py` | |
| Shots | `show.py` (cuts, light, camera shake, hit-stop holds), `shots_a.py`, `shots_b.py`, `shots_c.py` | `shot(t)` returns who stands where, camera and light, for any time in seconds |
| Score and SFX | `audio/mix.py` | all synthesised, nothing sampled |
| Captions | `caps.py` | writes `cap.ass` and `caps.json` |
| Finishing | `post.py` | ink hit-stops (`INKS`), debris wipe, grade, final encode |

```bash
(cd audio && python3 spans.py && python3 build_voice.py && python3 mix.py) && python3 caps.py
python3 strip.py look.jpg 8 270 0 5 .1        # quick contact sheet: columns, width, from, to, step
python3 hl.py head.jpg R smirk 1               # head turntable: R or V, expression, damage 0-2
python3 check.py                              # every frame: pops, stretched limbs, feet under the floor, camera in walls
mkdir -p hero && SPP=8 TH=1 $BPY bl.py 0 295  # Blender opening, 0:00-0:04.9, safe to stop and resume
python3 post.py frames 0 4080                 # everything else (after the hero frames), one file per second of film
mkdir -p deliver && python3 post.py final "deliver/Episode.mp4"
python3 qa.py "deliver/Episode.mp4"           # QA GATE: exit code 1 = do not ship
python3 post.py still .3334 deliver/cover.png  # caption-free cover frame
```
On 2 CPU cores: about 0.6 s per frame in the fast engine and 10-25 s per frame in Blender, so a 68 s episode is about 2 h.

To change one shot, delete its `chunks/cNNN.mkv` (NNN = the second it covers) and run the `frames` line again.

## How the two engines match
Both draw the same meshes with the same formula: two flat tones, one shadow, crisp rims, inverted-hull ink in `#0D0D12`. `cel.c` does it in C, `cel.osl` does it inside Blender Cycles. `python3 cmp.py <frame>` compares a finished Blender frame with the fast one (Ep 16: 0.7/255 average difference). The hand-off sits under the debris wipe at 0:04.7-0:05.1.

## The QA gate (`qa.py`)
Reads the finished MP4, not the project: format, exact length, loudness, silence under -60 dB, 2.5-3.2 words/s, no overlaps, 150 ms padding and 150 ms before cuts, ducking, room bed at -22 dB, no sirens or sliding tones, no dead air outside the scripted silence, a rising loop whoosh, speech-to-text of every clip and of the final mix against the script, captions word for word with one gold word in every block and one locked baseline (Y 72 %), no black, flat or frozen frames, and a full-lens wipe. The sound detectors live in `audio_gate.py`. Writes `qa_sheet.png` and `qa_report.txt` next to the film. The sheet's timestamps are the `want=` line. Still look at the sheet and watch the film: the gate cannot judge acting.

## Lessons from the Heavy Crown polish patch (apply to every episode)
- **Score:** taiko, distorted sub, low brass, bowed strings. No plucks, mallets or ticking.
- **Tension:** steel creaks, bowstring groans, heartbeat. Never a rising oscillator: viewers hear a siren.
- **No dead air:** every gap between lines gets reactive sound (steps, cloth, scrapes, breathing, stone, magma).
- **Speed lines** stay thin, tapered, at the edges, and never cross a face. No thick horizontal bars.
- **Acting:** no idle standing. Every beat needs anticipation, a small overshoot and a settle. `pk()` does this for pose keys. Smirks are narrow-eyed and one-sided (`faces.py`: `smirk`, `cocky`, `snarl`).
- **Arms and feet:** `sockets()` and `plant()` in `show.py` keep arms at their real length and feet on the floor. Check with `check.py`.
- **Damage is permanent:** broken pillars, a collapsed throne and dropped weapons stay that way until the last frame. One mesh per weapon for the whole film.
- **Lips** follow the real word times (`viseme()` in `show.py`), with brow and head accents on the stressed word.
- `hp` in a pose: positive = chin down, negative = chin up.

## Notes
- Voices: ElevenLabs `eleven_v4`. Narrator Liam `TX3LPaxmHKxFdv7VOQHJ`, Jax and Riven Harry `SOYHLrjzK2X1ezoPC6cr`, Aurelius George `JBFqnCBsd6RMkjVDRZzb`. Keep the same narrator in every episode. Credit ElevenLabs in the description.
- `bpy` 5.3.1 prints an `oslquery` / `CyclesRender.__del__` error when `bl.py` starts. It is harmless.
- ElevenLabs word times can be up to 0.3 s late. `audio/align.py` finds the real ones.
- Paths inside `episodes/` still point at the old workspace. They are for reference, not ready to run.
- Caption font: Lilita One (SIL Open Font License 1.1).
