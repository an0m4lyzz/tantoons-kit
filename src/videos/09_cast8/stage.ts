// Tantoons / Mr. Boater ep.5 "The Brass Key": staging per frame (terminal auction hall, see engine/kits/terminal).
// Hall: rear wall z -6 with the Grand Clock (0, 3.35) and its 1912 keyhole drawer (0, 1.12); podium (-2.5, -2.7) with Barnaby behind
// it; Lot #19 on Gus's trolley (-1.15, -2.5); LOT #19 chalkboard (1.15, -3.35); STATION LAW plaque on a post (-3.75, -2.45);
// station-master's counter (4.4, -2.4); waiting bench (-5.4, 1.0); arched doors to the steam platform at x +-5.3.
// Flashback ("15 MINUTES EARLIER") = rewind, law, whisper, plate.
import {TOTAL, shotAt, W, cl, ease, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {MeterP} from '../../engine/kits/downtown/street';
import {T} from '../../engine/kits/terminal/terminal';
export {TOTAL, shotAt};
export type Item = 'stub' | 'cash' | 'paddle' | 'gavel' | 'cane' | 'glasses' | 'key' | 'photo' | 'trunk' | 'bp';
export type Hand = 'R' | 'L' | 'both';
export type Card = {txt: string; who: string; t: number; col?: string; life?: number};
export type Stage = {people: PersonP[]; cars: any[]; carts: any[]; meters: MeterP[]; things: Record<string, any>; extra: string[]; held: {who: string; item: Item; hand?: Hand; dy?: number; fz?: number; u?: number}[];
  trolley: {p: V3; ry: number} | null; trunk: {p: V3; lid: number; ry?: number; photo?: boolean; key?: boolean} | null;
  clock: {plateTilt: number; plateOff: number; drawer: number; keyIn: number; keyTurn: number};
  cards: Card[]; keyFly: {a: string; b: string; k: number} | null; cashFly: {a: string; b: string; k: number} | null; iris: number; tally: number; sold: number; eq: number; dim: number; sun: number;
  bpWall: {u: number} | null};

// ---- places ----
export const BAR_P: V3 = [-2.5, 0, -3.22];
export const TROL_P: V3 = [-0.4, 0, -2.55];
const GUS_P: V3 = [-1.55, 0, -3.05];
// the bidding row, left to right as seen from the front: Mr. Boater, Evelyn, Clara, Vance
const BOATER_A: V3 = [-1.95, 0, -0.85], EV_A: V3 = [-0.85, 0, -1.0], CLARA_A: V3 = [0.25, 0, -1.2], VANCE_A: V3 = [1.4, 0, -0.95];
export const HALE_C: V3 = [4.15, 0.28, -2.98];   // on the raised booth floor behind the counter, so he reads above it
const CLARA_C: V3 = [4.95, 0, -1.9];   // on Hale's giving-hand side
export const TROL2: V3 = [2.6, 0, -3.2];   // after the sale: Lot #19 by the counter, near the clock
const V2: V3 = [3.42, 0, -3.3], C2: V3 = [1.9, 0, -2.6], B2: V3 = [1.0, 0, -2.35], H2: V3 = [1.6, 0, -4.5], E2: V3 = [-0.45, 0, -2.6];   // Vance digs at the trunk's side
export const isFlashback = (name: string) => ['rewind', 'law', 'whisper', 'plate'].includes(name);
const lerp = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const SCL: Record<string, number> = {clara: 0.88, baron: 1.1, evelyn: 1.02, barnaby: 1.04, hale: 1.06, gus: 0.96};
const walkLin = (lf: number, f0: number, f1: number, a: V3, b: V3, who: string) => {
  const k = cl((lf - f0) / (f1 - f0)), d = Math.hypot(b[0] - a[0], b[2] - a[2]), v = d / ((f1 - f0) / 30);
  return {p: lerp(a, b, k), pace: v / (0.61 * (SCL[who] ?? 1)), moving: lf >= f0 && lf < f1};
};
const sec = (shot: string, word: string) => W(shot, word) / 30;

export function stage(f: number): Stage {
  const s = shotAt(f), lf = s.lf, P: PersonP[] = [], Mt: MeterP[] = [];
  const st: Stage = {people: P, cars: [], carts: [], meters: Mt, things: {}, extra: [], held: [], trolley: {p: TROL_P, ry: Math.PI}, trunk: {p: [TROL_P[0], 0.33, TROL_P[2]], lid: 0},
    clock: {plateTilt: 0.03, plateOff: 0, drawer: 0, keyIn: 0, keyTurn: 0}, cards: [], keyFly: null, cashFly: null, iris: 1, tally: 0, sold: -1, eq: -1, dim: 0, sun: 1, bpWall: null};
  const push = (who: string, p: V3, list: [number, PersonP['act'], PersonP['expr']?][], o: Partial<PersonP> = {}, at = lf) => P.push({who: who as any, p, ...seq(at, list as any), ...o});
  const t = lf / 30;
  // the auction crowd as it stands during the bidding (present day)
  const auction = (o: {clara?: PersonP['expr']; vance?: [number, PersonP['act'], PersonP['expr']?][]; ev?: [number, PersonP['act'], PersonP['expr']?][]; boater?: [number, PersonP['act'], PersonP['expr']?][]; bar?: [number, PersonP['act'], PersonP['expr']?][]} = {}) => {
    push('barnaby', BAR_P, o.bar ?? [[-30, 'present', 'grin']], {gaze: [1.0, 1.4, 0.2]});
    push('clara', CLARA_A, [[-30, 'hold2', o.clara ?? 'sad']], {gaze: [TROL_P[0], 0.7, TROL_P[2]]}); st.held.push({who: 'clara', item: 'stub', hand: 'R'});
    push('baron', VANCE_A, o.vance ?? [[-30, 'idle', 'smug']], {gaze: [TROL_P[0], 0.7, TROL_P[2]]});
    push('evelyn', EV_A, o.ev ?? [[-30, 'idle', 'smirk']], {gaze: [VANCE_A[0], 1.5, VANCE_A[2]]});
    push('boater', BOATER_A, o.boater ?? [[-30, 'idle', 'happy']], {gaze: [TROL_P[0], 0.8, TROL_P[2]]});
    push('gus', GUS_P, [[-30, 'idle', 'sad']], {gaze: [CLARA_A[0], 1.2, CLARA_A[2]]});
  };
  {   // CAST SHEET
    st.trolley = null; st.trunk = null;
    const row: [string, number, string, any][] = [['boater', -3.6, 'happy', {}], ['soren', -2.4, 'smirk', {}], ['sorenBare', -1.2, 'shock', {sweat: true}], ['leo', 0, 'shy', {}], ['reporter', 1.2, 'happy', {}], ['soren', 2.4, 'smirk', {view: 'back'}], ['sorenBare', 3.6, 'smug', {}]];
    row.forEach(([w, x, e, o]) => push(w, [x, 0, -0.8], [[-30, 'idle', e]], {gaze: 'cam', ...o}, 40));
  }
  autoGaze(P, Mt);
  return st;
}
