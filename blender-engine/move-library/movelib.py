# READY-MADE HUMAN MOVES for our own fighters. Source: Mesh2Motion (CC0, free for videos that earn money). moves.npz holds the skeleton turns, this file turns them into a normal pose of our rig.
#   from movelib import move, length
#   p = move('hit-knockback', t, cast.VA)              a pose dict like GD or VCC: put(), go(), flow() and mixp() take it
#   p = move('punch-cross', t, cast.KO, mirror=True)   left and right swapped
# The travel of the hips over the floor is in p['walk'] = (sideways, backwards, up) in metres; add it to the place where he stands.
import os, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); _D = None; _S = {}
A = lambda v: np.array(v, float)
def nz(v): return v / (np.linalg.norm(v) + 1e-12)
def _q2m(q):
    x, y, z, w = q; return A([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
AX = A([[1, 0, 0], [0, 0, -1], [0, 1, 0]])   # their y is up and they look along +z. We: z up, look along -y
def _load():
    global _D
    if _D is None: _D = dict(np.load(HERE + '/moves.npz', allow_pickle=False)); _D['names'] = [str(x) for x in _D['bones']]; _D['i'] = {n: i for i, n in enumerate(_D['names'])}
    return _D
def names(): return sorted(k[2:] for k in _load() if k.startswith('q_'))
def length(n): return float(_load()['t_' + n][-1])
def _fk(n, t):
    D = _load(); T = D['t_' + n]; t = min(max(t, T[0]), T[-1]); k = int(min(len(T) - 2, max(0, np.searchsorted(T, t, side='right') - 1))); u = (t - T[k]) / (T[k + 1] - T[k])
    a, b = D['q_' + n][k].astype(float), D['q_' + n][k + 1].astype(float); b = np.where((a * b).sum(1)[:, None] < 0, -b, b); q = a * (1 - u) + b * u; q /= np.linalg.norm(q, axis=1)[:, None]; pv = D['p_' + n][k] * (1 - u) + D['p_' + n][k + 1] * u
    R, X = _chain(q, pv)
    if 'r_' + n in D: r = D['r_' + n]; X = X + AX @ (r[k] * (1 - u) + r[k + 1] * u - r[0])   # clips that travel
    return R, X
def _chain(q, pv):
    D = _load(); par = D['par']; off = D['off']; N = len(par); R = [None] * N; X = np.zeros((N, 3))
    for i in D['order']:
        M = _q2m(q[i]); o = A(pv) if D['names'][i] == 'pelvis' else off[i]
        if par[i] < 0: R[i] = M; X[i] = o
        else: R[i] = R[par[i]] @ M; X[i] = X[par[i]] + R[par[i]] @ o
    return [AX @ m for m in R], X @ AX.T
def _rest():
    if 'rest' not in _S: D = _load(); _S['rest'] = _chain(D['restq'].astype(float), D['restp'])
    return _S['rest']
def _rx(a): c, s = math.cos(a), math.sin(a); return A([[1, 0, 0], [0, c, -s], [0, s, c]])
def _ry(a): c, s = math.cos(a), math.sin(a); return A([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def _rz(a): c, s = math.cos(a), math.sin(a); return A([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def _zxy(M):   # M = RZ(a) RX(b) RY(c)
    return math.atan2(-M[0, 1], M[1, 1]), math.asin(max(-1, min(1, M[2, 1]))), math.atan2(-M[2, 0], M[2, 2])
def _spine(M, x0=(0., 0., 0.)):   # twist, bend, side of six vertebrae that add up to M
    x = A(x0)
    def f(x):
        q = _rz(x[0] / 6) @ _rx(x[1] / 6) @ _ry(x[2] / 6); q = q @ q @ q; return q @ q
    for _ in range(12):
        F = f(x); e = F.T @ M; r = A([e[2, 1] - e[1, 2], e[0, 2] - e[2, 0], e[1, 0] - e[0, 1]]) / 2
        if np.abs(r).max() < 1e-6: break
        J = np.zeros((3, 3))
        for j in range(3):
            d = x.copy(); d[j] += 1e-4; g = F.T @ f(d); J[:, j] = A([g[2, 1] - g[1, 2], g[0, 2] - g[2, 0], g[1, 0] - g[0, 1]]) / 2e-4
        x = x + np.clip(np.linalg.lstsq(J, r, rcond=None)[0], -.8, .8)
    return x
def joints(n, t):   # the source figure itself: name -> place, for measuring
    X = _fk(n, t)[1]; i = _load()['i']; return {k: X[i[v]] for k, v in dict(hip='pelvis', ch='spine_03', hc='head', shL='upperarm_l', shR='upperarm_r', elL='lowerarm_l', elR='lowerarm_r', hL='hand_l', hR='hand_r', knL='calf_l', knR='calf_r', anL='foot_l', anR='foot_r', baL='ball_l', baR='ball_r').items()}
def move(n, t, c, mirror=False, base=None, fists=True):
    import rig
    D = _load(); I = D['i']; R, X = _fk(n, t); R0, X0 = _rest(); d = lambda b: R[I[b]] @ R0[I[b]].T; P = lambda b: X[I[b]]; P0 = lambda b: X0[I[b]]
    p = dict(rig.pose() if base is None else base); leg0 = np.linalg.norm(P0('thigh_l') - P0('calf_l')) + np.linalg.norm(P0('calf_l') - P0('foot_l')); arm0 = np.linalg.norm(P0('upperarm_l') - P0('lowerarm_l')) + np.linalg.norm(P0('lowerarm_l') - P0('hand_l')); s = (c['th'] + c['sh']) / leg0
    HR = d('pelvis'); CM = d('spine_03'); HM = d('head'); p['hyaw'], p['hpit'], p['hroll'] = _zxy(HR); tw, be, si = _spine(HR.T @ CM); p['twist'], p['bend'], p['side'] = float(tw), float(be), float(si)
    q = _rx(be * .55) @ CM.T @ HM; a, b, r = _zxy(q); p['hy'], p['hp'], p['hr'] = a + tw * .4, b, r + si * .4
    mid = (P('thigh_l') + P('thigh_r')) / 2; mid0 = (P0('thigh_l') + P0('thigh_r')) / 2; g = (mid - mid0) * s; p['walk'] = (float(g[0]), float(g[1]), 0.); p['yaw'] = p['tilt'] = p['roll'] = 0.; p['root'] = A([0, 0, 0.]); p['cen'] = 0.; p['wL'] = p['wR'] = None
    p['hip'] = A([0, 0, mid[2] * s - c['hipz'] + .02]); G = rig.body(c, p)
    for L, l, sg in (('L', 'l', 1), ('R', 'r', -1)):   # arms: same directions, our lengths
        v = P('hand_' + l) - P('upperarm_' + l); h = G[L]['sh'] + v * (c['ua'] + c['fa']) / arm0; p['H' + L] = G['CM'].T @ (h - G['ch']); e = P('lowerarm_' + l) - P('upperarm_' + l); x = nz(v); e = e - x * (e @ x); p['e' + L] = G['CM'].T @ nz(e) if np.linalg.norm(e) > .015 else A([sg * .8, .4, -.4])
        f = nz(P('middle_01_' + l) - P('hand_' + l)); w = P('pinky_01_' + l) - P('index_01_' + l); p['f' + L] = f; p['n' + L] = nz(-sg * np.cross(f, w)); p['k' + L] = 'fist' if fists else 'relax'
        hj = G[L]['hj']; an = hj + (P('foot_' + l) - P('thigh_' + l)) * s; FM = d('foot_' + l); fd = FM @ A([0, -1., 0]); p['fy' + L] = math.atan2(fd[0], -fd[1]) if abs(fd[2]) < .97 else p['hyaw']; p['fp' + L] = -math.asin(max(-1, min(1, fd[2]))); p['F' + L] = an - A([0, 0, .085 * c['fs']]); k = P('calf_' + l) - P('thigh_' + l); x = nz(P('foot_' + l) - P('thigh_' + l)); k = k - x * (k @ x); p['kn' + L] = nz(k) if np.linalg.norm(k) > .02 else A([sg * .1, -1., 0])
    lo = min(min(P('foot_' + l)[2] - P0('foot_' + l)[2], P('ball_' + l)[2] - P0('ball_' + l)[2]) for l in 'lr') * s; G = rig.body(c, p)   # the lowest shoe is as high as in the source
    def low(L): FM = G[L]['FM']; o = G[L]['an']; return min((o + FM @ A([0, y, -.085 * c['fs']]))[2] for y in (.05 * c['fs'], -.12 * c['fs']))
    dz = lo - min(low('L'), low('R')); p['hip'] = p['hip'] + A([0, 0, dz]); p['FL'] = p['FL'] + A([0, 0, dz]); p['FR'] = p['FR'] + A([0, 0, dz])
    if mirror:
        o = dict(p); f = lambda v: None if v is None else A(v) * A([-1., 1, 1])
        for a in ('H', 'F', 'f', 'n', 'e', 'kn'): o[a + 'L'], o[a + 'R'] = f(p[a + 'R']), f(p[a + 'L'])
        o['kL'], o['kR'], o['fpL'], o['fpR'], o['fyL'], o['fyR'] = p['kR'], p['kL'], p['fpR'], p['fpL'], -p['fyR'], -p['fyL']; o['hip'] = f(p['hip']); o['walk'] = (-p['walk'][0], p['walk'][1], 0.)
        for k in ('hyaw', 'hroll', 'side', 'twist', 'hy', 'hr'): o[k] = -p[k]
        p = o
    return p
