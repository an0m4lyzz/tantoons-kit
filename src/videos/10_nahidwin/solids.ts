// Tantoons ep.8 solids: hall shell + the ten tables (axis-aligned boxes round each table centre) + prize easel.
import {HALL, tableAt, TABLE} from './places';
type Box = [number, number, number, number, number, number, string];
const T: Box[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((n) => { const c = tableAt(n), r = TABLE.W * 0.62; return [c[0] - r, c[0] + r, 0, TABLE.TOP, c[2] - r, c[2] + r, 'table ' + n] as Box; });
export const SOLIDS: Box[] = [
  [-HALL.SIDE_X - 0.2, HALL.SIDE_X + 0.2, 0, HALL.H, HALL.BACK_Z - 0.3, HALL.BACK_Z, 'rear wall'],
  [-HALL.SIDE_X - 0.3, -HALL.SIDE_X, 0, HALL.H, HALL.FLOOR[2], HALL.FLOOR[3], 'left wall'], [HALL.SIDE_X, HALL.SIDE_X + 0.3, 0, HALL.H, HALL.FLOOR[2], HALL.FLOOR[3], 'right wall'],
  ...T, [HALL.EASEL[0] - 0.45, HALL.EASEL[0] + 0.45, 0, 1.6, HALL.EASEL[2] - 0.35, HALL.EASEL[2] + 0.3, 'prize easel'],
];
export const LOGIC_SOLIDS: Box[] = [];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [
  {key: 'twin0', kind: 'FGBLOCK', why: 'same near-plane case as lapse_b: Leo sits behind the camera of the low Board 1 macro; draft frames 866-892 checked, no Leo in shot'},
  {key: 'lapse_b0', kind: 'FGBLOCK', why: 'Leo is behind the near plane of the low Board 1 macro; only the bottom half of this pass is replaced by the ALT pass and the top half was checked on stills 1530/1595 (no Leo in it)'},
];
