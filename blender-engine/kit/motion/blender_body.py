# blender_body.py: checks and repairs the anatomy of an animated person in real Blender (tested with 5.3.1).
#   blender -b film.blend -P blender_body.py -- check                    list every fault with its frame
#   blender -b film.blend -P blender_body.py -- fix fixed.blend          repair, check again, save a copy
# Inside Blender or with the bpy module:   import blender_body as bb;  bb.check(arm);  bb.fix(arm);  bb.check(arm)
# Needs a rest pose that stands upright (T or A pose). Knows Mixamo, Unreal / Mesh2Motion and Rigify bone names. Other rig: pass names=dict(hips='...', ...).
# fix() works on finished keys: IK and other constraints are baked into plain keys first and switched off. Always work on a copy.
import bpy, math, sys
from mathutils import Matrix, Vector, Quaternion
DEG = 180 / math.pi
KEYS = ['hips', 'chest', 'head'] + [k + s for s in 'LR' for k in ('uparm', 'forearm', 'hand', 'thigh', 'shin', 'foot')]
SETS = [dict(hips='Hips', chest='Spine2', head='Head', uparm='{S}Arm', forearm='{S}ForeArm', hand='{S}Hand', thigh='{S}UpLeg', shin='{S}Leg', foot='{S}Foot'),
        dict(hips='pelvis', chest='spine_03', head='head', uparm='upperarm_{s}', forearm='lowerarm_{s}', hand='hand_{s}', thigh='thigh_{s}', shin='calf_{s}', foot='foot_{s}'),
        dict(hips='DEF-spine', chest='DEF-spine.003', head='DEF-spine.006', uparm='DEF-upper_arm.{T}', forearm='DEF-forearm.{T}', hand='DEF-hand.{T}', thigh='DEF-thigh.{T}', shin='DEF-shin.{T}', foot='DEF-foot.{T}'),
        dict(hips='spine', chest='spine.003', head='spine.006', uparm='upper_arm.{T}', forearm='forearm.{T}', hand='hand.{T}', thigh='thigh.{T}', shin='shin.{T}', foot='foot.{T}')]
# degrees, for a trained adult: (low, high) where two numbers are needed
LIM = dict(head_turn=80, head_nod=60, head_tilt=42, trunk_twist=56, trunk_bend=(-32, 88), trunk_side=38, elbow=(-3, 152), knee=(-3, 152), knee_sideways=12, wrist=68, fist_wrist=24, foot_bend=62)
SPIN, WHIP, WHIP_HIT = 720., 840., 1560.   # degrees a second: forearm roll, upper arm outside a strike, upper arm in a strike. Boxers were measured at up to 1070
def bones(arm, names=None):
    if names: return names
    have = {b.name.split(':')[-1]: b.name for b in arm.data.bones}
    for S in SETS:
        o = {}
        for k, v in S.items():
            for s in ('L', 'R') if '{' in v else ('',):
                n = v.format(S='Left' if s == 'L' else 'Right', s=s.lower(), T=s); o[k + s] = have.get(n)
        if all(o.get(k) for k in KEYS): return o
    raise SystemExit('Bone names not recognised. Pass names=dict(...) with these keys: ' + ', '.join(KEYS))
