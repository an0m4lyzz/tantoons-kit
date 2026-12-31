# anatomy.py: no body leaves this file broken. Works with every fighter and every engine folder that has rig.py and human.py.
#
#   from anatomy import bake, check
#   P = bake(get, 'B', cast.BR, SECONDS, cuts=CUTS, hits=HITS)      # get(t) -> pose with p['xf']. Returns one corrected pose per film frame
#   check(P, 'B', cast.BR, cuts=CUTS, hits=HITS, contacts=[(4.90,'Lel',(x,y,z))])      # prints every fault with its time. Empty list = clean
#
# bake:  1. every joint is brought inside human limits (human.py)   2. elbows and knees swing on one arc instead of flipping   3. limits once more
# gate:  stops the render while a fault is open. A fault nobody can see (inside a dust cloud, off screen) needs a written reason:  gate(faults, allow=[(3.72,3.85,'hidden by the bench splinters')])
# check: joint limits, stretched limbs, flips, sliding feet, feet under the floor, hands inside the own body, lost balance, a fist beside its target
import math, numpy as np, rig, human as H
from rig import A, nz
D = math.pi / 180; FPS = 60
# Limits in degrees for a trained, healthy adult (usual clinical ranges, a little wider for a fighter). (low, high)
LIM = dict(neck_turn=(-80, 80), neck_nod=(-60, 58), neck_tilt=(-42, 42),
           spine_twist=(-56, 56), spine_bend=(-32, 88), spine_side=(-38, 38),
           elbow=(0, 152), upper_arm_back=(-180, 66), forearm_roll=(-102, 102), wrist=(0, 68), fist_wrist=(0, 24),
           hip_forward=(-42, 135), knee=(0, 152), knee_vs_toes=(-52, 52), ankle_up=(-36, 180), ankle_point=(-180, 68))
def world(p, c):
    G = rig.body(c, dict(p)); R, T = p['xf']; f = lambda v: R @ A(v, float) + T; o = {k: f(G[k]) for k in ('hip', 'ch', 'hc')}
    for L in 'LR': o[L] = {k: f(G[L][k]) for k in ('sh', 'el', 'h', 'hj', 'kn', 'an', 'sole')}
    return o
_a = lambda u, v: math.acos(max(-1, min(1, float(nz(u) @ nz(v))))) / D
def angles(p, c, clench=True):   # every joint of one pose, in degrees
    G = rig.body(c, dict(p)); CM = G['CM']; X = CM.T @ G['HM']; o = dict(neck_nod=math.asin(max(-1, min(1, float(X[2, 1])))) / D, neck_turn=math.atan2(-X[0, 1], X[1, 1]) / D, neck_tilt=math.atan2(-X[2, 0], X[2, 2]) / D)
    o['spine_twist'], o['spine_bend'], o['spine_side'] = p['twist'] / D, p['bend'] / D, p['side'] / D; HR = G['HMx']
    for L in 'LR':
        g = G[L]; s = 1 if L == 'L' else -1; u = nz(g['el'] - g['sh']); v = nz(g['h'] - g['el']); o['elbow' + L] = _a(u, v); ul = CM.T @ u; o['upper_arm_back' + L] = math.asin(max(-1, min(1, ul[1]))) / D if ul[2] < .5 else 0.
        m, _, _ = H.hinge(CM, u, v, s); ro, fl, si = H.wristparts(v, g['f'], g['n'], m); o['forearm_roll' + L] = ro / D; k = p.get('k' + L); fist = k == 'fist' or (not isinstance(k, str) and k is not None and np.mean(k) > 3.4); o[('fist_wrist' if fist and clench else 'wrist') + L] = math.hypot(fl, si) / D
        t = nz(g['kn'] - g['hj']); sh = nz(g['an'] - g['kn']); tl = HR.T @ t; o['hip_forward' + L] = math.atan2(-tl[1], -tl[2]) / D if abs(tl[0]) < .93 else 0.; o['knee' + L] = _a(t, sh)
        ax = nz(g['an'] - g['hj']); r = g['kn'] - g['hj']; r = r - ax * (r @ ax); toe = g['FM'] @ A([0, -1., 0]); q = toe - ax * (toe @ ax); o['knee_vs_toes' + L] = H.sgn(nz(r), nz(q), ax) / D if np.linalg.norm(r) > .07 and np.linalg.norm(q) > .45 else 0.
        a = H.ankle(g['FM'], nz(g['kn'] - g['an'])); o['ankle_up' + L] = a; o['ankle_point' + L] = a
        o['arm_len' + L] = float(np.linalg.norm(g['h'] - g['sh']) / (c['ua'] + c['fa'])); o['leg_len' + L] = float(np.linalg.norm(g['an'] - g['hj']) / (c['th'] + c['sh']))
    return o
