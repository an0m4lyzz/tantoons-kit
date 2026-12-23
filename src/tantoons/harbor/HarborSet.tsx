// Harbor set for the fast engine: village shore, pier, drifting dock, rowboat, gulls. Positions come from layout.ts (shared with Blender).
// Static parts are merged per colour (few draw calls); the engine's own ink pass and lens blur draw the outlines and depth blur.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {LAYOUT as L, DECK, type ColorName} from './layout';
import {makeWater} from './water';
import {NOINK} from '../../engine/look/ink';
import {lookToon} from '../../engine/look/look';

export type Pose = {p: [number, number, number]; r: [number, number, number]};
export type HarborState = {raft: Pose; boat: Pose | null; f: number};
type Xf = {p?: [number, number, number]; r?: [number, number, number]; s?: [number, number, number]};
const rnd = (seed: number) => { let s = seed; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };

/** the toon ramp lifts warm colours, so a few are painted a little cooler here to land on the same picture as Blender's '#rrggbb' */
const FAST: Partial<Record<ColorName, string>> = {plank: '#9c5c43', beam: '#7d4a37', trunk: '#5c3a2c', navy: '#33486e', teal: '#357f7a', rope: '#dcae78', orange: '#dc7138', pink: '#dc6f78', red: '#c84034', grass: '#74873f', leaf: '#5f8a42', leaf2: '#466f45', roof: '#bb4b34', sand: '#dcb48a'};
/** painted wood grain (streaks along the plank), added on top of the engine's own toon shader */
const grain = (m: THREE.Material, axis: 'x' | 'y') => { const prev = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { prev.call(m, sh, r);
  sh.vertexShader = 'varying vec3 vGr;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vGr = position;');
  sh.fragmentShader = `varying vec3 vGr; float gH(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);} float gN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(gH(i),gH(i+vec2(1,0)),f.x),mix(gH(i+vec2(0,1)),gH(i+vec2(1,1)),f.x),f.y);}\n` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { vec2 q = ${axis === 'x' ? 'vec2(vGr.x*1.3, vGr.z*17.+vGr.y*9.)' : 'vec2(vGr.y*1.6, (vGr.x+vGr.z)*19.)'}; float w = clamp(1.3 - length(fwidth(q))*.9, 0., 1.); float n = gN(q+floor(vGr.z/.29)*3.7)*.65 + gN(q*vec2(2.,2.3))*.35; diffuseColor.rgb *= 1. + (n-.5)*.55*w; }`); }; m.customProgramCacheKey = () => 'grain' + axis; return m; };
let MATS: Record<string, THREE.Material> | null = null;
const mats = () => { if (MATS) return MATS; MATS = {};
  for (const [k, c] of Object.entries(L.colors)) MATS[k] = k === 'glow' || k === 'win' ? new THREE.MeshBasicMaterial({color: c, vertexColors: true}) : lookToon({color: FAST[k as ColorName] ?? c, vertexColors: true, side: THREE.DoubleSide});
  grain(MATS.plank, 'x'); grain(MATS.beam, 'y');
  return MATS; };

/** collects shapes per colour, then merges each colour into one mesh; `shade` varies single planks / leaves a little */
class Kit {
  b: Record<string, THREE.BufferGeometry[]> = {}; soft: Record<string, THREE.BufferGeometry[]> = {}; r = rnd(99);
  add(g: THREE.BufferGeometry, m: ColorName, x: Xf = {}, o: {vary?: number; noink?: boolean; parent?: THREE.Matrix4} = {}) {
    let q = g.index ? g.toNonIndexed() : g.clone(); for (const k of Object.keys(q.attributes)) if (k !== 'position' && k !== 'normal') q.deleteAttribute(k);
    const M = new THREE.Matrix4().compose(new THREE.Vector3(...(x.p ?? [0, 0, 0])), new THREE.Quaternion().setFromEuler(new THREE.Euler(...(x.r ?? [0, 0, 0]))), new THREE.Vector3(...(x.s ?? [1, 1, 1])));
    if (o.parent) M.premultiply(o.parent); q.applyMatrix4(M);
    const n = q.attributes.position.count, k = 1 + (this.r() - 0.5) * 2 * (o.vary ?? 0), c = new Float32Array(n * 3).fill(k); q.setAttribute('color', new THREE.BufferAttribute(c, 3));
    ((o.noink ? this.soft : this.b)[m] ??= []).push(q);
  }
  box(w: number, h: number, d: number, m: ColorName, x: Xf, o = {}) { this.add(new THREE.BoxGeometry(w, h, d), m, x, o); }
  cyl(r0: number, r1: number, h: number, m: ColorName, x: Xf, o = {}, seg = 16) { this.add(new THREE.CylinderGeometry(r1, r0, h, seg), m, x, o); }
  sph(r: number, m: ColorName, x: Xf, o = {}, d = 2) { this.add(new THREE.IcosahedronGeometry(r, d + 1), m, x, o); }
  tor(R: number, r: number, m: ColorName, x: Xf, o = {}) { this.add(new THREE.TorusGeometry(R, r, 8, 28), m, x, o); }
  build(shadow = true) { const g = new THREE.Group();
    for (const [set, soft] of [[this.b, false], [this.soft, true]] as const) for (const [m, list] of Object.entries(set)) {
      const me = new THREE.Mesh(mergeGeometries(list)!, mats()[m]); me.castShadow = me.receiveShadow = shadow && m !== 'glow' && m !== 'win'; if (soft) me.layers.set(NOINK); g.add(me); }
    return g; }
}
const PI = Math.PI;
const post = (k: Kit, x: number, z: number, y0: number, y1: number, r = 0.13) => { k.cyl(r * 1.08, r, y1 - y0, 'beam', {p: [x, (y0 + y1) / 2, z]}); k.cyl(r * 1.14, r * 1.14, 0.09, 'cap', {p: [x, y1, z]}); k.tor(r * 1.09, 0.028, 'rope', {p: [x, y1 - 0.26, z], r: [PI / 2, 0, 0]}); };
const lantern = (k: Kit, x: number, y: number, z: number) => { k.cyl(0.11, 0.11, 0.05, 'iron', {p: [x, y + 0.02, z]}); k.cyl(0.075, 0.075, 0.2, 'glow', {p: [x, y + 0.14, z]}, {noink: true}); k.cyl(0.13, 0.03, 0.1, 'iron', {p: [x, y + 0.29, z]});
  for (let a = 0; a < 4; a++) k.cyl(0.011, 0.011, 0.22, 'iron', {p: [x + 0.09 * Math.cos(a * PI / 2 + 0.78), y + 0.14, z + 0.09 * Math.sin(a * PI / 2 + 0.78)]}, {}, 6); };
/** planks run across x; the ink stays on the slab outline and the big gaps only at a distance (thin gap lines are painted, so they never shimmer) */
const planks = (k: Kit, w: number, z0: number, z1: number, fine: boolean) => { k.box(w - 0.06, 0.05, z1 - z0, 'trunk', {p: [0, DECK - 0.075, (z0 + z1) / 2]});
  for (let z = z0 + 0.14; z < z1; z += 0.29) k.box(w + (k.r() - 0.5) * 0.16, 0.09, 0.262, 'plank', {p: [(k.r() - 0.5) * 0.05, DECK - 0.045, z]}, {vary: 0.16, noink: !fine}); };

const glowTex = () => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d')!, q = g.createRadialGradient(64, 64, 2, 64, 64, 64);
  q.addColorStop(0, 'rgba(255,190,96,.62)'); q.addColorStop(0.3, 'rgba(255,150,70,.2)'); q.addColorStop(1, 'rgba(255,130,60,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); };
const signTex = (lines: string[]) => { const c = document.createElement('canvas'); c.width = 640; c.height = 312; const g = c.getContext('2d')!; g.fillStyle = L.colors.cream; g.fillRect(0, 0, 640, 312); g.fillStyle = '#3a3540'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = '400 74px "Archivo Black", Impact, sans-serif'; lines.forEach((t, i) => g.fillText(t, 320, 156 + (i - (lines.length - 1) / 2) * 92, 590)); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

function buildStatic(sign: string[]) {
  const k = new Kit();
  // shore
  const sh = new THREE.Shape(); ([[-9.2, -0.6], [-10.6, 0.38], [-13, 0.62], [-13, -0.6]] as const).forEach(([x, y], i) => (i ? sh.lineTo(x, y) : sh.moveTo(x, y)));
  const sg = new THREE.ExtrudeGeometry(sh, {depth: 160, bevelEnabled: false}); sg.rotateY(-PI / 2); k.add(sg, 'sand', {p: [80, 0, 0]}, {noink: true});
  k.box(200, 0.1, 60, 'grass', {p: [0, 0.6, -43]}, {noink: true});
  // pier
  planks(k, 2.6, -12, -1.72, false); for (const x of [-1.05, 1.05]) k.box(0.2, 0.24, 10.3, 'beam', {p: [x, DECK - 0.22, -6.9]});
  L.pierPosts.forEach(([x, z]) => post(k, x, z, -1.5, 1.35)); L.pierLamps.forEach(([x, z]) => lantern(k, x, 1.4, z));
  for (const [x, l, a] of [[-0.7, 0.7, -0.25], [0.1, 0.45, 0.2], [0.75, 0.8, -0.12]]) k.box(0.24, 0.08, l, 'plank', {p: [x, DECK - 0.09, -1.75 + l / 2 - 0.1], r: [0.35, a, 0]});
  L.strings.forEach(([x, a, b]) => { for (let i = 1; i < 8; i++) { const t = i / 8; k.sph(0.05, 'win', {p: [x, 1.32 - 0.9 * t * (1 - t), a + (b - a) * t]}, {noink: true}, 1); } });
  k.box(0.1, 1.7, 0.1, 'beam', {p: [-1.45, 1.6, -2.1], r: [0, 0.12, 0]}); k.box(1.6, 0.78, 0.08, 'cream', {p: [-1.6, 2.35, -2.06], r: [0, 0.12, 0]});
  // trees, bushes, rocks, reeds, flowers, lilies
  L.trees.forEach((t) => { k.cyl(0.2 * t.s, 0.12 * t.s, t.h, 'trunk', {p: [t.x, 0.6 + t.h / 2, t.z]}); t.puffs.forEach((q, i) => k.sph(q.r, i % 2 ? 'leaf2' : 'leaf', {p: [t.x + Math.cos(q.a) * 0.62 * t.s, 0.6 + t.h + q.y, t.z + Math.sin(q.a) * 0.55 * t.s], s: [1, 0.85, 1]}, {vary: 0.1}));
    k.sph(0.85 * t.s, 'leaf', {p: [t.x, 0.6 + t.h + 1.15 * t.s, t.z], s: [1, 0.9, 1]}, {vary: 0.1}); });
  L.bushes.forEach((q, i) => k.sph(q.r, i % 3 ? 'leaf2' : 'leaf', {p: [q.x, 0.85, q.z], s: [1.15, 0.8, 1]}, {vary: 0.12}));
  L.rocks.forEach((q) => k.add(new THREE.IcosahedronGeometry(q.r, 0), 'rock', {p: [q.x, 0.08, q.z], r: [q.a, q.a * 2, 0]}, {vary: 0.12}));
  L.reeds.forEach((q, i) => { k.cyl(0.032, 0.004, q.h, i % 2 ? 'leaf2' : 'leaf', {p: [q.x, q.h / 2 - 0.02, q.z], r: [0, 0, Math.sin(q.p) * 0.08]}, {noink: true}, 5); if (i % 5 === 0) k.cyl(0.055, 0.055, 0.24, 'trunk', {p: [q.x - Math.sin(q.p) * 0.08 * q.h, q.h, q.z]}, {noink: true}, 8); });
  L.flowers.forEach((q, i) => k.sph(0.075, (['yel', 'pink', 'white'] as const)[i % 3], {p: [q.x, 0.76, q.z]}, {noink: true}, 0));
  L.lilies.forEach((q, i) => { k.cyl(0.24, 0.24, 0.03, 'lily', {p: [q.x, 0.045, q.z]}, {noink: true}); if (i % 3 === 0) for (let j = 0; j < 6; j++) k.sph(0.055, 'pink', {p: [q.x + 0.06 * Math.cos(j * 1.05), 0.11, q.z + 0.06 * Math.sin(j * 1.05)], s: [1, 1.5, 1]}, {noink: true}, 0); });
  // houses
  for (const [x, z, w, d, h, wall, roof, ry] of L.houses) {
    const P = new THREE.Matrix4().makeRotationY(ry).setPosition(x, 0.6, z), o = {parent: P}, W = wall as ColorName, Q = roof as ColorName, rh = w * 0.48, a = Math.atan2(rh, w / 2 + 0.35), len = Math.hypot(rh, w / 2 + 0.35), F = d / 2;
    k.box(w, h, d, W, {p: [0, h / 2, 0]}, o); for (let i = 1; i < h / 0.3 - 0.5; i++) k.box(w + 0.05, 0.03, d + 0.05, 'trunk', {p: [0, i * 0.3, 0], s: [1, 0.5, 1]}, {...o, noink: true});
    const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(0, rh * 0.93); s.closePath(); k.add(new THREE.ExtrudeGeometry(s, {depth: d, bevelEnabled: false}), W, {p: [0, h, -d / 2]}, o);
    for (const e of [-1, 1]) for (let i = 0; i < 7; i++) { const t = (i + 0.5) / 7; k.box(len / 7 + 0.07, 0.09, d + 0.6, Q, {p: [e * (w / 2 + 0.35) * (1 - t), h + rh * t + 0.03, 0], r: [0, 0, -e * (a + 0.1)]}, {...o, vary: 0.05}); }
    k.box(0.95, 1.75, 0.1, 'white', {p: [0, 0.87, F + 0.02]}, o); k.box(0.75, 1.6, 0.1, 'navy', {p: [0, 0.8, F + 0.06]}, o); k.box(1.2, 0.12, 0.5, 'plank', {p: [0, 0.06, F + 0.3]}, o);
    for (const e of [-1, 1]) { const X = e * w * 0.32, Y = h * 0.56; k.box(0.92, 1, 0.1, 'white', {p: [X, Y, F + 0.02]}, o); k.box(0.72, 0.8, 0.1, 'win', {p: [X, Y, F + 0.05]}, {...o, noink: true}); k.box(0.72, 0.05, 0.12, 'white', {p: [X, Y, F + 0.06]}, {...o, noink: true}); k.box(0.05, 0.8, 0.12, 'white', {p: [X, Y, F + 0.06]}, {...o, noink: true});
      k.box(0.98, 0.18, 0.28, 'beam', {p: [X, Y - 0.6, F + 0.16]}, o); for (let j = 0; j < 5; j++) k.sph(0.09, (['red', 'yel', 'pink'] as const)[j % 3], {p: [X - 0.36 + j * 0.18, Y - 0.46, F + 0.2]}, {...o, noink: true}, 0); for (const q of [-1, 1]) k.box(0.2, 0.95, 0.06, Q, {p: [X + q * 0.6, Y, F + 0.04]}, o); }
    k.box(0.5, 1.3, 0.5, 'rock', {p: [w * 0.24, h + rh * 0.95, -0.3]}, o);
  }
  const [lx, lz] = L.lighthouse; for (let i = 0; i < 7; i++) k.cyl(1.6 - i * 0.12, 1.6 - (i + 1) * 0.12, 1.7, i % 2 ? 'white' : 'red', {p: [lx, 0.6 + 0.85 + i * 1.7, lz]}, {}, 28); k.cyl(1.15, 1.15, 0.2, 'navy', {p: [lx, 12.6, lz]}); k.cyl(0.6, 0.6, 1.1, 'glow', {p: [lx, 13.2, lz]}, {noink: true}); k.cyl(1, 0.05, 1, 'red', {p: [lx, 14.2, lz]});
  L.hills.forEach((q, i) => k.sph(q.r, i % 2 ? 'leaf' : 'leaf2', {p: [q.x, -3, q.z], s: [1, q.k, 1]}, {noink: true}, 3));
  L.mounts.forEach((q) => { k.cyl(46, 0, q.h, 'mount', {p: [q.x, q.h / 2 - 3, q.z]}, {noink: true}, 8); k.cyl(46 * 0.29, 0, q.h * 0.29, 'snow', {p: [q.x, q.h * 0.858 - 2.6, q.z]}, {noink: true}, 8); });
  L.clouds.forEach((c) => c.puffs.forEach((q) => k.sph(q.r, 'cloud', {p: [c.x + q.x, c.y + q.y, c.z], s: [1.3, 0.62, 0.7]}, {noink: true}, 2)));
  const g = k.build(); const b = new THREE.Mesh(new THREE.PlaneGeometry(1.52, 0.72), new THREE.MeshBasicMaterial({map: signTex(sign), color: '#f0d2bb'})); b.position.set(-1.595, 2.35, -2.012); b.rotation.y = 0.12; b.layers.set(NOINK); g.add(b);
  return g;
}
const RP = L.raft;
function buildRaft() { const k = new Kit(), [kx, kz] = RP.knot; planks(k, 2.7, -1.45, 1.45, true); for (const x of [-1.05, 1.05]) k.box(0.2, 0.24, 2.9, 'beam', {p: [x, DECK - 0.22, 0]});
  for (const z of [-1, 0, 1]) [-0.88, 0, 0.88].forEach((x, i) => { k.cyl(0.29, 0.29, 0.76, i === 1 ? 'navy' : 'orange', {p: [x, 0.12, z], r: [0, 0, PI / 2]}, {}, 24); for (const q of [-0.22, 0.22]) k.cyl(0.303, 0.303, 0.07, 'cap', {p: [x + q, 0.12, z], r: [0, 0, PI / 2]}, {noink: true}, 24); });
  RP.posts.forEach(([x, z]) => post(k, x, z, -0.3, 1.25)); lantern(k, RP.lamp[0], 1.3, RP.lamp[1]); post(k, kx, kz, -0.3, 1.38, 0.15);
  for (let i = 0; i < 8; i++) k.tor(0.2 + 0.02 * (i % 2), 0.046, 'rope', {p: [kx, 0.84 + i * 0.063, kz], r: [PI / 2 + Math.sin(i * 5) * 0.15, Math.cos(i * 3) * 0.12, 0]});
  k.add(new THREE.TorusKnotGeometry(0.13, 0.05, 90, 8, 2, 3), 'rope', {p: [kx - 0.02, 1.12, kz + 0.26]});
  k.box(0.62, 0.45, 0.5, 'beam', {p: [-0.85, DECK + 0.23, -0.75]}); k.box(0.68, 0.07, 0.56, 'red', {p: [-0.85, DECK + 0.47, -0.75]}); k.cyl(0.13, 0.16, 0.32, 'navy', {p: [-0.23, DECK + 0.16, -0.65]}); k.tor(0.155, 0.02, 'white', {p: [-0.23, DECK + 0.31, -0.65], r: [PI / 2, 0, 0]}, {noink: true});
  for (let i = 0; i < 8; i++) k.add(new THREE.TorusGeometry(0.24, 0.078, 10, 8, PI / 4), i % 2 ? 'red' : 'white', {p: [-1.3, 1, 1.43], r: [0, 0, i * PI / 4]});
  return k.build(); }
/** rowboat, bow ring at local (0, 0.66, -1.46); seat top at y 0.335 */
function buildBoat() { const k = new Kit(), n = 30, J = 6;
  const P = (t: number, u: number, s: number): [number, number, number] => [s * 0.64 * Math.sin(PI * Math.min(1, Math.max(0, t))) ** 0.62 * (0.55 + 0.45 * u ** 0.6), -0.18 + u * 0.68 + 0.26 * Math.abs((t - 0.5) * 2) ** 2.4 * u, (t - 0.5) * 3 * (0.86 + 0.14 * u)];
  for (const [a, b, m] of [[0, 0.45, 'navy'], [0.45, 0.74, 'white'], [0.74, 1, 'red']] as const) { const v: number[] = []; for (const s of [-1, 1]) for (let i = 0; i < n; i++) for (let j = 0; j < J; j++) { const q = (x: number, y: number) => P((i + x) / n, a + (b - a) * (j + y) / J, s), A = q(0, 0), B = q(1, 0), C = q(1, 1), D = q(0, 1); v.push(...A, ...B, ...C, ...A, ...C, ...D); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); k.add(g, m); }
  const fl = new THREE.Shape(); for (let i = 0; i <= 40; i++) { const x = 0.64 * Math.sin(PI * i / 40) ** 0.62 * 0.8, z = (i / 40 - 0.5) * 2.7; i ? fl.lineTo(x, z) : fl.moveTo(x, z); } for (let i = 40; i >= 0; i--) fl.lineTo(-0.64 * Math.sin(PI * i / 40) ** 0.62 * 0.8, (i / 40 - 0.5) * 2.7);
  k.add(new THREE.ShapeGeometry(fl), 'plank', {p: [0, 0.13, 0], r: [-PI / 2, 0, 0]}); for (const z of [-0.8, 0.05, 0.85]) k.box(Math.abs(z) < 0.3 ? 0.98 : 0.74, 0.07, 0.26, 'plank', {p: [0, 0.3, z]}); k.tor(0.07, 0.02, 'iron', {p: [0, 0.66, -1.46]});
  for (const s of [-1, 1]) k.box(0.05, 0.1, 0.12, 'iron', {p: [s * 0.6, 0.55, 0.32]}); return k.build(); }
function buildGull(fly: boolean) { const g = new THREE.Group(), k = new Kit(); k.sph(0.14, 'white', {p: [0, 0.07, 0], s: [1, 0.95, 1.75]}); k.sph(0.105, 'white', {p: [0, 0.25, 0.18]}); k.cyl(0.038, 0.004, 0.15, 'orange', {p: [0, 0.23, 0.33], r: [PI / 2, 0, 0]}); for (const s of [-1, 1]) k.sph(0.02, 'iron', {p: [s * 0.055, 0.28, 0.262]}, {noink: true}, 0);
  if (!fly) { for (const s of [-1, 1]) k.sph(0.1, 'mount', {p: [s * 0.09, 0.09, -0.06], s: [0.45, 0.8, 2]}); } g.add(k.build()); const w: THREE.Object3D[] = [];
  if (fly) for (const s of [-1, 1]) { const q = new Kit(); q.box(0.62, 0.03, 0.2, 'white', {p: [s * 0.3, 0, 0]}); q.box(0.16, 0.035, 0.18, 'iron', {p: [s * 0.67, 0, 0]}); const o = q.build(); o.position.set(s * 0.08, 0.1, 0); g.add(o); w.push(o); }
  return {g, w}; }

export function useHarbor(sign: string[] = ['DOCK RENTAL', 'NO REFUNDS']) {
  return useMemo(() => {
    const root = new THREE.Group(), raft = buildRaft(), boat = buildBoat(), water = makeWater(), sit = buildGull(false), fly = [0, 1, 2, 3].map(() => buildGull(true)), gt = glowTex(), halos: [THREE.Sprite, THREE.Object3D][] = [];
    root.add(buildStatic(sign), raft, boat, water.mesh, ...fly.map((q) => q.g)); sit.g.position.set(-1.3, 1.33, -1.25); raft.add(sit.g);
    const halo = (p: THREE.Object3D, x: number, y: number, z: number, s: number) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({map: gt, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false})); m.position.set(x, y, z); m.scale.setScalar(s); m.layers.set(NOINK); p.add(m); halos.push([m, p]); };
    L.pierLamps.forEach(([x, z]) => halo(root, x, 1.55, z, 1.1)); halo(raft, RP.lamp[0], 1.45, RP.lamp[1], 1.1);
    const lamps = [[1.38, 1.5, -2.1], [-1.38, 1.5, -5.2]].map(([x, y, z]) => { const l = new THREE.PointLight('#ffb050', 2.2, 5, 1.6); l.position.set(x, y, z + 0.2); root.add(l); return l; }); const rl = new THREE.PointLight('#ffb050', 1.8, 4, 1.6); rl.position.set(1.3, 1.5, -1.05); raft.add(rl); void lamps;
    const buoys = L.buoys.map((b) => { const k = new Kit(); k.sph(0.28, b.c as ColorName, {p: [0, 0.06, 0]}); k.cyl(0.288, 0.288, 0.09, 'white', {p: [0, 0.08, 0]}, {noink: true}, 26); k.cyl(0.03, 0.03, 0.4, 'iron', {p: [0, 0.45, 0]}); k.sph(0.05, 'glow', {p: [0, 0.68, 0]}, {noink: true}, 0); const g = k.build(); g.position.set(b.x, 0, b.z); root.add(g); return {g, p: b.p}; });
    const set = (s: HarborState) => { const f = s.f; raft.position.set(...s.raft.p); raft.rotation.set(...s.raft.r); boat.visible = !!s.boat; if (s.boat) { boat.position.set(...s.boat.p); boat.rotation.set(...s.boat.r); }
      buoys.forEach((b) => { b.g.position.y = 0.07 * Math.sin(f * 0.09 + b.p); b.g.rotation.set(0.1 * Math.sin(f * 0.08 + b.p), 0, 0.18 * Math.sin(f * 0.07 + b.p)); });
      sit.g.rotation.y = 0.3 * Math.sin(f * 0.1);
      fly.forEach(({g, w}, i) => { const t = f * 0.011 + i * 1.4, r = 6 + i * 1.7; g.position.set(Math.cos(t) * r, 5 + i * 0.8 + 0.3 * Math.sin(t * 3), -11 + Math.sin(t) * 4); g.rotation.y = -t; w.forEach((q, j) => (q.rotation.z = (j ? 1 : -1) * (0.12 + 0.5 * Math.sin(f * 0.33 + i)))); });
      water.set(f, s.raft.p, s.boat?.p ?? null); };
    return {root, set, raft, boat, water};
  }, []);
}
export type Harbor = ReturnType<typeof useHarbor>;
export const HarborSet: React.FC<{h: Harbor; s: HarborState}> = ({h, s}) => { h.set(s); return <primitive object={h.root} />; };

/** the painted characters are flat cards: this invisible body-and-hat shape gives each one a real sun shadow on the dock */
const ghost = new THREE.MeshBasicMaterial({colorWrite: false, depthWrite: false}), gBody = new THREE.CapsuleGeometry(0.17, 0.5, 4, 12), gHead = new THREE.SphereGeometry(0.25, 14, 10), gHat = new THREE.CylinderGeometry(0.36, 0.36, 0.05, 18), gLeg = new THREE.CylinderGeometry(0.03, 0.03, 0.36, 6);
export const PersonShadow: React.FC<{p: [number, number, number]; s?: number; hat?: boolean; sit?: boolean}> = ({p, s = 1, hat, sit}) => { const y = sit ? -0.1 : 0; const M = (g: THREE.BufferGeometry, q: [number, number, number]) => <mesh geometry={g} material={ghost} position={q} castShadow layers={NOINK} />;
  return <group position={p} scale={s}>{!sit && M(gLeg, [-0.06, 0.18, 0])}{!sit && M(gLeg, [0.06, 0.18, 0])}{M(gBody, [0, 0.7 + y, 0])}{M(gHead, [0, 1.13 + y, 0])}{hat && M(gHat, [0, 1.33 + y, 0])}</group>; };
