# PLAYABLE STORYBOARD. The whole film as moving line drawings, with the voice, before the long render. Watch it on a phone and judge story, timing and staging.
#   python3 animatic.py <episode> [out.mp4]                 whole film
#   python3 animatic.py <episode> out.mp4 --from 18 --to 26 one stretch
#   python3 animatic.py <episode> --boards boards           only the still boards, one panel per shot
#   --look sketch | colour | light | final   --fps 15 (must divide 60)   --width 540   --audio file.wav   --jobs 2
# Reads the episode and never changes it. Needs rough poses, cameras and "cuts" in episode.json.
import argparse, json, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../motion-studio')
from _engine import open_engine
ap = argparse.ArgumentParser(); ap.add_argument('episode'); ap.add_argument('out', nargs='?', default='animatic.mp4')
ap.add_argument('--from', dest='a', type=float, default=0.); ap.add_argument('--to', dest='b', type=float)
ap.add_argument('--look', default='sketch', choices=['sketch', 'colour', 'light', 'final']); ap.add_argument('--fps', type=int, default=15)
ap.add_argument('--width', type=int, default=540); ap.add_argument('--audio'); ap.add_argument('--jobs', type=int, default=2); ap.add_argument('--boards')
A = ap.parse_args(); out = os.path.abspath(A.out); boards = A.boards and os.path.abspath(A.boards); sound = A.audio and os.path.abspath(A.audio)
E = open_engine(A.episode); W = A.width // 2 * 2; H = W * 16 // 9 // 2 * 2; BAR = int(W * .27) // 2 * 2; END = min(A.b or E.DUR, E.DUR); STEP = E.FPS // A.fps
if E.FPS % A.fps: sys.exit(f'--fps has to divide {E.FPS}')
SHOTS = E.shots(); INK = set(getattr(E.post, 'INKF', None) or getattr(E.post, 'STOPF', None) or ())   # film frames that will be ink panels
LINES = [(s['s'], s['e'], s['who'], s['name']) for s in json.load(open('audio/segments.json'))] if os.path.exists('audio/segments.json') else []
SAY = {}
if os.path.exists('caps.json'):
    for c in json.load(open('caps.json')): SAY[c['name']] = (SAY.get(c['name'], '') + ' ' + ' '.join(c['rows'])).strip()
F = lambda px: ImageFont.load_default(max(9, int(px)))
def shot(t): return next((i for i, (x, y) in enumerate(SHOTS) if x <= t + 1e-4 < y), len(SHOTS) - 1)
def line(a, b): return next(((w, SAY.get(n, n)) for s, e, w, n in LINES if s < b and e > a), None)
def fit(d, txt, px, w):
    while px > 9 and d.textlength(txt, F(px)) > w: px -= 1
    return F(px)
