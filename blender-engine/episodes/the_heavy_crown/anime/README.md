# The Heavy Crown, made new (43.1 s, 1080x1920, 60 fps)

Same story, twist and voice as Episode 16. Five narrator lines are out (swung, bare, pierce, smiled, stone), the other eleven are word for word.

| File | What |
|---|---|
| `hero.py` | bright vault, light, one way to draw a picture |
| `a_poses.py`, `a_cast.py`, `a_fall.py` | 0 to 11.4 s: four cuts, the backhand, simulated flight into the pillar, the leap over the blade, the stuck sword |
| `b_poses.py`, `b_cast.py` | 10.2 to 20.2 s: bare-hand rush, the dagger crushed, the knockback, one knee |
| `c_cast.py` | 20.1 to 43.1 s: slide, three dodges with the cable, four steps that load the sword, the throw, the walk |
| `d_cast.py` | the loaded sword, its launch, the simulated flight into the throne |
| `film.py`, `film_b.py` | cameras, effects, faces, ink pictures |
| `t5.py`, `jump.py`, `steps.py` | body check, sudden jumps, every step for the sound |
| `audio/` | voice, score and effects, all timed to the contacts |

```bash
gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp cel.c -o cel.so -lm
pip install pocketsphinx cmudict
(cd audio && python3 build_voice.py) && python3 caps.py && python3 steps.py && (cd audio && python3 mix.py)
python3 film.py strip sheet.jpg 0 43 .25 16 150    # look at it
python3 film.py film out.mp4 0 43.1 60 1080        # picture only, then join audio/mix.wav and cap.ass with ffmpeg
```

## Real 4K (2160x3840)
`CRF=10 PRE=veryfast bash k4.sh` draws all frames again in 4K, in pieces (about 50 minutes on 2 cores), then `bash k4final.sh` adds captions and sound.

Colour: the pieces are saved with the bt601 matrix, so `k4final.sh` converts them to bt709. Only tagging them bt709 turns the reds orange (the first 1080p file had that fault).
