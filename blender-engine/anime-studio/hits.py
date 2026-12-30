# hits.py: hits that land. Goes into an episode's engine, next to post.py.
#
#   in post.py, after show.HOLD and INKF are set:   import hits; hits.install(show, sys.modules[__name__])
#   in episode.json:                                "hits": {"22.20": "big", "34.60": "final"}      no "hits" = nothing changes
#
# What happens at every hit (60 fps):  ink 2-3 -> freeze, only the camera shakes -> the film catches up -> normal
# The catch-up is the trick: the film gets no longer, so voice, music and captions stay where they are.
import math, numpy as np
#         ink  freeze  catch-up (frames)  shake (metres at 4 m)
KIND = {'small': (2, 3, 10, .010), 'big': (3, 10, 26, .022), 'final': (3, 17, 40, .034)}
LIST = []; FPS = 60
def warp(t):                           # film time -> the moment that is drawn
    for h, (ink, frz, rec, _) in LIST:
        a = h + (ink + frz) / FPS; b = a + rec / FPS
        if h <= t < a: return h + .0008
        if a <= t < b: u = (t - a) / (b - a); return h + .0008 + (b - h) * (u * u * (3 - 2 * u) * .35 + u * .65)
    return t
def frozen(t):
    for h, (ink, frz, _, k) in LIST:
        if h <= t < h + (ink + frz + 6) / FPS: return h, k, (t - h) * FPS, ink + frz
def kick(t):                           # the camera is the only thing alive in the freeze: a hard kick that rings out
    z = frozen(t)
    if not z: return np.zeros(3), 0.
    h, k, n, m = z; e = k * max(0., 1 - n / (m + 6)) ** 1.4; s = 1 if int(n) // 2 % 2 == 0 else -1
    return np.array([s * e, 0., -s * e * .55]), s * e * 14
def install(show, post, plan=None, fps=None):
    global FPS
    from fps import EP, FPS as F
    plan = EP.get('hits') or {} if plan is None else plan; fps = FPS = fps or F; LIST[:] = []; cuts = sorted(list(EP.get('cuts') or getattr(show, 'CUTS', [])) + [EP.get('seconds', 1e9)])
    if not plan: return
    for h, k in sorted((float(h), k) for h, k in plan.items()):
        ink, frz, rec, amp = KIND[k] if isinstance(k, str) else k; f0 = round(h * fps); room = round(min(c for c in cuts + [1e9] if c > h + .02) * fps) - f0
        rec = min(rec, room - ink - frz)                                                                  # everything is caught up when the next shot starts
        if rec < frz + ink: print(f'hits: only {room} frames until the cut after {h:.2f} s. Use a smaller hit there.'); continue
        LIST.append((f0 / fps, (ink, frz, rec, amp)))
    old, sh0 = show.hold, show.shake; mine = lambda t: any(h - 1e-6 <= t < h + (k[0] + k[1] + k[2]) / fps for h, k in LIST)
    def hold(t): return warp(t) if mine(t) else old(t)
    def shake(t):                      # setf hands over the drawn moment, the kick needs the real one
        r = getattr(show.C, 'real', t); a, b = sh0(t); c, d = kick(r); return a * (0 if frozen(r) else 1) + c, b * (0 if frozen(r) else 1) + d
    show.hold, show.shake = hold, shake
    for h, (ink, frz, rec, _) in LIST:
        f0 = round(h * fps); had = [post.INKF[f] for f in range(f0, f0 + 4) if f in post.INKF]
        if had and len(had) < ink: post.INKF.update({f0 + i: had[-1] for i in range(len(had), ink)})      # a longer ink panel: hold the last one
        for w, V in getattr(show, 'VIS', {}).items():                                                    # lips would lag behind the voice
            if any(p is not None and h < a < h + (ink + frz + rec) / fps for a, p in V): print(f'hits: {w} talks right after {h:.2f} s. Use "small" there or move the line.')
