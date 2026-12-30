# review.py: everything worth looking at before a film goes out, in one go. Changes nothing in the film.
#   python review.py <film.mp4> <engine folder> [out folder] [bpm]
# -> 1_grey.jpg     every shot 160 px wide without colour: can you still tell who is where?
#    2_colours.jpg  the five main colours of every shot in a row: does the film change mood, or is it one long blue?
#    3_hits.jpg     every big hit frame by frame
#    4_faces.jpg    every face of the film in one row per fighter: any difference is a mistake
#    report.txt     the numbers: shots under 1.5 s, neighbours with the same colours, hits against sound, cuts against the beat
import sys, os, subprocess, json, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'motion-studio')); sys.dont_write_bytecode = True
film, eng = os.path.abspath(sys.argv[1]), sys.argv[2]; out = os.path.abspath(sys.argv[3] if len(sys.argv) > 3 else 'review'); bpm = float(sys.argv[4]) if len(sys.argv) > 4 else 0
os.makedirs(out, exist_ok=True)
from _engine import open_engine
E = open_engine(eng); FPS = E.FPS; cuts = [0.] + E.cuts + [E.DUR]; shots = list(zip(cuts, cuts[1:])); REP = []
say = lambda s: (REP.append(s), print(s))
hits = sorted({round(a, 3): n for a, n, *_ in getattr(E.post, 'INKS', ())}.items())
cap = cv2.VideoCapture(film); need = {}
def grab(times):
    want = sorted({max(0, min(E.NF - 1, round(t * FPS))) for t in times} - set(need)); i = 0
    if not want: return
    cap.set(cv2.CAP_PROP_POS_FRAMES, want[0]); f = want[0]
    while i < len(want):
        ok = cap.grab()
        if not ok: break
        if f == want[i]: _, im = cap.retrieve(); need[f] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); i += 1
        f += 1
at = lambda t: need[max(0, min(E.NF - 1, round(t * FPS)))]
def label(im, s, k=.5):
    cv2.putText(im, s, (5, 6 + int(24 * k)), 0, k, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, s, (5, 6 + int(24 * k)), 0, k, (255, 255, 255), 1, cv2.LINE_AA); return im
def sheet(name, L, cols, gap=4):
    h, w = L[0].shape[:2]; L = L + [np.zeros_like(L[0])] * (-len(L) % cols); L = [cv2.copyMakeBorder(x, 0, gap, 0, gap, cv2.BORDER_CONSTANT, value=(30, 30, 30)) for x in L]
    cv2.imwrite(f'{out}/{name}', np.vstack([np.hstack(L[i:i + cols]) for i in range(0, len(L), cols)]), [1, 92])
ink = lambda t: any(h - .02 <= t < h + .08 for h, _ in hits)
def mid(a, b):                                  # a normal frame near the middle, never an ink panel
    t = (a + b) / 2
    while ink(t): t += .1
    return min(t, b - .02)
