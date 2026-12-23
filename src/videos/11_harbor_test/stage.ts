// Harbor test staging: he ties his boat to the dock, the dock drifts off, he rows away and is still tied to it.
import {TOTAL, shotAt, cl, ease} from '../../engine/core/clock';
import {PersonP, seq} from '../../engine/chars/rig';
import {DECK} from '../../tantoons/harbor/layout';
import type {HarborState} from '../../tantoons/harbor/HarborSet';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: any[]; extra: string[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; harbor: HarborState; rowing: number; rope: number};
const rp = (f: number, a: number, b: number) => ease(cl((f - a) / (b - a)));
export function stage(f: number): Stage {
  const s = shotAt(f), row = s.name === 'row', P: PersonP[] = [], S = Math.sin;
  const raft = {p: [0.3 * S(f * 0.012), 0.045 * S(f * 0.09), 0.4 + f * 0.007 + 5.6 * cl((f - 30) / 108) ** 1.5] as [number, number, number], r: [0.012 * S(f * 0.09 + 1), 0, 0.012 * S(f * 0.07)] as [number, number, number]};
  const eff = row ? 1 - rp(f, 256, 268) : 0, ph = f * 0.4, sw = S(ph), up = Math.cos(ph);
  const boat = row ? {p: [raft.p[0] + 0.1 + 0.04 * S(f * 0.2) * eff, 0.05 + 0.03 * S(f * 0.12) + 0.02 * sw * eff, raft.p[2] + 3.8 + 0.12 * sw * eff] as [number, number, number], r: [0.03 * sw * eff, 0, 0.04 * S(f * 0.2) * eff + 0.02 * S(f * 0.07)] as [number, number, number]}
    : {p: [raft.p[0] + 2.1, 0.05 + 0.05 * S(f * 0.1 + 2), raft.p[2] - 0.55] as [number, number, number], r: [0.03 * S(f * 0.08), Math.PI - 0.22 + 0.04 * S(f * 0.04), 0.05 * S(f * 0.11)] as [number, number, number]};
  let rope = 0;
  if (!row) {
    const env = 1 - rp(f, 40, 48), tug = Math.max(0, S(f / 19 * Math.PI * 2 - 0.6)) * env, hold = 1 - rp(f, 47, 56); rope = 1 - cl((f - 47) / 9) ** 2;
    P.push({who: 'boater', p: [raft.p[0] - 0.05, DECK + raft.p[1], raft.p[2] + 0.1], view: 'front', ...seq(f, [[0, 'idle', 'angry'], [50, 'proud', 'smug'], [80, 'lookSide', 'worried'], [98, 'panic', 'surprised']], 9), sweat: f < 46 || f > 98,
      armR: [0.36 - 0.07 * tug, 0.16 + 0.02 * tug, -1, hold, 'fist'], armL: [-0.1 + 0.07 * tug, 0.1 + 0.02 * tug, 1, hold, 'fist'], lean: -0.1 * tug * env, gaze: f < 50 ? [raft.p[0] + 1, 1.0, raft.p[2] + 0.6] : f < 80 ? 'cam' : f < 98 ? [raft.p[0], 1, -3] : 'cam'});
  } else P.push({who: 'boater', p: [boat.p[0], boat.p[1] - 0.02, boat.p[2] + 0.18], view: 'front', sit: true, ...seq(f - 168, [[0, 'idle', 'angry'], [90, 'idle', 'surprised'], [110, 'idle', 'neutral']], 8), sweat: eff > 0.4,
      armR: [0.36 + 0.04 * sw * eff, 0.1 + 0.07 * up * eff, -1, 1, 'fist'], armL: [0.36 + 0.04 * sw * eff, 0.1 + 0.07 * up * eff, -1, 1, 'fist'], gaze: f > 258 && f < 276 ? [raft.p[0] + 1, 1, raft.p[2]] : 'cam'});
  P.push({who: 'nana', p: [0.1, DECK, -3.3], view: 'front', ...seq(f, [[0, 'idle', 'happy'], [88, 'wave', 'happy']]), gaze: [raft.p[0], 1.2, raft.p[2]]});
  return {people: P, carts: [], extra: [], cars: [], meters: [], things: {}, clock: 9, nStoryCars: 0, harbor: {raft, boat, f}, rowing: eff, rope};
}
