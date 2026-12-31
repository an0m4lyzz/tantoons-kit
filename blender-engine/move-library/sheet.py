# See moves on our fighter before using them.   python3 sheet.py <episode engine> out.jpg [K|V] name name:mirror ...     one row per move, 8 moments. No names = the fight moves
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1]); out = os.path.abspath(sys.argv[2]); who = sys.argv[3] if len(sys.argv) > 3 else 'K'
FIGHT = 'fighting-idle punch-jab punch-cross melee-hook-rec kick-front kick-side kick-roundhouse kick-spin attack-ground-pound hit-head hit-chest hit-knockback-rm dodge-back-rm dodge-left-rm roll-rm land-three-point death-a death-b death-c death-d'.split()
NM = sys.argv[4:] or FIGHT; os.environ['BAKE'] = '1'; os.environ['WIDTH'] = '540'; os.chdir(D); sys.path[:0] = [D, HERE]; sys.dont_write_bytecode = True
import cv2, numpy as np
from multiprocessing import Pool
def one(q):
    import show, movelib as moves; n, t, mi = q; A = show.A; L = 'KV'.index(who)
    def sh(_):
        S = show.newS(.5); p = moves.move(n, t, show.CFG[who], mi); w = p['walk']; R = show.RZ(show.LY_ if who == 'K' else show.RY_); v = R @ A(w); S[who] = show.put(p, 0., v[0], v[1], 0., R=show.LY_ if who == 'K' else show.RY_)
        S['cam'] = (A([v[0], -4.6, 1.15]), A([v[0], 0, .82]), 27); S['shk'] = 0.; S['amb'] = 0.; return S
    show.shot = sh; show.JOLT.clear(); im = show.frame(.5, 360, 420, 2).copy(); cv2.putText(im, f'{t:.2f}', (6, 410), 0, .55, (0, 0, 0), 3); cv2.putText(im, f'{t:.2f}', (6, 410), 0, .55, (255, 255, 0), 1); return cv2.resize(im, (200, 233), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    import movelib as moves; Q = []; rows = []
    for x in NM: n = x.split(':')[0]; T = moves.length(n); Q += [(n, T * k / 7.001, ':' in x) for k in range(8)]
    with Pool(2) as p: L = p.map(one, Q, 2)
    for i, x in enumerate(NM):
        r = np.hstack(L[i * 8:i * 8 + 8]); b = np.full((26, r.shape[1], 3), 20, np.uint8); cv2.putText(b, f'{x}   {moves.length(x.split(":")[0]):.2f} s', (8, 19), 0, .6, (250, 204, 21), 1, cv2.LINE_AA); rows += [b, r]
    cv2.imwrite(out, np.vstack(rows)[..., ::-1], [1, 88]); print('saved', out)
