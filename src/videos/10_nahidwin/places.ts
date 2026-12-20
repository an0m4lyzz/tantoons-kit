// Tantoons ep.8 "Nah, I'd Win": the 1930s Art Deco chess conservatory.
// Ten mahogany tables in a horseshoe opening toward the front (+z). Soren walks INSIDE the horseshoe; challengers sit OUTSIDE.
// Locked geography (180-degree rule): BOARD 1 = front-LEFT (cobalt lamp, Leo plays White), BOARD 2 = front-RIGHT (crimson lamp,
// Mr. Boater plays Black). Boards 3-10 curve round the back in warm shadow. Rear wall: SOREN 99 - 0 scoreboard + $1,000 banner.
export type V3 = [number, number, number];
export const HALL = {FLOOR: [-10, 10, -7.6, 12] as [number, number, number, number], BACK_Z: -7.6, SIDE_X: 9.6, H: 6.4,
  SCORE: [0, 3.85, -7.5] as V3, SCORE_W: 1.98, SCORE_H: 1.65, BANNER: [0, 2.42, -7.48] as V3, BANNER_W: 3.3, BANNER_H: 0.62,
  EASEL: [3.9, 0, -3.9] as V3};
export const HS = {C: [0, -1.7] as [number, number], R: 3.0};   // horseshoe centre (x, z) + radius of the table centres
// table angles (deg) measured from the rear (-z) round to the front; board 1 at -150 (front-left), board 2 at +150 (front-right)
export const ANG: Record<number, number> = {1: -150, 2: 150, 3: -116, 4: 116, 5: -82, 6: 82, 7: -48, 8: 48, 9: -14, 10: 14};
export const TABLE = {TOP: 0.56, W: 0.86, D: 0.86, T: 0.05, BOARD: 0.52, INSIDE: 0.62, OUTSIDE: 0.66};
const rad = (d: number) => d * Math.PI / 180;
/** table centre on the floor */
export const tableAt = (n: number): V3 => { const a = rad(ANG[n]); return [HS.C[0] + HS.R * Math.sin(a), 0, HS.C[1] - HS.R * Math.cos(a)]; };
/** yaw of a table's local frame: local +z points OUTWARD (challenger side), local -z inward (Soren's side) */
export const tableYaw = (n: number) => Math.PI - rad(ANG[n]);
/** world point in table n's local frame (x across, y up, z outward) */
export const onTable = (n: number, x: number, y: number, z: number): V3 => {
  const c = tableAt(n), yw = tableYaw(n), s = Math.sin(yw), co = Math.cos(yw);
  return [c[0] + x * co + z * s, y, c[2] - x * s + z * co];
};
export const chalSeat = (n: number) => onTable(n, 0, 0, TABLE.OUTSIDE);   // challenger (seated, outside)
export const sorenAt = (n: number) => onTable(n, 0, 0, -TABLE.INSIDE);    // Soren standing inside the horseshoe at board n
// ---- chess: board n in its table frame. Square (file 0..7 = a..h, rank 1..8) -> local (x, z) on the board.
// Board 1: White (Leo) OUTSIDE (+z): rank 1 at +z, a-file at -x.  Board 2: White (Soren) INSIDE (-z): rank 1 at -z, a-file at +x.
export const SQ = TABLE.BOARD / 8;
export const sqLocal = (n: number, file: number, rank: number): [number, number] => {
  const whiteOut = n !== 2;   // boards 1, 3-10 drawn like board 1 (the simul boards: Soren plays from inside)
  return whiteOut ? [(file - 3.5) * SQ, (4.5 - rank) * SQ] : [(3.5 - file) * SQ, (rank - 4.5) * SQ];
};
export const isDark = (file: number, rank: number) => (file + 1 + rank) % 2 === 0;   // a1 dark, h1 light, h8 dark
export const sqWorld = (n: number, sq: string, dy = 0): V3 => { const f = sq.charCodeAt(0) - 97, r = +sq[1], [x, z] = sqLocal(n, f, r); return onTable(n, x, TABLE.TOP + 0.006 + dy, z); };
export type Piece = {k: 'K' | 'Q' | 'R' | 'B' | 'N' | 'P'; w: boolean; sq: string};
/** the verified 11-piece endgame on boards 1 and 2 just before move 21 (White to play Ng5-f7#, a smothered mate) */
export const ENDGAME: Piece[] = [
  {k: 'K', w: false, sq: 'h8'}, {k: 'R', w: false, sq: 'g8'}, {k: 'P', w: false, sq: 'g7'}, {k: 'P', w: false, sq: 'h7'}, {k: 'P', w: false, sq: 'b7'}, {k: 'P', w: false, sq: 'a6'},
  {k: 'K', w: true, sq: 'g1'}, {k: 'R', w: true, sq: 'a1'}, {k: 'P', w: true, sq: 'g2'}, {k: 'P', w: true, sq: 'h2'}, {k: 'N', w: true, sq: 'g5'},
];
/** a busy middlegame for the background simul boards (seeded per board) */
export const simulPieces = (n: number): Piece[] => {
  let s = n * 7919; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647);
  const out: Piece[] = [], used = new Set<string>(), kinds: Piece['k'][] = ['P', 'P', 'P', 'N', 'B', 'R', 'Q'];
  const put = (k: Piece['k'], w: boolean, sq: string) => { if (!used.has(sq)) { used.add(sq); out.push({k, w, sq}); } };
  put('K', true, 'g1'); put('K', false, 'g8');
  for (let i = 0; i < 9; i++) for (const w of [true, false]) { const f = Math.floor(r() * 8), rk = w ? 2 + Math.floor(r() * 3) : 5 + Math.floor(r() * 3); put(kinds[Math.floor(r() * kinds.length)], w, String.fromCharCode(97 + f) + rk); }
  return out;
};
