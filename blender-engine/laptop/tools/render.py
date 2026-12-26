"""Tantoons render launcher. Renders one episode's frames, then builds the MP4. Safe to stop and start again.
   render.py <episode> [--frames N] [--mode gentle|night] [--cpu]      (N = only the first N frames)"""
import argparse, glob, json, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIN = os.name == 'nt'
MODES = {'gentle': dict(workers=1, threads=2), 'night': dict(workers=3, threads=4)}
STOP = os.path.join(ROOT, 'STOP')

def only_one():
    """Two launchers on the same folder would delete each other's locks."""
    f = open(os.path.join(ROOT, 'tools', 'running.lock'), 'a+')
    f.seek(0)
    try:
        if WIN:
            import msvcrt; msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl; fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit('A Tantoons render is already running. Look for its window in the taskbar.')
    return f

def keep_awake(on):
    if WIN:
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (1 if on else 0))

def clock(s):
    s = int(s); return f'{s // 3600}h {s % 3600 // 60:02d}m' if s >= 3600 else f'{s // 60}m {s % 60:02d}s'

def done(d, frames):
    have = set(os.listdir(d)) if os.path.isdir(d) else set()
    return sum(f'f{f:04d}.png' in have for f in frames)

def start(ep, p, frames, mode, cpu, log):
    env = dict(os.environ, HD='1', SPP='4', SAFE='1', TH=str(MODES[mode]['threads']), PYTHONUTF8='1', PYTHONUNBUFFERED='1', **p.get('env', {}))
    env.pop('GPU', None)
    if not cpu: env['GPU'] = 'force'
    return subprocess.Popen([sys.executable, 'main.py', p['out'], f'{frames[0]}-{frames[-1]}'], cwd=ep, env=env, stdout=log,
                            stderr=subprocess.STDOUT, creationflags=0x4000 if WIN else 0)   # 0x4000 = below normal priority

def render(ep, p, frames, mode, cpu, logfile):
    d = os.path.join(ep, p['out']); os.makedirs(d, exist_ok=True)
    first = done(d, frames); t0 = time.time(); device = None; line = ''
    for attempt in range(3):
        if done(d, frames) == len(frames): break
        for f in glob.glob(os.path.join(d, '*.png.lock')) + glob.glob(os.path.join(d, '*_tmp.png')): os.remove(f)   # left by an interrupted run
        with open(logfile, 'a', encoding='utf-8') as log:
            mark = log.tell(); left = len(frames) - done(d, frames)
            ws = [start(ep, p, frames, mode, cpu, log) for _ in range(min(MODES[mode]['workers'], left))]
            try:
                while any(w.poll() is None for w in ws):
                    if os.path.exists(STOP): raise KeyboardInterrupt
                    n = done(d, frames); el = time.time() - t0
                    if device is None:
                        with open(logfile, encoding='utf-8', errors='replace') as r:
                            r.seek(mark); m = re.search(r'DEVICE (GPU.*)', r.read())
                        if m: device = m.group(1).strip(); print('Using', device)
                    if n > first:
                        line = f"\r{p['out']}: {n}/{len(frames)} frames, {clock(el)} gone, about {clock(el / (n - first) * (len(frames) - n))} left     "
                        print(line, end='', flush=True)
                    time.sleep(2)
            finally:
                for w in ws:
                    if w.poll() is None: w.kill()
                for w in ws: w.wait()
        if done(d, frames) == first:   # nothing rendered at all: show why instead of retrying
            with open(logfile, encoding='utf-8', errors='replace') as r: r.seek(mark); tail = r.read().strip().splitlines()[-12:]
            sys.exit('\nNothing was rendered. Last messages:\n  ' + '\n  '.join(tail))
    n = done(d, frames); print()
    if n < len(frames):
        miss = [f for f in frames if not os.path.exists(os.path.join(d, f'f{f:04d}.png'))]
        sys.exit(f'{len(miss)} frames failed after 3 tries: {miss[:12]}. Details: {logfile}')
    return n - first, time.time() - t0

def main():
    a = argparse.ArgumentParser(); a.add_argument('episode'); a.add_argument('--frames', type=int); a.add_argument('--mode', choices=MODES, default='gentle'); a.add_argument('--cpu', action='store_true')
    a = a.parse_args(); ep = os.path.join(ROOT, 'episodes', a.episode)
    if not os.path.isfile(os.path.join(ep, 'episode.json')): sys.exit(f'No episode at {ep}')
    lock = only_one()
    if os.path.exists(STOP): os.remove(STOP)
    cfg = json.load(open(os.path.join(ep, 'episode.json'), encoding='utf-8')); total = cfg['frames']; nf = min(a.frames or total, total)
    vids = os.path.join(ROOT, 'videos'); os.makedirs(vids, exist_ok=True); logfile = os.path.join(vids, 'render_log.txt')
    open(logfile, 'w').close(); keep_awake(True); made = spent = 0
    print(f"{cfg['title']}: {nf} of {total} frames, {a.mode} mode. You can minimize this window. Closing it stops the render; finished frames are kept.\n")
    try:
        for p in cfg['passes']:
            fr = list(range(p['first'], min(p['last'], nf - 1) + 1))
            if fr: n, s = render(ep, p, fr, a.mode, a.cpu, logfile); made += n; spent += s
        out = os.path.join(vids, cfg['title'] + ('' if nf == total else f' TEST {nf / 30:.0f}s') + '.mp4'); tmp = out[:-4] + '.part.mp4'
        print('Building the video...'); import imageio_ffmpeg
        env = dict(os.environ, NF=str(nf), FFMPEG=imageio_ffmpeg.get_ffmpeg_exe(), PYTHONUTF8='1')
        with open(logfile, 'a', encoding='utf-8') as log:
            if subprocess.run([sys.executable, 'post.py', tmp], cwd=ep, env=env, stdout=log, stderr=subprocess.STDOUT, creationflags=0x4000 if WIN else 0).returncode: sys.exit(f'The video step failed. Details: {logfile}')
        os.replace(tmp, out); print('\nDONE:', out)
        if made: print(f'Speed: {spent / made:.2f} seconds per frame. A full {total / 30:.0f}-second episode takes about {clock(spent / made * sum(p["last"] - p["first"] + 1 for p in cfg["passes"]))} in {a.mode} mode.')
    except KeyboardInterrupt: print('\nStopped. Finished frames are kept, so it continues from here next time.')
    finally:
        keep_awake(False)
        if os.path.exists(STOP): os.remove(STOP)
if __name__ == '__main__': main()
