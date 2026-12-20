// Tantoons ep.8 light, 4 acts: 1 exhibition spotlight (warm gilded beams, cobalt Board 1, crimson Board 2), 2 violet convergence at the
// twin mate (set.tsx), 3 dimmed slate-gold schematic (filterAt), 4 warm golden respect finale.
import type {Tod} from '../../engine/look/look';
import {SHOT_REAL} from './timeline';
export const TOD: [number, Tod][] = [[0, 'golden']];
export const INTERIOR = {shots: Object.keys(SHOT_REAL), centre: [0, -1.7] as [number, number], pool: [0, 0, -1.7] as [number, number, number],
  lamp: [0, 5.4, -1.0] as [number, number, number], lampPt: [0, 3.0, -2.0] as [number, number, number], cool: [-3.0, 3.0, 2.0] as [number, number, number], warm: [2.0, 3.2, 0.5] as [number, number, number]};
export const MOOD = (f: number) => { const t = f / 30; if (t >= SHOT_REAL.tip) return 0.3; if (t >= SHOT_REAL.pivot && t < 50.9) return 0.5; return 0.62; };