class Body:
    def __init__(s, arm, names=None):
        s.arm = arm; s.n = bones(arm, names); B = arm.data.bones; s.rest = {k: B[v].matrix_local.to_3x3().normalized() for k, v in s.n.items()}; h = lambda k: B[s.n[k]].head_local
        s.left = (h('uparmL') - h('uparmR')).normalized(); up = h('head') - h('hips'); s.up = (up - s.left * up.dot(s.left)).normalized(); s.fwd = s.left.cross(s.up)
        s.tail = {k: (B[s.n[k]].tail_local - h(k)).normalized() for k in KEYS}
        for S in 'LR':   # the real bone line, even if the bone ends point elsewhere
            for a, b in (('uparm', 'forearm'), ('forearm', 'hand'), ('thigh', 'shin'), ('shin', 'foot')): s.tail[a + S] = (h(b + S) - h(a + S)).normalized()
        s.size = up.length; s.C = Matrix((s.left, s.fwd, s.up)); s.floor = min(h('footL').z, h('footR').z)
    def rot(s, k): return s.arm.pose.bones[s.n[k]].matrix.to_3x3().normalized() @ s.rest[k].transposed()   # how far this bone has turned away from rest
    def rel(s, a, b): return s.rot(a).transposed() @ s.rot(b)
    def tnt(s, J):   # turn, nod, tilt of a joint in degrees. nod: + forwards
        X = s.C @ J @ s.C.transposed(); nod = math.asin(max(-1, min(1, X[2][1]))); return math.atan2(-X[0][1], X[1][1]) * DEG, -nod * DEG, math.atan2(-X[2][0], X[2][2]) * DEG
    def untnt(s, t, n, r):
        X = Matrix.Rotation(t / DEG, 3, 'Z') @ Matrix.Rotation(-n / DEG, 3, 'X') @ Matrix.Rotation(r / DEG, 3, 'Y'); return s.C.transposed() @ X @ s.C
    def axis(s, k):   # the axis round which this hinge bends, and the zero line, both in the rest pose of the limb above
        S = k[-1]
        if 'forearm' in k: d = s.tail['uparm' + S]; a = d.cross(s.fwd).normalized()
        else: d = s.tail['thigh' + S]; a = d.cross(-s.fwd).normalized()
        return a, d
    def hinge(s, k):   # bend and sideways error of an elbow or knee
        S = k[-1]; J = s.rel(('uparm' if 'forearm' in k else 'thigh') + S, k); a, d = s.axis(k); v = J @ s.tail[k]; side = math.asin(max(-1, min(1, v.dot(a)))) * DEG; p = v - a * v.dot(a); return math.atan2(d.cross(p).dot(a), d.dot(p)) * DEG, side
    def wrist(s, S): a = s.rot('hand' + S) @ s.tail['hand' + S]; b = s.rot('forearm' + S) @ s.tail['forearm' + S]; r = s.tail['hand' + S].angle(s.tail['forearm' + S]); return max(0., a.angle(b) - r) * DEG
def palm(b, S):   # forearm direction and palm side, both seen from the chest
    C = b.rot('chest').transposed(); v = (C @ b.rot('forearm' + S) @ b.tail['forearm' + S]).normalized(); q = b.fwd - b.tail['hand' + S] * b.fwd.dot(b.tail['hand' + S]); n = C @ b.rot('hand' + S) @ q; n = n - v * n.dot(v); return v, n.normalized()
def spin(p, q):   # degrees the forearm and hand rolled between two frames
    v0, n0 = p; v1, n1 = q; a = v0.rotation_difference(v1) @ n0; return math.atan2(a.cross(n1).dot(v1), max(-1, min(1, a.dot(n1)))) * DEG
def _range(f0, f1): sc = bpy.context.scene; return (sc.frame_start if f0 is None else f0), (sc.frame_end if f1 is None else f1)
def measure(b, fists=()):
    o = {}; t, n, r = b.tnt(b.rel('chest', 'head')); o['head turned too far'] = (t, LIM['head_turn']); o['head nods too far'] = (n, LIM['head_nod']); o['head tilted too far'] = (r, LIM['head_tilt'])
    t, n, r = b.tnt(b.rel('hips', 'chest')); o['trunk twisted too far'] = (t, LIM['trunk_twist']); o['trunk bent too far'] = (n, LIM['trunk_bend']); o['trunk leans too far sideways'] = (r, LIM['trunk_side'])
    for S in 'LR':
        e, _ = b.hinge('forearm' + S); k, sd = b.hinge('shin' + S); o['elbow bends the wrong way ' + S if e < 0 else 'elbow folded too far ' + S] = (e, LIM['elbow']); o['knee bends the wrong way ' + S if k < 0 else 'knee folded too far ' + S] = (k, LIM['knee']); o['knee breaks sideways ' + S] = (sd if abs(k) > 6 else 0., LIM['knee_sideways'])
        o['wrist broken ' + S] = (b.wrist(S), LIM['fist_wrist' if S in fists else 'wrist'])
    return o
