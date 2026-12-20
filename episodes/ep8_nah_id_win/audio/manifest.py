"""audio_manifest.json: script words (exact spelling/case, 'Mr. Boater') with timings from the transcript of voice.wav,
dialogue windows (character lines only), the three silence drops, and the segment map."""
import json, re, difflib
SCR = json.load(open('script.json')); SEG = json.load(open('segments.json')); TR = json.load(open('voice_words.json'))
NUM = {'99': 'ninetynine', '10': 'ten', '21': 'twentyone', '$1': 'one', ',000': 'thousand', '1': 'one', '2': 'two'}
norm = lambda w: NUM.get(w.strip('.,?'), re.sub(r"[^a-z0-9]", '', w.lower()))
words = []
for name, who, text in SCR:
    for w in text.replace('...', ' ').split(): words.append({'w': w, 'seg': name, 'who': who})
a = [norm(w['w']) for w in words]; b = [norm(t['w']) for t in TR]
b = ['boater' if x == 'boder' else 'knight' if x == 'night' else 'twentyone' if x == 'twentyone' else x for x in b]
b = [x for x in b]
sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ('equal', 'replace') and (i2 - i1) == (j2 - j1):
        for k in range(i2 - i1): words[i1 + k]['s'], words[i1 + k]['e'] = TR[j1 + k]['s'], TR[j1 + k]['e']
    elif tag == 'replace' and j2 > j1:   # spread the matched span evenly
        t0, t1 = TR[j1]['s'], TR[j2 - 1]['e']; n = i2 - i1
        for k in range(n): words[i1 + k]['s'], words[i1 + k]['e'] = round(t0 + (t1 - t0) * k / n, 3), round(t0 + (t1 - t0) * (k + 1) / n, 3)
miss = [w['w'] for w in words if 's' not in w]
# clamp every word inside its segment
seg = {s['name']: s for s in SEG['segments']}
for w in words:
    s = seg[w['seg']]; w['s'] = max(s['s'], min(w.get('s', s['s']), s['e'])); w['e'] = max(w['s'] + 0.04, min(w.get('e', s['e']), s['e']))
S = SEG['segments']; gap = lambda a_, b_: (seg[a_]['e'], seg[b_]['s'])
W2 = lambda txt, after=0: next(w for w in words if w['w'].lower().strip('.,?') == txt and w['s'] >= after)
drops = [
    {'n': 1, 'before': "Nah, I'd win.", 'len': 0.25, 'at': round(seg['nah']['s'] - 0.25 - 0.03, 3)},
    {'n': 2, 'before': 'Leo slid one quiet knight', 'len': 0.25, 'at': round(W2('later', 28.5)['e'] + 0.02, 3)},
    {'n': 3, 'before': 'Mr. Boater tipped his straw hat.', 'len': 0.30, 'at': round(seg['tip']['s'] - 0.30 - 0.03, 3)},
]
dlg = [{'who': s['who'], 'from': s['s'], 'to': s['e'], 'text': next(t for n, _, t in SCR if n == s['name'])} for s in S if s['who'] != 'narrator']
M = {'episode': "Tantoons Ep 8 - Nah, I'd Win", 'fps': 30, 'duration': SEG['duration'], 'finale_silent_from': S[-1]['e'],
     'voices': {'narrator': 'TX3LPaxmHKxFdv7VOQHJ (Liam, eleven_v4, tempo x%s)' % SEG['tempo'], 'reporter': 'onwK4e9ZLuTAKqWW03F9 (Daniel, eleven_v4)',
                'soren': 'N2lVS1w4EtoT3dr4eOWO (Callum, eleven_v4)', 'boater': 'AOLUVLMs1jzrUpQeAea8 (Arric, eleven_v4)'},
     'segments': S, 'dialogueWindows': dlg, 'silenceDrops': drops,
     'words': [{'w': w['w'], 's': round(w['s'], 3), 'e': round(w['e'], 3), 'who': w['who']} for w in words]}
json.dump(M, open('audio_manifest.json', 'w'), indent=1)
print('words', len(words), 'unmatched', miss); [print(d) for d in dlg]; [print(d) for d in drops]
