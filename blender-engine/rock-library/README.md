# rock-library: 16 rocks for sets and rubble
Grown with [Infinigen](https://github.com/princeton-vl/infinigen) (BSD-3 licence), shrunk to 520 triangles each, drawn in our ink look. See `rocks.jpg`.
```python
from rocks import rock                       # copy rocks.py and rocks.npz into the engine
C.fr.add(rock(3, (1.2, .4, 0), .8, turn=1.2, m='rub'))
```
More: `python grow.py rocks.npz 17 18 19` in a Python 3.11 environment with Infinigen (`INFINIGEN_MINIMAL_INSTALL=True pip install <repo>`, then add gin-config, psutil, landlab and whatever it asks for). Under a second per rock on a processor. Its full worlds are photorealistic and far too heavy for us; only single objects are useful.
