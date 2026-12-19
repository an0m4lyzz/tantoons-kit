#!/usr/bin/env python3
"""Ep 7 voice track: narrator (narr2 + the two re-recorded "Mr. Boater" sentences from fixB) with the character lines
(Victor = Silas, Mr. Boater = Arric) cut in at their story points. Long pauses compressed; narration time-stretched
(rubberband, pitch kept) so the episode lands at TARGET seconds. Writes voice.wav (44.1 kHz mono) + segments.json."""
import json, subprocess, sys, numpy as np, soundfile as sf

SR = 44100
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 65.0
TAIL = 2.5   # silent finale (Shot 14: sign flip + hat tip) after the last line
load = lambda f: np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f + '.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), dtype=np.float32).copy()
words = lambda f: json.load(open(f + '_words.json'))
A = {f: load(f) for f in ['narr2', 'fixB', 'victor_raw', 'boater_raw']}
W = {f: words(f) for f in A}

def quiet_point(f, t0, t1):
    """time of minimum energy between t0 and t1 (10 ms frames) - a safe cut"""
    a = A[f]; i0, i1 = int(t0 * SR), min(int(t1 * SR), len(A[f]))
    if i1 - i0 < 441: return (t0 + t1) / 2
    h = 441; n = (i1 - i0) // h; e = np.sqrt(np.mean(a[i0:i0 + n * h].reshape(n, h) ** 2, axis=1))
    return t0 + (int(np.argmin(e)) + 0.5) * h / SR

def find(f, word, after=0.0):
    for i, w in enumerate(W[f]):
        if w['s'] >= after - 1e-3 and w['w'].strip('.,:"').lower() == word.lower(): return i
    sys.exit(f'{word} not found in {f} after {after}')

def span(f, first, last, after=0.0):
    """cut from the quiet point before word `first` to the quiet point after word `last`"""
    i = find(f, first, after); j = find(f, last, W[f][i]['s'])
    ws = W[f]; t0 = quiet_point(f, ws[i - 1]['e'] if i else 0.0, ws[i]['s'] + 0.02) if i else 0.0
    t1 = quiet_point(f, ws[j]['e'] - 0.02, ws[j + 1]['s'] if j + 1 < len(ws) else ws[j]['e'] + 0.35)
    return f, t0, t1, ws[i:j + 1]

def compress(f, t0, t1, ws, maxgap, keep=()):
    """audio t0..t1 with every SILENT run (energy < 3 % of the segment peak, 10 ms frames) longer than maxgap shortened to
    maxgap - cuts happen only inside measured silence, never on word boundaries guessed by the transcriber.
    keep: list of (time, gap) - silences that contain `time` keep `gap` instead"""
    a = A[f][int(t0 * SR):int(t1 * SR)].copy(); h = 441; n = len(a) // h
    e = np.sqrt(np.mean(a[:n * h].reshape(n, h) ** 2, axis=1)); thr = e.max() * 0.045; sil = e < thr
    out = []; cur = 0; k = 0
    while k < n:
        if not sil[k]: k += 1; continue
        r = k
        while r < n and sil[r]: r += 1
        if k > 0 and r < n:                                        # interior silence only
            mg = maxgap
            for tt, g in keep:
                if k * h / SR <= tt - t0 <= r * h / SR: mg = g
            L = (r - k) * h / SR
            if L > mg + 0.03:
                cut = int((L - mg) * SR); mid = (k + r) * h // 2
                out.append(a[cur:mid - cut // 2]); cur = mid + (cut - cut // 2)
        k = r
    out.append(a[cur:]); x = np.concatenate(out)
    h = 441; n = len(x) // h; e = np.sqrt(np.mean(x[:n * h].reshape(n, h) ** 2, axis=1)); on = np.where(e > e.max() * 0.04)[0]
    if len(on): x = x[max(0, on[0] * h - 1764):min(len(x), (on[-1] + 1) * h + 1764)]
    fade = int(0.008 * SR); x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
    return x

def stretch(x, tempo):
    if abs(tempo - 1) < 1e-3: return x
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={tempo}:pitchq=quality',
                        '-f', 'f32le', '-'], input=x.tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()

# (name, who, source span, max pause inside, gap after (s))   gap after = silence before the next segment
SEG = [
    ('hook',     'N', span('fixB', 'Mr', 'crook'), 0.24, 0.42),
    ('rule',     'N', span('narr2', 'any', 'apple', after=8.0), 0.22, 0.22),
    ('rotten',   'V', span('victor_raw', 'This', 'up'), 0.34, 0.30),
    ('mic',      'N', span('fixB', 'Mr', 'air', after=8.5), 0.22, 0.20),
    ('stays',    'B', span('boater_raw', "Grandma's", 'open'), 0.30, 0.50),   # silence drop #1 (0.25 s hush) sits in this gap
    ('goahead',  'B', span('boater_raw', 'Go', 'down'), 0.30, 0.36),
    ('result',   'N', span('narr2', 'Ten', 'whispered'), 0.22, 0.34),         # silence drop #2 right before "Just as planned"
    ('planned',  'V', span('victor_raw', 'Just', 'planned'), 0.30, 0.18),
    ('dropped',  'N', span('narr2', 'and', 'hand', after=56.0), 0.22, 0.48),  # silence drop #3 (0.35 s) before the last line
    ('aired',    'B', span('boater_raw', 'This', 'B'), 0.30, 0.25),
]
# the narration pauses that carry story beats stay a little longer: after "crook" is the segment gap; inside 'result' the
# pivot "Here's how Mr. Boater trapped him." gets 0.42 s before and after.
parts = []
for name, who, (f, t0, t1, ws), mg, gap in SEG:
    keep = ()
    if name == 'result':   # the pivot "Here's how Mr. Boater trapped him." gets 0.42 s before and after
        keep = [(w['e'] + 0.1, 0.42) for w in ws if w['w'].startswith(('chalk', 'him'))]
    parts.append([name, who, compress(f, t0, t1, ws, mg, keep), gap])
fixed = sum(len(p[2]) / SR for p in parts if p[1] != 'N') + sum(p[3] for p in parts)
narr = sum(len(p[2]) / SR for p in parts if p[1] == 'N')
tempo = min(1.13, max(1.0, narr / (TARGET - 0.25 - TAIL - fixed)))   # 0.25 s lead-in, ~0.9 s tail for the final chord
print(f'narration {narr:.2f}s, lines+gaps {fixed:.2f}s -> narration tempo {tempo:.3f}')
lead = np.zeros(int(0.25 * SR), np.float32); out = [lead]; segs = []; t = 0.25
for name, who, x, gap in parts:
    if who == 'N': x = stretch(x, tempo)
    segs.append({'name': name, 'who': {'N': 'narrator', 'V': 'victor', 'B': 'boater'}[who], 's': round(t, 3), 'e': round(t + len(x) / SR, 3)})
    out += [x, np.zeros(int(gap * SR), np.float32)]; t += len(x) / SR + gap
out.append(np.zeros(int(TAIL * SR), np.float32))
y = np.concatenate(out); sf.write('voice.wav', y, SR, subtype='PCM_16')
json.dump({'tempo': round(tempo, 4), 'segments': segs, 'duration': round(len(y) / SR, 3)}, open('segments.json', 'w'), indent=1)
print(f'voice.wav {len(y) / SR:.2f}s'); [print(s) for s in segs]
