# The Wet Fuse (Cole vs. Zara)

42.0 s, 60 fps, 2160x3840, 20 shots, 16 spoken lines. The picture, the score and every effect are made in code; the voices are ElevenLabs.

- `BRIEF_the_wet_fuse.md`: the brief it was built from. `refs/`: turnaround, expressions and action sheets.
- `engine/cast.py` (Cole, Zara, whole and broken gauntlets), `visage.py` (both faces), `world.py` (the pier and the sea floor), `poses.py`, `shots.py` (every shot), `show.py` (cuts, faces, lip sync), `cover.py` (the cover, staged from its own camera).
- `engine/audio/mix.py`: score and effects, synthesised. Everything from 16.55 to 36.8 s is muffled by the sea. `takes.json`: which voice take each line uses.

Build it: compile the renderer once (`gcc -O3 -march=native -ffast-math -shared -fPIC cel.c -o cel.so -lm`), then
`python audio/build_voice.py`, `python caps.py`, `python audio/mix.py`, `python qa.py audio`, `python render.py night`, `python qa.py film out/The_Wet_Fuse.mp4`, `python cover.py out/The_Wet_Fuse_cover.png`.

Checks worth keeping: `check.py` (limb jumps, over-stretched arms, sliding feet), `strip.py` (motion strips), `capprev.py` (one captioned frame per phrase), `zoom.py` (4K crops of faces).