def straight(p, c):   # a closed fist sits straight on the forearm
    for L in 'LR':
        if p.get('k' + L) == 'fist' and p.get('f' + L) is not None:
            g = rig.body(c, dict(p))[L]; v = nz(g['h'] - g['el']); f = nz(g['f']); a = _a(v, f)
            if a > 9: p['f' + L] = H.swing(v, f) @ v if a < 1 else nz(H.rot(nz(np.cross(v, f)), H.soft(a, 9, 18) * D) @ v) if np.linalg.norm(np.cross(v, f)) > 1e-4 else v
    return p
def _cutid(f, cuts): return sum(f / FPS + 1e-6 >= x - 1e-6 for x in cuts)
def bake(get, who, c, sec, cuts=(), hits=(), ground=0., spine=True, t0=0.):
    n = int(round(sec * FPS)); T = [t0 + f / FPS for f in range(n)]; P = []; cut = [_cutid(f, [x - t0 for x in cuts]) for f in range(n)]; H.CUTF = [(x - t0) * FPS for x in cuts]
    near = [min([9.] + [abs(t - h) for h in hits]) for t in T]
    def tidy(p):
        p = dict(p)
        if spine:
            lo, hi = LIM['spine_twist']; q = H.soft(p['twist'], 44 * D, (hi - 2) * D); p['hyaw'] = p['hyaw'] + (p['twist'] - q); p['twist'] = q   # what the spine cannot turn, the hips turn
            p['bend'] = H.soft(p['bend'], 70 * D, 86 * D) if p['bend'] > 0 else H.soft(p['bend'], 22 * D, 30 * D); p['side'] = H.soft(p['side'], 28 * D, 36 * D)
        G = rig.body(c, dict(p))
        for L in 'LR':   # bones do not stretch: what is out of reach is reached less far
            g = G[L]; v = g['h'] - g['sh']; l = np.linalg.norm(v); m = (c['ua'] + c['fa']) * .995
            if l > m:
                if p.get('w' + L) is None: p['H' + L] = A(p['H' + L], float) - G['CM'].T @ (v * (1 - m / l))
                else: p['w' + L] = A(p['w' + L], float) - v * (1 - m / l)
            v = g['an'] - g['hj']; l = np.linalg.norm(v); m = (c['th'] + c['sh']) * .995
            if l > m: p['F' + L] = A(p['F' + L], float) - G['RT'].T @ (v * (1 - m / l))
        straight(p, c)
        return p
    for t in T: P.append(tidy(get(t)))
    H.TAB = {}; R = []
    for p in P: H.human(p, c, ground); R.append(rig.body(c, dict(p)))
    TAB = {}
    for j, a, b, e, fr, sg0 in (('el', 'sh', 'el', 'h', 'CM', 4.2), ('kn', 'hj', 'kn', 'an', 'RT', 2.5)):
        for L in 'LR':
            V = []
            for G in R: x = nz(G[L][e] - G[L][a]); r = G[L][b] - G[L][a]; V.append(G[fr].T @ (r - x * (r @ x)))
            M = np.zeros((n, 3))
            for f in range(n):
                sg = sg0 * (.33 + .67 * min(1., near[f] / .12)) if j == 'el' else sg0
                for q in range(max(0, f - 12), min(n, f + 13)):
                    if cut[q] == cut[f]: M[f] += V[q] * math.exp(-.5 * ((q - f) / sg) ** 2)
                M[f] = nz(M[f])
            TAB[who + j + L] = M
    H.TAB = TAB
    for f, t in enumerate(T): p = tidy(P[f]); H.human(p, c, ground, (who, f)); P[f] = straight(p, c)
    H.TAB = {}; return P
