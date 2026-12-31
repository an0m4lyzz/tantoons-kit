# The Overload, anime rebuild

| File | What it is |
|---|---|
| `PROMPT.md` | The full prompt: style, acting, weight, 45 cuts, gates |
| `style.jpg` | The look: arena, speed, black shape, split strip |
| `boards.jpg` | One picture per cut |
| `style.py` | Draws the four style pictures |
| `board.py`, `cuts.py` | The moving storyboard. One line in `cuts.py` = one camera |

```bash
cp -r ../engine /tmp/ov && cp style.py board.py cuts.py ../../../move-library/{movelib.py,moves.npz} /tmp/ov && cd /tmp/ov
gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp cel.c -o cel.so -lm   # once
python3 board.py strip out.jpg 0,10,36        # look at single cuts
python3 board.py film out.mp4 30              # whole storyboard, about 20 minutes on one core
```

The storyboard shows new cameras and the new look on the **old** movement. Only the throw (2.9), the blown guard (26.7), the coil (32.2) and the landing (39.0) already move in a new way. The rest of the acting is gate 2 of the prompt.

Known to fix on the way: at 34.8 the giant fist covers Brant's face instead of passing over the hair; hit rings are still closed hoops; 17.2 the hands arrive late; long guard poses at 18.2 to 19.2 and 27.4 to 28.4.
