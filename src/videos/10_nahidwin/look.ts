// Tantoons ep.8 light: a moody Art Deco hall (warm gilded beams), cobalt over Board 1, crimson over Board 2.
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'golden']];
export const INTERIOR = {shots: ['hall'] as string[], centre: [0, -1.7] as [number, number], pool: [0, 0, -1.7] as [number, number, number],
  lamp: [0, 5.4, -1.0] as [number, number, number], lampPt: [0, 3.0, -2.0] as [number, number, number], cool: [-3.0, 3.0, 2.0] as [number, number, number], warm: [2.0, 3.2, 0.5] as [number, number, number]};
export const MOOD = (_f: number) => 0.62;