def check(P, who, c, cuts=(), hits=(), contacts=(), skid=(), air=(), t0=0., ground=0., clench=True, quiet=False):
    n = len(P); W = [world(p, c) for p in P]; An = [angles(p, c, clench) for p in P]; F = {}; free = lambda t, S: any(a <= t <= b for a, b in S)
    def add(k, f, v): F.setdefault(k, []).append((f, v))
    for f, o in enumerate(An):
        for k, v in o.items():
            b = k[:-1] if k[-1] in 'LR' else k
            if b in LIM and not LIM[b][0] - 1 <= v <= LIM[b][1] + 1: add(k, f, v)
            if b == 'arm_len' and v > 1.004: add('arm longer than it is ' + k[-1], f, v)
            if b == 'leg_len' and v > 1.004: add('leg longer than it is ' + k[-1], f, v)
    for f in range(n):
        t = t0 + f / FPS; w = W[f]
        for L in 'LR':
            if w[L]['sole'][2] < ground - .035 and not free(t, air): add('foot under the floor ' + L, f, w[L]['sole'][2])
            h = w[L]['h']; ax = nz(w['ch'] - w['hip']); d = h - w['hip']; k = d @ ax; r = np.linalg.norm(d - ax * k)
            if .02 < k < np.linalg.norm(w['ch'] - w['hip']) and r < c['shx'] * .42: add('hand inside the own body ' + L, f, r)
            if np.linalg.norm(h - w['hc']) < c['head'] * .95: add('hand inside the own head ' + L, f, np.linalg.norm(h - w['hc']))
        if f and _cutid(f, [x - t0 for x in cuts]) == _cutid(f - 1, [x - t0 for x in cuts]):
            v = W[f - 1]
            for L in 'LR':
                a, b = v[L]['sole'], w[L]['sole']
                if max(a[2], b[2]) < ground + .008 and np.linalg.norm((b - a)[:2]) > .012 and not free(t, skid) and not free(t, air): add('foot slides ' + L, f, np.linalg.norm((b - a)[:2]))
                for j, s, e, m in (('elbow', 'sh', 'h', 'el'), ('knee', 'hj', 'an', 'kn')):
                    q = []
                    for z in (v, w): x = nz(z[L][e] - z[L][s]); r = z[L][m] - z[L][s]; q.append(r - x * (r @ x))
                    if min(map(np.linalg.norm, q)) > .06 and _a(*q) > (24 if min([9] + [abs(t - h) for h in hits]) > .10 else 60): add(j + ' flips ' + L, f, _a(*q))
            if f > 1 and not free(t, air):   # quiet and standing: the weight has to be over the feet
                sp = np.linalg.norm(w['hip'] - v['hip']) * FPS; so = [w[L]['sole'] for L in 'LR']
                if sp < .25 and all(x[2] < ground + .04 for x in so):
                    m = (w['hip'] * .55 + w['ch'] * .30 + w['hc'] * .15)[:2]; a, b = so[0][:2], so[1][:2]; u = min(1, max(0, (m - a) @ (b - a) / ((b - a) @ (b - a) + 1e-9))); r = np.linalg.norm(m - a - (b - a) * u)
                    if r > .24: add('falls over', f, r)
    for t, j, tg in contacts:
        w = W[int(round((t - t0) * FPS))]; x = w[j] if j in w else w[j[0]][j[1:]]; g = np.linalg.norm(x - A(tg, float))
        if g > .06: add(f'{j} misses its target by', int(round((t - t0) * FPS)), g)
    L_ = []
    for k, q in F.items():   # neighbouring frames become one line
        i = 0
        while i < len(q):
            j = i
            while j + 1 < len(q) and q[j + 1][0] - q[j][0] <= 3: j += 1
            v = max((x[1] for x in q[i:j + 1]), key=abs); L_.append((q[i][0] / FPS + t0, q[j][0] / FPS + t0, k, round(float(v), 3))); i = j + 1
    L_.sort()
    if not quiet:
        print(f'{who}: {n} frames, {len(L_)} faults')
        for a, b, k, v in L_: print(f'   {a:6.2f} - {b:6.2f}  {k:34s} {v}')
    return L_
def gate(faults, allow=()):   # put this in front of every film render
    bad = [q for q in faults if not any(a - .02 <= q[0] and q[1] <= b + .02 for a, b, _ in allow)]
    for a, b, why in allow: print(f'   allowed {a:.2f} - {b:.2f}: {why}')
    if bad: raise SystemExit('NOT RENDERED. Fix these first:\n' + '\n'.join(f'   {a:6.2f} - {b:6.2f}  {k}  {v}' for a, b, k, v in bad))
    print('anatomy: clean, rendering')
