# The Rail Grind (Kael vs Vexia): where things stand

**FINISHED 2026-12-28 18:32. rail_grind\out\Tantoons_The_Rail_Grind.mp4 passed 23/23 checks and was sent to the user. Not posted anywhere.**

Updated 2026-12-28, evening. Brief: `BRIEF_rail_grind.md`. The user said: no more questions, 100% maximum quality, render without holding back. Stay inside C:\tantoons, leave PredatorSense alone, keep render windows visible.

## Render
- `RAIL GRIND night render (full speed).bat` (visible window) runs `rail_grind\render.py night`; gentle and stop versions sit next to it. Resumable, one at a time, log in `rail_grind\render_log.txt`. The .bat files in Tantoons-laptop render Ep 15 only.
- Quality: Blender opening F0-289 at 48 samples (`hero\`), fast engine at 4x4 supersampling (`chunks\cNNN.mkv`, 60 frames each), final H.264 in `rail_grind\out\`.
- Shots where Vexia talks wait until her four lines exist in `audio\segments.json`; run the launcher again after that. If a shot's code changes, move its old chunk or hero frames away first, because finished files are kept.

## Voices (ElevenLabs flow T8irM0MD41dXbvJ6iaSv, model eleven_v4)
- Narrator = Liam (raw_N0, raw_N1), Kael = Will (raw_K0): done, word-perfect.
- Vexia = Laura `FGY2WhTYpPnrIDTdsKH5`: recorded (raw_V0, raw_V1), all four lines in.
- To change a voice line, in order: `audio\spans.py` (run inside `audio`), add trapped / midair / riding / down to `audio\takes.json`, `audio\build_voice.py`, `audio\mix.py`, `caps.py`, `qa.py audio`, launcher, `qa.py film out\Tantoons_The_Rail_Grind.mp4`.

## Code
- `visage.py` replaces faces.py. `tools\patch1-10` and `stage1-3` are already applied: never run again.
- `show.py` directs, `shots_a.py` / `shots_b.py` hold the shots, `post.py` finishes frames, `audio\synth.py` holds the instruments, `audio\mix.py` the score, `caps.py` the captions (Poppins Black).

## Brief conflicts already settled
- Floor cracks start at 6.60; boots stay above the beam; Vexia = turnaround outfit plus long gauntlets, no back jets; opening uses Cycles instead of Eevee; camera sits on Kael's left flank; captions may cross camera cuts inside a scene.
- Some lines run a little past the brief's end frame because voices may not be sped up over 1.05x. "Checkmate" starts at F1896, not F1923, so it clears the silence.

## After the film passes
- Deliver the MP4, `out\qa_sheet.png` (look at all 16 frames), `out\hero_cover.png` (F1200 without captions), title, tags and pinned comment from the brief. Never post without an explicit OK.

## Notes for next time
- User wants no popup windows: run render.py in the app's Terminal panel.
- show.py now keeps the camera above 0.12 m. Impact shake had pushed it under the floor (F2087 was black, F511 slightly).
- Older versions of edited files: temp\before_vexia.
