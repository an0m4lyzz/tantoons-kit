# WEIGHT, for shots.py. Everything depends on t only, so any frame can be drawn alone and rendered in any order.
#   sys.path.append('<this folder>') or copy this file into the episode, then:  from feel import *
import math
def spring(t, f=2.2, d=.45):   # 0 before the start, passes 1, settles on 1. f = swings per second, d = damping 0..1
    if t <= 0: return 0.
    w = 2 * math.pi * f; q = w * math.sqrt(1 - d * d); return 1 - math.exp(-d * w * t) * (math.cos(q * t) + d * w / q * math.sin(q * t))
LIGHT, BODY, HEAVY, GIANT = dict(f=3.5, d=.40), dict(f=2.4, d=.55), dict(f=1.5, d=.70), dict(f=.9, d=.80)   # sleeve or hair tip, fighter, armour or hammer, boss
def late(fn, t, frames, fps=60): return fn(t - frames / fps)   # loose parts do what the body did, a few frames later: chest 1, hands 3, hair and cloth 4-6
def squash(k): return (1 / math.sqrt(max(.2, 1 - k)),) * 2 + (1 - k,)   # k = .2: 20 % lower and wider in both directions, same volume -> scale (x, y, z)
def heavy(t, a, b):   # 0 -> 1 for a big mass: slow to start, hard stop, 3 % back
    u = max(0., min(1., (t - a) / (b - a))); return u ** 2.6 if u < 1 else 1 - .03 * math.exp(-(t - b) * 14) * math.sin((t - b) * 30)
def coil(t, hit, frames=11, fps=60):   # 1 while the fist is cocked, sinking a little every frame, 0 from the hit on
    s = hit - frames / fps; return 0. if t < s - .18 or t >= hit else min(1., (t - s + .18) / .18) * (1 + .06 * max(0., t - s) * fps / frames)
def loopnoise(t, dur, seed=0., n=1):   # smooth wobble that ends where it began: only whole cycles
    a = 2 * math.pi * t / dur * n; return .6 * math.sin(a + seed) + .3 * math.sin(2 * a + seed * 2.3) + .1 * math.sin(3 * a + seed * 4.1)
if __name__ == '__main__':
    for n, k in (('LIGHT', LIGHT), ('BODY', BODY), ('HEAVY', HEAVY), ('GIANT', GIANT)): v = [spring(i / 60, **k) for i in range(240)]; print(f"{n:6s} arrives in {next(i for i, x in enumerate(v) if x > .98):3d} frames, goes {100 * (max(v) - 1):4.1f} % too far, still after {max([i for i, x in enumerate(v) if abs(x - 1) > .01]) + 1:3d}")
    x, y, z = squash(.2); assert abs(x * y * z - 1) < 1e-9 and abs(loopnoise(0, 9, 2) - loopnoise(9, 9, 2)) < 1e-9 and spring(0) == 0 and abs(spring(9) - 1) < 1e-6 and abs(heavy(9, 0, 1) - 1) < 1e-6; print('ok')
