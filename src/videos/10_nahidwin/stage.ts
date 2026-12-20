// Tantoons ep.8 "Nah, I'd Win": per-frame staging, all beats driven by the word times in audio_manifest.json (timeline.ts).
// Geography (never flipped): Board 1 front-LEFT, cobalt lamp, Leo (White) seated outside; Board 2 front-RIGHT, crimson lamp,
// Mr. Boater (Black) seated outside; Soren works INSIDE the horseshoe. Mouths move only inside TALK (quoted lines).
import {TOTAL, shotAt, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import {SHOT_REAL as R} from './timeline';
import {chalSeat, sorenAt, tableAt, onTable, TABLE, ENDGAME, simulPieces, HALL, type Piece} from './places';
import type {BoardState} from './props';
export {TOTAL, shotAt};
export type Held = {who: string; item: 'camera' | 'check' | 'envelope'; hand?: 'R' | 'L' | 'both'; dy?: number; s?: number; flash?: number};
export type Arc = {from: 1 | 2; to: 1 | 2; u: number; col: 'white' | 'gold'};
export type Stage = {people: PersonP[]; cars: any[]; carts: any[]; meters: any[]; things: Record<string, any>; extra: string[]; held: Held[];
  boards: Record<number, BoardState>; lamps: {blue: number; red: number; violet: number; gold: number}; arc: Arc | null; crowd: number};
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sm = (x: number) => { const t = cl(x); return t * t * (3 - 2 * t); };
/** arm override that travels rest -> chest -> head target (t0: start, hold: seconds held at the head, then back down) */
const chestLift = (T: number, t0: number, head: [number, number], hold: number, bend: 1 | -1 = -1): [number, number, 1 | -1, number, any] | undefined => {
  const u = T - t0, ub = u - 0.35 - hold; if (u < 0 || ub > 0.45) return undefined;
  const C: [number, number] = [0.09, 0.42], b = sm((u - 0.14) / 0.2) * (1 - sm(ub / 0.2)), k = sm(u / 0.14) * (1 - sm((ub - 0.18) / 0.27));   // up via the chest, back down via the chest
  return [C[0] + (head[0] - C[0]) * b, C[1] + (head[1] - C[1]) * b, bend, k, 'fist']; };
const lerp = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const SCL: Record<string, number> = {soren: 1.09, sorenBare: 1.09, leo: 0.86, reporter: 0.96, boater: 1};
const walkT = (t: number, t0: number, t1: number, a: V3, b: V3, who: string) => {
  const k = sm((t - t0) / (t1 - t0)), d = Math.hypot(b[0] - a[0], b[2] - a[2]), v = d / (t1 - t0);
  return {p: lerp(a, b, k), pace: v / (0.61 * (SCL[who] ?? 1)), moving: t >= t0 && t < t1 && d > 0.01};
};
// ---- quoted lines only (audio_manifest.json dialogueWindows) ----
export const TALK: Record<string, [number, number][]> = {reporter: [[11.087, 12.982]], soren: [[15.663, 17.333]], sorenBare: [[55.071, 57.391]], boater: [[59.383, 62.703]]};
const talking = (who: string, T: number) => (TALK[who] ?? []).some(([a, b]) => T >= a - 0.03 && T < b);
// ---- story times (word-locked) ----
export const T_ = {
  hookSlam: 4.28,        // "checkmate himself" - the teased knight lands
  hookFlash: 4.75,       // 0.5 s flash-forward of Soren's shocked face
  flash: 13.02,          // flashbulb POP right after "tonight?"
  tug: 13.55,            // hand rises to the blindfold ("tugged down")
  bare: 14.25,           // blindfold off the eyes -> neck drape
  drop1: 15.383, panel: 15.66, panelEnd: 17.36,   // silence drop #1 -> 2-pass B&W freeze panel
  mate2: 27.0,           // "slammed checkmate" - board 2 knight lands on f7
  drop2: 29.68,          // silence drop #2
  mate1: 30.45,          // Leo slides the knight (lands at ~31.15 on "knight")
  tear: 31.74,           // "tore off his blindfold"
  cheer: 33.9,           // crowd erupts, Leo with the check
  twinMate: 53.0,        // "smothered checkmate" - both knights leap in unison
  drop3: 57.421, tip: 58.32,
};
export const PANEL = [T_.panel, T_.panelEnd] as const;
export const SPLIT12 = [50.9, 53.72] as const;   // side-by-side corner split (two passes, composited)
// ---- board positions ----
const START: Piece[] = (() => { const o: Piece[] = []; const back: Piece['k'][] = ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R'];
  for (let f = 0; f < 8; f++) { const fl = String.fromCharCode(97 + f); o.push({k: back[f], w: true, sq: fl + '1'}, {k: 'P', w: true, sq: fl + '2'}, {k: 'P', w: false, sq: fl + '7'}, {k: back[f], w: false, sq: fl + '8'}); }
  return o; })();
const play = (ps: Piece[], from: string, to: string): Piece[] => ps.filter((p) => p.sq !== to).map((p) => p.sq === from ? {...p, sq: to} : p);
const P1 = play(START, 'e2', 'e4'), P2 = play(P1, 'e7', 'e5'), P3 = play(P2, 'g1', 'f3'), P4 = play(P3, 'b8', 'c6');
/** a mid-game step on the way to the endgame (identical on both boards - it is the same game) */
const MID7: Piece[] = [{k: 'K', w: false, sq: 'g8'}, {k: 'R', w: false, sq: 'f8'}, {k: 'P', w: false, sq: 'g7'}, {k: 'P', w: false, sq: 'h7'}, {k: 'P', w: false, sq: 'b7'}, {k: 'P', w: false, sq: 'a6'}, {k: 'N', w: false, sq: 'c6'}, {k: 'Q', w: false, sq: 'd8'},
  {k: 'K', w: true, sq: 'g1'}, {k: 'R', w: true, sq: 'a1'}, {k: 'P', w: true, sq: 'g2'}, {k: 'P', w: true, sq: 'h2'}, {k: 'N', w: true, sq: 'f3'}, {k: 'Q', w: true, sq: 'd1'}, {k: 'B', w: true, sq: 'c4'}];
const MID14: Piece[] = [{k: 'K', w: false, sq: 'h8'}, {k: 'R', w: false, sq: 'f8'}, {k: 'P', w: false, sq: 'g7'}, {k: 'P', w: false, sq: 'h7'}, {k: 'P', w: false, sq: 'b7'}, {k: 'P', w: false, sq: 'a6'}, {k: 'Q', w: false, sq: 'e7'},
  {k: 'K', w: true, sq: 'g1'}, {k: 'R', w: true, sq: 'a1'}, {k: 'P', w: true, sq: 'g2'}, {k: 'P', w: true, sq: 'h2'}, {k: 'N', w: true, sq: 'g5'}, {k: 'Q', w: true, sq: 'h5'}];
const mate = (T: number, t0: number, slide: number): BoardState => ({pieces: ENDGAME,
  move: T >= t0 ? {from: 'g5', to: 'f7', u: (T - t0) / slide} : undefined, topple: T >= t0 + slide * 0.7 ? {sq: 'h8', u: (T - t0 - slide * 0.7) / 0.42} : undefined});
const mated = (): BoardState => ({pieces: ENDGAME, move: {from: 'g5', to: 'f7', u: 1}, topple: {sq: 'h8', u: 1}});
// ---- places ----
export const SEAT_DY: Record<string, number> = {leo: 0.0, boater: 0.0};
const seat = (n: number, who: string): V3 => { const c = chalSeat(n); return [c[0], SEAT_DY[who] ?? -0.06, c[2]]; };
const stand = (n: number, out = 0.95): V3 => onTable(n, 0, 0, out);
export const P_ = {
  aisleFront: [0.0, 0, 1.55] as V3, reporter: [0.78, 0, 2.35] as V3, sorenInterview: [-0.15, 0, 1.45] as V3,
  finaleBoater: [0.45, 0, 1.95] as V3, finaleSoren: [-0.75, 0, 0.55] as V3, finaleLeo: [1.6, 0, 0.6] as V3,
};
const B1 = tableAt(1), B2 = tableAt(2);
const atBoard = (n: number): V3 => [tableAt(n)[0], TABLE.TOP + 0.05, tableAt(n)[2]];

export function stage(f: number): Stage {
  const s = shotAt(f), T = f / 30, name = s.name, P: PersonP[] = [];
  const st: Stage = {people: P, cars: [], carts: [], meters: [], things: {}, extra: [], held: [], boards: {}, lamps: {blue: 1, red: 1, violet: 0, gold: 1}, arc: null, crowd: 0};
  const push = (who: string, p: V3, list: [number, PersonP['act'], PersonP['expr']?][], o: Partial<PersonP> = {}) => {
    P.push({who: who as any, p, ...seq(T * 30, list.map(([a, b, c]) => [a * 30, b, c]) as any), talk: talking(who, T), ...o}); return P[P.length - 1]; };
  const seatLeo = (list: [number, PersonP['act'], PersonP['expr']?][] = [[-9, 'idle', 'shy']], o: Partial<PersonP> = {}) => push('leo', seat(1, 'leo'), list, {gaze: atBoard(1), noLegs: true, ...o});
  const seatBoater = (list: [number, PersonP['act'], PersonP['expr']?][] = [[-9, 'idle', 'calm']], o: Partial<PersonP> = {}) => push('boater', seat(2, 'boater'), list, {gaze: atBoard(2), noLegs: true, ...o});
  st.boards[1] = {pieces: START}; st.boards[2] = {pieces: START};
  st.things.envelope = true; st.things.T = T; st.things.schem = ['colors', 'copyW', 'copyB', 'lapse'].includes(name) ? 1 : 0;
  switch (name) {
    case 'hook': {   // 1A: low split-depth two-shot over Board 2's corner; 1B: whip to the macro tease; 4.75: flash of the shocked face
      st.boards[2] = mate(T, T_.hookSlam - 0.32, 0.4); st.boards[1] = {pieces: ENDGAME};
      seatBoater([[-9, 'idle', 'calm']]);
      if (T < T_.hookFlash) push('soren', sorenAt(2), [[-9, 'idle', 'smirk']], {gaze: atBoard(2), armR: [0.16, 0.3, -1, 1, 'open']});
      else push('sorenBare', sorenAt(2), [[-9, 'idle', 'shock']], {gaze: 'cam' as any, sweat: true});
      break; }
    case 'hall': {   // crane down the aisle: Soren glides from table to table snapping a move on three of them
      st.boards[1] = {pieces: START}; st.boards[2] = {pieces: START};
      const stops: [number, number][] = [[9, 6.0], [10, 7.25], [8, 8.55]];   // table, tap time
      let p = sorenAt(9), moving = false, pace = 0;
      for (let i = 0; i < stops.length; i++) { const [n, t] = stops[i]; if (i > 0) { const w = walkT(T, stops[i - 1][1] + 0.35, t - 0.25, sorenAt(stops[i - 1][0]), sorenAt(n), 'soren'); if (T >= stops[i - 1][1] + 0.35) { p = w.p; moving = w.moving; pace = w.pace; } } }
      const wEnd = walkT(T, 8.9, 10.2, sorenAt(8), [0.2, 0, -2.6], 'soren'); if (T >= 8.9) { p = wEnd.p; moving = wEnd.moving; pace = wEnd.pace; }
      const tap = stops.some(([, t]) => T >= t - 0.18 && T < t + 0.22);
      const nTap = (stops.find(([, t]) => T >= t - 0.4 && T < t + 0.4) ?? [8])[0];
      push('soren', p, moving ? [[-9, 'walk', 'smirk']] : [[-9, 'idle', 'smirk']], {pace: moving ? pace : undefined, gaze: moving ? [0, 1.2, 2] : atBoard(nTap),
        armR: tap ? [0.3, 0.05, -1, 1, 'open'] : undefined, armL: [-0.12, -0.05, 1, 0.8, 'fist']});
      for (const [n] of stops) { const t = stops.find(([m]) => m === n)![1]; st.boards[n] = {pieces: simulPieces(n), move: T >= t - 0.12 ? {from: simulPieces(n).find((q) => !q.w && q.k === 'P')!.sq, to: (() => { const q = simulPieces(n).find((x) => !x.w && x.k === 'P')!.sq; return q[0] + String(+q[1] - 1); })(), u: (T - t + 0.12) / 0.3} : undefined}; }
      seatLeo(); seatBoater();
      break; }
    case 'reporter': {   // 3A: side medium on the reporter; flashbulb POP right after "tonight?"
      const fl = T >= T_.flash ? Math.max(0, 1 - (T - T_.flash) / 0.14) : 0;
      push('reporter', P_.reporter, [[-9, 'idle', 'happy']], {gaze: [P_.sorenInterview[0], 1.45, P_.sorenInterview[2]], lean: 0.08, armR: [0.14, 0.24, -1, 1, 'fist'], armL: [-0.14, 0.24, 1, 1, 'fist']});
      st.held.push({who: 'reporter', item: 'camera', hand: 'both', dy: 0.02, flash: fl});
      push('soren', P_.sorenInterview, [[-9, 'idle', 'smirk']], {gaze: [P_.reporter[0], 1.4, P_.reporter[2]]});
      st.things.flash = fl;
      break; }
    case 'nah': {   // 3B/3C: tight close-up; his LEFT hand (viewer-right) rises, tugs the blindfold down onto the collar; freeze panel on "Nah, I'd win."
      const bare = T >= T_.bare;   // the band snaps down onto the collar (hands stay down: a raised hand would hide behind the big head); the ivory smear in Overlay + a kick sell the tug
      push(bare ? 'sorenBare' : 'soren', P_.sorenInterview, [[-9, 'idle', bare ? 'smug' : 'smirk']], {gaze: 'cam' as any});
      st.things.tug = T >= T_.bare - 0.06 && T < T_.bare + 0.14 ? (T - T_.bare + 0.06) / 0.2 : 0;
      push('reporter', P_.reporter, [[-9, 'idle', 'surprised']], {gaze: [P_.sorenInterview[0], 1.4, P_.sorenInterview[2]]});
      st.things.panel = T >= T_.panel && T < T_.panelEnd ? 1 : 0;
      break; }
    case 'prize': {   // push-in on the $1,000 easel + banner; Soren a soft silhouette far left
      break; }
    case 'seat1': {   // Board 1, blue: Leo sets down the TUITION DUE envelope, adjusts his glasses, swallows
      seatLeo([[-9, 'idle', 'worried'], [21.4, 'glasses', 'shy'], [22.25, 'idle', 'shy']]);
      break; }
    case 'seat2': {   // Board 2, red: Mr. Boater eases in behind the black pieces, folds his hands, glances off-frame left toward Leo
      seatBoater([[-9, 'idle', 'calm'], [23.0, 'clasp', 'calm']], {gaze: T > 23.9 ? [B1[0], 1.0, B1[2]] : atBoard(2)});
      seatLeo();
      break; }
    case 'mate2': {   // MOVE 21: Soren slams the White knight g5-f7 on Board 2 (smothered mate), the Black king tips; Mr. Boater calmly turns to Board 1
      st.boards[2] = mate(T, T_.mate2 - 0.28, 0.36); st.boards[1] = {pieces: ENDGAME};
      push('soren', sorenAt(2), [[-9, 'idle', 'grin']], {gaze: atBoard(2), armR: T > 26.4 && T < 27.6 ? [0.32, T < T_.mate2 ? 0.3 : 0.02, -1, 1, 'fist'] : undefined});
      seatBoater([[-9, 'idle', 'calm']], {gaze: T > 27.8 ? [B1[0], 1.0, B1[2]] : atBoard(2)});
      seatLeo([[-9, 'idle', 'shy']]);
      st.things.counter = 21;
      break; }
    case 'twin': {   // 7A Leo's quiet knight on Board 1; 7B violet: Soren tears the blindfold down, chalk-pale; 7C the crowd erupts, Leo with the $1,000 check
      st.boards[2] = mated(); st.boards[1] = mate(T, T_.mate1, 0.7);
      const torn = T >= T_.tear + 0.18;
      if (T < T_.cheer) seatLeo([[-9, 'idle', 'shy'], [31.3, 'idle', 'surprised']], {armR: T > T_.mate1 - 0.3 && T < 31.3 ? [0.26, 0.22, -1, 1, 'fist'] : undefined});
      else { push('leo', stand(1, 0.98), [[-9, 'hugShow', 'happy']], {gaze: 'cam' as any, blush: 0.8, armR: [0.2, 0.42, -1, 1, 'fist'], armL: [-0.2, 0.42, 1, 1, 'fist']}); st.held.push({who: 'leo', item: 'check', hand: 'both', dy: -0.12, s: 0.95}); st.things.checkGone = 1; }
      if (T < T_.cheer) push(torn ? 'sorenBare' : 'soren', sorenAt(1), [[-9, 'idle', torn ? 'shock' : 'smirk']], {gaze: T < T_.mate1 + 0.8 ? atBoard(1) : 'cam' as any, sweat: torn,
        armL: chestLift(T, T_.tear - 0.3, [0.24, 0.8], 0.15)});
      seatBoater([[-9, 'idle', 'calm'], [T_.cheer, 'clap', 'happy']], {gaze: T > 31.2 ? [B1[0], 1.0, B1[2]] : atBoard(2)});
      st.lamps.violet = T >= 31.5 && T < T_.cheer ? 1 : 0; st.crowd = T >= T_.cheer ? 1 : 0;
      break; }
    case 'pivot': {   // iris rises off Mr. Boater's calm eyes into the schematic
      st.boards[1] = {pieces: START}; st.boards[2] = {pieces: START};
      seatBoater([[-9, 'idle', 'calm']], {gaze: 'cam' as any}); seatLeo();
      break; }
    case 'colors': {   // overhead schematic: Turn 1 as White on Board 2 FIRST (gold pulse), then Black on Board 1, then off to boards 3-10
      const tW = 37.95, tB = 39.45;
      st.boards[2] = {pieces: T < tW ? START : T < 40.05 ? P1 : P2, move: T >= tW && T < tW + 0.35 ? {from: 'e2', to: 'e4', u: (T - tW) / 0.3} : undefined};
      st.boards[1] = {pieces: T < 38.65 ? START : T < tB ? P1 : P2, move: T >= tB && T < tB + 0.35 ? {from: 'e7', to: 'e5', u: (T - tB) / 0.3} : undefined};
      const w1 = walkT(T, 38.3, 39.2, sorenAt(2), sorenAt(1), 'soren'), w2 = walkT(T, 39.75, 40.6, sorenAt(1), sorenAt(5), 'soren');
      const p = T < 39.75 ? w1.p : w2.p, mv = T < 39.75 ? w1.moving : w2.moving, pace = T < 39.75 ? w1.pace : w2.pace;
      push('soren', p, mv ? [[-9, 'walk', 'smirk']] : [[-9, 'idle', 'smirk']], {pace: mv ? pace : undefined, gaze: T < 38.3 ? atBoard(2) : atBoard(1),
        armR: (T > tW - 0.2 && T < tW + 0.3) || (T > tB - 0.2 && T < tB + 0.3) ? [0.3, 0.05, -1, 1, 'open'] : undefined});
      seatLeo([[-9, 'idle', 'shy']]); seatBoater([[-9, 'idle', 'calm']]);
      st.things.pulse = T >= 37.6 && T < 38.8 ? 2 : T >= 39.1 && T < 40.0 ? 1 : 0;
      st.lamps.gold = 0.5;
      break; }
    case 'copyW': {   // White move on Board 2 -> pearl arc RIGHT->LEFT -> Leo copies it on Board 1
      const t0 = 40.85, t1 = 42.55;
      st.boards[2] = {pieces: T < t0 ? P2 : P3, move: T >= t0 && T < t0 + 0.35 ? {from: 'g1', to: 'f3', u: (T - t0) / 0.3} : undefined};
      st.boards[1] = {pieces: T < t1 ? P2 : P3, move: T >= t1 && T < t1 + 0.35 ? {from: 'g1', to: 'f3', u: (T - t1) / 0.3} : undefined};
      push('soren', sorenAt(2), [[-9, 'idle', 'smirk']], {gaze: atBoard(2), armR: T > t0 - 0.2 && T < t0 + 0.3 ? [0.3, 0.05, -1, 1, 'open'] : undefined});
      seatLeo([[-9, 'idle', 'shy']], {gaze: T > 41.2 && T < 42.2 ? [B2[0], 0.9, B2[2]] : atBoard(1), armR: T > t1 - 0.2 && T < t1 + 0.3 ? [0.26, 0.2, -1, 1, 'fist'] : undefined});
      seatBoater([[-9, 'idle', 'calm']]);
      st.arc = T >= 41.15 && T < 42.45 ? {from: 2, to: 1, u: (T - 41.15) / 1.0, col: 'white'} : null;
      st.lamps.gold = 0.5;
      break; }
    case 'copyB': {   // Black reply on Board 1 -> gold arc LEFT->RIGHT -> Mr. Boater copies it on Board 2
      const t0 = 44.2, t1 = 46.15;
      st.boards[1] = {pieces: T < t0 ? P3 : P4, move: T >= t0 && T < t0 + 0.35 ? {from: 'b8', to: 'c6', u: (T - t0) / 0.3} : undefined};
      st.boards[2] = {pieces: T < t1 ? P3 : P4, move: T >= t1 && T < t1 + 0.35 ? {from: 'b8', to: 'c6', u: (T - t1) / 0.3} : undefined};
      push('soren', sorenAt(1), [[-9, 'idle', 'smirk']], {gaze: atBoard(1), armR: T > t0 - 0.2 && T < t0 + 0.3 ? [0.3, 0.05, -1, 1, 'open'] : undefined});
      seatLeo([[-9, 'idle', 'shy']]);
      seatBoater([[-9, 'idle', 'calm']], {gaze: T > 44.5 && T < 45.9 ? [B1[0], 0.9, B1[2]] : atBoard(2), armR: T > t1 - 0.2 && T < t1 + 0.3 ? [0.26, 0.2, -1, 1, 'fist'] : undefined});
      st.arc = T >= 44.5 && T < 45.8 ? {from: 1, to: 2, u: (T - 44.5) / 1.0, col: 'gold'} : null;
      st.lamps.gold = 0.5;
      break; }
    case 'lapse': {   // 12A time-lapse MOVE 1 -> 7 -> 14 -> 21 (same game on both boards, arcs alternate); 12B side-by-side corner split, twin smothered mate
      const pos = T < 48.6 ? P4 : T < 49.5 ? MID7 : T < 50.3 ? MID14 : ENDGAME;
      if (T < SPLIT12[0]) { st.boards[1] = {pieces: pos}; st.boards[2] = {pieces: pos}; }
      else { st.boards[1] = mate(T, T_.twinMate - 0.3, 0.38); st.boards[2] = mate(T, T_.twinMate - 0.3, 0.38); }
      st.things.counter = T < 48.6 ? 1 : T < 49.5 ? 7 : T < 50.3 ? 14 : 21;
      const k = Math.floor((T - 47.7) / 0.55), hop = [2, 1, 4, 6, 8, 2, 1][Math.max(0, Math.min(6, k))];
      push('soren', T < SPLIT12[0] ? sorenAt(hop) : sorenAt(2), [[-9, 'idle', 'smirk']], {gaze: atBoard(T < SPLIT12[0] ? hop : 2), armR: ((T - 47.7) % 0.55) < 0.18 && T < 50.6 ? [0.3, 0.05, -1, 1, 'open'] : undefined});
      seatLeo([[-9, 'idle', 'shy']]); seatBoater([[-9, 'idle', 'calm']]);
      st.arc = T < 50.6 ? {from: (k % 2 ? 1 : 2) as 1 | 2, to: (k % 2 ? 2 : 1) as 1 | 2, u: ((T - 47.7) % 0.55) / 0.5, col: k % 2 ? 'gold' : 'white'} : null;
      st.lamps.gold = T < SPLIT12[0] ? 0.5 : 1; st.lamps.violet = T >= T_.twinMate ? 1 : 0;
      break; }
    case 'awe': {   // humbled realisation between the blue (left) and red (right) lamps
      st.boards[1] = mated(); st.boards[2] = mated();
      push('sorenBare', P_.aisleFront, [[-9, 'idle', 'sad'], [55.0, 'idle', 'tender']], {gaze: T < 54.6 ? [B1[0], 0.8, B1[2]] : T < 55.3 ? [B2[0], 0.8, B2[2]] : 'cam' as any});
      seatLeo([[-9, 'idle', 'happy']]); seatBoater([[-9, 'idle', 'calm']]);
      break; }
    case 'tip': {   // warm finale: Mr. Boater stands, tips his boater 12 deg on "tipped", says the line; Soren nods (bg left), Leo hugs the check (bg right)
      st.boards[1] = mated(); st.boards[2] = mated();
      push('boater', P_.finaleBoater, [[-9, 'idle', 'calm'], [T_.tip - 0.05, 'tipHat', 'happy'], [59.8, 'idle', 'happy']], {gaze: 'cam' as any, armR: chestLift(T, T_.tip - 0.05, [0.19, 0.77], 0.65)});
      push('sorenBare', P_.finaleSoren, [[-9, 'idle', 'tender']], {gaze: [P_.finaleBoater[0], 1.4, P_.finaleBoater[2]], turn: T > 61.0 && T < 61.6 ? 0.25 : 0});
      push('leo', P_.finaleLeo, [[-9, 'hugHold', 'happy']], {gaze: [P_.finaleBoater[0], 1.3, P_.finaleBoater[2]], blush: 0.7});
      st.held.push({who: 'leo', item: 'check', hand: 'both', dy: -0.02, s: 0.8}); st.things.checkGone = 1;
      st.lamps.gold = 1.2;
      break; }
  }
  // the Act-1 exhibition crowd behind the velvet rope (front); cheers at the twin mate
  st.things.crowdBase = ['hall', 'twin', 'prize'].includes(name) ? 1 : 0;
  autoGaze(P, []);
  return st;
}
void HALL; void B2; void R;
