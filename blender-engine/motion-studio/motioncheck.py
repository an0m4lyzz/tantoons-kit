# MOVEMENT, IN NUMBERS. Finds pops inside a shot, dead time, hits with no wind-up and an ending that does not loop.
#   python3 motioncheck.py <episode> [--from 20 --to 27]     straight from the engine, before the long render (every 2nd frame)
#   python3 motioncheck.py film.mp4 [episode]                on a finished film (add the episode so cuts and hit-stops are known)
# check.py looks at joints. This looks at the picture, so it also sees props, effects, light and camera.
import argparse, os, sys, subprocess, time, numpy as np
from multiprocessing import Pool, Process, Queue
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('episode', nargs='?'); ap.add_argument('--from', dest='a', type=float, default=0); ap.add_argument('--to', dest='b', type=float, default=1e9); ap.add_argument('--every', type=int, default=2); a = ap.parse_args(); W, H = 90, 160; E = None; GREY = np.array([.299, .587, .114], np.float32)
def quiet(ep):
    so = sys.stdout; sys.stdout = open(os.devnull, 'w')
    from _engine import open_engine
    e = open_engine(ep, 270); sys.stdout = so; return e
def init(ep):
    global E
    E = quiet(ep)
def one(f): sc = E.scene(f / E.FPS); return E.geo.draw(sc[0], sc[1], dict(sc[2], shadow=0), sc[3], W, H, 2).astype(np.float32) @ GREY   # cast shadows off: seven times faster, same movement
def info(ep, q): e = quiet(ep); q.put(dict(fps=e.FPS, n=e.NF, cuts=[round(c * e.FPS) for c in e.cuts], sil=e.EP.get('silence') or [0, 0], ink=[round(x[0] * e.FPS) for x in e.post.INKS], stop=sorted(set(e.post.INKF) | set(getattr(e.post, 'STOPF', ())))))
if __name__ == '__main__':
    film = a.what.lower().endswith(('.mp4', '.mov', '.mkv', '.webm')); ep = a.episode if film else a.what; I = dict(cuts=[], stop=[], sil=[0, 0], ink=[]); z = time.time()
    if ep: q = Queue(); p = Process(target=info, args=(ep, q)); p.start(); I = q.get(timeout=600); p.join()
    if film:
        r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', a.what], capture_output=True, text=True).stdout.strip().strip(',').split('/'); fps = round(int(r[0]) / int(r[1]))
        F = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', a.what, '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout, np.uint8).reshape(-1, H, W).astype(np.float32); N = list(range(len(F))); whole = True
    else:
        fps = I['fps']; N = list(range(max(0, round(a.a * fps)), min(I['n'], round(a.b * fps)), a.every)); whole = N[0] == 0 and N[-1] > I['n'] - 4; F = []
        with Pool(os.cpu_count() or 2, init, (ep,)) as p:
            for i, x in enumerate(p.imap(one, N, 10)):
                F.append(x)
                if i % 200 == 199: print(f'  ... {N[i] / fps:.0f} s of film checked, {(time.time() - z) / 60:.1f} min', flush=True)
        F = np.stack(F)
    m = np.abs(np.diff(F, axis=0)).mean((1, 2)); med = float(np.median(m)); T = [n / fps for n in N]; bad = 0; hit = lambda i, S, k: any(N[i] - k <= s <= N[i + 1] + k for s in S)
    print(f'{T[0]:.1f}-{T[-1]:.1f} s, usual movement {med:.2f}')
    for i, v in enumerate(m):
        if hit(i, I['cuts'], 1) or hit(i, I['stop'], 3): continue
        near = np.median(np.r_[m[max(0, i - 5):i], m[i + 1:i + 6]])
        if v > 9 and v > 3.5 * max(near, .5): bad += 1; print(f"  POP     at {T[i + 1]:.2f} s ({v:.0f} against {near:.1f}). {'A cut, or a mistake?' if not ep else 'No cut there. A flash on purpose, or did something jump?'}")
    run = 0
    for i, v in enumerate(list(m) + [99]):
        if v < .06: run += 1; continue
        s0, s1 = T[i - run], T[min(i, len(T) - 1)]
        if run and s1 - s0 > .25 and not (s0 < I['sil'][1] + .1 and s1 > I['sil'][0] - .1): bad += 1; print(f'  FROZEN  for {s1 - s0:.2f} s from {s0:.2f} s')
        run = 0
    for h in I['ink']:   # a hit needs contrast: calmer just before, louder just after
        c0 = max([0] + [c for c in I['cuts'] if c <= h]); mid = lambda lo, hi: np.array([m[i] for i in range(len(m)) if lo <= N[i] and N[i + 1] <= hi]); pre = mid(max(c0 + 1, h - 18), h - 2); aft = mid(h + 4, h + 20)
        if len(pre) < 4 or len(aft) < 4: continue
        calm, loud = float(np.sort(pre)[:max(2, len(pre) // 2)].mean()), float(np.percentile(aft, 75))
        if calm > loud: bad += 1; print(f'  NO COIL before the hit at {h / fps:.2f} s: the picture is busier before it ({calm:.1f}) than after ({loud:.1f}). Hold the wind-up 8-14 frames, or make the aftermath bigger.')
    if whole: s = float(np.abs(F[-1] - F[0]).mean()); print(f'  LOOP    last frame to first: {s:.1f}. ' + ('Closes.' if s < max(4 * med, 6) else 'It reads as a cut. Fine if angle and direction match; compare both frames.'))
    print(('Nothing odd found.' if not bad else f'{bad} thing(s) to look at.') + f'  ({(time.time() - z) / 60:.1f} min)')