M = [mid(a, b) for a, b in shots]; HT = [h + k / FPS for h, _ in hits for k in range(-6, 26, 2)]
grab(M + HT + [a + (b - a) * q for a, b in shots for q in (.2, .8)])
# 1 ---- grey
sheet('1_grey.jpg', [label(cv2.cvtColor(cv2.cvtColor(cv2.resize(at(t), (160, 284), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), f'{t:.1f}', .42) for t in M], 10)
# 2 ---- colours
def five(ims):
    X = np.concatenate([cv2.resize(i, (54, 96), interpolation=cv2.INTER_AREA).reshape(-1, 3) for i in ims]).astype(np.float32); L = cv2.cvtColor((X / 255)[None], cv2.COLOR_BGR2LAB)[0]; cv2.setRNGSeed(1)
    _, l, c = cv2.kmeans(L, 5, None, (3, 30, .5), 3, cv2.KMEANS_PP_CENTERS); n = np.bincount(l.ravel(), minlength=5) / len(L); o = np.argsort(-n); return c[o], n[o], L.mean(0)
COL = [five([at(a + (b - a) * q) for q in (.2, .8) if not ink(a + (b - a) * q)] or [at(m)]) for (a, b), m in zip(shots, M)]
S = []
for (c, n, _), m in zip(COL, M):
    rgb = (cv2.cvtColor(c[None], cv2.COLOR_LAB2BGR)[0] * 255).clip(0, 255).astype(np.uint8); bar = np.zeros((240, 96, 3), np.uint8); y = 0
    for q, r in zip(n, rgb): e = y + int(round(q * 240)); bar[y:e] = r; y = e
    bar[y:] = rgb[-1]; S.append(np.vstack([label(bar, f'{m:.1f}', .42), cv2.resize(at(m), (96, 170), interpolation=cv2.INTER_AREA)]))
cv2.imwrite(f'{out}/2_colours.jpg', np.hstack(S), [1, 94])
d = [float(np.linalg.norm(x[2] - y[2])) for x, y in zip(COL, COL[1:])]; run = best = 1; end = 0
for i, v in enumerate(d):
    run = run + 1 if v < 9 else 1
    if run > best: best, end = run, i + 1
say(f'COLOUR  longest row of shots with the same overall colour: {best}' + (f' ({shots[end - best + 1][0]:.1f}-{shots[end][1]:.1f} s)' if best > 1 else '') + ('  <- change light or place once in there' if best > 4 else ''))
short = [f'{a:.1f} s ({b - a:.2f})' for a, b in shots if b - a < 1.5]; say(f'LENGTH  {len(shots)} shots, {min(b - a for a, b in shots):.2f}-{max(b - a for a, b in shots):.2f} s; under 1.5 s: ' + (', '.join(short) or 'none') + ('  <- fine for a held breath or a hit, too short for new information' if short else ''))
# 3 ---- hits
if hits: sheet('3_hits.jpg', [label(cv2.resize(at(h + k / FPS), (150, 266), interpolation=cv2.INTER_AREA), f'{h:.2f} {k:+d}', .4) for h, _ in hits for k in range(-6, 26, 2)], 16, 3)
sr = 48000; raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', film, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout; m = np.frombuffer(raw, np.float32)
if len(m):
    from scipy.signal import butter, sosfiltfilt
    lowm = sosfiltfilt(butter(4, (35, 170), 'band', fs=sr, output='sos'), m)      # the thump of a hit, without the voices
    w = sr // 240; e = np.sqrt((lowm[:len(lowm) // w * w].reshape(-1, w) ** 2).mean(1)) + 1e-4; rise = np.maximum(0, 20 * np.log10(e[4:] / e[:-4])); lev = lambda x, a, b: 20 * np.log10(np.sqrt((x[int(a * sr):int(b * sr)] ** 2).mean()) + 1e-9)
    for h, _ in hits:
        i0 = max(0, int((h - .12) * 240)); q = rise[i0:i0 + 58]; pk = [j for j in range(len(q)) if q[j] >= max(3, .6 * q.max())]; off = min((((i0 + j + 2) / 240 - h) * FPS for j in pk), key=abs) if pk else None; jump = lev(lowm, h, h + .15) - lev(lowm, h - .15, h)
        say(f'HIT     {h:6.2f} s  ' + (f'thump {off:+.1f} frames' if pk else 'no thump') + f', {jump:+.0f} dB in the bass' + ('  <- sound and picture are apart' if pk and abs(off) > 4 else '') + ('  <- weak: something loud plays right before it, or the thump is missing' if not pk or jump < 3 else ''))
if bpm:
    T = E.cuts + [h for h, _ in hits]; r = [(t, (t * bpm / 60 * 2 - round(t * bpm / 60 * 2)) * 30 / bpm * FPS) for t in sorted(set(T))]; bad = [f'{t:.2f} ({o:+.0f})' for t, o in r if abs(o) > 2]
    say(f'BEAT    {len(r) - len(bad)} of {len(r)} cuts and hits sit on a half beat of {bpm:g} bpm' + (f'; frames off: {", ".join(bad)}' if bad else ''))
# 4 ---- faces
A = lambda x: np.asarray(x, float); F = {}
for (a, b), m0 in zip(shots, M):
    for t in (m0,):
        fr, cam, lt, tex, who = E.scene(t); R, k = A(cam['R']), 1 / np.tan(cam['fov'] / 2)
        for nm in 'ZCAB':
            try: p = A(E.show.wb(nm, E.show.shot(t)[nm])['hc']) if nm in E.show.CFG else None
            except Exception: p = None
            if p is None: continue
            q = p - cam['pos']; z = -(q @ R[:, 2])
            if z < .2: continue
            x, y = .5 + k * (q @ R[:, 0]) / z * 8 / 9, .5 - k * (q @ R[:, 1]) / z / 2; r = k * .20 / z / 2 * 960
            if not (.04 < x < .96 and .03 < y < .97) or r < 14: continue
            im = E.final(t, 1080, 2) if r < 90 else at(t)[:, :, ::-1]; s = im.shape[1] / 540; r = min(r * s, 520 * s); cx, cy = int(x * im.shape[1]), int(y * im.shape[0]); r = int(r)
            pad = cv2.copyMakeBorder(np.ascontiguousarray(im), r, r, r, r, cv2.BORDER_REPLICATE); F.setdefault(nm, []).append(label(cv2.resize(pad[cy:cy + 2 * r, cx:cx + 2 * r][:, :, ::-1], (200, 200), interpolation=cv2.INTER_AREA).copy(), f'{nm} {t:.1f}', .45))
if F:
    n = max(len(v) for v in F.values()); c = min(12, n); L = []
    for v in F.values(): L += v + [np.zeros((200, 200, 3), np.uint8)] * (-len(v) % c)
    sheet('4_faces.jpg', L, c)
say('FACES   ' + ', '.join(f'{k}: {len(v)}' for k, v in F.items()) + ' to compare with the model sheet')
open(f'{out}/report.txt', 'w').write('\n'.join(REP) + '\n')
