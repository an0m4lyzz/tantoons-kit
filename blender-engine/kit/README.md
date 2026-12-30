# The Tantoons kit: start every new episode here

It joins the two best engines: The Rail Grind (newest look, faces, plasma, voices) and the Heavy Crown checks, plus three new things: a brightness grade, bigger captions and a retention gate.

```bash
python3 kit/new_episode.py "Shadow Duel" --seconds 44   # makes episodes/shadow_duel/engine
cd episodes/shadow_duel/engine
gcc -O3 -march=native -ffast-math -shared -fPIC cel.c -o cel.so -lm      # Windows: same, with MinGW gcc
```
Then, in this order:

1. **Read `NEXT_VIDEO_RULES.md`.** Plan the first 10 seconds before anything else.
2. **`episode.json`**: title, seconds, the silence, the QA sheet labels, `cuts` (the list of cut times in seconds; the gate is exact with it and only estimates without it).
3. **Voices**: `audio/lines.py`, save the ElevenLabs takes as `audio/raw_*.mp3`, then `spans.py`, `takes.json`, `build_voice.py`, `mix.py`.
4. **Picture**: rewrite `cast.py`, `world.py`, `shots_a.py`, `shots_b.py`, `show.py`, and the `INKS` and `WHIP` tables in `post.py`. They still hold The Rail Grind, as a working example. The shared parts are `rig`, `geo`, `cel.c`, `bl`, `visage` (faces), `plasma` (beams), `fx`, `act`, `look`, `audio/synth`.
5. `python3 caps.py`, `python3 check.py`, `python3 qa.py audio`
6. `python3 render.py night` (or `gentle`). Stop and start it whenever you like. It opens no extra windows.
7. `python3 qa.py film out/<name>.mp4`. Any FAIL means it does not ship. Then `python3 ../../../anime-studio/review.py out/<name>.mp4 . review <bpm>` and look at the four sheets. Then watch it in motion.

To try the tools first: `python3 kit/new_episode.py "Kit Test" --example`.

## What is in here
| File | Job |
|---|---|
| `new_episode.py` | Copies the engine, clears the old voices, adds everything below |
| `hits.py` (from `anime-studio/`) | Real freeze on every hit listed under `"hits"` in `episode.json` |
| `render.py` | One resumable render for Windows and Linux |
| `retention.py` | Gate on why viewers leave: length, brightness, first 10 seconds, long shots, standing still, title. Also runs alone: `retention.py film.mp4 episode.json` |
| `grade.py` | Lifts shadows and mid-tones for phones, keeps ink lines black. Set `"grade"` in `episode.json` (0 off, 0.6 normal, 0.85 for a very dark film). Fix the set lighting first |
| `caps.py` | Caption pill with the gold word pop at 120 px, never under 112. Long lines are shown phrase by phrase by themselves |
| `qa.py`, `audio_gate.py` | The full film and sound gate, driven by `episode.json` |

## 4K for YouTube
YouTube compresses every upload again, and 1080p gets the hardest squeeze. So the kit now draws real 2160x3840 at 60 fps (`"width": 2160` in `episode.json`), not an enlarged 1080p. Lines, bursts, blur and captions all scale.
- Upload the finished MP4 as it is. Metricool stores it untouched. Its limit for YouTube is 500 MB; a 45 s film is about 300 MB. `qa.py` checks this.
- On 2 cores the fast engine needs about 1-3 s a frame, but Blender needs about a minute a frame. The two look almost the same, so set `"blender_frames": 0` when time is short.
- Test copy: `"width": 1080`.

## Notes
- The speech check needs `sherpa-onnx-whisper-small.en`. Put its folder in `episode.json` as `"whisper"`.
- `hp` in a pose: positive = chin down, negative = chin up.
- `cairocffi.py` in the Rail Grind engine is a stand-in for Windows. `new_episode.py` removes it where the real library is installed.
- Without `cuts`, shot lengths are estimates (`LOOK`), because fast fights hide cuts. Check those by eye.
- Tested on Linux only: starter, stills, captions, the full gate on The Rail Grind, and a short 4K render with three Blender frames. The Windows path of `render.py` has not been run yet.
