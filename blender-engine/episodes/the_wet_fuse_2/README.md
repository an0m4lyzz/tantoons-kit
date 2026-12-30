# The Wet Fuse, second build (Cole vs. Zara)

Same story, voices, sound, captions and cuts as [`../the_wet_fuse`](../the_wet_fuse). New picture, made with [`../../motion-studio`](../../motion-studio):

- **Scenery** (`engine/scenery.py`): a hill town, lighthouse, sailing boats, gulls that scatter at each blast, flags, lamps and harbour clutter above; coral, kelp, fish schools that flee the shock waves, a turtle, a wreck and rock arches below.
- **Movement**: shots 3, 4, 6-11, 14-16, 18 and 19 acted again. Overlap on every pose, real footsteps, and `engine/human.py` keeps every joint inside human range (133 broken joints before, a handful of frames a few degrees over now). After any pose change run `python human.py`, it rewrites `joints.npz`.

---

42.0 s, 60 fps, 2160x3840, 20 shots, 16 spoken lines. The picture, the score and every effect are made in code; the voices are ElevenLabs.

- `BRIEF_the_wet_fuse.md`: the brief it was built from. `refs/`: turnaround, expressions and action sheets.
- `engine/cast.py` (Cole, Zara, whole and broken gauntlets), `visage.py` (both faces), `world.py` (the pier and the sea floor), `poses.py`, `shots.py` (every shot), `show.py` (cuts, faces, lip sync), `cover.py` (the cover, staged from its own camera).
- `engine/audio/mix.py`: score and effects, synthesised. Everything from 16.55 to 36.8 s is muffled by the sea. `takes.json`: which voice take each line uses.

Build it: compile the renderer once (`gcc -O3 -march=native -ffast-math -shared -fPIC cel.c -o cel.so -lm`), then
`python audio/build_voice.py`, `python caps.py`, `python audio/mix.py`, `python qa.py audio`, `python render.py night`, `python qa.py film out/The_Wet_Fuse.mp4`, `python cover.py out/The_Wet_Fuse_cover.png`.

Checks worth keeping: `check.py` (limb jumps, over-stretched arms, sliding feet), `strip.py` (motion strips), `capprev.py` (one captioned frame per phrase), `zoom.py` (4K crops of faces).

## Newer cut: hits that land (30 Dec, afternoon)
Five hits now freeze (`"hits"` in `engine/episode.json`, see [`../../anime-studio`](../../anime-studio)), and the third sky bomb at 0:06.65 has real bass. Length, cuts, voices and captions are the same. 32/32 checks passed.
Empty the `hits` list to get the earlier picture back.
