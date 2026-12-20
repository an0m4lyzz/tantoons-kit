// Tantoons ep.8 "Nah, I'd Win": hero props. Every multi-part prop is ONE hierarchy with ONE anchor (Tantoons Bible §3-4).
//  ChessTable : floor anchor; top at TABLE.TOP; inlaid ivory/ebony board; pieces are children of the table frame (grounded on the squares)
//  ChessPiece : base-centre anchor on the square (y = 0 is the felt base), lathe-turned Staunton shapes; the knight is an extruded profile
//  Pendant    : ceiling anchor; brass shade + glowing bulb + soft coloured light cone (additive)
//  Scoreboard / Banner / PrizeEasel: wall or floor anchors, canvas faces
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../../engine/look/look';
import {drawMatcap, drawWood} from '../../engine/look/draw';
import {TABLE, SQ, sqLocal, isDark, type Piece, type V3} from './places';
export type {V3};
const toon = lookToon;
export const FONT = '"Archivo Black", Impact, sans-serif';
export const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const sm = (x: number) => { const t = cl(x); return t * t * (3 - 2 * t); };
/** Elastic Impact cubic-bezier(0.34, 1.56, 0.64, 1) - overshoot then settle */
export const elastic = (x: number) => { const t = cl(x); return 1 + 2.56 * Math.pow(t - 1, 3) + 1.56 * Math.pow(t - 1, 2); };
/** Cinema Silk cubic-bezier(0.22, 1, 0.36, 1) ~ strong ease-out */
export const silk = (x: number) => 1 - Math.pow(1 - cl(x), 4);
const mkc = (w: number, h: number): [HTMLCanvasElement, CanvasRenderingContext2D] => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')!]; };
export const tex = (c: HTMLCanvasElement, rep = false) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
export const box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(1, 1, 1, 28), sph = new THREE.SphereGeometry(1, 20, 14), plane = new THREE.PlaneGeometry(1, 1), circ = new THREE.CircleGeometry(1, 40);
export const cone = new THREE.ConeGeometry(1, 1, 32, 1, true);
export const M: React.FC<{g?: THREE.BufferGeometry; m: THREE.Material; p?: V3; s?: V3 | number; r?: V3; sh?: boolean; ro?: number}> = ({g = box, m, p = [0, 0, 0], s = 1, r, sh = true, ro}) =>
  <mesh geometry={g} material={m} position={p} scale={typeof s === 'number' ? [s, s, s] : s} rotation={r} castShadow={sh} receiveShadow renderOrder={ro} />;

