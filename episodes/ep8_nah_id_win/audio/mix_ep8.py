#!/usr/bin/env python3
"""Ep8 'Nah, I'd Win' soundtrack: narration + original ElevenLabs score (delayed 0.4 s so its big hit lands on the cheer at 33.9),
chess clacks / flashbulbs / ink-panel boom synced to stage.ts, 3 silence drops -> mix (-14 LUFS, TP -1.5)."""
import json, subprocess, sys
import numpy as np
CODE = '/home/claude/kit/animated-shorts-kit/code'
E3, E4, E5, E6 = ('/home/claude/ep%d/sfx' % i for i in (3, 4, 5, 6))
S8 = '/home/claude/ep8/audio/sfx'
LEN = 63.5
MUS_DELAY = 0.4
DROPS = [(15.383, 0.25), (29.68, 0.25), (57.421, 0.30)]

def onset(f):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.abs(np.frombuffer(a, np.float32)); i = np.argmax(x > 10 ** (-38 / 20)); return i / 16000

W, C, B, F = f'{E3}/sfx_whoosh.mp3', f'{S8}/clack.mp3', f'{S8}/boom.mp3', f'{S8}/flashbulb.mp3'
SFX = [  # (file, extra trim after onset, length, at, gain dB)
    (W, 0, 0.6, 2.25, -12),             # whip to Board 2
    (C, 0, 0.6, 4.30, -2),              # Soren slams the mating knight
    (B, 0, 1.2, 4.30, -9),
    (F, 0, 0.7, 4.75, -6),              # flash pop
    (f'{S8}/murmur.mp3', 0, 3.9, 5.70, -16),   # the hall
    (C, 0, 0.5, 6.00, -9), (C, 0, 0.5, 7.25, -10), (C, 0, 0.5, 8.55, -9),   # simul taps
    (F, 0, 0.7, 13.02, -4),             # reporter's flashbulb
    (f'{E6}/strap.mp3', 0, 0.35, 13.55, -13),  # blindfold tugged down
    (B, 0, 1.4, 15.64, -3),             # B&W "Nah, I'd win." panel
    (f'{S8}/clock.mp3', 0, 2.0, 21.0, -17), (f'{S8}/clock.mp3', 0, 2.0, 23.0, -16), (f'{S8}/clock.mp3', 0, 2.0, 25.0, -15),
    (C, 0, 0.6, 27.02, -2),             # Board 2 mate
    (C, 0, 0.6, 31.10, -1),             # Leo's knight lands (after drop 2)
    (C, 0, 0.4, 31.36, -10),            # the king topples
    (W, 0, 0.6, 31.50, -10),            # whip to Soren
    (f'{E3}/rip.mp3', 0, 0.5, 31.74, -9),   # blindfold torn off
    (f'{S8}/cheer.mp3', 0, 4.0, 33.90, -7),
    (f'{E3}/sfx_rewind.mp3', 0, 0.9, 36.25, -9),   # EARLIER — HOW IT WORKED
    (C, 0, 0.5, 37.95, -10), (C, 0, 0.5, 39.45, -10),
    (C, 0, 0.5, 40.85, -9), (W, 0, 0.6, 41.20, -15), (C, 0, 0.5, 42.55, -9),
    (C, 0, 0.5, 44.20, -9), (W, 0, 0.6, 44.55, -15), (C, 0, 0.5, 46.15, -9),
    (f'{S8}/clock.mp3', 0, 2.0, 47.75, -13), (f'{S8}/clock.mp3', 0, 1.1, 49.75, -13),   # time-lapse
    (W, 0, 0.6, 50.85, -8),             # split slash
    (C, 0, 0.6, 53.05, -1),             # twin mate
    (B, 0, 1.3, 53.05, -7),
    (f'{S8}/murmur.mp3', 0, 3.3, 53.85, -13),  # stunned hall
    (f'{E3}/flap.mp3', 0, 0.4, 58.35, -9),     # hat tip
]
inputs = ['-i', f'{CODE}/public/10_nahidwin/voice.wav', '-i', '/home/claude/ep8/audio/music_raw.mp3']
duck = ','.join(f"volume=enable='between(t,{a - 0.03:.3f},{a + d:.3f})':volume=0.03" for a, d in DROPS)
md = int(MUS_DELAY * 1000)
fc = [f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={md}|{md},atrim=0:{LEN},asetpts=PTS-STARTPTS,volume=-12dB,{duck},'
      f'afade=t=out:st={LEN - 1.4}:d=1.4,apad,atrim=0:{LEN}[mus]',
      f'[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:{LEN},asplit=2[v1][vsc]',
      '[mus][vsc]sidechaincompress=threshold=0.03:ratio=3:attack=60:release=450:makeup=1[bedd]']
mix = ['[v1]', '[bedd]']
for i, (f, ex, ln, at, g) in enumerate(SFX):
    for a, d in DROPS: assert not (at < a + d and at + ln > a + 0.02), ('sfx in drop', f, at)
    ss = onset(f) + ex; inputs += ['-i', f]; d = int(round(at * 1000))
    fc.append(f'[{i + 2}:a]atrim={ss:.3f}:{ss + ln:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,'
              f'afade=t=out:st={max(0.0, ln - 0.15):.2f}:d=0.15,volume={g}dB,adelay={d}|{d}[s{i}]'); mix.append(f'[s{i}]')
fc.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{LEN}[out]')
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/ep8/mix_ep8.wav'; pre = '/tmp/ep8_premix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[out]', '-ac', '2', pre], check=True)
m = subprocess.run(['ffmpeg', '-v', 'info', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
J = json.loads(m[m.rindex('{'):m.rindex('}') + 1]); gain = -13.15 - float(J['input_i'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f'volume={gain:.2f}dB,alimiter=limit=0.81:attack=2:release=60:level=disabled,aresample=48000', out], check=True)
print('premix', J['input_i'], '-> gain', round(gain, 2), 'dB; wrote', out)
