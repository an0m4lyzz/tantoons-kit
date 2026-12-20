#!/usr/bin/env python3
"""Ep 8 voice track: narrator (narr2 + the two re-recorded "Mr. Boater" sentences from fixB) with the character lines
(Victor = Silas, Mr. Boater = Arric) cut in at their story points. Long pauses compressed; narration time-stretched
(rubberband, pitch kept) so the episode lands at TARGET seconds. Writes voice.wav (44.1 kHz mono) + segments.json."""
import json, subprocess, sys, numpy as np, soundfile as sf

SR = 44100
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 62.0
TAIL = 0.75   # clean hold after the last line (hat tip settles)
load = lambda f: np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f + '.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), dtype=np.float32).copy()
words = lambda f: json.load(open(f + '_words.json'))
A = {f: load(f) for f in ['narrA', 'fix', 'repA', 'nahA', 'nobodyA', 'standA']}
W = {f: words(f) for f in A}

def quiet_point(f, t0, t1):
    """time of minimum energy between t0 and t1 (10 ms frames) - a safe cut"""
    a = A[f]; i0, i1 = int(t0 * SR), min(int(t1 * SR), len(A[f]))
    if i1 - i0 < 441: return (t0 + t1) / 2
    h = 441; n = (i1 - i0) // h; e = np.sqrt(np.mean(a[i0:i0 + n * h].reshape(n, h) ** 2, axis=1))
    return t0 + (int(np.argmin(e)) + 0.5) * h / SR

def find(f, word, after=0.0):
    for i, w in enumerate(W[f]):
        if w['s'] >= after - 1e-3 and w['w'].strip('.,:"?!').lower() == word.lower(): return i
    sys.exit(f'{word} not found in {f} after {after}')

def span(f, first, last, after=0.0, last_after=None):
    """cut from the quiet point before word `first` to the quiet point after word `last`"""
    i = find(f, first, after); j = find(f, last, last_after if last_after is not None else W[f][i]['s'])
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
# N narrator (Liam; "Mister Boat-terr" sentences from the fix take), R reporter (Daniel), S Soren (Callum), B Mr. Boater (Arric)
SEG = [
    ('hook',    'N', span('fix', 'Mr', 'himself'), 0.22, 0.26),                      # L01
    ('streak',  'N', span('narrA', 'Blindfolded', 'asked', after=5.0), 0.2, 0.14),   # L02 + L03 tag
    ('whatif',  'R', span('repA', 'What', 'tonight'), 0.3, 0.3),                    # flashbulb POP in this gap
    ('tug',     'N', span('narrA', 'Soren', 'smirked', after=14.5), 0.2, 0.30),     # SILENCE DROP #1 (0.25 s hush) in this gap
    ('nah',     'S', span('nahA', 'Nah', 'win'), 0.3, 0.44),                         # B&W freeze panel hold
    ('prize',   'N', span('narrA', '$1', 'board', after=14.0), 0.2, 0.2),            # L05
    ('leo',     'N', span('narrA', 'Quiet', 'Leo', after=21.0), 0.2, 0.04),           # L06 (trimmed: the TUITION DUE envelope carries "needing tuition money")
    ('leo2',    'N', span('narrA', 'took', 'white', after=23.3), 0.2, 0.18),
    ('board2',  'N', span('fix', 'Mr', 'black', after=7.0), 0.2, 0.26),             # L07
    ('mate21',  'N', span('fix', '21', 'board', after=10.0), 0.2, 0.24),            # L08
    ('twin',    'N', span('narrA', 'Two', 'prize', after=30.0), 0.2, 0.34),         # L09 (drop #2 kept inside after "later,")
    ('how',     'N', span('narrA', "Here's", 'black', after=40.0, last_after=46.7), 0.2, 0.14),        # L10-L11 (trimmed: "juggling eight more games" - the 10-board juggle is in L02 + on screen)
    ('copyW',   'N', span('narrA', 'Every', 'one', after=49.0, last_after=52.0), 0.2, 0.16),       # L12
    ('copyB',   'N', span('fix', 'Every', 'two', after=15.0), 0.2, 0.18),           # L13
    ('fight',   'N', span('narrA', 'For', 'boards', after=55.0), 0.2, 0.16),         # L14 + L15 tag
    ('nobody',  'S', span('nobodyA', 'Nobody', 'me'), 0.3, 0.36),                    # SILENCE DROP #3 (0.30 s) in this gap
    ('tip',     'N', span('fix', 'Mr', 'hat', after=20.5), 0.2, 0.12),               # L16 tag
    ('stand',   'B', span('standA', 'Stand', 'best'), 0.26, 0.0),
]
parts = []
for name, who, (f, t0, t1, ws), mg, gap in SEG:
    keep = ()
    if name == 'twin': keep = [(w['e'] + 0.08, 0.30) for w in ws if w['w'].startswith('later')]   # hush before "Leo slid one quiet knight"
    if name == 'how': keep = [(w['e'] + 0.08, 0.32) for w in ws if w['w'].startswith('how')]      # beat after the pivot "Here's how."
    parts.append([name, who, compress(f, t0, t1, ws, mg, keep), gap])
fixed = sum(len(p[2]) / SR for p in parts if p[1] != 'N') + sum(p[3] for p in parts)
narr = sum(len(p[2]) / SR for p in parts if p[1] == 'N')
tempo = min(1.23, max(1.0, narr / (TARGET - 0.15 - TAIL - fixed)))
print(f'narration {narr:.2f}s, lines+gaps {fixed:.2f}s -> narration tempo {tempo:.3f}')
lead = np.zeros(int(0.15 * SR), np.float32); out = [lead]; segs = []; t = 0.15
WHO = {'N': 'narrator', 'R': 'reporter', 'S': 'soren', 'B': 'boater'}
for name, who, x, gap in parts:
    if who == 'N': x = stretch(x, tempo)
    segs.append({'name': name, 'who': WHO[who], 's': round(t, 3), 'e': round(t + len(x) / SR, 3)})
    out += [x, np.zeros(int(gap * SR), np.float32)]; t += len(x) / SR + gap
out.append(np.zeros(int(TAIL * SR), np.float32))
y = np.concatenate(out); sf.write('voice.wav', y, SR, subtype='PCM_16')
json.dump({'tempo': round(tempo, 4), 'segments': segs, 'duration': round(len(y) / SR, 3)}, open('segments.json', 'w'), indent=1)
print(f'voice.wav {len(y) / SR:.2f}s'); [print(s) for s in segs]
