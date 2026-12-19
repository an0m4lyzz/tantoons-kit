// Tantoons ep.7 "Booth B": hero props. Every multi-part prop is ONE hierarchy with ONE anchor (Tantoons Bible §3-4):
//  Notebook  : spine anchor; cover hinged on the spine; the right page writes its text live (prog) - nibLocal() says where the nib is
//  Pen       : nib anchor (child of a hand anchor or of the flat-lay HandInsert)
//  Apple     : centre anchor (held / tossed / dropped by the stage maths)
//  RibbonMic : floor anchor (weighted base on the floor -> pole -> yoke -> ribbon capsule)
//  Patchboard: floor anchor; jack sockets are child points; the CITY ANTENNA cord is a continuous tube from its port to the plug
//  HandInsert: flat-lay 2D hand + sleeve + cuff for overhead macros (lies in the horizontal plane, reads as the same cut-out style)
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../../engine/look/look';
import {drawMatcap, drawWood} from '../../engine/look/draw';
import {handTex, LOOKS} from '../../engine/chars/charparts';
export type V3 = [number, number, number];
const toon = lookToon;
export const FONT = '"Archivo Black", Impact, sans-serif';
export const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const sm = (x: number) => { const t = cl(x); return t * t * (3 - 2 * t); };
const mkc = (w: number, h: number): [HTMLCanvasElement, CanvasRenderingContext2D] => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')!]; };
export const tex = (c: HTMLCanvasElement, rep = false) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
export const box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(1, 1, 1, 28), sph = new THREE.SphereGeometry(1, 20, 14), plane = new THREE.PlaneGeometry(1, 1), circ = new THREE.CircleGeometry(1, 40);
export const M: React.FC<{g?: THREE.BufferGeometry; m: THREE.Material; p?: V3; s?: V3 | number; r?: V3; sh?: boolean; ro?: number}> = ({g = box, m, p = [0, 0, 0], s = 1, r, sh = true, ro}) =>
  <mesh geometry={g} material={m} position={p} scale={typeof s === 'number' ? [s, s, s] : s} rotation={r} castShadow={sh} receiveShadow renderOrder={ro} />;

