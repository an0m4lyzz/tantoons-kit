#!/usr/bin/env python3
"""Ep7 'Booth B' soundtrack: narration + ElevenLabs noir score (unshifted; its hits land on the split at 31.9 and the
resolve at 59), radio static under the on-air beats, effects synced to stage.ts -> mix (-14 LUFS, TP -1.5)."""
import json, subprocess, sys
import numpy as np
CODE = '/home/claude/kit/animated-shorts-kit/code'
E3, E4, E5, E6 = ('/home/claude/ep%d/sfx' % i for i in (3, 4, 5, 6))
LEN = 65.0
DROPS = [(31.488, 0.25), (54.776, 0.25), (59.01, 0.35)]

def onset(f):   # first moment the file rises above -38 dBFS (so every effect lands on its frame, not on leading silence)
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.abs(np.frombuffer(a, np.float32)); i = np.argmax(x > 10 ** (-38 / 20)); return i / 16000

W = f'{E3}/sfx_whoosh.mp3'
# (file, extra trim after onset, length, at, gain dB)
SFX = [
    (f'{E6}/click.mp3', 0, 0.4, 0.10, -6),        # ON AIR snaps on
    (W, 0, 0.6, 2.05, -12),                        # whip up to Booth B
    (f'{E6}/lid.mp3', 0, 0.8, 2.70, -2),           # the notebook slams shut
    (f'{E5}/tick.mp3', 0, 0.9, 4.66, -8),         # tease: stopwatch on "ten seconds"
    (f'{E6}/crate.mp3', 0, 0.5, 5.64, -5),        # the door bursts open on "caught"
    (f'{E5}/cane.mp3', 0, 0.35, 6.33, -11),        # the dropped apple hits the floor
    (f'{E4}/pencil.mp3', 0, 1.45, 7.80, -7),       # the gold pen writes MILLER'S TAILOR
    (f'{E5}/gavel.mp3', 0, 1.2, 9.55, -2),         # CLOSED stamp
    (W, 0, 0.6, 10.95, -11),                       # the slip rockets down pipe B
    (f'{E6}/click.mp3', 0, 0.3, 11.0, -16),        # B's lamp dips
    (f'{E5}/key.mp3', 0, 0.6, 11.56, -9),          # CLANK into the basket
    (f'{E5}/catch.mp3', 0, 0.5, 22.55, -9),        # apple caught
    (f'{E6}/click.mp3', 0, 0.4, 28.30, -6),        # mic toggle: ON AIR
    (W, 0, 0.6, 31.80, -8),                        # split-screen slash
    (f'{E5}/tick.mp3', 0, 0.5, 34.14, -6),         # stopwatch: ten seconds later
    (f'{E6}/crate.mp3', 0, 0.55, 35.70, -5),       # Booth B's door flies open
    (f'{E4}/steps.mp3', 0, 0.7, 35.95, -11),       # Hale strides in
    (f'{E5}/cane.mp3', 0, 0.35, 39.10, -10),       # the apple drops from Victor's fingers
    (f'{E3}/sfx_rewind.mp3', 0, 0.9, 40.62, -9),   # EARLIER
    (f'{E4}/steps.mp3', 0, 0.9, 42.40, -13),       # the hallway: his steps by the peels
    (W, 0, 0.5, 45.53, -14),                       # a slip down the chute
    (f'{E6}/click.mp3', 0, 0.3, 45.85, -11),       # only B's lamp flickers
    (f'{E6}/strap.mp3', 0, 0.35, 49.05, -6),       # he yanks the city plug
    (f'{E6}/click.mp3', 0, 0.3, 49.07, -8),
    (f'{E4}/pencil.mp3', 0, 2.2, 52.17, -8),       # Victor scribbles Grandma's name
    ('/home/claude/ep7/sfx/choir_sting.mp3', 0, 2.6, 54.78, -9),   # original ElevenLabs choir + organ hit in the silence before "Just as planned"
    (W, 0, 0.6, 55.10, -8),                        # split-screen slash
    (W, 0, 0.55, 57.33, -11),                      # the notebook drops down the chute
    (f'{E5}/catch.mp3', 0, 0.5, 57.92, -5),        # ... straight into Hale's hand
    (f'{E3}/flap.mp3', 0, 0.4, 62.90, -8),         # the bakery sign flips to OPEN
    (f'{E4}/doorbell.mp3', 0, 1.6, 62.98, -11),
]
STATIC = [(0.0, 2.2), (28.3, 34.14), (51.92, 55.16), (59.42, 62.5)]   # radio hiss under the broadcast beats

inputs = ['-i', f'{CODE}/public/08_boothb/voice.wav', '-i', '/home/claude/ep7/music_raw.mp3']
duck = ','.join(f"volume=enable='between(t,{a - 0.03:.3f},{a + d:.3f})':volume=0.04" for a, d in DROPS)
st = '+'.join(f'between(t,{a:.2f},{b:.2f})' for a, b in STATIC)
fc = [f'[1:a]atrim=0:{LEN},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume=-11dB,{duck},'
      f'afade=t=out:st={LEN - 1.2}:d=1.2,apad,atrim=0:{LEN}[mus]',
      f"anoisesrc=d={LEN}:c=pink:a=0.5:r=48000,highpass=f=900,lowpass=f=4200,volume=0.010,volume='if({st},1,0)':eval=frame,"
      f'aformat=sample_rates=48000:channel_layouts=stereo[hiss]',
      '[mus][hiss]amix=inputs=2:normalize=0:duration=first[bed]',
      f'[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:{LEN},asplit=2[v1][vsc]',
      '[bed][vsc]sidechaincompress=threshold=0.03:ratio=3:attack=60:release=450:makeup=1[bedd]']
mix = ['[v1]', '[bedd]']
for i, (f, ex, ln, at, g) in enumerate(SFX):
    ss = onset(f) + ex; inputs += ['-i', f]; d = int(round(at * 1000))
    fc.append(f'[{i + 2}:a]atrim={ss:.3f}:{ss + ln:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,'
              f'afade=t=out:st={max(0.0, ln - 0.15):.2f}:d=0.15,volume={g}dB,adelay={d}|{d}[s{i}]'); mix.append(f'[s{i}]')
fc.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{LEN}[out]')
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/ep7/mix_ep7.wav'; pre = '/tmp/ep7_premix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[out]', '-ac', '2', pre], check=True)
m = subprocess.run(['ffmpeg', '-v', 'info', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
J = json.loads(m[m.rindex('{'):m.rindex('}') + 1]); gain = -14.0 - float(J['input_i'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f'volume={gain:.2f}dB,alimiter=limit=0.81:attack=2:release=60:level=disabled,aresample=48000', out], check=True)
print('premix', J['input_i'], '-> gain', round(gain, 2), 'dB; wrote', out)
