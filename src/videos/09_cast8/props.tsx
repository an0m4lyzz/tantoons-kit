// Tantoons ep.5 "The Brass Key": story props in the kit style (flat toon materials, canvas-painted art, ink outlines from the post).
// Lot #19 trunk (E.W. on the lid, LOT #19 tag), the brass luggage trolley, the 1912 key, the sepia photo, cash stacks, Clara's $13 +
// STUB #19, the bid paddle, Barnaby's gavel, Vance's cane, Evelyn's opera glasses, the rolled / unrolled cyanotype blueprints,
// and camera-facing kinetic cards (bids, $13, $2,980).
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../../engine/look/look';
import {drawMatcap} from '../../engine/look/draw';
export type V3 = [number, number, number];
const toon = lookToon;
const INK = '#241726', FONT = '"Archivo Black", Impact, sans-serif';
const cv = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const tex = (c: HTMLCanvasElement) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 24), plane = new THREE.PlaneGeometry(1, 1), sph = new THREE.SphereGeometry(0.5, 16, 12);
const ringG = new THREE.TorusGeometry(0.5, 0.08, 8, 32);
export const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const fit = (g: CanvasRenderingContext2D, t: string, max: number, fs: number, w = 900) => { g.font = `${w} ${fs}px ${FONT}`; while (g.measureText(t).width > max && fs > 6) { fs *= 0.95; g.font = `${w} ${fs}px ${FONT}`; } };

// ---------- canvas art ----------
/** trunk front panel: scuffed chestnut leather with peeling gold "E.W." */
function trunkFrontTex(H = 512, ew = true) {
  const c = cv(1024, H), g = c.getContext('2d')!; g.fillStyle = '#6B3F23'; g.fillRect(0, 0, 1024, H); g.translate(0, (H - 512) / 2);
  let k = 7; const r = () => ((k = (k * 16807) % 2147483647) / 2147483647);
  for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '30,14,6' : '200,150,100'},${0.04 + r() * 0.07})`; g.fillRect(r() * 1024, r() * 512, 2 + r() * 10, 1 + r() * 3); }
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `900 250px ${FONT}`;
  if (ew) { g.fillStyle = 'rgba(30,14,6,.55)'; g.fillText('E.W.', 518, 270); }
  const gr = g.createLinearGradient(0, 150, 0, 380); gr.addColorStop(0, '#ffe58a'); gr.addColorStop(1, '#c8902a'); g.fillStyle = gr; if (ew) g.fillText('E.W.', 512, 262);
  g.globalCompositeOperation = 'destination-over';
  g.globalCompositeOperation = 'source-over'; g.fillStyle = '#6B3F23';                          // peeling flecks
  if (ew) for (let i = 0; i < 40; i++) { g.beginPath(); g.arc(300 + r() * 430, 160 + r() * 200, 2 + r() * 6, 0, 7); g.fill(); }
  g.setTransform(1, 0, 0, 1, 0, 0); g.lineWidth = 14; g.strokeStyle = '#3a1e0e'; g.strokeRect(7, 7, 1010, H - 14);
  return tex(c);
}
function leatherTex(col = '#6B3F23') { const c = cv(256, 256), g = c.getContext('2d')!; g.fillStyle = col; g.fillRect(0, 0, 256, 256); let k = 3; const r = () => ((k = (k * 16807) % 2147483647) / 2147483647);
  for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '30,14,6' : '200,150,100'},${0.04 + r() * 0.07})`; g.fillRect(r() * 256, r() * 256, 2 + r() * 6, 1 + r() * 2); } return tex(c); }
function tagTex() { const c = cv(384, 192), g = c.getContext('2d')!; g.fillStyle = '#f4ead2'; g.fillRect(0, 0, 384, 192); g.strokeStyle = '#8a6a44'; g.lineWidth = 8; g.strokeRect(4, 4, 376, 184);
  g.beginPath(); g.arc(40, 96, 14, 0, 7); g.stroke(); g.fillStyle = '#2a1a10'; g.textAlign = 'center'; g.textBaseline = 'middle'; fit(g, 'LOT #19', 290, 110); g.fillText('LOT #19', 210, 100); return tex(c); }
