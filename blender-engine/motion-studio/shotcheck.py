# MEASURE THE STAGING before anything is rendered. Every shot, a few moments each, straight from the engine.
#   python3 shotcheck.py <episode> [--step .3]
# LOOK = open that moment with passes.py and decide. It is a list of places to look, not a verdict: a close-up or a hidden fighter can be on purpose.
import argparse, os, sys, json, cv2, numpy as np
from multiprocessing import Pool
ap = argparse.ArgumentParser(); ap.add_argument('episode'); ap.add_argument('--step', type=float, default=.3); a = ap.parse_args()
W, H = 216, 384; E = None
def init():
    global E
    from _engine import open_engine
    sys.stdout = open(os.devnull, 'w'); E = open_engine(a.episode)
def one(t):
    sc = E.scene(t); who = [(n, G) for n, G, _ in sc[4]]; cam = sc[1]; m = E.draw(sc, 'mask', W, 1); Y = E.final(t, W, 2).astype(np.float32) @ np.array([.299, .587, .114], np.float32); o = dict(t=t, f={})
    any_ = m.max(2) > 90; o['big'] = float(any_.any(1).sum() / H)
    for n, G in who:
        k = m[..., E.fighters.index(n) % 3] > 90; px = int(k.sum()); d = dict(px=px / (W * H))
        if px > 60:
            ys, xs = np.where(k); d['h'] = float((np.percentile(ys, 99) - np.percentile(ys, 1)) / H); d['cx'] = float(xs.mean() / W)
            ring = (cv2.dilate(k.astype(np.uint8), np.ones((15, 15))) > 0) & ~any_; d['val'] = float(abs(Y[k].mean() - Y[ring].mean())) if ring.sum() > 60 else None; d['spread'] = float(Y[k].std())
        p = E.project(cam, G['hc'])
        if p:
            r = p[2] * .14; d['head'] = (float(p[0]), float(p[1]), float(r)); x, y = int(p[0] * W), int(p[1] * H); rr = max(2, int(r * H * .6)); box = k[max(0, y - rr):y + rr, max(0, x - rr):x + rr] if 0 <= x < W and 0 <= y < H else np.zeros((1, 1)); d['seen'] = float(box.mean()) if box.size else 0.
        o['f'][n] = d
    return o
if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    d = os.path.abspath(a.episode); d = d + '/engine' if os.path.isdir(d + '/engine') else d; ep = json.load(open(d + '/episode.json', encoding='utf-8')); cuts = [c for c in ep.get('cuts', []) if 0 < c < ep['seconds']]
    if not cuts: sys.exit('Fill in "cuts" in episode.json first: the list of cut times in seconds.')
    e = [0.] + cuts + [float(ep['seconds'])]; J = [(i, float(t)) for i, (x, y) in enumerate(zip(e, e[1:])) for t in np.arange(x + .06, y - .03, a.step)]
    with Pool(os.cpu_count() or 2, init) as p: R = p.map(one, [t for _, t in J], 4)
    caps = json.load(open(d + '/caps.json', encoding='utf-8')) if os.path.exists(d + '/caps.json') else []; fps = ep.get('fps', 60); spoken = lambda t: not caps or any(c.get('fa', 0) / fps <= t <= c.get('fb', 0) / fps for c in caps if 'fa' in c)
    tot = 0; small = 0
    for i, (x, y) in enumerate(zip(e, e[1:])):
        S = [r for (j, _), r in zip(J, R) if j == i]; L = []; best = max(r['big'] for r in S)
        if best < .33: small += 1; L.append((f'fighters fill only {best:.0%} of the height (rule: a third)', S[0]['t']))
        for n in {n for r in S for n in r['f']}:
            Q = [(r['t'], r['f'][n]) for r in S if n in r['f']]; vis = [(t, q) for t, q in Q if q.get('seen', 0) > .35]
            cap = [t for t, q in vis if spoken(t) and q['head'][1] - q['head'][2] * .7 < .75 and q['head'][1] + q['head'][2] * .7 > .70 and .06 < q['head'][0] < .94]
            if cap: L.append((f'{n}: face behind the captions', cap[0]))
            off = [t for t, q in vis if not (.08 < q['head'][0] < .86) or not (.10 < q['head'][1] < .80)]
            if len(off) > len(vis) * .5 and vis: L.append((f'{n}: head near the edge or under the YouTube buttons in {len(off)}/{len(vis)} looks', off[0]))
            v = [(q['val'], q['spread'], t) for t, q in Q if q.get('val') is not None and q['px'] > .02]
            low = [t for c, s, t in v if c < 14 and s < 38]
            if v and len(low) > len(v) * .5: L.append((f'{n}: same brightness as the background, only colour separates them', low[0]))
        tot += len(L); print(f"shot {i + 1:2d}  {x:5.1f}-{y:4.1f} s  fighters {best:4.0%} high  " + ('ok' if not L else '')); [print(f'        LOOK {m}  -> --t {t:.2f}') for m, t in L]
    ln = np.diff(e); print(f"\n{len(ln)} shots, {tot} things to look at. {small} wide shot(s) with small fighters (rule: one at most).")
    if ln.std() / ln.mean() < .18: print('LOOK every shot has nearly the same length: use at least one very short and one longer one.')
