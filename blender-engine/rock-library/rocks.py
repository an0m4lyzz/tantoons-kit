# 16 ready rocks for sets and rubble. Copy rocks.py and rocks.npz into an episode's engine.
#   from rocks import rock
#   C.fr.add(rock(3, (x, y, 0), .8, turn=1.2, m='rub'))      number 1-16, place on the floor, size in metres (longest side), any material of the episode
import os, numpy as np
from geo import Build
from rig import RZ
_Q = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rocks.npz'))
def rock(n, at, size=.8, turn=0., m='rub', sink=.05, ink=.8):
    V = _Q[f'v{n}'].astype(float) * size @ RZ(turn).T; V[:, 2] -= V[:, 2].min() + sink * size; b = Build(); b.add(V + np.array(at, float), [tuple(t) for t in _Q[f't{n}']], m, ink, False, True); return b.mesh()