// ---------- canvas faces ----------
function drawBoard() {   // 8x8 inlaid ivory / ebony with a mahogany border and brass corner stars; a1 (texture bottom-left) is dark
  const N = 1024, [c, g] = mkc(N, N), B = 64, s = (N - 2 * B) / 8;
  g.fillStyle = '#4a1e10'; g.fillRect(0, 0, N, N); g.strokeStyle = '#c9a050'; g.lineWidth = 6; g.strokeRect(B - 10, B - 10, N - 2 * B + 20, N - 2 * B + 20);
  for (let f = 0; f < 8; f++) for (let r = 1; r <= 8; r++) { g.fillStyle = isDark(f, r) ? '#2a160c' : '#efe2c4'; g.fillRect(B + f * s, N - B - r * s, s, s);
    g.fillStyle = isDark(f, r) ? 'rgba(255,200,140,.05)' : 'rgba(120,80,40,.06)'; for (let k = 0; k < 6; k++) g.fillRect(B + f * s, N - B - r * s + k * s / 6, s, 2); }
  return tex(c);
}
function drawScore() {
  const [c, g] = mkc(768, 640); const gr = g.createLinearGradient(0, 0, 0, 640); gr.addColorStop(0, '#15131a'); gr.addColorStop(1, '#221c24'); g.fillStyle = gr; g.fillRect(0, 0, 768, 640);
  g.strokeStyle = '#d8b25a'; g.lineWidth = 10; g.strokeRect(16, 16, 736, 608); g.lineWidth = 3; g.strokeRect(34, 34, 700, 572);
  for (const x of [58, 710]) { g.beginPath(); g.moveTo(x, 120); g.lineTo(x + (x < 384 ? 30 : -30), 320); g.lineTo(x, 520); g.stroke(); }   // Deco chevrons
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = '#ffcf6a'; g.shadowBlur = 24; g.fillStyle = '#ffe1a0';
  g.font = `900 132px ${FONT}`; g.fillText('SOREN:', 384, 190); g.font = `900 196px ${FONT}`; g.fillText('99 - 0', 384, 380);
  g.shadowBlur = 0; g.font = `900 34px ${FONT}`; g.fillStyle = '#c9a050'; g.fillText('BLINDFOLD SIMUL · UNBEATEN', 384, 540);
  return tex(c);
}
function drawBanner() {
  const [c, g] = mkc(1024, 200); const gr = g.createLinearGradient(0, 0, 0, 200); gr.addColorStop(0, '#7a1b22'); gr.addColorStop(1, '#4e1016'); g.fillStyle = gr; g.fillRect(0, 0, 1024, 200);
  g.strokeStyle = '#e8c36a'; g.lineWidth = 8; g.strokeRect(12, 12, 1000, 176);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#ffe9b0'; g.font = `900 84px ${FONT}`; g.fillText('BEAT 1 BOARD = $1,000', 512, 104);
  return tex(c);
}
function drawDrape() {   // velvet drape folds (tileable horizontally)
  const [c, g] = mkc(256, 512);
  for (let x = 0; x < 256; x++) { const v = 0.5 + 0.5 * Math.cos((x / 256) * Math.PI * 2 * 3); g.fillStyle = `rgb(${Math.round(18 + 30 * v)},${Math.round(52 + 46 * v)},${Math.round(56 + 44 * v)})`; g.fillRect(x, 0, 1, 512); }
  const v = g.createLinearGradient(0, 0, 0, 512); v.addColorStop(0, 'rgba(0,0,0,.35)'); v.addColorStop(0.3, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.25)'); g.fillStyle = v; g.fillRect(0, 0, 256, 512);
  return tex(c, true);
}
function drawParquet() {   // herringbone parquet
  const [c, g] = mkc(512, 512); let s = 11; const r = () => ((s = (s * 16807) % 2147483647) / 2147483647);
  g.fillStyle = '#6a3a1c'; g.fillRect(0, 0, 512, 512); const L = 128, W = 32;
  for (let y = -L; y < 512 + L; y += W * 2) for (let x = -L; x < 512 + L; x += W * 2) for (const o of [0, 1]) {
    g.save(); g.translate(x + o * W, y + o * W); g.rotate(o ? -Math.PI / 4 : Math.PI / 4); const t = r();
    g.fillStyle = `rgb(${Math.round(120 + t * 40)},${Math.round(68 + t * 24)},${Math.round(34 + t * 14)})`; g.fillRect(0, 0, L * 0.7, W * 0.7);
    g.strokeStyle = 'rgba(40,20,8,.55)'; g.lineWidth = 2; g.strokeRect(0, 0, L * 0.7, W * 0.7); g.restore(); }
  return tex(c, true);
}
function drawPlaque(n: number) { const [c, g] = mkc(128, 128); g.fillStyle = '#c9a050'; g.beginPath(); g.arc(64, 64, 60, 0, 7); g.fill(); g.fillStyle = '#2a1a10'; g.beginPath(); g.arc(64, 64, 50, 0, 7); g.fill();
  g.fillStyle = '#ffe1a0'; g.font = `900 ${n > 9 ? 58 : 70}px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(n), 64, 68); return tex(c); }
function drawGlow(col: string) { const [c, g] = mkc(128, 128); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return tex(c); }
function drawConeTex() { const [c, g] = mkc(64, 256); const v = g.createLinearGradient(0, 0, 0, 256); v.addColorStop(0, 'rgba(255,255,255,.9)'); v.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = v; g.fillRect(0, 0, 64, 256); return tex(c); }
function drawCheck() {
  const [c, g] = mkc(900, 400); g.fillStyle = '#f6e7b8'; g.fillRect(0, 0, 900, 400); g.strokeStyle = '#b8892e'; g.lineWidth = 14; g.strokeRect(10, 10, 880, 380); g.lineWidth = 3; g.strokeRect(34, 34, 832, 332);
  g.fillStyle = '#5a3a10'; g.font = `900 40px ${FONT}`; g.fillText('PAY TO THE BEARER', 60, 96); g.font = `900 150px ${FONT}`; g.fillStyle = '#2e6a3a'; g.textAlign = 'center'; g.fillText('$1,000', 450, 250);
  g.font = `900 30px ${FONT}`; g.fillStyle = '#5a3a10'; g.textAlign = 'left'; g.fillText('BLINDFOLD SIMUL PRIZE', 60, 340); return tex(c);
}
function drawEnvelope() { const [c, g] = mkc(512, 320); g.fillStyle = '#f1e6cc'; g.fillRect(0, 0, 512, 320); g.strokeStyle = 'rgba(90,60,30,.5)'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 0); g.lineTo(256, 170); g.lineTo(512, 0); g.stroke();
  g.save(); g.translate(256, 230); g.rotate(-0.08); g.strokeStyle = '#b02a2a'; g.lineWidth = 8; g.strokeRect(-200, -44, 400, 88); g.fillStyle = '#b02a2a'; g.font = `900 46px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('TUITION DUE: $1,000', 0, 2); g.restore(); return tex(c); }

