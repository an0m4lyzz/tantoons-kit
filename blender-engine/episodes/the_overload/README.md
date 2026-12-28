# The Overload (Brant vs. Krag)

40.0 s, 60 fps, 2160x3840, 21 shots, 18 spoken lines. The picture, the score and most effects are made in code.

- `BRIEF_the_overload.md`: the brief it was built from. `POLISH_PATCH.md`: the 7-section polish patch this version applies. `refs/`: the two character sheets.
- `engine/cast.py` (both characters), `visage.py` (Brant's face), `world.py` (the sunlit atrium), `poses.py`, `shots.py` (every shot), `show.py` (cuts, faces, visor, cracks, camera shake).
- `engine/audio/mix.py`: score and effects, synthesised. `audio/sfx/`: two roars and one ceramic fracture made with ElevenLabs, layered under every roar and heavy hit. `takes.json`: which voice take each line uses.

Build it: compile the renderer once (`gcc -O3 -march=native -ffast-math -shared -fPIC cel.c -o cel.so -lm`), then
`python audio/build_voice.py`, `python caps.py`, `python audio/mix.py`, `python qa.py audio`, `python render.py night`, `python qa.py film out/The_Overload.mp4`.

Checks worth keeping: `check.py` (limb jumps, over-stretched arms, feet under the floor, sliding feet), `strip.py` (motion strips), `psheet.py` (finished stills), `zoom.py` (4K crops of faces).

Learned here
- Look at faces at 4K, not only on a contact sheet: hanging hair strands read as hooks up close, and flat hair locks turn into ribs in profile.
- When two fighters are turned towards the lens, a point-of-view shot needs its own straight-on staging.
- If the speech check mishears a word, hold its soft consonant slightly longer (`hold` in `takes.json`) instead of slowing the whole line.
