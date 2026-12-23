// What the hybrid player, the captions and the Blender export need to know about this story.
import * as THREE from 'three';
import type {Cap} from '../../tantoons/captions/SafeCaption';
import type {Stage} from './stage';
import {gripOf, solveOars} from '../../tantoons/rigs/HeldProps';
import {LAYOUT, DECK} from '../../tantoons/harbor/layout';
export const STORY = '11_harbor_test', HOOK_FRAMES = 150;
export const CAPTIONS: Cap[] = [{from: 0.1, to: 0.75, text: 'Mr. Boater'}, {from: 0.75, to: 1.3, text: 'tied his boat'}, {from: 1.3, to: 2.4, text: 'down tight.', key: 'tight.'}, {from: 2.8, to: 3.4, text: 'Not the'}, {from: 3.4, to: 4.7, text: 'dock.', key: 'dock.'},
  {from: 5.7, to: 6.4, text: 'So he rowed.'}, {from: 6.6, to: 7.3, text: 'And rowed.'}, {from: 7.4, to: 8.3, text: 'And rowed.'}, {from: 8.9, to: 9.35, text: 'Still tied'}, {from: 9.35, to: 10, text: 'down tight.', key: 'tight.', color: 'cobalt'}];
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z), at = (v: THREE.Vector3, q: {p: number[]; r: number[]}) => v.applyEuler(new THREE.Euler(q.r[0], q.r[1], q.r[2])).add(V(q.p[0], q.p[1], q.p[2]));
export const locksAt = (st: Stage): [THREE.Vector3, THREE.Vector3] => { const b = st.harbor.boat!, z = 0.32 + 0.16 * Math.sin(st.harbor.f * 0.4) * st.rowing; return [at(V(-0.6, 0.58, z), b), at(V(0.6, 0.58, z), b)]; };
/** [mooring rope, loose end]; the loose end runs through both fists while he pulls */
export function ropesAt(f: number, st: Stage, cam: THREE.Vector3): THREE.Vector3[][] {
  const [kx, kz] = LAYOUT.raft.knot, R = st.harbor.raft, knot = at(V(kx - 0.02, 1.08, kz), R), ring = at(V(0, 0.66, -1.46), st.harbor.boat!), taut = st.rowing, mid = knot.clone().lerp(ring, 0.5); mid.y -= 0.2 - 0.17 * taut - 0.02 * Math.sin(f * 2.4) * taut;
  const fl = (x: number, z: number) => at(V(x, DECK + 0.03, z), R), G = [fl(0.72, 0.85), fl(0.5, 0.93), fl(0.25, 0.98), fl(0, 0.85)]; let P = G;
  if (st.rope > 0) { const c = st.people[0], a = gripOf(c, 'R', f, cam), b = gripOf(c, 'L', f, cam), H = [a, b, fl(-0.02, 0.62), fl(-0.35, 0.72)]; P = H.map((h, i) => G[i].clone().lerp(h, st.rope)); }
  return [[knot, mid, ring], [knot, ...P]]; }
/** where each prop is held, for tools/check_grips.ts: measured on the prop itself (rope curve points, oar handles), not on the hand */
export function gripsAt(f: number, st: Stage, cam: THREE.Vector3): {person: number; hand: 'L' | 'R'; at: THREE.Vector3}[] {
  if (st.rope > 0.999) { const r = ropesAt(f, st, cam)[1]; return [{person: 0, hand: 'R', at: r[1]}, {person: 0, hand: 'L', at: r[2]}]; }
  if (f >= 168) return solveOars(st.people[0], f, cam, locksAt(st)).map((o, i) => ({person: 0, hand: i ? 'R' : 'L', at: o.tip.clone().addScaledVector(o.dir, -2.05)}));
  return []; }