// ---------- canvas art ----------
export const VICTOR = LOOKS.victor;
const NB = {w: 0.15, h: 0.21};   // one page (m)
export const PAGE_TEXT = {x0: 0.018, x1: 0.138, y: 0.11};   // right-page writing line (page coords from the spine / top edge, m)
/** a ruled cream page; prog reveals `text` left to right (ink behind the nib), wet = glossy fresh-ink sheen */
const pageCache = new Map<string, THREE.Texture>();
function pageTex(text: string, prog: number, wet: boolean, left = false) {
  const q = Math.round(cl(prog) * 48), key = `${text}|${q}|${wet}|${left}`;
  if (pageCache.has(key)) return pageCache.get(key)!;
  const W = 600, H = 840, [c, g] = mkc(W, H), k = W / NB.w;
  g.fillStyle = '#f3ead2'; g.fillRect(0, 0, W, H);
  g.strokeStyle = 'rgba(70,110,150,.35)'; g.lineWidth = 2; for (let y = 90; y < H - 40; y += 52) { g.beginPath(); g.moveTo(24, y); g.lineTo(W - 20, y); g.stroke(); }
  g.strokeStyle = 'rgba(190,60,60,.4)'; g.beginPath(); g.moveTo(left ? W - 60 : 60, 0); g.lineTo(left ? W - 60 : 60, H); g.stroke();
  if (left) {   // earlier entries, struck through: the shops already shut down
    g.fillStyle = '#16161a'; g.font = `900 46px ${FONT}`; g.textBaseline = 'alphabetic';
    ['ROSE FLORIST', 'KOVAC SHOES', 'LUND RADIO', 'DOYLE BOOKS'].forEach((n, i) => { const y = 190 + i * 104; g.fillText(n, 60, y); g.fillRect(52, y - 16, g.measureText(n).width + 18, 6); });
  } else if (text) {
    const x0 = PAGE_TEXT.x0 * k, x1 = PAGE_TEXT.x1 * k, y = PAGE_TEXT.y * k;
    let fs = 64; g.font = `900 ${fs}px ${FONT}`; while (g.measureText(text).width > x1 - x0 && fs > 20) { fs -= 2; g.font = `900 ${fs}px ${FONT}`; }
    g.save(); g.beginPath(); g.rect(0, 0, x0 + (x1 - x0) * cl(q / 48), H); g.clip();
    g.fillStyle = '#121216'; g.textBaseline = 'alphabetic'; g.fillText(text, x0, y);
    if (wet) { g.fillStyle = 'rgba(255,255,255,.28)'; g.fillText(text, x0 - 2, y - 3); g.fillStyle = 'rgba(40,40,60,.55)'; g.beginPath(); g.ellipse(x0 + (x1 - x0) * cl(q / 48) + 4, y + 8, 7, 5, 0, 0, 7); g.fill(); }
    g.restore();
  }
  const t = tex(c); pageCache.set(key, t); return t;
}
function leatherTex() { const [c, g] = mkc(256, 360); g.fillStyle = '#141418'; g.fillRect(0, 0, 256, 360);
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(255,255,255,${0.02 + 0.03 * Math.random()})`; g.fillRect(Math.random() * 256, Math.random() * 360, 1.5, 1.5); }
  g.strokeStyle = 'rgba(200,200,210,.25)'; g.lineWidth = 3; g.setLineDash([8, 6]); g.strokeRect(12, 12, 232, 336);
  g.setLineDash([]); g.fillStyle = '#b8bcc6'; for (const [x, y] of [[0, 0], [256, 0], [0, 360], [256, 360]]) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + (x ? -34 : 34), y); g.lineTo(x, y + (y ? -34 : 34)); g.closePath(); g.fill(); }
  return tex(c); }
function grilleTex() { const [c, g] = mkc(128, 256); g.fillStyle = '#2a2c30'; g.fillRect(0, 0, 128, 256); g.strokeStyle = '#c9ced6'; g.lineWidth = 5;
  for (let y = 10; y < 256; y += 14) { g.beginPath(); g.moveTo(8, y); g.lineTo(120, y); g.stroke(); } return tex(c); }
export function plateTex(lines: [string, number, string][], o: {w?: number; h?: number; bg?: string; border?: string; glow?: boolean} = {}) {
  const W = o.w ?? 512, H = o.h ?? 160, [c, g] = mkc(W, H); g.fillStyle = o.bg ?? '#c99a3a'; g.fillRect(0, 0, W, H);
  if (o.border) { g.strokeStyle = o.border; g.lineWidth = Math.max(4, H * 0.05); g.strokeRect(g.lineWidth, g.lineWidth, W - 2 * g.lineWidth, H - 2 * g.lineWidth); }
  const tot = lines.reduce((a, l) => a + l[1], 0); let y = H * 0.5 - (tot * H * 0.36) / 2;
  for (const [t, k, col] of lines) { let fs = H * 0.36 * k; g.font = `900 ${fs}px ${FONT}`; while (g.measureText(t).width > W * 0.88 && fs > 8) { fs -= 2; g.font = `900 ${fs}px ${FONT}`; }
    g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; if (o.glow) { g.shadowColor = col; g.shadowBlur = fs * 0.4; } g.fillText(t, W / 2, y + fs * 0.5); y += H * 0.36 * k; }
  return tex(c);
}
function slipTex() { const [c, g] = mkc(128, 96); g.fillStyle = '#fbf8ee'; g.fillRect(0, 0, 128, 96); g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 2; g.strokeRect(1, 1, 126, 94);
  g.beginPath(); g.moveTo(0, 48); g.lineTo(128, 48); g.stroke(); g.fillStyle = '#16161a'; for (let i = 0; i < 4; i++) g.fillRect(14, 14 + i * 9, 60 + (i * 17) % 40, 3); return tex(c); }
function peelTex() { const [c, g] = mkc(256, 64); g.clearRect(0, 0, 256, 64); g.lineCap = 'round';
  g.strokeStyle = '#1a0c0c'; g.lineWidth = 30; g.beginPath(); g.moveTo(16, 40); g.bezierCurveTo(70, 4, 120, 62, 170, 22); g.quadraticCurveTo(210, 4, 240, 30); g.stroke();
  g.strokeStyle = '#d4262c'; g.lineWidth = 22; g.stroke(); g.strokeStyle = '#f4eed8'; g.lineWidth = 7; g.beginPath(); g.moveTo(24, 44); g.bezierCurveTo(72, 12, 120, 66, 168, 30); g.stroke(); return tex(c); }

// ---------- materials ----------
export type PM = ReturnType<typeof makePropMats>;
export function makePropMats() {
  const wd = (c: string, o: any = {}, rx = 1, ry = 1) => { const t = drawWood(c, o); t.repeat.set(rx, ry); return toon({map: t}); };
  return {
    brass: new THREE.MeshMatcapMaterial({matcap: drawMatcap('brass')}), chrome: new THREE.MeshMatcapMaterial({matcap: drawMatcap('chrome')}),
    gold: new THREE.MeshMatcapMaterial({matcap: drawMatcap('brass'), color: '#ffe7a0'}),
    leather: toon({map: leatherTex()}), leatherD: toon({color: '#0e0e12'}), pageL: new THREE.MeshBasicMaterial({map: pageTex('', 0, false, true)}),
    apple: toon({color: '#c92a2a'}, 1), appleHi: new THREE.MeshBasicMaterial({color: '#ff9a9a', transparent: true, opacity: 0.7, depthWrite: false}), leaf: toon({color: '#3f8a3a'}), stem: toon({color: '#4a2e1a'}),
    peel: new THREE.MeshBasicMaterial({map: peelTex(), transparent: true, depthWrite: false, alphaTest: 0.05}),
    ink: toon({color: '#16161a'}), rubber: toon({color: '#141416'}), redBand: toon({color: '#c92a2a'}), blueBand: toon({color: '#2a6ed0'}),
    mahogany: wd('#6a2a1a', {planks: 4, seed: 91}), mahoganyD: wd('#4a1c12', {planks: 2, seed: 92}), grille: toon({map: grilleTex()}),
    meterFace: new THREE.MeshBasicMaterial({color: '#f3ead2'}), needle: new THREE.MeshBasicMaterial({color: '#c92a2a'}),
    bulbRedOn: new THREE.MeshBasicMaterial({color: new THREE.Color(2.4, 0.35, 0.3), toneMapped: false}), bulbRedOff: toon({color: '#3a1414'}),
    bulbBlueOn: new THREE.MeshBasicMaterial({color: new THREE.Color(0.4, 1.1, 3.0), toneMapped: false}), bulbBlueOff: toon({color: '#141a2a'}),
    plateCity: new THREE.MeshBasicMaterial({map: plateTex([['CITY ANTENNA', 1, '#1a1208']], {bg: '#d9b45a', border: '#6a4a14'})}),
    plateBooth: new THREE.MeshBasicMaterial({map: plateTex([['BOOTH B ONLY', 1, '#1a1208']], {bg: '#d9b45a', border: '#6a4a14'})}),
    tagCity: new THREE.MeshBasicMaterial({map: plateTex([['CITY ANTENNA', 1, '#1a1208']], {w: 384, h: 128, bg: '#f3ead2', border: '#c92a2a'}), side: THREE.DoubleSide}),
    slip: new THREE.MeshBasicMaterial({map: slipTex(), side: THREE.DoubleSide}), slipGlow: new THREE.MeshBasicMaterial({color: new THREE.Color(1.6, 1.55, 1.4), toneMapped: false}),
    tubeGlass: new THREE.MeshBasicMaterial({color: '#cfe3f2', transparent: true, opacity: 0.16, depthWrite: false, side: THREE.DoubleSide}),
    wire: toon({color: '#b08a3a'}), sleeve: toon({color: VICTOR.main}), cuffW: toon({color: '#f7f3ea'}), cuffInk: new THREE.MeshBasicMaterial({color: '#0c0c10'}),
    cloth: toon({color: '#f3ead2'}),
  };
}
export const usePropMats = () => useMemo(() => makePropMats(), []);

// ---------- notebook ----------
/** origin = middle of the spine, lying flat (pages up, +x = right page, -z = top edge). open 0 = closed (cover lies on the right page) */
export const Notebook: React.FC<{m: PM; open?: number; text?: string; prog?: number; wet?: boolean; s?: number}> = ({m, open = 1, text = '', prog = 1, wet = false, s = 1}) => {
  const page = useMemo(() => new THREE.MeshBasicMaterial({map: pageTex(text, prog, wet)}), [text, Math.round(prog * 48), wet]);
  const ang = Math.PI * (1 - cl(open));   // front cover rotates about the spine (z axis) from lying on the right page to lying left
  return (<group scale={[s, s, s]}>
    {/* back cover (right, under the pages) + right page block */}
    <M m={m.leather} p={[NB.w / 2, 0.003, 0]} s={[NB.w + 0.008, 0.006, NB.h + 0.008]} />
    <M m={m.cloth} p={[NB.w / 2, 0.009, 0]} s={[NB.w, 0.006, NB.h]} sh={false} />
    <mesh geometry={plane} material={page} position={[NB.w / 2, 0.0125, 0]} rotation={[-Math.PI / 2, 0, 0]} scale={[NB.w, NB.h, 1]} />
    {/* spine */}
    <M m={m.leatherD} p={[0, 0.008, 0]} s={[0.012, 0.016, NB.h + 0.008]} />
    {/* front cover + left page block, hinged on the spine */}
    <group position={[0, 0.014, 0]} rotation={[0, 0, ang]}>
      <M m={m.leather} p={[-NB.w / 2, 0.003, 0]} s={[NB.w + 0.008, 0.006, NB.h + 0.008]} />
      {open > 0.02 && <><M m={m.cloth} p={[-NB.w / 2, -0.004, 0]} s={[NB.w, 0.005, NB.h]} sh={false} />
        <mesh geometry={plane} material={m.pageL} position={[-NB.w / 2, -0.0068, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[NB.w, NB.h, 1]} /></>}
      {/* an open notebook shows two white pages: the left page lies on the inside of the opened cover (turns face-down as it closes) */}
      {open > 0.5 && <mesh geometry={plane} material={m.pageL} position={[-NB.w / 2, 0.0072, 0]} rotation={[-Math.PI / 2, 0, 0]} scale={[NB.w - 0.006, NB.h - 0.006, 1]} />}
      {/* embossed silver corner clasps on the cover */}
      {[[-NB.w + 0.012, -NB.h / 2 + 0.012], [-NB.w + 0.012, NB.h / 2 - 0.012]].map(([x, z], i) => <M key={i} m={m.chrome} p={[x, 0.0068, z]} s={[0.02, 0.002, 0.02]} sh={false} />)}
    </group>
  </group>);
};
/** nib point on the right page for a writing progress (notebook-local coords) */
export const nibLocal = (prog: number): V3 => [PAGE_TEXT.x0 + (PAGE_TEXT.x1 - PAGE_TEXT.x0) * cl(prog), 0.013, -NB.h / 2 + PAGE_TEXT.y];

// ---------- gold fountain pen (origin = nib point, body along +y tilted by the parent) ----------
export const Pen: React.FC<{m: PM; s?: number}> = ({m, s = 1}) => (<group scale={[s, s, s]}>
  <mesh geometry={cyl} material={m.ink} position={[0, 0.012, 0]} scale={[0.0035, 0.024, 0.0035]} />
  <mesh geometry={new THREE.ConeGeometry(1, 1, 12)} material={m.gold} position={[0, 0.003, 0]} rotation={[Math.PI, 0, 0]} scale={[0.0042, 0.008, 0.0042]} />
  <mesh geometry={cyl} material={m.gold} position={[0, 0.07, 0]} scale={[0.0058, 0.09, 0.0058]} castShadow />
  <mesh geometry={cyl} material={m.ink} position={[0, 0.118, 0]} scale={[0.0062, 0.012, 0.0062]} />
  <mesh geometry={box} material={m.gold} position={[0.006, 0.1, 0]} scale={[0.0025, 0.04, 0.003]} />
</group>);

// ---------- apple / peel / slip ----------
export const Apple: React.FC<{m: PM; s?: number}> = ({m, s = 1}) => (<group scale={[s, s, s]}>
  <mesh geometry={sph} material={m.apple} scale={[0.052, 0.048, 0.052]} castShadow />
  <mesh geometry={sph} material={m.appleHi} position={[-0.02, 0.022, 0.035]} scale={[0.012, 0.008, 0.004]} />
  <mesh geometry={cyl} material={m.stem} position={[0, 0.054, 0]} rotation={[0, 0, 0.2]} scale={[0.003, 0.018, 0.003]} />
  <mesh geometry={sph} material={m.leaf} position={[0.014, 0.058, 0]} rotation={[0, 0, -0.6]} scale={[0.016, 0.004, 0.009]} />
</group>);
/** a curled peel lying on the carpet (flat decal + soft contact shadow) */
export const Peel: React.FC<{m: PM; p: V3; ry: number; s?: number}> = ({m, p, ry, s = 1}) => (<group position={p} rotation={[0, ry, 0]}>
  <mesh geometry={plane} material={m.peel} position={[0, 0.006, 0]} rotation={[-Math.PI / 2, 0, 0]} scale={[0.2 * s, 0.05 * s, 1]} renderOrder={3} />
</group>);
/** the folded complaint slip (origin = centre); glow = 0..1 inner light while it travels the glass chute */
export const Slip: React.FC<{m: PM; glow?: number; s?: number}> = ({m, glow = 0, s = 1}) => (<group scale={[s, s, s]}>
  <mesh geometry={box} material={glow > 0.5 ? m.slipGlow : m.slip} scale={[0.09, 0.006, 0.06]} castShadow />
</group>);

// ---------- ribbon microphone on its weighted floor stand (origin = floor) ----------
export const MIC_H = 1.28;
export const RibbonMic: React.FC<{m: PM; on?: number}> = ({m, on = 0}) => (<group>
  <mesh geometry={cyl} material={m.brass} position={[0, 0.02, 0]} scale={[0.17, 0.04, 0.17]} castShadow />
  <mesh geometry={cyl} material={m.ink} position={[0, 0.045, 0]} scale={[0.12, 0.012, 0.12]} />
  <mesh geometry={cyl} material={m.chrome} position={[0, MIC_H / 2, 0]} scale={[0.012, MIC_H, 0.012]} castShadow />
  {/* yoke + capsule (rounded pill with a grille) */}
  <group position={[0, MIC_H + 0.06, 0]}>
    <mesh geometry={box} material={m.chrome} position={[0, -0.05, 0]} scale={[0.15, 0.012, 0.02]} />
    {[-1, 1].map((sx) => <mesh key={sx} geometry={box} material={m.chrome} position={[sx * 0.07, 0.0, 0]} scale={[0.012, 0.1, 0.02]} />)}
    <mesh geometry={new THREE.CapsuleGeometry(0.055, 0.1, 8, 20)} material={m.chrome} scale={[1, 1, 0.75]} castShadow />
    <mesh geometry={plane} material={m.grille} position={[0, 0, 0.043]} scale={[0.07, 0.16, 1]} />
    <mesh geometry={box} material={on > 0.5 ? m.bulbRedOn : m.bulbRedOff} position={[0, -0.12, 0.02]} scale={[0.03, 0.014, 0.01]} />
  </group>
</group>);

// ---------- broadcast patchboard (origin = floor centre front, faces +z) ----------
export const PB = {W: 1.1, H: 1.35, D: 0.38, CITY: [-0.22, 1.08, 0.2] as V3, BOOTH: [-0.22, 0.78, 0.2] as V3, METER: [0.24, 1.08, 0.2] as V3, LAMP: [0.24, 0.78, 0.2] as V3, PORT: [0.5, 0.22, 0.2] as V3};
/** cityIn 1 = plugged; 0 = out (the plug is drawn by CablePlug in the hand); needle 0..1; booth lamp 0..1 */
export const Patchboard: React.FC<{m: PM; cityIn: number; needle: number; boothOn: number; cityLamp: number}> = ({m, cityIn, needle, boothOn, cityLamp}) => (<group>
  <M m={m.mahogany} p={[0, PB.H / 2, 0]} s={[PB.W, PB.H, PB.D]} />
  <M m={m.mahoganyD} p={[0, PB.H + 0.03, -0.02]} s={[PB.W + 0.06, 0.06, PB.D + 0.06]} />
  <M m={m.brass} p={[0, 0.93, PB.D / 2 + 0.004]} s={[PB.W - 0.12, 0.62, 0.008]} sh={false} />
  <M m={m.mahoganyD} p={[0, 0.93, PB.D / 2 + 0.01]} s={[PB.W - 0.18, 0.56, 0.006]} sh={false} />
  {/* labels */}
  <mesh geometry={plane} material={m.plateCity} position={[PB.CITY[0], PB.CITY[1] + 0.1, PB.D / 2 + 0.016]} scale={[0.34, 0.1, 1]} />
  <mesh geometry={plane} material={m.plateBooth} position={[PB.BOOTH[0], PB.BOOTH[1] - 0.1, PB.D / 2 + 0.016]} scale={[0.34, 0.1, 1]} />
  {/* sockets: red ring = city, blue ring = booth B */}
  {([[PB.CITY, m.redBand], [PB.BOOTH, m.blueBand]] as [V3, THREE.Material][]).map(([p, ring], i) => <group key={i} position={[p[0], p[1], PB.D / 2 + 0.014]}>
    <mesh geometry={cyl} material={ring} rotation={[Math.PI / 2, 0, 0]} scale={[0.05, 0.012, 0.05]} />
    <mesh geometry={cyl} material={m.ink} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.004]} scale={[0.022, 0.012, 0.022]} />
  </group>)}
  {/* booth B: its plug stays in (short loop of blue-banded cord down into the console) */}
  <group position={[PB.BOOTH[0], PB.BOOTH[1], PB.D / 2 + 0.03]}><mesh geometry={cyl} material={m.brass} rotation={[Math.PI / 2, 0, 0]} scale={[0.022, 0.05, 0.022]} />
    <mesh geometry={cyl} material={m.blueBand} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.035]} scale={[0.026, 0.02, 0.026]} /></group>
  <Cord m={m} a={[PB.BOOTH[0], PB.BOOTH[1], PB.D / 2 + 0.07]} b={[PB.PORT[0] - 0.06, PB.PORT[1], PB.D / 2 + 0.01]} sag={0.32} band={m.blueBand} />
  {/* city plug while still plugged in */}
  {cityIn > 0.5 && <group position={[PB.CITY[0], PB.CITY[1], PB.D / 2 + 0.03]}><Plug m={m} /></group>}
  {/* meter (city) + indicator lamps */}
  <group position={[PB.METER[0], PB.METER[1], PB.D / 2 + 0.016]}>
    <mesh geometry={circ} material={m.brass} scale={0.1} /><mesh geometry={circ} material={m.meterFace} position={[0, 0, 0.002]} scale={0.085} />
    <group position={[0, -0.06, 0.004]} rotation={[0, 0, 0.9 - 1.8 * cl(needle)]}><mesh geometry={box} material={m.needle} position={[0, 0.06, 0]} scale={[0.005, 0.12, 0.002]} /></group>
    <mesh geometry={sph} material={cityLamp > 0.5 ? m.bulbRedOn : m.bulbRedOff} position={[0.12, 0.05, 0.01]} scale={0.022} />
  </group>
  <mesh geometry={sph} material={boothOn > 0.5 ? m.bulbBlueOn : m.bulbBlueOff} position={[PB.LAMP[0], PB.LAMP[1], PB.D / 2 + 0.03]} scale={0.035} />
  <mesh geometry={plane} material={m.plateBooth} position={[PB.LAMP[0], PB.LAMP[1] - 0.1, PB.D / 2 + 0.016]} scale={[0.3, 0.085, 1]} />
  {/* cord port low on the right side: where the CITY ANTENNA cord comes out of the console */}
  <mesh geometry={cyl} material={m.brass} position={[PB.PORT[0], PB.PORT[1], PB.D / 2 + 0.01]} rotation={[Math.PI / 2, 0, 0]} scale={[0.035, 0.02, 0.035]} />
</group>);
/** brass jack plug: origin = tip at the socket face, body along +z (toward the operator) */
export const Plug: React.FC<{m: PM; tag?: boolean}> = ({m, tag}) => (<group>
  <mesh geometry={cyl} material={m.brass} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.025]} scale={[0.016, 0.05, 0.016]} />
  <mesh geometry={cyl} material={m.rubber} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.075]} scale={[0.024, 0.06, 0.024]} />
  <mesh geometry={cyl} material={m.redBand} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.06]} scale={[0.026, 0.014, 0.026]} />
  {tag && <mesh geometry={plane} material={m.tagCity} position={[0, -0.075, 0.11]} rotation={[0, 0, 0]} scale={[0.17, 0.057, 1]} />}
</group>);
/** a thick rubber cord from a to b hanging in a catenary-ish curve (sag below the lower end), continuous tube */
export const Cord: React.FC<{m: PM; a: V3; b: V3; sag?: number; band?: THREE.Material; r?: number; ctrl?: V3[]}> = ({m, a, b, sag = 0.3, band, r = 0.014, ctrl}) => {
  const key = [...a, ...b, sag, ...(ctrl ?? []).flat()].map((v) => v.toFixed(3)).join(',');
  const geo = useMemo(() => {
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), mid = A.clone().lerp(B, 0.5); mid.y = Math.min(A.y, B.y) - sag;
    const pts = ctrl ? [A, ...ctrl.map((c) => new THREE.Vector3(...c)), B] : [A, A.clone().lerp(mid, 0.5).setY((A.y + mid.y) / 2 - sag * 0.15), mid, B.clone().lerp(mid, 0.5).setY((B.y + mid.y) / 2 - sag * 0.15), B];
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'centripetal'), 64, r, 10, false);
  }, [key]);
  return <mesh geometry={geo} material={band && false ? band : m.rubber} castShadow />;
};

// ---------- pneumatic glass chute (brass collars on a glass tube) ----------
export const Chute: React.FC<{m: PM; a: V3; b: V3; r?: number}> = ({m, a, b, r = 0.085}) => {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), L = d.length(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
  const n = Math.max(2, Math.round(L / 0.35));
  return (<group position={A.clone().lerp(B, 0.5)} quaternion={q}>
    <mesh geometry={cyl} material={m.tubeGlass} scale={[r, L, r]} renderOrder={4} />
    {Array.from({length: n + 1}, (_, i) => <mesh key={i} geometry={cyl} material={m.brass} position={[0, -L / 2 + (L * i) / n, 0]} scale={[r * 1.18, 0.04, r * 1.18]} castShadow />)}
    {[-1, 1].map((sx) => <mesh key={sx} geometry={cyl} material={m.brass} position={[sx * r * 0.9, 0, 0]} scale={[0.008, L, 0.008]} />)}
  </group>);
};
export const Basket: React.FC<{m: PM}> = ({m}) => (<group>
  <mesh geometry={cyl} material={m.brass} position={[0, 0.42, 0]} scale={[0.05, 0.84, 0.05]} castShadow />
  <mesh geometry={cyl} material={m.brass} position={[0, 0.02, 0]} scale={[0.2, 0.04, 0.2]} castShadow />
  <group position={[0, 0.9, 0]}>
    <mesh geometry={cyl} material={m.brass} position={[0, -0.06, 0]} scale={[0.16, 0.012, 0.16]} />
    <mesh geometry={new THREE.TorusGeometry(1, 0.06, 8, 32)} material={m.brass} rotation={[Math.PI / 2, 0, 0]} position={[0, 0.06, 0]} scale={0.22} castShadow />
    {Array.from({length: 14}, (_, i) => { const a = (i / 14) * Math.PI * 2; return <mesh key={i} geometry={cyl} material={m.wire} position={[Math.cos(a) * 0.19, 0, Math.sin(a) * 0.19]} rotation={[Math.sin(a) * 0.2, 0, -Math.cos(a) * 0.2]} scale={[0.005, 0.13, 0.005]} />; })}
  </group>
</group>);

// ---------- flat-lay hand insert for overhead macros (lies in the horizontal plane; +x = toward the fingers) ----------
/** a 2D cut-out hand + emerald sleeve + white cuff (with the ink smudge) lying flat, seen from above. origin = the grip point */
export const HandInsert: React.FC<{m: PM; kind?: 'fist' | 'open'; sleeveLen?: number}> = ({m, kind = 'fist', sleeveLen = 0.45}) => {
  // show style: stick arm + round ink hand (same read as the rigs), a crisp white cuff band at the wrist with the ink smudge
  const R = 0.028, cuffX = -R - 0.018;
  const inkB = useMemo(() => new THREE.MeshBasicMaterial({color: '#1c1a24'}), []);   // unlit: the limb ink must read black under the desk lamp, as on the rigs
  return (<group rotation={[-Math.PI / 2, 0, 0]}>
    {kind === 'fist'
      ? <><mesh geometry={circ} material={inkB} position={[0, 0, 0.004]} scale={R} /><mesh geometry={circ} material={inkB} position={[0.012, R * 0.85, 0.004]} scale={[0.016, 0.011, 1]} /></>
      : <><mesh geometry={circ} material={inkB} position={[0.006, 0, 0.004]} scale={[R * 1.15, R * 1.3, 1]} /><mesh geometry={circ} material={inkB} position={[0.012, R * 1.25, 0.004]} scale={[0.024, 0.012, 1]} /></>}
    <mesh geometry={plane} material={inkB} position={[cuffX - 0.01 - sleeveLen / 2, 0, 0.001]} scale={[sleeveLen, 0.03, 1]} />
    <mesh geometry={plane} material={inkB} position={[cuffX, 0, 0.002]} scale={[0.034, 0.058, 1]} />
    <mesh geometry={plane} material={m.cuffW} position={[cuffX, 0, 0.003]} scale={[0.026, 0.05, 1]} />
    <mesh geometry={circ} material={m.cuffInk} position={[cuffX + 0.002, 0.012, 0.004]} scale={[0.009, 0.012, 1]} />
    <mesh geometry={circ} material={m.chrome} position={[cuffX - 0.004, -0.016, 0.004]} scale={0.005} />
  </group>);
};
/** the white shirt cuff with the black ink smudge + silver cufflink, as a camera-facing sprite at a wrist (2D rig shots) */
export const CuffSprite: React.FC<{m: PM; s?: number}> = ({m, s = 1}) => (<group scale={[s, s, s]}>
  <mesh geometry={plane} material={m.ink} scale={[0.05, 0.066, 1]} />
  <mesh geometry={plane} material={m.cuffW} position={[0, 0, 0.001]} scale={[0.04, 0.056, 1]} />
  <mesh geometry={circ} material={m.cuffInk} position={[0.004, 0.01, 0.002]} scale={[0.012, 0.015, 1]} />
  <mesh geometry={circ} material={m.chrome} position={[-0.008, -0.018, 0.002]} scale={0.006} />
</group>);
