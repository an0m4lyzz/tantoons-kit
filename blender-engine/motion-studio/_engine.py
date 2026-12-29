# Shared by the tools in this folder: opens any episode engine and draws its real scene in different ways.
# Nothing here writes into the episode. Works with every engine that has show.setf(), geo.draw() and cast.py (The Rail Grind onwards).
import os, sys, math, subprocess, colorsys
import numpy as np

def open_engine(path, width=540):
    d = os.path.abspath(path)
    if os.path.isdir(d + '/engine'): d += '/engine'
    if not os.path.exists(d + '/show.py'): sys.exit('No engine here: ' + path + '  (I need the folder that holds show.py)')
    if not os.path.exists(d + '/cel.so'):
        if subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', 'cel.c', '-o', 'cel.so', '-lm'], cwd=d).returncode: sys.exit('Could not compile cel.c')
    os.environ['WIDTH'] = str(width); os.chdir(d); sys.path.insert(0, d); sys.dont_write_bytecode = True
    import geo, cast, show, post   # post fills in the hit-stop holds, so a moment here is the moment in the film
    return Engine(d, geo, cast, show, post)

class Engine:
    def __init__(s, d, geo, cast, show, post):
        s.dir, s.geo, s.cast, s.show, s.post = d, geo, cast, show, post
        from fps import FPS, NF, DUR, EP
        s.FPS, s.NF, s.DUR, s.EP = FPS, NF, DUR, EP
        s.cuts = [float(c) for c in (EP.get('cuts') or getattr(show, 'CUTS', []))]; s.cuts = [c for c in s.cuts if 0 < c < DUR]
        s.names = {}; s.rec = []; s._tag()
        s.mask = [s._mat('ms_mask%d' % i, c) for i, c in enumerate(((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)))]
    def _mat(s, n, c): s.geo.mat(n, c, c, em=1, fog=0, rim=0, recv=0); return s.geo.MN[n]
    def _tag(s):   # remember which meshes belong to which fighter, whatever the episode calls them
        seen = set()
        def walk(v, n, depth=0):
            if depth > 3: return
            if isinstance(v, dict): [walk(x, n, depth + 1) for x in v.values()]
            elif isinstance(v, (list, tuple)): [walk(x, n, depth + 1) for x in v]
            elif isinstance(v, np.ndarray) and v.dtype == object: [walk(x, n, depth + 1) for x in v.ravel()]
            elif hasattr(v, 'pose') and not isinstance(v, type) and type(v).__module__ in ('cast', 'rig'): s.names[id(v)] = n; seen.add(type(v))
        for n, v in list(vars(s.cast).items()):
            if not n.startswith('_'): walk(v, n)
        for c in seen:
            def wrap(f):
                def pose(me, *a, **k):
                    G, L = f(me, *a, **k); L = list(L); s.rec.append((s.names.get(id(me), '?'), G, {id(m) for m in L})); return G, L
                return pose
            c.pose = wrap(c.pose)
        s.fighters = list(dict.fromkeys(s.names.values()))
    def scene(s, t):   # -> frame, camera, light, face texture, [(name, joints, mesh ids)]
        s.rec.clear(); fr, cam, lt, tex = s.show.setf(t + 1e-6)[:4]; return fr, cam, lt, tex, list(s.rec)
    def final(s, t, w=540, ss=2): return s.show.frame(t + 1e-6, w, w * 16 // 9, ss)
    def draw(s, sc, how, w=540, ss=2):
        fr, cam, lt, tex, who = sc; MT = s.geo.MT; keep = [list(r) for r in MT]; F = fr.fx; C0, B0 = list(F.C), list(F.B); T0, TB = list(fr.top.C), list(fr.top.B); lum = np.array([.2126, .7152, .0722])
        lin = lambda c: np.asarray(s.geo.lin(c), float); grey = lambda c: np.full(3, float(lin(c) @ lum))
        def fx(fn):
            for f in (F, fr.top):
                for i in range(len(f.C)):
                    c = np.array(f.C[i], float); b = np.array(f.B[i]); f.C[i], f.B[i] = fn(c, b)
        try:
            if how == 'final': return s.geo.draw(fr, cam, lt, tex, w, w * 16 // 9, ss)
            ink = s.geo.MN['ink']
            if how == 'sketch':   # line on paper. Effects are a pale blue wash: you see what they cover
                for i, r in enumerate(MT):
                    dark = r[6] > .5 and sum(r[:3]) < .12
                    if i == ink or dark: r[:3] = r[3:6] = [.012, .012, .02]
                    else: r[:3] = r[3:6] = [.93, .91, .86]; r[6] = 0
                    r[7] = r[10] = r[12] = 0; r[9] = 0
                g = tex.astype(float) @ lum; tex = np.ascontiguousarray(np.repeat(np.clip((g - 20) * 2.1, 0, 250).astype(np.uint8)[..., None], 3, 2))
                fx(lambda c, b: (np.c_[np.tile([.35, .55, .85], (len(c), 1)), np.clip(c[:, 3], 0, 1) * .30], np.zeros_like(b)))
                lt = dict(lt, keyc=[1, 1, 1], shade=[1, 1, 1], foglo=[.93, .91, .86], foghi=[.93, .91, .86], shadow=0, rimk=0, rim2k=0, pts=[], inkw=.0036)
            elif how == 'colour':   # flat fills only: no shadow, rim, haze or glow
                for i, r in enumerate(MT): r[3:6] = r[:3]; r[7] = r[10] = r[12] = 0; r[9] = 0
                sky = (lin(lt['foglo']) + lin(lt['foghi'])) / 2
                fx(lambda c, b: (np.c_[np.clip(c[:, :3], 0, 1), np.clip(c[:, 3], 0, 1)], np.zeros_like(b)))
                lt = dict(lt, keyc=[1, 1, 1], shade=[1, 1, 1], foglo=sky, foghi=sky, shadow=0, rimk=0, rim2k=0, pts=[])
            elif how == 'light':   # grey clay with the real lights. Only what makes light still glows
                for i, r in enumerate(MT):
                    if i == ink: continue
                    if r[6] > .5: r[10] = 0   # painted-on colour (sea, lines) has no real surface to catch a rim
                    r[:3] = [.50] * 3; r[3:6] = [.17] * 3; r[6] = r[7] = r[11] = 0
                fx(lambda c, b: (np.c_[np.repeat((c[:, :3] @ lum)[:, None], 3, 1), c[:, 3] * (b.max(initial=0) > 0)], b))
                k = min(1.6, max(.7, float(lin(lt['keyc']).mean())))
                lt = dict(lt, keyc=[k] * 3, shade=grey(lt['shade']) * 1.1, foglo=grey(lt['foglo']) * .8, foghi=grey(lt['foghi']) * .8, rimc=[1, 1, 1], rim2c=[1, 1, 1], pts=[(p, grey(c), r, q) for p, c, r, q in lt['pts']], inkw=.0020)
            else:   # mask: every fighter in one flat colour, everything else black
                fr2 = s.geo.Frame()
                for m in fr.L:
                    o = s.geo.Mesh.__new__(s.geo.Mesh)
                    for a in ('P', 'N', 'UV', 'T', 'FL'): setattr(o, a, getattr(m, a))
                    j = next((1 + s.fighters.index(n) % 3 for n, _, ids in who if id(m) in ids), 0); o.M = np.full(len(m.T), s.mask[j], np.int16); o.IK = np.zeros(len(m.P), np.float32); fr2.L.append(o)
                black = [0, 0, 0]; return s.geo.draw(fr2, cam, dict(lt, foglo=black, foghi=black, shadow=0, pts=[]), tex, w, w * 16 // 9, 1)
            return s.geo.draw(fr, cam, lt, tex, w, w * 16 // 9, ss)
        finally:
            MT[:] = keep; F.C[:] = C0; F.B[:] = B0; fr.top.C[:] = T0; fr.top.B[:] = TB
    def project(s, cam, p):   # world point -> (x, y, pixels per metre), all as fractions of the frame height/width
        q = cam['R'].T @ (np.asarray(p, float) - cam['pos']); z = -q[2]
        if z < .05: return None
        f = .5 / math.tan(cam['fov'] / 2); return .5 + q[0] / z * f * 16 / 9, .5 - q[1] / z * f, f / z
    def shots(s): e = [0.] + s.cuts + [s.DUR]; return list(zip(e, e[1:]))
