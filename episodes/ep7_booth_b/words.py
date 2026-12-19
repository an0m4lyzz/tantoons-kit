import json, sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
for name in sys.argv[1:]:
    a = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',name+'.mp3','-ac','1','-ar','16000','-f','f32le','-']), dtype=np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, language='en', beam_size=5)
    W = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in s.words]
    json.dump(W, open(name + '_words.json', 'w'))
    print(f'== {name}: {len(W)} words'); print(' '.join(f"{x['w']}" for x in W))