// ---------- materials ----------
/** person-shaped alpha card (head + shoulders + body) for the background challengers and the crowd; aspect = width / height */
function drawSil(aspect: number) { const h = 512, w = Math.round(h * aspect), c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d')!;
  g.fillStyle = '#fff'; const hr = Math.min(w * 0.2, h * 0.12), cy = hr * 1.15; g.beginPath(); g.arc(w / 2, cy, hr, 0, Math.PI * 2); g.fill();
  const top = cy + hr * 1.05, sw = w * 0.86, r = Math.min(w * 0.3, h * 0.12); g.beginPath(); g.moveTo((w - sw) / 2, h); g.lineTo((w - sw) / 2, top + r); g.quadraticCurveTo((w - sw) / 2, top, (w - sw) / 2 + r, top);
  g.lineTo((w + sw) / 2 - r, top); g.quadraticCurveTo((w + sw) / 2, top, (w + sw) / 2, top + r); g.lineTo((w + sw) / 2, h); g.closePath(); g.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
export function usePropMats() {
  return useMemo(() => {
    const wd = (cc: string, o: any = {}, rx = 1, ry = 1) => { const t = drawWood(cc, o); t.repeat.set(rx, ry); return toon({map: t}); };
    const add = (map: THREE.Texture, o = 1) => new THREE.MeshBasicMaterial({map, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending, fog: false});
    const parquet = drawParquet(); parquet.repeat.set(10, 10);
    const drape = drawDrape(); drape.repeat.set(8, 1);
    const plaques: Record<number, THREE.Material> = {}; for (let n = 1; n <= 10; n++) plaques[n] = new THREE.MeshBasicMaterial({map: drawPlaque(n), transparent: true});
    const coneT = drawConeTex();
    return {
      mahog: wd('#6a2a16', {}, 1, 1), mahogDk: toon({color: '#3a160c'}), board: toon({map: drawBoard()}),
      baize: toon({color: '#07120c'}), ivory: toon({color: '#f4ead2'}), ebony: toon({color: '#2a2024'}), feltW: toon({color: '#2e5a3a'}), feltB: toon({color: '#2e5a3a'}),
      brass: new THREE.MeshMatcapMaterial({matcap: drawMatcap('brass')}), chrome: new THREE.MeshMatcapMaterial({matcap: drawMatcap('chrome')}),
      parquet: toon({map: parquet}), drape: toon({map: drape}), wall: toon({color: '#2a1e1c'}), wallTrim: toon({color: '#3a2a22'}), ceil: toon({color: '#120e10'}),
      score: new THREE.MeshBasicMaterial({map: drawScore(), toneMapped: false}), banner: toon({map: drawBanner()}),
      velvet: toon({color: '#5a1a22'}), rope: toon({color: '#c9a050'}),
      bulb: new THREE.MeshBasicMaterial({color: new THREE.Color(1.6, 1.4, 1.0), toneMapped: false}),
      coneBlue: Object.assign(add(coneT, 0.32), {}), coneRed: add(coneT, 0.3), coneGold: add(coneT, 0.16), coneViolet: add(coneT, 0.32),
      glowBlue: add(drawGlow('rgba(46,134,255,.9)')), glowRed: add(drawGlow('rgba(224,49,49,.9)')), glowGold: add(drawGlow('rgba(255,232,182,.9)')), glowViolet: add(drawGlow('rgba(132,94,194,.95)')),
      plaques, check: toon({map: drawCheck()}), envelope: toon({map: drawEnvelope()}), bills: toon({color: '#8fb08a'}), paper: toon({color: '#f3ead2'}),
      shadow: new THREE.MeshBasicMaterial({color: '#000000', transparent: true, opacity: 0.24, depthWrite: false}),
      silhouette: new THREE.MeshBasicMaterial({color: '#0b0809', map: drawSil(0.75), alphaTest: 0.5, transparent: true, opacity: 0.92, side: THREE.DoubleSide}),
      crowdSil: new THREE.MeshBasicMaterial({color: '#0b0809', map: drawSil(0.38), alphaTest: 0.5, transparent: true, opacity: 0.92, side: THREE.DoubleSide}),
      arcWhite: new THREE.MeshBasicMaterial({color: new THREE.Color(1.5, 1.45, 1.35), toneMapped: false}), arcGold: new THREE.MeshBasicMaterial({color: new THREE.Color(1.4, 1.05, 0.35), toneMapped: false}),
    };
  }, []);
}
export type PM = ReturnType<typeof usePropMats>;
(globalThis as any).__ep8tint = (m: THREE.MeshBasicMaterial, c: string) => { m.color = new THREE.Color(c); return m; };

// ---------- chess pieces (lathe profiles, metres; base on y = 0) ----------
const lathe = (pts: [number, number][]) => new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), 28);
const BASE: [number, number][] = [[0, 0], [0.0175, 0], [0.0185, 0.004], [0.0175, 0.008], [0.013, 0.011]];
const GEO = {
  P: lathe([...BASE, [0.009, 0.016], [0.007, 0.03], [0.011, 0.033], [0.006, 0.036], [0.0095, 0.042], [0.0095, 0.05], [0.006, 0.054], [0, 0.055]]),
  R: lathe([...BASE, [0.0115, 0.02], [0.011, 0.045], [0.0145, 0.048], [0.0145, 0.06], [0.0105, 0.06], [0.0105, 0.056], [0, 0.056]]),
  B: lathe([...BASE, [0.009, 0.02], [0.007, 0.044], [0.011, 0.047], [0.006, 0.05], [0.009, 0.058], [0.0085, 0.066], [0.004, 0.072], [0.0035, 0.075], [0, 0.076]]),
  Q: lathe([...BASE, [0.01, 0.022], [0.0075, 0.058], [0.0125, 0.061], [0.008, 0.064], [0.012, 0.074], [0.009, 0.08], [0.0045, 0.081], [0, 0.084]]),
  K: lathe([...BASE, [0.0105, 0.022], [0.008, 0.062], [0.013, 0.065], [0.0085, 0.068], [0.012, 0.08], [0.0085, 0.084], [0, 0.084]]),
};
const knightGeo = (() => {   // horse-head profile in the x-y plane (faces +x), extruded across z
  const s = new THREE.Shape(); const P: [number, number][] = [[-0.014, 0.011], [0.013, 0.011], [0.011, 0.024], [0.006, 0.034], [0.012, 0.044], [0.022, 0.05], [0.026, 0.056], [0.021, 0.063], [0.009, 0.067], [0.006, 0.075], [0.0, 0.082], [-0.004, 0.073], [-0.012, 0.069], [-0.017, 0.056], [-0.018, 0.036], [-0.016, 0.02]];
  s.moveTo(...P[0]); P.slice(1).forEach((p) => s.lineTo(...p)); s.closePath();
  const g = new THREE.ExtrudeGeometry(s, {depth: 0.016, bevelEnabled: true, bevelSize: 0.002, bevelThickness: 0.002, bevelSegments: 2}); g.translate(0, 0, -0.008); return g;
})();
const crossGeo = new THREE.BoxGeometry(1, 1, 1);
/** one piece standing on its square; fwd = yaw the knight faces; topple 0..1 lays the piece on its side (pivoting on its base edge) */
export const ChessPiece: React.FC<{m: PM; k: Piece['k']; w: boolean; fwd?: number; topple?: number; s?: number}> = ({m, k, w, fwd = 0, topple = 0, s = 1}) => {
  const mat = w ? m.ivory : m.ebony, h = {P: 0.055, R: 0.06, B: 0.076, Q: 0.084, K: 0.084, N: 0.08}[k];
  const tilt = topple * Math.PI / 2;
  return (
    <group scale={s}>
      <group position={[0, 0, topple > 0 ? -0.018 * Math.sin(tilt) : 0]} rotation={[-tilt, 0, 0]}>
        {k === 'N' ? <>
          <mesh geometry={lathe(BASE)} material={mat} castShadow receiveShadow />
          <mesh geometry={knightGeo} material={mat} rotation={[0, fwd, 0]} castShadow receiveShadow />
        </> : <mesh geometry={GEO[k]} material={mat} castShadow receiveShadow />}
        {k === 'K' && <><M g={crossGeo} m={mat} p={[0, 0.093, 0]} s={[0.004, 0.018, 0.004]} /><M g={crossGeo} m={mat} p={[0, 0.095, 0]} s={[0.012, 0.004, 0.004]} /></>}
        {k === 'Q' && [0, 1, 2, 3, 4, 5].map((i) => <M key={i} g={sph} m={mat} p={[Math.cos(i) * 0.008, 0.083, Math.sin(i) * 0.008]} s={0.0022} />)}
      </group>
      {topple < 0.5 && <mesh geometry={circ} material={m.shadow} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.0006, 0]} scale={0.02} />}
      {void h}
    </group>
  );
};
/** a set of pieces on table n's board (rendered inside the table frame). move: optional animation of one piece {from, to, u 0..1 (Elastic Impact hop)} */
export type BoardState = {pieces: Piece[]; move?: {from: string; to: string; u: number}; topple?: {sq: string; u: number}; glow?: string; s?: number};
export const BoardPieces: React.FC<{m: PM; n: number; b: BoardState}> = ({m, n, b}) => {
  const out: React.ReactNode[] = [];
  b.pieces.forEach((p, i) => {
    const f = p.sq.charCodeAt(0) - 97, r = +p.sq[1]; let [x, z] = sqLocal(n, f, r), y = 0;
    if (b.move && b.move.from === p.sq) { const ff = b.move.to.charCodeAt(0) - 97, rr = +b.move.to[1], [x2, z2] = sqLocal(n, ff, rr), u = cl(b.move.u);
      const e = elastic(u); x = x + (x2 - x) * Math.min(1, e); z = z + (z2 - z) * Math.min(1, e); y = 0.06 * Math.sin(Math.PI * Math.min(1, u * 1.15)) * (u < 1 ? 1 : 0); }
    const whiteOut = n !== 2, toBlack = whiteOut ? Math.PI : 0;   // knights face the opponent's side (local -z for White when White sits outside)
    const fwd = p.k === 'N' ? (p.w ? (whiteOut ? Math.PI / 2 : -Math.PI / 2) : (whiteOut ? -Math.PI / 2 : Math.PI / 2)) : 0;
    const top = b.topple && b.topple.sq === p.sq ? elastic(b.topple.u) : 0;
    out.push(<group key={i} position={[x, TABLE.TOP + 0.004 + y, z]} rotation={[0, toBlack * 0, 0]}><ChessPiece m={m} k={p.k} w={p.w} fwd={fwd} topple={Math.min(1.04, top)} s={b.s ?? 1} /></group>);
  });
  return <>{out}</>;
};
/** mahogany table with the inlaid board (local frame: +z outward). The board face lies just above the top. */
export const ChessTable: React.FC<{m: PM; n: number; b?: BoardState; plaque?: boolean}> = ({m, n, b, plaque = true}) => (
  <group>
    <M m={m.mahog} p={[0, TABLE.TOP - TABLE.T / 2, 0]} s={[TABLE.W, TABLE.T, TABLE.D]} />
    <M m={m.mahogDk} p={[0, TABLE.TOP - TABLE.T - 0.04, 0]} s={[TABLE.W - 0.08, 0.08, TABLE.D - 0.08]} />
    {/* tournament baize skirt to the floor on all four sides (hides the seated players' legs) + gilt hem */}
    <M m={m.mahogDk} p={[0, (TABLE.TOP - TABLE.T) / 2, 0]} s={[TABLE.W - 0.1, TABLE.TOP - TABLE.T, TABLE.D - 0.1]} />
    <M m={m.brass} p={[0, TABLE.TOP - TABLE.T - 0.012, 0]} s={[TABLE.W - 0.085, 0.016, TABLE.D - 0.085]} sh={false} />
    <mesh geometry={plane} material={m.board} rotation={[-Math.PI / 2, 0, n === 2 ? Math.PI : 0]} position={[0, TABLE.TOP + 0.002, 0]} scale={[TABLE.BOARD * 1024 / 896, TABLE.BOARD * 1024 / 896, 1]} receiveShadow />
    {plaque && <mesh geometry={plane} material={m.plaques[n]} position={[0, TABLE.TOP - 0.03, TABLE.D / 2 + 0.002]} scale={0.07} />}
    {b && <BoardPieces m={m} n={n} b={b} />}
  </group>
);
export const Chair: React.FC<{m: PM}> = ({m}) => (
  <group>
    <M m={m.mahog} p={[0, 0.34, 0]} s={[0.44, 0.05, 0.42]} />
    {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz], i) => <M key={i} g={cyl} m={m.mahogDk} p={[sx * 0.18, 0.17, sz * 0.17]} s={[0.022, 0.34, 0.022]} />)}
    <M m={m.velvet} p={[0, 0.38, 0]} s={[0.4, 0.04, 0.38]} />
  </group>
);
/** hanging brass pendant lamp (anchor = ceiling point); the cone reaches the table top */
export const Pendant: React.FC<{m: PM; drop: number; cone: THREE.Material; glow: THREE.Material; spread?: number}> = ({m, drop, cone: coneM, glow, spread = 0.55}) => (
  <group>
    <M g={cyl} m={m.brass} p={[0, -drop / 2, 0]} s={[0.008, drop, 0.008]} sh={false} />
    <mesh geometry={new THREE.ConeGeometry(0.2, 0.16, 28, 1, true)} material={m.brass} position={[0, -drop - 0.06, 0]} />
    <M g={sph} m={m.bulb} p={[0, -drop - 0.12, 0]} s={0.05} sh={false} />
    <mesh geometry={cone} material={coneM} position={[0, -drop - 0.12 - 0.8, 0]} scale={[spread, 1.6, spread]} renderOrder={6} />
    <mesh geometry={plane} material={glow} position={[0, -drop - 0.12, 0.01]} scale={0.6} renderOrder={6} />
  </group>
);
export const Scoreboard: React.FC<{m: PM}> = ({m}) => (
  <group>
    <M m={m.brass} p={[0, 0, -0.05]} s={[2.1, 1.75, 0.08]} />
    <mesh geometry={plane} material={m.score} position={[0, 0, 0.0]} scale={[1.98, 1.65, 1]} />
    {[-1, 1].map((sx) => <M key={sx} m={m.brass} p={[sx * 1.14, 0, -0.03]} s={[0.1, 2.1, 0.1]} />)}
    <M m={m.brass} p={[0, 0.98, -0.03]} s={[0.9, 0.1, 0.1]} />
  </group>
);
export const Banner: React.FC<{m: PM}> = ({m}) => (
  <group>
    <M g={cyl} m={m.brass} p={[0, 0.36, 0.02]} s={[0.025, 3.5, 0.025]} r={[0, 0, Math.PI / 2]} />
    <mesh geometry={plane} material={m.banner} position={[0, 0, 0.0]} scale={[3.3, 0.62, 1]} />
    {[-1, 1].map((sx) => <M key={sx} g={sph} m={m.brass} p={[sx * 1.76, 0.36, 0.02]} s={0.05} />)}
  </group>
);
/** the $1,000 prize easel: gilded check on a velvet board + a brass tray of banded bills (floor anchor) */
export const PrizeEasel: React.FC<{m: PM; checkGone?: boolean}> = ({m, checkGone}) => (
  <group>
    {[-0.32, 0.32].map((x) => <M key={x} m={m.mahogDk} p={[x, 0.75, 0]} s={[0.05, 1.5, 0.05]} r={[0.12, 0, 0]} />)}
    <M m={m.mahogDk} p={[0, 0.72, -0.22]} s={[0.05, 1.45, 0.05]} r={[-0.25, 0, 0]} />
    <M m={m.velvet} p={[0, 1.22, 0.03]} s={[0.92, 0.66, 0.03]} r={[-0.12, 0, 0]} />
    {!checkGone && <mesh geometry={plane} material={m.check} position={[0, 1.24, 0.05]} rotation={[-0.12, 0, 0]} scale={[0.8, 0.36, 1]} />}
    <M m={m.brass} p={[0, 0.83, 0.06]} s={[0.8, 0.03, 0.18]} />
    {[-0.24, -0.08, 0.08, 0.24].map((x) => <group key={x}><M m={m.bills} p={[x, 0.865, 0.06]} s={[0.13, 0.04, 0.07]} /><M m={m.paper} p={[x, 0.866, 0.06]} s={[0.02, 0.042, 0.072]} /></group>)}
  </group>
);
export const Envelope: React.FC<{m: PM}> = ({m}) => <mesh geometry={plane} material={m.envelope} rotation={[-Math.PI / 2, 0, 0]} scale={[0.2, 0.125, 1]} />;
export const CheckProp: React.FC<{m: PM; s?: number}> = ({m, s = 1}) => <group scale={s}><M m={m.paper} p={[0, 0, -0.003]} s={[0.46, 0.21, 0.004]} /><mesh geometry={plane} material={m.check} scale={[0.45, 0.2, 1]} /></group>;
/** vintage bellows flash camera with a brass reflector dish (anchor = between the hands) */
export const FlashCamera: React.FC<{m: PM; flash?: number}> = ({m, flash = 0}) => (
  <group>
    <M m={m.ebony} p={[0, 0, 0]} s={[0.16, 0.13, 0.08]} />
    <M m={m.ebony} p={[0, 0, 0.08]} s={[0.12, 0.1, 0.08]} />
    <M g={cyl} m={m.chrome} p={[0, 0, 0.13]} s={[0.035, 0.03, 0.035]} r={[Math.PI / 2, 0, 0]} />
    <M g={cyl} m={m.chrome} p={[0.1, 0.1, 0.02]} s={[0.012, 0.1, 0.012]} />
    <mesh geometry={new THREE.ConeGeometry(0.075, 0.05, 24, 1, true)} material={m.brass} position={[0.1, 0.16, 0.04]} rotation={[-Math.PI / 2, 0, 0]} />
    <M g={sph} m={m.bulb} p={[0.1, 0.16, 0.03]} s={0.02 + 0.02 * flash} sh={false} />
    {flash > 0.01 && <mesh geometry={plane} material={m.glowGold} position={[0.1, 0.16, 0.06]} scale={1.6 * flash} renderOrder={7} />}
  </group>
);
