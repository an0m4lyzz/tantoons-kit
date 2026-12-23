"""Eases the Blender hook's colours onto the fast engine's over the last second, so the cut does not jump.
usage: python3 match_hook.py <blender_dir> <fast_frame_at_cut.png> <out_dir> <last_frame> [ease_frames=36] [strength=0.9]
Also scales to 1080x1920 and adds the hook's soft glow. Needs numpy + opencv-python-headless."""
import sys, glob, os, re, numpy as np, cv2
src, ref, out, last = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); N = int(sys.argv[5]) if len(sys.argv) > 5 else 36; S = float(sys.argv[6]) if len(sys.argv) > 6 else 0.9
os.makedirs(out, exist_ok=True); lab = lambda im: cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)
def finish(im):
    im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -0.35, 0)
    g = cv2.GaussianBlur(cv2.LUT(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA), np.clip((np.arange(256) - 158) * 255 / 97, 0, 255).astype(np.uint8)), (0, 0), 6); g = cv2.resize(g, (1080, 1920)).astype(np.float32) * 0.3
    return np.clip(255 - (255 - im.astype(np.float32)) * (255 - g) / 255, 0, 255).astype(np.uint8)
B = lab(cv2.resize(finish(cv2.imread(f'{src}/f{last:04d}.png')), (270, 480), interpolation=cv2.INTER_AREA)); R = lab(cv2.resize(cv2.imread(ref), (270, 480), interpolation=cv2.INTER_AREA))
# per lightness band, so wood, water and sky each move toward their own target
edges = [0, 25, 45, 65, 101]; rows = []
for a, b in zip(edges, edges[1:]):
    m = (B[..., 0] >= a) & (B[..., 0] < b); rows.append(((a + min(b, 100)) / 2, *((R[m].mean(0) - B[m].mean(0)) if m.sum() > 400 else (0, 0, 0))))
xs = np.array([r[0] for r in rows]); print('colour gap at the cut, before:', round(float(np.linalg.norm(B.mean((0, 1)) - R.mean((0, 1)))), 1))
for f in sorted(glob.glob(f'{src}/f*.png')):
    i = int(re.findall(r'f(\d+)', os.path.basename(f))[0]); t = np.clip((i - (last - N)) / N, 0, 1); k = S * t * t * (3 - 2 * t); im = finish(cv2.imread(f))
    if k > 0:
        L = lab(im); light = L[..., 0].copy(); white = np.clip((light - 74) / 14, 0, 1) * np.clip(1 - (np.hypot(L[..., 1], L[..., 2]) - 14) / 12, 0, 1); w = k * (1 - white)   # white faces stay white
        for c in range(3): L[..., c] += w * np.interp(light, xs, [r[c + 1] for r in rows]).astype(np.float32)
        im = np.clip(cv2.cvtColor(L, cv2.COLOR_LAB2BGR) * 255, 0, 255).astype(np.uint8)
        if i == last: print('after:', round(float(np.linalg.norm(lab(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)).mean((0, 1)) - R.mean((0, 1)))), 1))
    cv2.imwrite(f'{out}/f{i:04d}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 1])
