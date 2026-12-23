// Harbor layout: ONE list of positions used by the fast engine (HarborSet.tsx) and by Blender (via hybrid/plan_export.ts).
// Because both read the same numbers, the picture lines up when an episode cuts from the Blender hook to the fast engine.
// World: metres, y up, camera looks toward -z. Shore at z < -9, pier z -12..-1.7, open water toward +z.
export type P2 = [number, number];
const rnd = (seed: number) => { let s = seed; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };
const r = rnd(4711), U = (a: number, b: number) => a + (b - a) * r(), side = (i: number) => (i % 2 ? 1 : -1);
const list = <T,>(n: number, f: (i: number) => T) => Array.from({length: n}, (_, i) => f(i));
export const DECK = 0.62;
export const LAYOUT = {
  deck: DECK,
  pierPosts: [2.1, 5.2, 8.2, 11].flatMap((z) => [[-1.38, -z], [1.38, -z]] as P2[]),
  pierLamps: [[-1.38, -5.2], [1.38, -2.1], [1.38, -8.2]] as P2[],
  strings: [-1.38, 1.38].flatMap((x) => [[2.1, 5.2], [5.2, 8.2], [8.2, 11]].map(([a, b]) => [x, -a, -b] as [number, number, number])),
  // x, z, width, depth, height, wall, roof, yaw
  houses: [[-5.2, -16.6, 4.2, 3.4, 2.8, 'cream', 'roof', 0.12], [4.6, -16.2, 4.4, 3.4, 2.9, 'teal', 'roof', -0.15], [12.6, -18.5, 4.6, 3.6, 2.9, 'pink', 'navy', -0.3],
    [-12.8, -19.5, 4.6, 3.6, 2.9, 'yel', 'roof', 0.3], [20.5, -24, 5, 4, 3, 'cream', 'teal', -0.3]] as [number, number, number, number, number, string, string, number][],
  trees: ([[-2.6, -19.5, 1.2], [1, -21, 1.3], [8.6, -18.5, 1.1], [-7.8, -18, 1.2], [-10, -24, 1.5], [4, -27, 1.5], [12, -26, 1.6], [-3.5, -27, 1.5], [16, -21, 1.3], [-15, -21, 1.4], [-20, -26, 1.6], [21, -27, 1.6],
    [-6.2, -30, 1.7], [8.3, -31, 1.7]] as [number, number, number][]).map(([x, z, s]) => ({x, z, s, h: U(1.6, 2.4) * s, puffs: list(6, (i) => ({a: i * 1.05, r: U(0.62, 0.85) * s, y: U(0.1, 0.8) * s}))})),
  lighthouse: [8.6, -33] as P2,
  hills: list(13, (i) => ({x: -96 + i * 16, z: -U(66, 92), r: U(13, 20), k: U(0.62, 0.95)})),
  mounts: list(9, (i) => ({x: -168 + i * 42, z: -U(170, 205), h: U(48, 80)})),
  bushes: list(34, (i) => ({x: side(i) * U(1.9, 19), z: -U(13, 15), r: U(0.42, 0.8)})),
  rocks: list(46, (i) => ({x: side(i) * U(1.8, 24), z: -U(9.1, 10.6), r: U(0.18, 0.55), a: U(0, 6)})),
  reeds: list(150, (i) => ({x: side(i) * U(1.9, 20), z: -U(8.7, 10.2), h: U(0.7, 1.6), p: U(0, 6)})),
  flowers: list(110, () => ({x: U(-14, 14), z: -U(12.4, 14.6)})).filter((q) => Math.abs(q.x) > 1.7),
  lilies: list(34, (i) => ({x: side(i) * U(2.1, 8), z: -U(4.6, 8.6)})),
  buoys: ([[-2.7, 2.4, 'red'], [3.7, -4.2, 'yel'], [-3.4, -5.6, 'orange'], [-4.6, 5.5, 'yel']] as [number, number, string][]).map(([x, z, c]) => ({x, z, c, p: U(0, 6)})),
  clouds: list(11, (i) => ({x: -120 + i * 26, z: -U(150, 190), y: U(44, 86), puffs: list(6, (k) => ({x: (k - 2.5) * 6, y: U(-1, 2.5), r: U(4, 8)}))})),
  raft: {posts: [[-1.3, 1.25], [-1.3, -1.25], [1.3, -1.25]] as P2[], lamp: [1.3, -1.25] as P2, knot: [1.02, 0.42] as P2},
  /** painted colours (sRGB hex), same names in Blender */
  colors: {plank: '#b87a45', beam: '#8a5733', cap: '#f3e3c0', rope: '#e8c07c', red: '#d6402f', cream: '#f8ead0', navy: '#27457d', teal: '#2f938f', yel: '#f2b63a', orange: '#f07f2b', white: '#fff8ea', rock: '#8f8796',
    sand: '#e9c890', grass: '#6f9f3c', leaf: '#5f9d3f', leaf2: '#3d8048', pink: '#ee7f8c', roof: '#c4502f', trunk: '#6b4329', iron: '#3a3540', glow: '#ffbf57', win: '#ffc766', mount: '#8378ad', snow: '#fff1ee', cloud: '#ffd9c9', lily: '#58a14e'},
};
export type ColorName = keyof typeof LAYOUT.colors;