/** sepia photo: little Clara hugging her watchmaker grandfather */
function photoTex() {
  const c = cv(512, 640), g = c.getContext('2d')!; g.fillStyle = '#5a3a1e'; g.fillRect(0, 0, 512, 640); g.fillStyle = '#e8d4a8'; g.fillRect(36, 36, 440, 568);
  const gr = g.createLinearGradient(0, 36, 0, 604); gr.addColorStop(0, '#d8b880'); gr.addColorStop(1, '#a07848'); g.fillStyle = gr; g.fillRect(52, 52, 408, 536);
  const fig = (x: number, y: number, s: number, hat: boolean) => { g.fillStyle = '#4a2e18'; g.lineWidth = 9 * s; g.strokeStyle = '#4a2e18'; g.lineCap = 'round';
    g.beginPath(); g.arc(x, y, 46 * s, 0, 7); g.fillStyle = '#f2e2c0'; g.fill(); g.stroke(); g.fillStyle = '#4a2e18';
    g.beginPath(); g.moveTo(x - 50 * s, y + 70 * s); g.quadraticCurveTo(x, y + 40 * s, x + 50 * s, y + 70 * s); g.lineTo(x + 46 * s, y + 230 * s); g.lineTo(x - 46 * s, y + 230 * s); g.closePath(); g.fill();
    g.beginPath(); g.arc(x - 15 * s, y - 2 * s, 5 * s, 0, 7); g.arc(x + 15 * s, y - 2 * s, 5 * s, 0, 7); g.fill(); g.beginPath(); g.arc(x, y + 14 * s, 14 * s, 0.2, Math.PI - 0.2); g.stroke();
    if (hat) { g.beginPath(); g.arc(x, y - 28 * s, 40 * s, Math.PI, 0); g.fill(); g.fillRect(x - 60 * s, y - 30 * s, 120 * s, 10 * s); } };
  fig(200, 210, 1.15, true); fig(320, 300, 0.8, false);
  g.strokeStyle = '#4a2e18'; g.lineWidth = 8; g.beginPath(); g.moveTo(240, 330); g.quadraticCurveTo(280, 360, 300, 380); g.stroke();
  g.fillStyle = 'rgba(60,30,10,.25)'; g.fillRect(52, 52, 408, 536);
  return tex(c);
}
/** money: green banknote edge-stack art */
function billTex() { const c = cv(256, 128), g = c.getContext('2d')!; g.fillStyle = '#7fb07a'; g.fillRect(0, 0, 256, 128); g.strokeStyle = '#2e5a32'; g.lineWidth = 8; g.strokeRect(6, 6, 244, 116);
  g.beginPath(); g.ellipse(128, 64, 30, 38, 0, 0, 7); g.stroke(); g.fillStyle = '#2e5a32'; g.font = `900 34px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', 128, 66); g.fillText('20', 36, 30); g.fillText('20', 220, 98); return tex(c); }
/** Clara's yellowed claim stub */
function stubTex() { const c = cv(384, 256), g = c.getContext('2d')!; g.fillStyle = '#f2df9e'; g.fillRect(0, 0, 384, 256); g.setLineDash([10, 8]); g.strokeStyle = '#8a6a2a'; g.lineWidth = 6; g.strokeRect(10, 10, 364, 236); g.setLineDash([]);
  g.fillStyle = '#3a2208'; g.textAlign = 'center'; g.textBaseline = 'middle'; fit(g, 'CLAIM STUB', 320, 46); g.fillText('CLAIM STUB', 192, 70); fit(g, '#19', 300, 130); g.fillText('#19', 192, 170); return tex(c); }
/** blueprint: Prussian-blue cyanotype, white gear schematic, red wax seal, title */
function blueprintTex() {
  const W = 1024, H = 1400, c = cv(W, H), g = c.getContext('2d')!; g.fillStyle = '#1B3B6F'; g.fillRect(0, 0, W, H);
  g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = 2; for (let x = 0; x < W; x += 48) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); } for (let y = 0; y < H; y += 48) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
  g.strokeStyle = '#f2f6ff'; g.lineWidth = 10; g.strokeRect(30, 30, W - 60, H - 60);
  // title block (top: readable first)
  g.fillStyle = '#f2f6ff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  fit(g, 'GRAND STATION CLOCK', W * 0.84, 108); g.fillText('GRAND STATION CLOCK', W / 2, 150);
  g.fillRect(120, 220, W - 240, 8);
  fit(g, 'SOLE INVENTOR:', W * 0.7, 84); g.fillText('SOLE INVENTOR:', W / 2, 300);
  fit(g, 'E.W. (1912)', W * 0.8, 170); g.fillText('E.W. (1912)', W / 2, 430);
  // gear schematic
  const gear = (x: number, y: number, r: number, n: number) => { g.beginPath(); for (let i = 0; i < n * 2; i++) { const a = i * Math.PI / n, rr = i % 2 ? r : r * 1.18; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.closePath(); g.lineWidth = 6; g.stroke();
    g.beginPath(); g.arc(x, y, r * 0.35, 0, 7); g.stroke(); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; g.beginPath(); g.moveTo(x + Math.cos(a) * r * 0.35, y + Math.sin(a) * r * 0.35); g.lineTo(x + Math.cos(a) * r * 0.85, y + Math.sin(a) * r * 0.85); g.stroke(); } };
  g.strokeStyle = '#f2f6ff'; gear(380, 820, 170, 18); gear(640, 960, 110, 12); gear(700, 700, 70, 9);
  g.setLineDash([16, 12]); g.lineWidth = 4; g.beginPath(); g.arc(380, 820, 250, 0, 7); g.stroke(); g.setLineDash([]);
  // wax seal
  g.fillStyle = '#B82424'; g.beginPath(); for (let i = 0; i < 24; i++) { const a = i * Math.PI / 12, rr = i % 2 ? 92 : 104; g.lineTo(820 + Math.cos(a) * rr, 1200 + Math.sin(a) * rr); } g.closePath(); g.fill();
  g.fillStyle = '#8a1616'; g.beginPath(); g.arc(820, 1200, 66, 0, 7); g.fill(); g.fillStyle = '#f4c0b0'; g.font = `900 54px ${FONT}`; g.fillText('E.W.', 820, 1204);
  g.fillStyle = '#f2f6ff'; g.font = `700 40px ${FONT}`; g.textAlign = 'left'; g.fillText('MAINSPRING  ·  ESCAPEMENT  ·  1912', 70, 1290);
  return tex(c);
}
/** kinetic card art (cream + gold Art Deco frame) */
export function cardTex(text: string, accent = '#F4C430', bg = '#FFFDF5') {
  const c = cv(768, 320), g = c.getContext('2d')!; const r = 40;
  g.fillStyle = INK; g.beginPath(); g.roundRect(0, 0, 768, 320, r); g.fill();
  g.fillStyle = bg; g.beginPath(); g.roundRect(14, 14, 740, 292, r - 10); g.fill();
  g.strokeStyle = accent; g.lineWidth = 12; g.beginPath(); g.roundRect(34, 34, 700, 252, r - 20); g.stroke();
  for (const [x, y] of [[60, 60], [708, 60], [60, 260], [708, 260]]) { g.fillStyle = accent; g.beginPath(); g.moveTo(x, y - 14); g.lineTo(x + 14, y); g.lineTo(x, y + 14); g.lineTo(x - 14, y); g.closePath(); g.fill(); }
  g.fillStyle = '#1e1622'; g.textAlign = 'center'; g.textBaseline = 'middle'; fit(g, text, 640, 190); g.fillText(text, 384, 168);
  return tex(c);
}

export type PM = ReturnType<typeof makePM>;
function makePM() {
  const brass = new THREE.MeshMatcapMaterial({matcap: drawMatcap('brass')});
  return {
    brass, leather: toon({map: leatherTex()}), leatherD: toon({map: leatherTex('#4e2c16')}), trunkFront: toon({map: trunkFrontTex(512, false)}), trunkLid: toon({map: trunkFrontTex(600)}), tag: toon({map: tagTex()}),
    lining: toon({color: '#7a2a2a'}), photo: toon({map: photoTex()}), bill: toon({map: billTex()}), billEdge: toon({color: '#dfe8d2'}), stub: toon({map: stubTex()}),
    paddle: toon({color: '#f4ead2'}), paddleNum: toon({map: cardTex('7', '#4B234A')}), wood: toon({color: '#5a2a1a'}), woodD: toon({color: '#3e1c12'}),
    cane: toon({color: '#141218'}), ivory: toon({color: '#f4ecd8'}), pearl: toon({color: '#faf4e8'}), lens: new THREE.MeshBasicMaterial({color: '#cfe6ee', transparent: true, opacity: 0.55}),
    bp: new THREE.MeshBasicMaterial({map: blueprintTex(), side: THREE.DoubleSide}), bpBack: toon({color: '#dfe6f2'}), ribbon: toon({color: '#f4ecd8'}), roll: toon({color: '#264a80'}),
    gear: brass, ink: toon({color: INK}),
  };
}
export const usePropMats = () => useMemo(() => makePM(), []);
const M: React.FC<{g?: THREE.BufferGeometry; m: THREE.Material; p?: V3; s: V3; r?: V3; sh?: boolean}> = ({g = box, m, p = [0, 0, 0], s, r, sh = true}) =>
  <mesh geometry={g} material={m} position={p} scale={s} rotation={r} castShadow={sh} receiveShadow />;

/** Lot #19: chestnut leather trunk with brass corners, E.W. on the front, LOT #19 tag. Origin = bottom centre, front = +z.
 * lid: 0 closed .. 1 open (hinged at the back) */
export const Trunk: React.FC<{m: PM; lid?: number; photo?: boolean; key19?: boolean; s?: number}> = ({m, lid = 0, photo = true, key19 = true, s = 1}) => {
  const w = 0.78, d = 0.46, h = 0.36, lh = 0.1;
  return (<group scale={[s, s, s]}>
    <M m={m.leather} p={[0, h / 2, 0]} s={[w, h, d]} />
    <mesh geometry={plane} material={m.trunkFront} position={[0, h * 0.52, d / 2 + 0.002]} scale={[w * 0.96, h * 0.9, 1]} />
    {[-1, 1].map((sx) => [-1, 1].map((sz) => <M key={`${sx}${sz}`} m={m.brass} p={[sx * (w / 2 - 0.03), h / 2, sz * (d / 2 - 0.03)]} s={[0.07, h + 0.01, 0.07]} />))}
    <M m={m.leatherD} p={[0, 0.06, 0]} s={[w + 0.01, 0.03, d + 0.01]} />
    {lid < 0.02 && <M m={m.brass} p={[0, h - 0.02, d / 2 + 0.01]} s={[0.08, 0.06, 0.02]} />}
    {/* inside: lining, photo, key (shown when the lid opens) */}
    {lid > 0.02 && <M m={m.lining} p={[0, h - 0.005, 0]} s={[w - 0.06, 0.01, d - 0.06]} sh={false} />}
    {lid > 0.02 && photo && <mesh geometry={plane} material={m.photo} position={[-0.15, h + 0.004, 0.0]} rotation={[-Math.PI / 2, 0, 0.12]} scale={[0.2, 0.25, 1]} />}
    {lid > 0.02 && key19 && <group position={[0.17, h + 0.012, 0.04]} rotation={[-Math.PI / 2, 0, -0.5]}><Key m={m} s={1.4} /></group>}
    {/* lid */}
    <group position={[0, h, -d / 2]} rotation={[-lid * 1.85, 0, 0]}>
      <M m={m.leather} p={[0, lh / 2, d / 2]} s={[w + 0.01, lh, d + 0.01]} />
      <M m={m.brass} p={[0, lh / 2, d + 0.008]} s={[w + 0.02, 0.02, 0.02]} />
      <mesh geometry={plane} material={m.trunkLid} position={[0, lh + 0.003, d / 2]} rotation={[-Math.PI / 2, 0, 0]} scale={[w * 0.94, d * 0.9, 1]} />
    </group>
    {/* tag on a string at the front right */}
    <group position={[w / 2 - 0.04, h * 0.8, d / 2 + 0.03]} rotation={[0, 0, -0.25]}>
      <mesh geometry={plane} material={m.tag} position={[0.05, -0.12, 0.002]} scale={[0.16, 0.08, 1]} />
      <M m={m.ivory} p={[0.0, -0.05, 0]} s={[0.006, 0.1, 0.006]} sh={false} />
    </group>
  </group>);
};
/** brass luggage trolley: deck, tubular push bar, two wheels. Origin floor centre; handle at -x */
export const Trolley: React.FC<{m: PM}> = ({m}) => (<group>
  <M m={m.woodD} p={[0, 0.3, 0]} s={[1.1, 0.06, 0.62]} />
  <M g={cyl} m={m.brass} p={[-0.56, 0.75, 0.27]} s={[0.04, 0.95, 0.04]} /><M g={cyl} m={m.brass} p={[-0.56, 0.75, -0.27]} s={[0.04, 0.95, 0.04]} />
  <M g={cyl} m={m.brass} p={[-0.56, 1.22, 0]} s={[0.045, 0.58, 0.045]} r={[Math.PI / 2, 0, 0]} />
  {[-0.4, 0.4].map((x) => [-0.32, 0.32].map((z) => <M key={`${x}${z}`} g={cyl} m={m.ink} p={[x, 0.13, z]} s={[0.24, 0.05, 0.24]} r={[Math.PI / 2, 0, 0]} />))}
  <M g={cyl} m={m.brass} p={[0.56, 0.42, 0]} s={[0.035, 0.6, 0.035]} r={[Math.PI / 2, 0, 0]} />
</group>);
/** the 1912 key: ornate bow (ring) stamped 1912, shaft, bit. Origin = bow centre; shaft along +y */
export const Key: React.FC<{m: PM; s?: number}> = ({m, s = 1}) => (<group scale={[s, s, s]}>
  <mesh geometry={ringG} material={m.brass} scale={[0.05, 0.05, 0.05]} castShadow />
  <M g={cyl} m={m.brass} p={[0, 0.075, 0]} s={[0.012, 0.1, 0.012]} />
  <M m={m.brass} p={[0.012, 0.11, 0]} s={[0.022, 0.016, 0.008]} /><M m={m.brass} p={[0.012, 0.09, 0]} s={[0.016, 0.012, 0.008]} />
</group>);
/** framed sepia photo, origin centre, facing +z */
export const Photo: React.FC<{m: PM; s?: number}> = ({m, s = 1}) => <mesh geometry={plane} material={m.photo} scale={[0.16 * s, 0.2 * s, 1]} castShadow />;
/** stack of banknotes (thick = the $2,980 payout) */
export const Cash: React.FC<{m: PM; thick?: number; s?: number}> = ({m, thick = 0.05, s = 1}) => (<group scale={[s, s, s]}>
  <M m={m.billEdge} p={[0, 0, 0]} s={[0.16, thick, 0.08]} />
  <mesh geometry={plane} material={m.bill} position={[0, thick / 2 + 0.001, 0]} rotation={[-Math.PI / 2, 0, 0]} scale={[0.16, 0.08, 1]} />
  <mesh geometry={plane} material={m.bill} position={[0, 0, 0.041]} scale={[0.16, thick, 1]} />
</group>);
/** Clara's $13 (three small bills) + the STUB #19 ticket, fanned in one hand */
export const StubAndBills: React.FC<{m: PM}> = ({m}) => (<group>
  {[-0.25, 0, 0.25].map((a, i) => <mesh key={i} geometry={plane} material={m.bill} position={[i * 0.015 - 0.02, 0.03, -0.004 * i]} rotation={[0, 0, a]} scale={[0.13, 0.065, 1]} />)}
  <mesh geometry={plane} material={m.stub} position={[0.07, 0.05, 0.006]} rotation={[0, 0, -0.2]} scale={[0.12, 0.08, 1]} />
</group>);
export const Paddle: React.FC<{m: PM}> = ({m}) => (<group>
  <M g={cyl} m={m.wood} p={[0, 0.12, 0]} s={[0.025, 0.24, 0.025]} />
  <M g={cyl} m={m.paddle} p={[0, 0.32, 0]} s={[0.22, 0.012, 0.22]} r={[Math.PI / 2, 0, 0]} />
  <mesh geometry={plane} material={m.paddleNum} position={[0, 0.32, 0.008]} scale={[0.18, 0.075, 1]} />
</group>);
/** mahogany-and-brass gavel: origin at the grip, head along +y */
export const Gavel: React.FC<{m: PM}> = ({m}) => (<group>
  <M g={cyl} m={m.wood} p={[0, 0.12, 0]} s={[0.028, 0.26, 0.028]} />
  <group position={[0, 0.26, 0]} rotation={[0, 0, Math.PI / 2]}><M g={cyl} m={m.woodD} s={[0.1, 0.2, 0.1]} /><M g={cyl} m={m.brass} p={[0, 0.07, 0]} s={[0.104, 0.03, 0.104]} /><M g={cyl} m={m.brass} p={[0, -0.07, 0]} s={[0.104, 0.03, 0.104]} /></group>
</group>);
export const Cane: React.FC<{m: PM}> = ({m}) => (<group><M g={cyl} m={m.cane} p={[0, -0.42, 0]} s={[0.022, 0.84, 0.022]} /><M g={sph} m={m.ivory} p={[0, 0.02, 0]} s={[0.06, 0.06, 0.06]} /><M g={cyl} m={m.brass} p={[0, -0.85, 0]} s={[0.028, 0.03, 0.028]} /></group>);
/** pearl-handled opera glasses held at the eyes (origin between the lenses, facing +z) */
export const OperaGlasses: React.FC<{m: PM}> = ({m}) => (<group>
  {[-0.045, 0.045].map((x) => <group key={x}><M g={cyl} m={m.pearl} p={[x, 0, 0]} s={[0.06, 0.07, 0.06]} r={[Math.PI / 2, 0, 0]} /><M g={cyl} m={m.brass} p={[x, 0, 0.038]} s={[0.066, 0.012, 0.066]} r={[Math.PI / 2, 0, 0]} /></group>)}
  <M g={cyl} m={m.pearl} p={[0.07, -0.09, 0]} s={[0.018, 0.16, 0.018]} r={[0, 0, -0.3]} />
</group>);
/** the cyanotype: rolled (u = 0) .. fully unrolled (u = 1) downward from the top bar. Origin = top centre of the sheet, faces +z */
export const Blueprint: React.FC<{m: PM; u: number; w?: number; h?: number}> = ({m, u, w = 0.72, h = 0.98}) => {
  const k = cl(u), hh = Math.max(0.001, h * k);
  const geo = useMemo(() => new THREE.PlaneGeometry(1, 1), []);
  // show only the top `k` of the art (the rest is still rolled up at the bottom edge)
  const uv = geo.attributes.uv as THREE.BufferAttribute;
  for (let i = 0; i < uv.count; i++) { const y0 = i < 2 ? 1 : 1 - k; uv.setY(i, y0); } uv.needsUpdate = true;
  return (<group>
    <M g={cyl} m={m.roll} p={[0, 0, 0.01]} s={[0.05, w + 0.06, 0.05]} r={[0, 0, Math.PI / 2]} />
    <mesh geometry={geo} material={m.bp} position={[0, -hh / 2, 0.012]} scale={[w, hh, 1]} />
    <M g={cyl} m={m.roll} p={[0, -hh, 0.02]} s={[0.07 * (1 - k * 0.5), w + 0.04, 0.07 * (1 - k * 0.5)]} r={[0, 0, Math.PI / 2]} />
    {k < 0.05 && <M m={m.ribbon} p={[0, -0.02, 0.05]} s={[0.04, 0.12, 0.02]} />}
  </group>);
};
/** camera-facing kinetic card: pops in with spring overshoot. k = seconds since pop (negative = hidden) */
export const PopCard: React.FC<{tex: THREE.Texture; p: V3; cam: THREE.Vector3; k: number; w?: number; life?: number}> = ({tex: t, p, cam, k, w = 0.62, life = 99}) => {
  const mat = useMemo(() => new THREE.MeshBasicMaterial({map: t, transparent: true, depthTest: false, depthWrite: false, toneMapped: false, fog: false}), [t]);
  if (k < 0 || k > life) return null;
  const e = k < 0.28 ? 1 + 0.34 * Math.sin((k / 0.28) * Math.PI) * (1 - k / 0.28) : 1, a = k < 0.28 ? Math.min(1, k / 0.12) * e : 1;
  const out = life < 99 ? cl((life - k) / 0.2) : 1, s = w * a * out;
  const g = new THREE.Object3D(); g.position.set(...p); g.lookAt(cam);
  return <mesh geometry={plane} material={mat} position={p} quaternion={g.quaternion} scale={[s, s * 320 / 768, 1]} renderOrder={20} />;
};
