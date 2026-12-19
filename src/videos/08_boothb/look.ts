// Tantoons ep.7 "Booth B" light: 4-act arc. Act 1 noir radio thriller (deep mahogany dark + cool broadcast spot + green booth glow),
// act 2 sepia-slate flashback (overlay), act 3 cobalt vs crimson duel, act 4 warm studio lights fully on; the bakery is warm daylight.
import type {Tod} from '../../engine/look/look';
import {SHOT_REAL} from './timeline';
export const TOD: [number, Tod][] = [[0, 'golden']];
export const INTERIOR = {shots: ['hook', 'chute', 'booths', 'apple', 'mic', 'split1', 'result', 'pivot', 'peels', 'flicker', 'cuff', 'wire', 'split2', 'catch', 'rule', 'bait'] as string[],
  centre: [0, 0.5] as [number, number], pool: [-0.85, 0, 1.25] as [number, number, number],
  lamp: [-0.2, 4.5, 2.2] as [number, number, number], lampPt: [0, 2.4, -1.5] as [number, number, number], cool: [-2.5, 3.0, 3.0] as [number, number, number], warm: [1.5, 3.0, 1.5] as [number, number, number]};
/** night mix: deep noir in the hall and booth; the warm checkmate lights come up at 59.05; the bakery is day */
export const MOOD = (f: number) => { const t = f / 30;
  if (t >= SHOT_REAL.bakery && t < SHOT_REAL.booths) return 0.12;
  if (t >= 62.5) return 0.05;
  if (t >= 59.05) return 0.75 - 0.55 * Math.min(1, (t - 59.05) / 0.35);
  return 0.85; };