def check(arm, f0=None, f1=None, names=None, fists=(), hits=(), skid=(), cuts=(), quiet=False):   # cuts: first frame of every new shot. hits, skid: frames where a jump or a slide is wanted
    b = Body(arm, names); sc = bpy.context.scene; f0, f1 = _range(f0, f1); F = {}; last = old = None; fps = sc.render.fps; hu = b.size / .72   # hu: about one body height
    add = lambda k, f, v: F.setdefault(k, []).append((f, v))
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for k, (v, l) in measure(b, fists).items():
            lo, hi = l if isinstance(l, tuple) else (-l, l)
            if not lo - 1 <= v <= hi + 1: add(k, f, v)
        W = arm.matrix_world; P = {k: W @ arm.pose.bones[b.n[k]].head for k in KEYS}; sf = W.to_scale().z; fl = (W @ Vector((0, 0, b.floor))).z
        for S in 'LR':
            if P['foot' + S].z < fl - .03 * hu * sf: add('foot under the floor ' + S, f, P['foot' + S].z - fl)
            if last and f not in cuts and f not in skid and max(P['foot' + S].z, last['foot' + S].z) < fl + .010 * hu * sf and (P['foot' + S].xy - last['foot' + S].xy).length > .72 / fps * hu * sf: add('foot slides ' + S, f, (P['foot' + S].xy - last['foot' + S].xy).length)
        now = {}; hot = any(abs(f - h) <= .10 * fps for h in hits)
        for S in 'LR':
            u = (b.rot('chest').transposed() @ b.rot('uparm' + S) @ b.tail['uparm' + S]).normalized(); now[S] = (palm(b, S), u)
            if old and f not in cuts:
                x = spin(old[S][0], now[S][0]) * fps; y = u.angle(old[S][1]) * DEG * fps
                if abs(x) > SPIN: add('forearm spins ' + S, f, x)
                if y > (WHIP_HIT if hot else WHIP): add('upper arm whips ' + S, f, y)
        old = now
        if last and f not in cuts:
            for k in ('hips', 'chest', 'head', 'handL', 'handR', 'footL', 'footR'):
                if (P[k] - last[k]).length > 22. / fps * hu * sf and all(abs(f - h) > 2 for h in hits): add(k + ' jumps', f, (P[k] - last[k]).length)
        last = P
    L = []
    for k, q in F.items():
        i = 0
        while i < len(q):
            j = i
            while j + 1 < len(q) and q[j + 1][0] - q[j][0] <= 3: j += 1
            L.append((q[i][0], q[j][0], k, round(max((x[1] for x in q[i:j + 1]), key=abs), 2))); i = j + 1
    L.sort()
    if not quiet:
        print(f'{arm.name}: frames {f0}-{f1}, {len(L)} faults')
        for a, c, k, v in L: print(f'   {a:5d} - {c:5d}  {k:32s} {v}')
    return L
def soft(v, lo, hi, m=.80):   # inside the comfortable part nothing changes, outside it glides to the limit
    c = lambda x, h: x if x <= h * m else h * m + (h - h * m) * math.tanh((x - h * m) / (h - h * m)); return c(v, hi) if v >= 0 else -c(-v, -lo)
def fix(arm, f0=None, f1=None, names=None, fists=(), cuts=()):
    b = Body(arm, names); sc = bpy.context.scene; f0, f1 = _range(f0, f1); vl = bpy.context.view_layer; pbs = [arm.pose.bones[x.name] for x in arm.data.bones]; keep = {}
    for f in range(f0, f1 + 1): sc.frame_set(f); keep[f] = {p.name: p.matrix.copy() for p in pbs}   # what is really seen, constraints included
    for p in pbs:
        for c in p.constraints: c.mute = True
        p.rotation_mode = 'QUATERNION'
    prev = {}
    def turn(k, R):   # give this bone a new rotation, its joint stays where it is
        p = arm.pose.bones[b.n[k]]; m = (R @ b.rest[k]).to_4x4(); m.translation = p.head; p.matrix = m; vl.update()
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for p in pbs: p.matrix = keep[f][p.name]; vl.update()
        for a, c, l in (('hips', 'chest', ('trunk_twist', 'trunk_bend', 'trunk_side')), ('chest', 'head', ('head_turn', 'head_nod', 'head_tilt'))):
            v = b.tnt(b.rel(a, c)); w = []
            for x, n in zip(v, l): lo, hi = LIM[n] if isinstance(LIM[n], tuple) else (-LIM[n], LIM[n]); w.append(soft(x, lo, hi))
            if max(abs(x - y) for x, y in zip(v, w)) > .05: turn(c, b.rot(a) @ b.untnt(*w))
        for S in 'LR':
            for k, up in (('forearm' + S, 'uparm' + S), ('shin' + S, 'thigh' + S)):
                e, sd = b.hinge(k); a, d = b.axis(k); e2 = max(1.5, soft(e, -1, 150)); s2 = soft(sd, -9, 9) if 'shin' in k else sd
                if abs(e - e2) > .05 or abs(sd - s2) > .05:
                    J = b.rel(up, k); v = J @ b.tail[k]; p_ = Matrix.Rotation(e2 / DEG, 3, a) @ d; w = p_ * math.cos(s2 / DEG) + a * math.sin(s2 / DEG); turn(k, b.rot(up) @ v.rotation_difference(w).to_matrix() @ J)
            h = LIM['fist_wrist' if S in fists else 'wrist']; w = b.wrist(S); w2 = soft(w, -h, h)
            if w - w2 > .05: x = b.rot('hand' + S) @ b.tail['hand' + S]; y = b.rot('forearm' + S) @ b.tail['forearm' + S]; turn('hand' + S, Quaternion(x.cross(y).normalized(), (w - w2) / DEG).to_matrix() @ b.rot('hand' + S))
        for p in pbs:
            q = p.rotation_quaternion.copy()
            if p.name in prev and prev[p.name].dot(q) < 0: q.negate(); p.rotation_quaternion = q
            prev[p.name] = q; p.keyframe_insert('rotation_quaternion', frame=f); p.keyframe_insert('location', frame=f); p.keyframe_insert('scale', frame=f)
    unspin(b, f0, f1, cuts); return arm