def picture(t, w): return Image.fromarray(np.ascontiguousarray(E.final(t, w, 1) if A.look == 'final' else E.draw(E.scene(t), A.look, w, 2))).convert('RGB')
def panel(f):   # one film frame with its strip: shot number, length, clock, spoken line, map of all cuts
    t = f / E.FPS; i = shot(t); x, y = SHOTS[i]; im = Image.new('RGB', (W, H + BAR), (20, 20, 26)); im.paste(picture(t, W).resize((W, H)), (0, 0)); d = ImageDraw.Draw(im); m = int(W * .035)
    if any(k in INK for k in range(f, f + STEP)):
        d.rectangle([0, 0, W - 1, H - 1], outline=(250, 204, 21), width=max(4, W // 60)); d.text((W - m, m), 'HIT', (200, 40, 40), F(W * .07), anchor='ra')
    d.text((m, H + m * .7), f'Shot {i + 1} of {len(SHOTS)}', (255, 255, 255), F(W * .046)); d.text((W * .5, H + m * .7), f'{y - x:.2f} s', (150, 150, 165), F(W * .046), anchor='ma'); d.text((W - m, H + m * .7), f'{int(t // 60)}:{t % 60:05.2f}', (255, 255, 255), F(W * .046), anchor='ra')
    q = line(t, t + 1 / E.FPS)
    if q: s = f'{q[0]}: {q[1]}'; d.text((m, H + BAR * .43), s, (250, 204, 21), fit(d, s, W * .046, W - 2 * m))
    X = lambda v: m + (W - 2 * m) * v / E.DUR; yy = H + BAR * .82; d.rectangle([m, yy - 4, W - m, yy + 4], fill=(60, 60, 74)); d.rectangle([X(x), yy - 4, X(y), yy + 4], fill=(110, 110, 190))
    for c in E.cuts: d.line([X(c), yy - 7, X(c), yy + 7], fill=(150, 150, 165))
    d.line([X(t), yy - 12, X(t), yy + 12], fill=(250, 204, 21), width=3); return im
def raw(f): return panel(f).tobytes()
def key(i):   # the moment that tells the shot: its hit, or a little past the middle
    x, y = SHOTS[i]; h = [f for f in sorted(INK) if x <= f / E.FPS < y]; return h[0] / E.FPS if h else x + (y - x) * .6
def card(i):
    x, y = SHOTS[i]; w = 270; h = 480; im = Image.new('RGB', (w + 12, h + 92), (255, 255, 255)); im.paste(picture(key(i), w).resize((w, h)), (6, 6)); d = ImageDraw.Draw(im); d.rectangle([6, 6, w + 5, h + 5], outline=(20, 20, 26), width=2)
    d.text((8, h + 12), str(i + 1), (20, 20, 26), F(26)); d.text((w + 4, h + 14), f'{x:.2f} s, lasts {y - x:.2f}', (90, 90, 100), F(17), anchor='ra'); q = line(x, y); s = f'{q[0]}: {q[1]}' if q else ''; d.text((8, h + 52), s, (20, 20, 26), fit(d, s, 18, w - 6)); return im
def make_boards():
    os.makedirs(boards, exist_ok=True); C, R = 4, 3
    with Pool(A.jobs) as p: L = p.map(card, range(len(SHOTS)), 1)
    for k in range(0, len(L), C * R):
        g = L[k:k + C * R]; w, h = g[0].size; S = Image.new('RGB', (C * w, -(-len(g) // C) * h), (255, 255, 255)); [S.paste(c, (j % C * w, j // C * h)) for j, c in enumerate(g)]; fn = f'{boards}/boards_{k // (C * R) + 1}.png'; S.save(fn); print('saved', fn)
def make_film():
    a, b = round(A.a * E.FPS), round(END * E.FPS); a -= a % STEP; fs = range(a, b, STEP); global sound
    sound = sound or next((os.path.abspath(p) for p in ('audio/mix.wav', 'audio/voice.wav') if os.path.exists(p)), None); print('sound:', sound or 'none, silent film')
    au = ['-ss', str(a / E.FPS), '-i', sound, '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k'] if sound else []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H + BAR}', '-r', str(A.fps), '-i', '-', *au, '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-t', str((b - a) / E.FPS), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(A.jobs) as q:
        for n, r in enumerate(q.imap(raw, fs, 4)):
            p.stdin.write(r)
            if n % 60 == 0: print(f'{n}/{len(fs)}', flush=True)
    p.stdin.close()
    if p.wait(): sys.exit('ffmpeg failed')
    print('saved', out)
def notes():
    s = [(i + 1, x, y - x) for i, (x, y) in enumerate(SHOTS) if y - x < .5]; print(f'{len(SHOTS)} shots, {E.DUR:.1f} s, {E.DUR / len(SHOTS):.2f} s on average')
    if not E.cuts: print('No "cuts" in episode.json: shot numbers are missing.')
    if s: print('Under half a second, can you read them? ' + ', '.join(f'shot {i} at {x:.2f} ({d:.2f} s)' for i, x, d in s))
if __name__ == '__main__': notes(); make_boards() if boards else make_film()
