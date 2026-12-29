# LOOK AT A SHOT FOUR TIMES. Sketch, colour, light, final, plus the fighters as black shapes. Same scene, same camera, same moment.
#   python3 passes.py <episode> --t 4.4,8.5,22.2          any moments, in seconds
#   python3 passes.py <episode> --shot 3                  start, middle and end of shot 3
#   python3 passes.py <episode> --t 4.4 --only sketch     one pass, bigger
# Read the sheet from the top. The first row that looks wrong is where the shot broke: fix it there, not in a later row.
import argparse, os, cv2, numpy as np
from _engine import open_engine
ap = argparse.ArgumentParser(); ap.add_argument('episode'); ap.add_argument('--t'); ap.add_argument('--shot', type=int); ap.add_argument('--only', choices=['sketch', 'colour', 'light', 'final', 'shape']); ap.add_argument('--out', default='passes.jpg'); a = ap.parse_args(); out = os.path.abspath(a.out)
E = open_engine(a.episode)
if a.shot: x, y = E.shots()[a.shot - 1]; T = [x + .02, (x + y) / 2, y - .03]
else: T = [float(v) for v in a.t.split(',')] if a.t else [.02, E.DUR * .37, E.DUR * .74]
ASK = dict(sketch='1 SKETCH  clear what it is, where to look?', shape='1b SHAPE  does the pose read in black?', colour='2 COLOUR  does the eye land on the fighter?', light='3 LIGHT  do I believe the space?', final='4 FINAL  does it hold up at 100%?')
rows = [a.only] if a.only else ['sketch', 'shape', 'colour', 'light', 'final']; w = 540 if a.only else 300; h = w * 16 // 9; R = []
for how in rows:
    L = []
    for t in T:
        if how == 'final': im = E.final(t, w * 2, 1)
        elif how == 'shape':
            m = E.draw(E.scene(t), 'mask', w * 2); im = np.full_like(m, 238); hit = m.max(2) > 90; im[hit] = (18, 18, 22); im[hit & (m[..., 1] > 90)] = (120, 24, 24)   # second fighter dark red, so overlaps show
        else: im = E.draw(E.scene(t), how, w * 2, 1)
        im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[:, :, ::-1].copy(); cv2.putText(im, f'{t:.2f} s', (8, h - 10), 0, .5, (0, 0, 0), 4); cv2.putText(im, f'{t:.2f} s', (8, h - 10), 0, .5, (255, 255, 255), 1); L += [im, np.full((h, 6, 3), 20, np.uint8)]
    r = np.hstack(L[:-1]); bar = np.full((30, r.shape[1], 3), 20, np.uint8); cv2.putText(bar, ASK[how], (8, 21), 0, .52, (90, 200, 250), 1, cv2.LINE_AA); R += [bar, r]
cv2.imwrite(out, np.vstack(R), [1, 90]); print('saved', out, '- open it and look')