def unspin(b, f0, f1, cuts=(), sec=.09):   # the roll of forearm and hand runs on one soft curve. Palms that flip between two keys no longer wring the arm
    arm = b.arm; sc = bpy.context.scene; fps = sc.render.fps; sg = max(1., sec * fps); vl = bpy.context.view_layer; T = {S: [] for S in 'LR'}; shot = lambda f: sum(f >= c for c in cuts)
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for S in 'LR': T[S].append(palm(b, S))
    for S in 'LR':
        F = [0.]
        for i in range(1, len(T[S])): F.append(F[-1] + (spin(T[S][i - 1], T[S][i]) if shot(f0 + i) == shot(f0 + i - 1) else 0.))
        R = []
        for i in range(len(F)):
            w = r = 0.
            for j in range(max(0, i - int(3 * sg)), min(len(F), i + int(3 * sg) + 1)):
                if shot(f0 + i) == shot(f0 + j): k = math.exp(-.5 * ((j - i) / sg) ** 2); w += k; r += k * F[j]
            R.append(r / w - F[i])
        p = arm.pose.bones[b.n['forearm' + S]]; prev = None
        for i, d in enumerate(R):
            if abs(d) < .3: continue
            sc.frame_set(f0 + i); k = 'forearm' + S; v = b.rot(k) @ b.tail[k]; m = (Matrix.Rotation(d / DEG, 3, v) @ b.rot(k) @ b.rest[k]).to_4x4(); m.translation = p.head; p.matrix = m; vl.update(); q = p.rotation_quaternion.copy()
            if prev and prev.dot(q) < 0: q.negate(); p.rotation_quaternion = q
            prev = q; p.keyframe_insert('rotation_quaternion', frame=f0 + i)
def punch(arm, frame, side='R', names=None, quiet=False):   # is it a punch, or only an arm? Power runs hips, chest, fist, and the fist is still fast when it lands
    b = Body(arm, names); sc = bpy.context.scene; fps = sc.render.fps; n = max(6, round(.27 * fps)); H_, C_, X = [], [], []; at = sc.frame_current
    for f in range(frame - n, frame + 1):
        sc.frame_set(f); W = arm.matrix_world.to_3x3()
        for L, k in ((H_, 'hips'), (C_, 'chest')): v = W @ b.rot(k) @ Vector((1, 0, 0)); L.append(math.atan2(v.y, v.x))
        X.append(arm.matrix_world @ arm.pose.bones[b.n['hand' + side]].head)
    turn = lambda L: [abs(math.atan2(math.sin(q - p), math.cos(q - p))) * DEG for p, q in zip(L, L[1:])]; h, c = turn(H_), turn(C_); v = [(q - p).length * fps for p, q in zip(X, X[1:])]; mid = lambda L: sum(i * x for i, x in enumerate(L)) / (sum(L) + 1e-9); tol = .005 * fps; o = []
    if sum(h) < 12: o.append(('hips sleep during the punch', round(sum(h))))
    if sum(c) < 25: o.append(('chest does not turn into the punch', round(sum(c))))
    if sum(h) >= 12 and sum(c) >= 25 and not (mid(h) <= mid(c) + tol and mid(c) <= mid(v) + tol): o.append(('power runs in the wrong order', [round(mid(q), 1) for q in (h, c, v)]))
    if max(v[-3:]) < .55 * max(v): o.append(('fist has slowed down before it lands', round(max(v[-3:]), 1)))
    sc.frame_set(at)
    if not quiet: print(f'punch {side} at frame {frame}:', 'good' if not o else o)
    return o
def people(): return [o for o in bpy.data.objects if o.type == 'ARMATURE']
if __name__ == '__main__' and '--' in sys.argv:
    a = sys.argv[sys.argv.index('--') + 1:]
    if a and a[0].endswith('.blend'): bpy.ops.wm.open_mainfile(filepath=a.pop(0))   # python blender_body.py -- film.blend check
    for arm in people():
        check(arm)
        if a and a[0] == 'fix': fix(arm); print('after the repair:'); check(arm)
    if a and a[0] == 'fix': bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath(a[1]) if len(a) > 1 else bpy.path.abspath('//fixed.blend'), copy=True)
