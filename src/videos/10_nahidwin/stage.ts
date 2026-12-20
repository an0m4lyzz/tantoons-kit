// Tantoons ep.8 "Nah, I'd Win": per-frame staging. (Step 2 test staging: cast in place round the horseshoe.)
import {TOTAL, shotAt, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import {chalSeat, sorenAt, tableAt, ENDGAME, type Piece} from './places';
import type {BoardState} from './props';
export {TOTAL, shotAt};
export type Held = {who: string; item: 'camera' | 'check' | 'envelope'; hand?: 'R' | 'L' | 'both'; dy?: number; s?: number; flash?: number};
export type Stage = {people: PersonP[]; cars: any[]; carts: any[]; meters: any[]; things: Record<string, any>; extra: string[]; held: Held[];
  boards: Record<number, BoardState>; lamps: {blue: number; red: number; violet: number; gold: number}};
/** seated challenger: lowered behind the table, legs hidden under it */
export const SEAT_DY: Record<string, number> = {leo: 0.0, boater: -0.06};
export function stage(f: number): Stage {
  const s = shotAt(f), lf = s.lf, P: PersonP[] = [];
  const st: Stage = {people: P, cars: [], carts: [], meters: [], things: {envelope: true}, extra: [], held: [], boards: {}, lamps: {blue: 1, red: 1, violet: 0, gold: 1}};
  const push = (who: string, p: V3, list: [number, PersonP['act'], PersonP['expr']?][], o: Partial<PersonP> = {}) => P.push({who: who as any, p, ...seq(lf, list as any), ...o});
  const seat = (n: number, who: string): V3 => { const c = chalSeat(n); return [c[0], SEAT_DY[who] ?? -0.1, c[2]]; };
  const t = lf / 30;
  st.boards[1] = {pieces: ENDGAME as Piece[], move: t > 6 ? {from: 'g5', to: 'f7', u: (t - 6) / 0.5} : undefined, topple: t > 6.4 ? {sq: 'h8', u: (t - 6.4) / 0.4} : undefined};
  st.boards[2] = {pieces: ENDGAME as Piece[], move: t > 6 ? {from: 'g5', to: 'f7', u: (t - 6) / 0.5} : undefined, topple: t > 6.4 ? {sq: 'h8', u: (t - 6.4) / 0.4} : undefined};
  push('leo', seat(1, 'leo'), [[-30, 'idle', 'shy']], {gaze: [tableAt(1)[0], 0.75, tableAt(1)[2]], noLegs: true});
  push('boater', seat(2, 'boater'), [[-30, 'idle', 'calm']], {gaze: [tableAt(2)[0], 0.75, tableAt(2)[2]], noLegs: true});
  push('soren', sorenAt(9), [[-30, 'idle', 'smirk']], {gaze: [tableAt(2)[0], 0.75, tableAt(2)[2]]});
  autoGaze(P, []);
  return st;
}
