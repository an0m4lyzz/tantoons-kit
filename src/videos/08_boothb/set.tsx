// Tantoons ep.7 "Booth B": sets (radio hall, Booth B + hallway, Grandma's bakery), held props parented to hand anchors,
// the slip on the chutes, and the 2D overlays (grade per act, CLOSED stamp, stopwatch wipe, iris, EARLIER, clue numbers,
// speed lines, captions in Sentence case with keyword colours).
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {getInputProps} from 'remotion';
import {lookToon} from '../../engine/look/look';
import {drawMatcap, drawWood} from '../../engine/look/draw';
import {charPts, viewOf} from '../../engine/camera/camera';
import type {V3} from '../../engine/core/clock';
import {WORDS, CAPS} from './timeline';
import {stage, type Stage, SPLIT, FINALE} from './stage';
import {H, BO, BR, BK, BKS, bo, bk, feederTop} from './places';
import {usePropMats, type PM, M, box, cyl, sph, plane, circ, tex, plateTex, FONT, cl, sm, Notebook, nibLocal, Pen, Apple, Peel, Slip, RibbonMic, Patchboard, PB, Plug, Cord, Chute, Basket, HandInsert, CuffSprite} from './props';
const toon = lookToon;
type P = {d: SD; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod?: any};
export const ALT = (() => { try { return !!(getInputProps() as any).alt; } catch { return false; } })();   // second pass: the Victor half of the split screens
export const AUDIO: {voice: string | null; bed: string | null} = {voice: '08_boothb/voice.wav', bed: null};
export const FX_LAMPS: [number, number, number][] = [];
export const FX_SHAFTS: [number, number][] = [];
export const NO_MOOD_PRACTICALS = true;
export const NIGHT = {sun: '#5d6f95', amb: '#2a2f45', sky: '#2c3350', ground: '#1a1b24', rim: '#9fb4dc', fog: '#14151d', tint: '#c9ccd8'};

// ---------- canvas art ----------
const mkc = (w: number, h: number): [HTMLCanvasElement, CanvasRenderingContext2D] => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')!]; };
const R = (s: number) => { let k = s; return () => ((k = (k * 16807) % 2147483647) / 2147483647); };
function drawTerrazzo() { const [c, g] = mkc(512, 512), r = R(5);
  for (let y = 0; y < 2; y++) for (let x = 0; x < 2; x++) { g.fillStyle = (x + y) % 2 ? '#1c2a26' : '#e6dcc4'; g.fillRect(x * 256, y * 256, 256, 256); }
  for (let i = 0; i < 2600; i++) { const x = r() * 512, y = r() * 512, dark = ((x < 256) !== (y < 256)); g.fillStyle = dark ? `rgba(230,220,196,${0.12 + r() * 0.2})` : `rgba(40,50,46,${0.1 + r() * 0.18})`; g.fillRect(x, y, 2 + r() * 3, 2 + r() * 3); }
  g.strokeStyle = '#b8954a'; g.lineWidth = 5; g.strokeRect(0, 0, 512, 512); g.beginPath(); g.moveTo(256, 0); g.lineTo(256, 512); g.moveTo(0, 256); g.lineTo(512, 256); g.stroke(); return tex(c, true); }
function drawFluted() { const [c, g] = mkc(512, 512); g.fillStyle = '#4a2716'; g.fillRect(0, 0, 512, 512);
  for (let x = 0; x < 512; x += 32) { const gr = g.createLinearGradient(x, 0, x + 32, 0); gr.addColorStop(0, '#2c160c'); gr.addColorStop(0.35, '#6a3a20'); gr.addColorStop(0.7, '#5a301a'); gr.addColorStop(1, '#2c160c'); g.fillStyle = gr; g.fillRect(x, 0, 32, 512); }
  g.fillStyle = 'rgba(255,200,120,.06)'; for (let y = 0; y < 512; y += 7) g.fillRect(0, y, 512, 1); return tex(c, true); }
function drawCarpet() { const [c, g] = mkc(256, 256); g.fillStyle = '#3a1218'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(201,154,58,.35)'; g.lineWidth = 3;
  for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(128, 20 + i * 8); g.lineTo(236 - i * 8, 128); g.lineTo(128, 236 - i * 8); g.lineTo(20 + i * 8, 128); g.closePath(); g.stroke(); } return tex(c, true); }
function drawBokeh() { const [c, g] = mkc(512, 512), r = R(9); const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#120f14'); gr.addColorStop(1, '#2a1e18'); g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 26; i++) { const x = r() * 512, y = 260 + r() * 220, rad = 14 + r() * 26, gl = g.createRadialGradient(x, y, 0, x, y, rad); const warm = r() > 0.3; gl.addColorStop(0, warm ? 'rgba(255,210,140,.75)' : 'rgba(200,220,255,.7)'); gl.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gl; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill(); }
  return tex(c); }
function drawSilhouette(hat: 'bowler' | 'none' | 'slick') { const [c, g] = mkc(256, 320); g.clearRect(0, 0, 256, 320); g.fillStyle = 'rgba(8,6,10,.92)';
  g.beginPath(); g.ellipse(128, 300, 110, 80, 0, Math.PI, 0); g.fill(); g.beginPath(); g.ellipse(128, 150, 52, 58, 0, 0, 7); g.fill();
  if (hat === 'bowler') { g.beginPath(); g.ellipse(128, 104, 80, 14, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(128, 92, 50, 40, 0, Math.PI, 0); g.fill(); }
  if (hat === 'slick') { g.beginPath(); g.moveTo(74, 130); g.quadraticCurveTo(110, 70, 184, 104); g.lineTo(180, 128); g.closePath(); g.fill(); }
  return tex(c); }
function drawBread() { const [c, g] = mkc(512, 256), r = R(17); g.fillStyle = '#5a3a24'; g.fillRect(0, 0, 512, 256); g.fillStyle = '#8a5a34'; g.fillRect(0, 150, 512, 14); g.fillRect(0, 230, 512, 14);
  for (let row = 0; row < 2; row++) for (let i = 0; i < 7; i++) { const x = 40 + i * 70 + r() * 8, y = 120 + row * 80; g.fillStyle = '#2a1408'; g.beginPath(); g.ellipse(x, y, 32, 20, 0, 0, 7); g.fill(); g.fillStyle = ['#d99a4a', '#e2b060', '#c9843a'][i % 3]; g.beginPath(); g.ellipse(x, y - 2, 29, 17, 0, 0, 7); g.fill();
    g.strokeStyle = 'rgba(255,240,200,.6)'; g.lineWidth = 3; for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(x + k * 10 - 5, y - 10); g.lineTo(x + k * 10 + 5, y + 4); g.stroke(); } }
  return tex(c); }
function drawAwning() { const [c, g] = mkc(1024, 256); for (let x = 0; x < 1024; x += 64) { g.fillStyle = (x / 64) % 2 ? '#f6ecd6' : '#3f7a78'; g.fillRect(x, 0, 64, 256); }
  g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(0, 200, 1024, 56); g.fillStyle = '#3f7a78'; g.fillRect(60, 40, 904, 130); g.strokeStyle = '#f2d48a'; g.lineWidth = 8; g.strokeRect(72, 52, 880, 106);
  let fs = 92; g.font = `900 ${fs}px ${FONT}`; while (g.measureText("GRANDMA'S BAKERY").width > 820) { fs -= 2; g.font = `900 ${fs}px ${FONT}`; }
  g.fillStyle = '#fff6dc'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText("GRANDMA'S BAKERY", 512, 106); return tex(c); }
function drawSignFace(txt: string, col: string) { const [c, g] = mkc(256, 128); g.fillStyle = '#f6ecd6'; g.fillRect(0, 0, 256, 128); g.strokeStyle = col; g.lineWidth = 10; g.strokeRect(6, 6, 244, 116);
  g.fillStyle = col; g.font = `900 64px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 128, 68); return tex(c); }
function drawClosedShadow() { const [c, g] = mkc(512, 256); g.clearRect(0, 0, 512, 256); g.fillStyle = 'rgba(10,10,20,.55)'; g.fillRect(56, 40, 400, 176);
  g.globalCompositeOperation = 'destination-out'; g.font = `900 96px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('CLOSED?', 256, 132); return tex(c); }
function drawOnAir(on: boolean) { const [c, g] = mkc(512, 160); g.fillStyle = on ? '#3a0606' : '#1a0a0a'; g.fillRect(0, 0, 512, 160); g.strokeStyle = on ? '#ffcf8a' : '#6a4a2a'; g.lineWidth = 10; g.strokeRect(8, 8, 496, 144);
  g.font = `900 100px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; if (on) { g.shadowColor = '#ff3a2a'; g.shadowBlur = 30; } g.fillStyle = on ? '#ff5a46' : '#4a1c18'; g.fillText('ON AIR', 256, 84); return tex(c); }
function drawSky() { const [c, g] = mkc(256, 256); const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#9cc6e8'); gr.addColorStop(1, '#fde6b8'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return tex(c); }
function drawBrick() { const [c, g] = mkc(256, 256), r = R(3); g.fillStyle = '#d8c9a8'; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 32) for (let x = (y / 32) % 2 ? -32 : 0; x < 256; x += 64) { const v = r(); g.fillStyle = `rgb(${150 + v * 40},${70 + v * 20},${48 + v * 14})`; g.fillRect(x + 3, y + 3, 58, 26); } return tex(c, true); }
function drawStreet() { const [c, g] = mkc(256, 256), r = R(8); g.fillStyle = '#8a8478'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 1200; i++) { g.fillStyle = `rgba(0,0,0,${r() * 0.08})`; g.fillRect(r() * 256, r() * 256, 2, 2); }
  g.strokeStyle = 'rgba(40,36,30,.35)'; g.lineWidth = 3; for (let x = 0; x <= 256; x += 128) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); } for (let y = 0; y <= 256; y += 128) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); } return tex(c, true); }
function drawGlow(col: string) { const [c, g] = mkc(128, 128); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return tex(c); }
function drawBeam() { const [c, g] = mkc(64, 256); const v = g.createLinearGradient(0, 0, 0, 256); v.addColorStop(0, 'rgba(255,255,255,.85)'); v.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = v; g.fillRect(0, 0, 64, 256);
  g.globalCompositeOperation = 'destination-in'; const h = g.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, 'rgba(0,0,0,0)'); h.addColorStop(0.5, 'rgba(0,0,0,1)'); h.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = h; g.fillRect(0, 0, 64, 256); return tex(c); }

// ---------- set materials ----------
function makeSetMats() {
  const terr = drawTerrazzo(); terr.repeat.set(7, 6);
  const flute = drawFluted(); flute.repeat.set(10, 3);
  const carpet = drawCarpet(); carpet.repeat.set(6, 1.2);
  const brick = drawBrick(); brick.repeat.set(5, 3);
  const street = drawStreet(); street.repeat.set(8, 4);
  const wd = (cc: string, o: any = {}, rx = 1, ry = 1) => { const t = drawWood(cc, o); t.repeat.set(rx, ry); return toon({map: t}); };
  const add = (map: THREE.Texture, o = 1) => new THREE.MeshBasicMaterial({map, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending, fog: false});
  return {
    terrazzo: toon({map: terr}, 1), fluted: toon({map: flute}), walnut: wd('#5a3420', {planks: 6, seed: 81}, 2, 1), walnutD: wd('#3a1e10', {planks: 3, seed: 82}), ceiling: toon({color: '#120d0c'}),
    brassM: new THREE.MeshMatcapMaterial({matcap: drawMatcap('brass')}), smoke: new THREE.MeshBasicMaterial({color: '#0d0f14', transparent: true, opacity: 0.72, depthWrite: false, side: THREE.DoubleSide}),
    boothIn: toon({color: '#120c0a'}), silA: new THREE.MeshBasicMaterial({map: drawSilhouette('bowler'), transparent: true, depthWrite: false}),
    silB: new THREE.MeshBasicMaterial({map: drawSilhouette('slick'), transparent: true, depthWrite: false}), silC: new THREE.MeshBasicMaterial({map: drawSilhouette('none'), transparent: true, depthWrite: false}),
    letters: ['A', 'B', 'C'].map((L) => new THREE.MeshBasicMaterial({map: plateTex([[L, 2.2, '#ffd98a']], {w: 256, h: 256, bg: 'rgba(0,0,0,0)', glow: true}), transparent: true, toneMapped: false, depthWrite: false})),
    onAirOn: new THREE.MeshBasicMaterial({map: drawOnAir(true), toneMapped: false}), onAirOff: new THREE.MeshBasicMaterial({map: drawOnAir(false)}),
    lampGreen: new THREE.MeshBasicMaterial({color: new THREE.Color(0.25, 1.6, 0.6), toneMapped: false}), shadeGreen: new THREE.MeshBasicMaterial({color: new THREE.Color(0.1, 0.62, 0.3), toneMapped: false, side: THREE.DoubleSide}), lampAmber: new THREE.MeshBasicMaterial({color: new THREE.Color(1.6, 1.05, 0.45), toneMapped: false}),
    glowG: add(drawGlow('rgba(90,255,150,1)'), 0.55), glowA: add(drawGlow('rgba(255,190,110,1)'), 0.45), glowW: add(drawGlow('rgba(255,240,220,1)'), 0.4),
    beam: add(drawBeam(), 0.11), beamWarm: add(drawBeam(), 0.08),
    boards: wd('#4a2c1a', {planks: 8, seed: 83}, 2, 2), carpet: toon({map: carpet}), wallpaper: toon({color: '#4a2a22'}), bokeh: new THREE.MeshBasicMaterial({map: drawBokeh(), fog: false}),
    door: wd('#5a3420', {planks: 3, seed: 84, vertical: true}), plaqueB: new THREE.MeshBasicMaterial({map: plateTex([['BOOTH B', 1.2, '#1a1208']], {w: 384, h: 128, bg: '#d9b45a', border: '#6a4a14'})}),
    radio: wd('#6a3a1e', {planks: 2, seed: 85}), cloth: toon({color: '#c9a874'}),
    brick: toon({map: brick}), trim: toon({color: '#2f5a58'}), street: toon({map: street}), walk: toon({color: '#b9b0a0'}), sky: new THREE.MeshBasicMaterial({map: drawSky(), fog: false}),
    bread: new THREE.MeshBasicMaterial({map: drawBread()}), awning: toon({map: drawAwning()}), winGlass: new THREE.MeshBasicMaterial({color: '#fff3dc', transparent: true, opacity: 0.12, depthWrite: false}),
    signOpen: new THREE.MeshBasicMaterial({map: drawSignFace('OPEN', '#2f7a4a')}), signClosed: new THREE.MeshBasicMaterial({map: drawSignFace('CLOSED', '#b8322a')}),
    closedShadow: new THREE.MeshBasicMaterial({map: drawClosedShadow(), transparent: true, depthWrite: false}), stoop: toon({color: '#8a7a68'}),
  };
}
type SM = ReturnType<typeof makeSetMats>;
export type SD = SM & {pm: PM};
export const useSetData = () => { const m = useMemo(() => makeSetMats(), []), pm = usePropMats(); return useMemo(() => Object.assign(m, {pm}) as SD, [m, pm]); };

// ---------- the radio hall ----------
const Hall: React.FC<{d: SD; st: Stage; f: number}> = ({d, st, f}) => {
  const pm = d.pm, [x0, x1, z0, z1] = H.FLOOR, warm = st.hallLight;
  return (<group>
    <M m={d.terrazzo} p={[(x0 + x1) / 2, -0.05, (z0 + z1) / 2]} s={[x1 - x0, 0.1, z1 - z0]} sh={false} />
    <M m={d.fluted} p={[0, 4.5, H.BACK_Z - 0.1]} s={[14, 9, 0.2]} sh={false} />
    {[-1, 1].map((sx) => <M key={sx} m={d.fluted} p={[sx * 7.1, 4.5, 1.4]} s={[0.2, 9, 11.2]} sh={false} />)}
    <M m={d.ceiling} p={[0, 8.6, 1.4]} s={[14.4, 0.2, 11.2]} sh={false} />
    {/* mezzanine slab with a brass Art Deco fascia and rail */}
    <M m={d.walnutD} p={[0, H.MEZ_Y - H.MEZ_T / 2, (H.BACK_Z + H.MEZ_Z) / 2]} s={[9.4, H.MEZ_T, H.MEZ_Z - H.BACK_Z]} />
    <M m={d.brassM} p={[0, H.MEZ_Y - H.MEZ_T / 2, H.MEZ_Z + 0.01]} s={[9.4, 0.05, 0.03]} sh={false} />
    <M m={d.brassM} p={[0, H.MEZ_Y + 0.92, H.MEZ_Z]} s={[9.4, 0.04, 0.04]} />
    {Array.from({length: 19}, (_, i) => <M key={i} m={d.brassM} p={[-4.5 + i * 0.5, H.MEZ_Y + 0.46, H.MEZ_Z]} s={[0.025, 0.92, 0.025]} sh={false} />)}
    {/* booths A B C */}
    {H.BOOTH_X.map((bx, i) => { const w = H.BOOTH_W, y0 = H.MEZ_Y, y1 = H.MEZ_Y + H.BOOTH_H, lamp = st.lamps[i];
      return (<group key={i}>
        <M m={d.boothIn} p={[bx, (y0 + y1) / 2, (H.BACK_Z + H.GLASS_Z) / 2 - 0.02]} s={[w - 0.08, H.BOOTH_H, H.GLASS_Z - H.BACK_Z - 0.04]} sh={false} />
        {[-1, 1].map((sx) => <M key={sx} m={d.walnut} p={[bx + sx * w / 2, (y0 + y1) / 2, (H.BACK_Z + H.GLASS_Z) / 2]} s={[0.12, H.BOOTH_H + 0.1, H.GLASS_Z - H.BACK_Z]} />)}
        <M m={d.walnut} p={[bx, y1 + 0.08, (H.BACK_Z + H.GLASS_Z) / 2]} s={[w + 0.12, 0.16, H.GLASS_Z - H.BACK_Z]} />
        {/* desk lamp glow + seated silhouette behind the smoked glass */}
        <mesh geometry={plane} material={i === 1 ? d.glowG : d.glowA} position={[bx - 0.45, y0 + 1.0, H.GLASS_Z - 0.6]} scale={1.3 * lamp} />
        <mesh geometry={sph} material={i === 1 ? d.lampGreen : d.lampAmber} position={[bx - 0.45, y0 + 0.92, H.GLASS_Z - 0.55]} scale={[0.14 * (0.4 + 0.6 * lamp), 0.06, 0.08]} />
        <mesh geometry={plane} material={[d.silA, d.silB, d.silC][i]} position={[bx + 0.15, y0 + 0.95, H.GLASS_Z - 0.75]} scale={[0.95, 1.2, 1]} />
        <mesh geometry={plane} material={d.smoke} position={[bx, (y0 + y1) / 2, H.GLASS_Z]} scale={[w - 0.1, H.BOOTH_H - 0.05, 1]} renderOrder={5} />
        <M m={d.brassM} p={[bx, y0 + 0.02, H.GLASS_Z + 0.02]} s={[w, 0.05, 0.05]} sh={false} /><M m={d.brassM} p={[bx, y1 - 0.02, H.GLASS_Z + 0.02]} s={[w, 0.05, 0.05]} sh={false} />
        <mesh geometry={plane} material={d.letters[i]} position={[bx, y1 + 0.55, H.GLASS_Z + 0.05]} scale={0.62} />
        {/* feeder: the booth's slot in the slab -> glass pipe to the merge */}
        <Chute m={pm} a={feederTop(i)} b={H.MERGE} r={0.075} />
        <mesh geometry={cyl} material={pm.brass} position={feederTop(i)} scale={[0.11, 0.08, 0.11]} />
      </group>); })}
    {/* the one central chute + brass spout + catch basket */}
    <Chute m={pm} a={H.MERGE} b={[H.CHUTE_OUT[0], H.CHUTE_OUT[1] + 0.06, H.MERGE[2]]} r={0.095} />
    <mesh geometry={sph} material={pm.brass} position={H.MERGE} scale={0.13} />
    <group position={[H.CHUTE_OUT[0], H.CHUTE_OUT[1], H.MERGE[2]]}><mesh geometry={cyl} material={pm.brass} rotation={[-0.55, 0, 0]} position={[0, -0.02, 0.08]} scale={[0.1, 0.24, 0.1]} castShadow /></group>
    <group position={H.BASKET}><Basket m={pm} /></group>
    {/* ON AIR sign on two chains over the mic */}
    <group position={H.ONAIR}>
      <M m={pm.brass} s={[1.08, 0.34, 0.1]} /><mesh geometry={plane} material={st.onAir > 0.5 ? d.onAirOn : d.onAirOff} position={[0, 0, 0.052]} scale={[1.0, 0.31, 1]} />
      {[-0.42, 0.42].map((x) => <M key={x} m={pm.chrome} p={[x, 3.0, 0]} s={[0.012, 5.7, 0.012]} sh={false} />)}
      {st.onAir > 0.5 && <mesh geometry={plane} material={d.glowW} position={[0, 0, 0.1]} scale={[2.2, 0.9, 1]} />}
    </group>
    <group position={H.MIC}><RibbonMic m={pm} on={st.onAir} /></group>
    <group position={H.PATCH} rotation={[0, H.PATCH_RY, 0]}><Patchboard m={pm} cityIn={st.plugK > 0 ? 0 : st.patch.cityIn} needle={st.patch.needle} boothOn={st.patch.boothOn} cityLamp={st.patch.cityLamp} /></group>
    {/* volumetric beams: cool broadcast spot on the mic; warm studio wash in act 4 */}
    <mesh geometry={plane} material={d.beam} position={[H.MIC[0] + 0.3, 3.3, H.MIC[2] - 0.2]} rotation={[0, 0.3, 0.28]} scale={[1.4, 6.6, 1]} />
    {warm > 0.02 && [-3, 0, 3].map((x) => <mesh key={x} geometry={plane} material={d.beamWarm} position={[x, 4.4, 0.2]} rotation={[0, 0, -0.22]} scale={[2.0, 8, 1]} />)}
  </group>);
};
const HallLights: React.FC<{st: Stage}> = ({st}) => { const w = st.hallLight;
  return (<>
    <spotLight position={[H.MIC[0] + 1.0, 6.8, H.MIC[2] + 0.6]} target-position={[H.MIC[0] + 0.3, 0, H.MIC[2]]} angle={0.34} penumbra={0.6} intensity={140 * (1 - 0.5 * w)} distance={14} decay={1.6} color={'#e6f0ff'} castShadow shadow-bias={-0.0004} />
    {H.BOOTH_X.map((bx, i) => <pointLight key={i} position={[bx - 0.45, H.MEZ_Y + 1.05, H.GLASS_Z - 0.4]} intensity={(i === 1 ? 3.2 : 2.0) * st.lamps[i]} distance={3.5} decay={1.6} color={i === 1 ? '#7dffb0' : '#ffbe78'} />)}
    <pointLight position={[0, 2.6, -2.0]} intensity={6} distance={6} decay={1.5} color={'#ffb070'} />
    <pointLight position={[H.PATCH[0] + 0.4, 2.2, H.PATCH[2] + 1.2]} intensity={5 + 10 * w} distance={6} decay={1.5} color={w > 0.5 ? '#ffd9a0' : '#ff9a5a'} />
    {w > 0.02 && <><ambientLight intensity={0.9 * w} color={'#ffe2b8'} /><pointLight position={[0, 6, 3]} intensity={40 * w} distance={18} decay={1.2} color={'#ffd9a0'} /></>}
  </>);
};

// ---------- Booth B interior + hallway ----------
const Booth: React.FC<{d: SD; st: Stage}> = ({d, st}) => {
  const pm = d.pm, w = BR.X1 - BR.X0, cx = (BR.X0 + BR.X1) / 2, lampB = st.lamps[1];
  const hinge = BR.DOOR_X - BR.DOOR_W / 2;
  return (<group position={BO}>
    <M m={d.boards} p={[cx, -0.05, (BR.Z0 + BR.Z1) / 2]} s={[w, 0.1, BR.Z1 - BR.Z0]} sh={false} />
    <M m={d.ceiling} p={[cx, BR.H + 0.05, (BR.Z0 + BR.Z1) / 2]} s={[w, 0.1, BR.Z1 - BR.Z0]} sh={false} />
    {[BR.X0, BR.X1].map((x, i) => <M key={i} m={d.walnut} p={[x, BR.H / 2, (BR.Z0 + BR.Z1) / 2]} s={[0.1, BR.H, BR.Z1 - BR.Z0]} sh={false} />)}
    {/* door wall with the doorway */}
    <M m={d.walnut} p={[(BR.X0 + hinge) / 2, BR.H / 2, BR.Z0]} s={[hinge - BR.X0, BR.H, 0.1]} sh={false} />
    <M m={d.walnut} p={[(hinge + BR.DOOR_W + BR.X1) / 2, BR.H / 2, BR.Z0]} s={[BR.X1 - hinge - BR.DOOR_W, BR.H, 0.1]} sh={false} />
    <M m={d.walnut} p={[BR.DOOR_X, (BR.DOOR_H + BR.H) / 2, BR.Z0]} s={[BR.DOOR_W, BR.H - BR.DOOR_H, 0.1]} sh={false} />
    <group position={[hinge, 0, BR.Z0 + 0.03]} rotation={[0, -1.45 * cl(st.door), 0]}>
      <M m={d.door} p={[BR.DOOR_W / 2, BR.DOOR_H / 2, 0]} s={[BR.DOOR_W - 0.02, BR.DOOR_H - 0.02, 0.05]} />
      <mesh geometry={sph} material={pm.brass} position={[BR.DOOR_W - 0.1, 1.0, -0.04]} scale={0.03} />
      <mesh geometry={plane} material={d.plaqueB} position={[BR.DOOR_W / 2, 1.5, -0.028]} rotation={[0, Math.PI, 0]} scale={[0.36, 0.12, 1]} />
    </group>
    {/* the BOOTH B plaque on the hallway side of the frame */}
    <mesh geometry={plane} material={d.plaqueB} position={[hinge - 0.3, 1.45, BR.Z0 - 0.056]} rotation={[0, Math.PI, 0]} scale={[0.4, 0.13, 1]} />
    <mesh geometry={plane} material={d.plaqueB} position={[hinge - 0.32, 0.34, BR.Z0 - 0.056]} rotation={[0, Math.PI, 0]} scale={[0.42, 0.14, 1]} />   {/* low brass sign by the door (floor-level macro) */}
    {/* smoked window onto the studio (bokeh lights below) */}
    <mesh geometry={plane} material={d.bokeh} position={[cx, 1.2, BR.Z1 + 1.6]} rotation={[0, Math.PI, 0]} scale={[w * 2.2, 2.6, 1]} />
    <mesh geometry={plane} material={d.smoke} position={[cx, 1.35, BR.Z1]} scale={[w - 0.1, 1.5, 1]} renderOrder={5} />
    <M m={d.walnut} p={[cx, 0.3, BR.Z1]} s={[w, 0.6, 0.1]} sh={false} /><M m={d.walnut} p={[cx, BR.H - 0.05, BR.Z1]} s={[w, 0.2, 0.1]} sh={false} />
    {/* desk + chair */}
    <group position={BR.DESK}>
      <M m={pm.mahogany} p={[0, BR.DESK_H - 0.025, 0]} s={[BR.DESK_W, 0.05, BR.DESK_D]} />
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([a, b], i) => <M key={i} m={pm.mahoganyD} p={[a * (BR.DESK_W / 2 - 0.05), (BR.DESK_H - 0.05) / 2, b * (BR.DESK_D / 2 - 0.05)]} s={[0.05, BR.DESK_H - 0.05, 0.05]} />)}
      <M m={pm.mahoganyD} p={[0, BR.DESK_H / 2, -BR.DESK_D / 2 + 0.02]} s={[BR.DESK_W - 0.1, BR.DESK_H - 0.12, 0.03]} />
    </group>
    {/* green banker's lamp */}
    <group position={BR.LAMP}>
      <mesh geometry={cyl} material={pm.brass} position={[0, 0.012, 0]} scale={[0.07, 0.024, 0.07]} /><mesh geometry={cyl} material={pm.brass} position={[0, 0.16, 0]} scale={[0.01, 0.3, 0.01]} />
      <mesh geometry={new THREE.CylinderGeometry(0.03, 0.11, 0.08, 20, 1, true, 0, Math.PI)} material={(d as any).shadeGreen} position={[0, 0.32, 0.02]} rotation={[Math.PI / 2 - 0.2, 0, Math.PI / 2]} scale={[1, 1, 1]} />
      <mesh geometry={plane} material={d.glowG} position={[0, 0.3, 0.06]} scale={0.9 * lampB} />
    </group>
    {/* tabletop radio speaker (pulled out of the hook's over-the-desk lens, where it would sit in the foreground) */}
    <group position={BR.RADIO} visible={!(st.things as any).noRadio}>
      <M m={d.radio} p={[0, 0.13, 0]} s={[0.26, 0.26, 0.16]} /><mesh geometry={circ} material={d.cloth} position={[0, 0.15, 0.081]} scale={0.085} />
      <mesh geometry={cyl} material={pm.brass} position={[0.08, 0.05, 0.085]} rotation={[Math.PI / 2, 0, 0]} scale={[0.018, 0.012, 0.018]} />
    </group>
    {/* brass chute slot on the desk corner (pipe B starts below the floor) */}
    <group position={BR.SLOT} visible={!(st.things as any).noRadio}><M m={pm.brass} p={[0, 0.05, 0]} s={[0.14, 0.1, 0.1]} /><M m={pm.ink} p={[0, 0.101, 0]} s={[0.1, 0.002, 0.012]} sh={false} /></group>
    {st.notebookDesk && <group position={BR.NOTE}><Notebook m={pm} open={st.notebookDesk.open} text={st.notebookDesk.text} prog={st.notebookDesk.prog} wet={st.notebookDesk.wet} /></group>}
    {/* hallway behind the door wall */}
    <M m={d.carpet} p={[cx, -0.045, (BR.Z0 + BR.HALL_Z0) / 2]} s={[w + 4, 0.09, BR.Z0 - BR.HALL_Z0]} sh={false} />
    <M m={d.wallpaper} p={[cx, BR.H / 2, BR.HALL_Z0]} s={[w + 4, BR.H, 0.1]} sh={false} />
    <M m={d.ceiling} p={[cx, BR.H + 0.05, (BR.Z0 + BR.HALL_Z0) / 2]} s={[w + 4, 0.1, BR.Z0 - BR.HALL_Z0]} sh={false} />
    {[-1.6, 2.6].map((x) => <group key={x} position={[x, 1.65, BR.HALL_Z0 + 0.07]}><mesh geometry={sph} material={d.lampAmber} scale={[0.06, 0.08, 0.04]} /><mesh geometry={plane} material={d.glowA} position={[0, 0, 0.05]} scale={0.8} /></group>)}
    <pointLight position={[0.5, 1.7, BR.Z0 - 1.1]} intensity={3} distance={4} decay={1.6} color={'#ffbe78'} />
    {st.peels && [[-0.12, -0.25, 0.4], [0.12, -0.42, -0.9], [-0.28, -0.55, 2.1]].map(([dx, dz, ry], i) => <Peel key={i} m={pm} p={[hinge - 0.2 + dx, 0, BR.Z0 + dz - 0.12]} ry={ry} s={0.9 + 0.1 * i} />)}
  </group>);
};

// ---------- Grandma's bakery ----------
const Bakery: React.FC<{d: SD; st: Stage}> = ({d, st}) => {
  const fz = BKS.FACADE_Z, sign = st.sign.k;
  return (<group position={BK}>
    <mesh geometry={plane} material={d.sky} position={[0, 4, -9]} scale={[40, 14, 1]} />
    <M m={d.street} p={[0, -0.05, 4]} s={[30, 0.1, 10]} sh={false} /><M m={d.walk} p={[0, 0.03, fz + 1.4]} s={[30, 0.06, 2.8]} sh={false} />
    <M m={d.brick} p={[0, 2.2, fz - 0.15]} s={[9, 4.4, 0.3]} sh={false} />
    <M m={d.trim} p={[BKS.WIN[0], BKS.WIN[1], fz + 0.02]} s={[BKS.WIN_W + 0.16, BKS.WIN_H + 0.16, 0.06]} />
    <mesh geometry={plane} material={d.bread} position={[BKS.WIN[0], BKS.WIN[1], fz + 0.05]} scale={[BKS.WIN_W, BKS.WIN_H, 1]} />
    {st.closedShadow > 0.01 && <mesh geometry={plane} material={d.closedShadow} position={[BKS.WIN[0] + 0.9 - 0.9 * st.closedShadow, BKS.WIN[1] + 0.05, fz + 0.065]} scale={[1.4, 0.7, 1]} />}
    <mesh geometry={plane} material={d.winGlass} position={[BKS.WIN[0], BKS.WIN[1], fz + 0.07]} scale={[BKS.WIN_W, BKS.WIN_H, 1]} />
    {/* door (open) with the hanging two-sided sign */}
    <M m={d.trim} p={[BKS.DOOR_X, BKS.DOOR_H / 2, fz + 0.02]} s={[BKS.DOOR_W + 0.14, BKS.DOOR_H + 0.07, 0.06]} />
    <M m={d.boothIn} p={[BKS.DOOR_X, BKS.DOOR_H / 2, fz + 0.03]} s={[BKS.DOOR_W - 0.04, BKS.DOOR_H - 0.04, 0.02]} sh={false} />
    <group position={[BKS.DOOR_X - BKS.DOOR_W / 2 + 0.02, 0, fz + 0.06]} rotation={[0, 0.95, 0]}>
      <M m={d.trim} p={[BKS.DOOR_W / 2, BKS.DOOR_H / 2, 0]} s={[BKS.DOOR_W - 0.04, BKS.DOOR_H - 0.04, 0.05]} />
      <mesh geometry={plane} material={d.winGlass} position={[BKS.DOOR_W / 2, 1.25, 0.03]} scale={[0.5, 0.7, 1]} />
      <group position={[BKS.DOOR_W / 2, 1.32, 0.05]} rotation={[0, Math.PI * sign, 0]}>
        <mesh geometry={plane} material={d.signClosed} position={[0, 0, 0.004]} scale={[0.34, 0.17, 1]} />
        <mesh geometry={plane} material={d.signOpen} position={[0, 0, -0.004]} rotation={[0, Math.PI, 0]} scale={[0.34, 0.17, 1]} />
        <M m={d.brassM} p={[0, 0.14, 0]} s={[0.004, 0.1, 0.004]} sh={false} />
      </group>
    </group>
    <M m={d.stoop} p={[BKS.DOOR_X, 0.05, fz + 0.3]} s={[BKS.DOOR_W + 0.3, 0.1, 0.5]} />
    {/* awning */}
    <mesh geometry={plane} material={d.awning} position={[0.15, 2.55, fz + 0.45]} rotation={[-0.55, 0, 0]} scale={[3.9, 1.05, 1]} castShadow />
    <directionalLight position={[BK[0] + 4, 7, 6]} target-position={BK} intensity={2.2} color={'#ffe2b0'} castShadow />
    <ambientLight intensity={0.5} color={'#ffe6c4'} />
  </group>);
};

// ---------- the overhead flat-lay insert on Booth B's desk ----------
const NOTE_RY = 0;   // the notebook's top edge points away from Victor (he sits on the window side, facing -z): it reads upright for him
const noteWorld = () => new THREE.Vector3(...bo(BR.NOTE[0], BR.NOTE[1], BR.NOTE[2]));
/** notebook-local -> world for the desk notebook */
const deskLocal = (l: V3) => new THREE.Vector3(...l).applyAxisAngle(new THREE.Vector3(0, 1, 0), NOTE_RY).add(noteWorld());
const Insert: React.FC<{d: SD; st: Stage; f: number}> = ({d, st, f}) => {
  const pm = d.pm, ins = st.insert!;
  const nib = deskLocal(nibLocal(ins.kind === 'write' ? ins.prog : 1));
  const jitter = ins.kind === 'write' && ins.prog > 0 && ins.prog < 1 ? 0.004 * Math.sin(f * 2.1) : 0;
  // the hand sits on the pen (pen tilted back toward the writer's side, +z = Victor's side of the desk)
  const penDir = new THREE.Vector3(0.3, 0.7, 0.6).normalize(), grip = nib.clone().addScaledVector(penDir, 0.15).add(new THREE.Vector3(0, 0.02 + jitter, 0));
  const slamHand = deskLocal([0.075, 0.03 + ins.hand[1], 0.0]);
  return (<group>
    <group position={noteWorld()} rotation={[0, NOTE_RY, 0]}><Notebook m={pm} open={ins.open} text={ins.text} prog={ins.kind === 'write' ? ins.prog : 1} wet={ins.wet} /></group>
    {ins.apple && <group position={deskLocal([-0.22, 0.05, 0.05]).toArray()}><Apple m={pm} /></group>}
    {ins.kind === 'write' && <>
      <group position={nib} quaternion={new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), penDir)}><Pen m={pm} s={1.35} /></group>
      <group position={grip} rotation={[0, Math.PI / 2 + 0.35, 0]}><HandInsert m={pm} kind="fist" /></group>
    </>}
    {ins.kind === 'slam' && <group position={slamHand} rotation={[0, Math.PI / 2 + 0.2, 0]}><HandInsert m={pm} kind="open" /></group>}
  </group>);
};

// ---------- hand anchors ----------
const handAt = (st: Stage, who: string, hand: 'R' | 'L', f: number, cam: THREE.Vector3, vel: (THREE.Vector3 | null)[], fz = 0.05) => {
  const i = st.people.findIndex((q) => q.who === who); if (i < 0) return null;
  const c = st.people[i], q = charPts(c, f, cam, vel[i]), v = viewOf(c, cam, vel[i]);
  const h = (hand === 'L' ? q.handL : q.handR).clone(), toCam = new THREE.Vector3(cam.x - c.p[0], 0, cam.z - c.p[2]).normalize();
  return {h: h.add(toCam.clone().multiplyScalar(fz)), toCam, yaw: Math.atan2(cam.x - c.p[0], cam.z - c.p[2]), c, q, view: v.view};
};
const qFacing = (yaw: number, tiltX = 0) => new THREE.Quaternion().setFromEuler(new THREE.Euler(tiltX, yaw, 0, 'YXZ'));
/** apple position for its mode (hand anchor + gravity) */
function applePos(st: Stage, f: number, cam: THREE.Vector3, vel: (THREE.Vector3 | null)[]): THREE.Vector3 | null {
  const a = st.apple; if (!a) return null;
  if (a.mode === 'desk') return new THREE.Vector3(...bo(BR.DESK[0] - 0.4, BR.DESK_H + 0.05, BR.DESK[2] + 0.1));
  const h = handAt(st, a.who ?? 'victor', 'R', f, cam, vel, 0.07); if (!h) return null;
  const palm = h.h.clone().add(new THREE.Vector3(0, 0.07, 0));
  if (a.mode === 'hand') return palm;
  if (a.mode === 'toss' || a.mode === 'freeze') { const u = cl(a.u ?? 0), hgt = 0.42 * 4 * u * (1 - u); return palm.clone().add(new THREE.Vector3(0, hgt, 0)); }
  if (a.mode === 'drop') {   // free fall from the palm, two bounces on the floor (y = radius), drifting toward the camera side
    const t = a.u ?? 0, y0 = palm.y, r = 0.05, g = 9.8, tf = Math.sqrt(2 * (y0 - r) / g), v1 = 0.45 * g * tf, t2 = 2 * v1 / g, v2 = 0.4 * v1, t3 = 2 * v2 / g;
    let y = r; if (t < tf) y = y0 - 0.5 * g * t * t; else if (t < tf + t2) { const u = t - tf; y = r + v1 * u - 0.5 * g * u * u; } else if (t < tf + t2 + t3) { const u = t - tf - t2; y = r + v2 * u - 0.5 * g * u * u; }
    const drift = Math.min(t, tf + t2 + t3) * 0.35; return new THREE.Vector3(palm.x + h.toCam.x * drift * 0.4 + 0.12 * drift, y, palm.z + h.toCam.z * drift);
  }
  return null;
}
/** the slip's position on the chutes / in a hand */
function slipPos(st: Stage, f: number, cam: THREE.Vector3, vel: (THREE.Vector3 | null)[]): {p: THREE.Vector3; glow: number} | null {
  const s = st.slip; if (!s) return null;
  const A = new THREE.Vector3(...feederTop(1)), Mg = new THREE.Vector3(...H.MERGE), O = new THREE.Vector3(H.CHUTE_OUT[0], H.CHUTE_OUT[1] + 0.06, H.MERGE[2]);
  const basket = new THREE.Vector3(H.BASKET[0], H.BASKET_TOP - 0.06, H.BASKET[2]);
  if (s.seg === 'B') return {p: A.clone().lerp(Mg, s.u * s.u), glow: 1};
  if (s.seg === 'centre') return {p: Mg.clone().lerp(O, s.u), glow: 1};
  const hh = s.who ? handAt(st, s.who, 'R', f, cam, vel, 0.06) : null, end = hh ? hh.h.clone().add(new THREE.Vector3(0, 0.03, 0)) : basket;
  if (s.seg === 'out') { const p = O.clone().lerp(end, s.u); p.y += 0.12 * Math.sin(s.u * Math.PI) * 0.5; return {p, glow: s.u < 0.3 ? 1 : 0}; }
  return {p: end, glow: 0};
}

export const SetBefore: React.FC<P> = ({d, st, f}) => (<>
  <Hall d={d} st={st} f={f} />{st.place === 'hall' && <HallLights st={st} />}
  <Booth d={d} st={st} />
  <Bakery d={d} st={st} />
</>);

export const SetAfter: React.FC<P> = ({d, st, cam, f, vel}) => {
  const pm = d.pm;
  const items: React.ReactNode[] = [];
  if (st.place === 'insert' && st.insert) items.push(<Insert key="ins" d={d} st={st} f={f} />);
  if (st.place === 'booth' || st.place === 'insert') items.push(<pointLight key="bl" position={bo(BR.LAMP[0], BR.LAMP[1] + 0.35, BR.LAMP[2] + 0.25)} intensity={(st.grade === 'duel' ? 1.2 : 2.4) * st.lamps[1]} distance={3} decay={1.5} color={'#8dffb8'} />);
  if (st.place === 'booth' && st.door > 0.05) items.push(<pointLight key="dl" position={bo(BR.DOOR_X, 1.6, BR.Z0 - 0.7)} intensity={9 * st.door} distance={5} decay={1.4} color={'#fff2dc'} />);
  if (st.grade === 'duel' && (st.place === 'booth' || st.place === 'insert')) items.push(<pointLight key="cr" position={bo(BR.SEAT[0] + 0.9, 1.4, BR.SEAT[2] - 1.0)} intensity={6} distance={4} decay={1.5} color={'#ff3a3a'} />);
  if (st.grade === 'duel' && st.place === 'hall') items.push(<pointLight key="cb" position={[H.MIC[0] - 0.8, 2.0, H.MIC[2] + 1.6]} intensity={14} distance={6} decay={1.5} color={'#3a7cff'} />);
  // held props
  st.held.forEach((it, i) => {
    const h = handAt(st, it.who, it.hand, f, cam, vel, it.item === 'notebook' ? 0.06 : 0.05); if (!h) return;
    const face = qFacing(h.yaw);
    const faceC = (it as any).face === 'cam' ? qFacing(Math.atan2(cam.x - h.h.x, cam.z - h.h.z)) : face;   // 'cam': the held page is turned to the lens (the reveal)
    const toC = (it as any).face === 'cam' ? new THREE.Vector3(cam.x - h.h.x, 0, cam.z - h.h.z).normalize().multiplyScalar(0.12) : new THREE.Vector3();   // in front of the body plane, never behind the head
    if (it.item === 'notebook') items.push(<group key={'h' + i} position={h.h.clone().add(new THREE.Vector3(0, 0.1, 0)).add(toC)} quaternion={faceC}>
      <group rotation={[Math.PI / 2 - 0.15, 0, 0]} position={[0, 0, 0]}><group position={[0, 0, 0]}><Notebook m={pm} open={it.open ?? 1} text={it.text} prog={it.prog ?? 1} wet={it.wet} s={1.45} /></group></group></group>);
    if (it.item === 'slip') items.push(<group key={'h' + i} position={h.h.clone().add(new THREE.Vector3(0, 0.05, 0))} quaternion={it.face === 'up' ? undefined : faceC}><group rotation={it.face === 'up' ? [0, h.yaw, 0] : [Math.PI / 2, 0, 0.2]}><Slip m={pm} s={1.4} /></group></group>);
    if (it.item === 'pen') items.push(<group key={'h' + i} position={h.h} quaternion={face}><group rotation={[0.3, 0, -0.5]} position={[0, -0.03, 0.01]}><Pen m={pm} s={1.2} /></group></group>);
  });
  // apple
  const ap = applePos(st, f, cam, vel); if (ap) items.push(<group key="apple" position={ap}><Apple m={pm} s={1.1} /></group>);
  // the unplugged CITY ANTENNA plug: jack -> hand, always on its continuous cord back to the console port
  if (st.plugK > 0 && st.place === 'hall') {
    const pt = new THREE.Object3D(); pt.position.set(...H.PATCH); pt.rotation.y = H.PATCH_RY; pt.updateMatrixWorld();
    const jack = new THREE.Vector3(PB.CITY[0], PB.CITY[1], PB.D / 2 + 0.03).applyMatrix4(pt.matrixWorld), port = new THREE.Vector3(PB.PORT[0], PB.PORT[1], PB.D / 2 + 0.02).applyMatrix4(pt.matrixWorld);
    const hh = st.held.find((q) => q.item === 'plug'), h = hh ? handAt(st, hh.who, hh.hand, f, cam, vel, 0.06) : null;
    const pos = h ? jack.clone().lerp(h.h, st.plugK) : jack; const yaw = h ? h.yaw : H.PATCH_RY;
    const tail = pos.clone().add(new THREE.Vector3(Math.sin(yaw) * 0.13, -0.06, Math.cos(yaw) * 0.13));
    items.push(<group key="plug" position={pos} quaternion={qFacing(yaw, h ? -0.9 * st.plugK : 0)}><Plug m={pm} tag={!!hh?.tag} /></group>);
    items.push(<Cord key="cord" m={pm} a={tail.toArray() as V3} b={port.toArray() as V3} sag={0.35 + 0.25 * (1 - st.plugK)} r={0.016} />);
  }
  // slip on the chutes
  const sp = slipPos(st, f, cam, vel); if (sp && !st.held.some((q) => q.item === 'slip')) items.push(<group key="slip" position={sp.p} rotation={[0.4, 0.3, 0.2]}><Slip m={pm} glow={sp.glow} /></group>);
  // Victor's inked cuff (camera-facing, at his right wrist) whenever he is on screen in a front view
  { const vi = st.people.findIndex((q) => q.who === 'victor'); if (vi >= 0) { const h = handAt(st, 'victor', 'R', f, cam, vel, 0.035);
      if (h && h.view !== 'back') { const toSh = h.q.shoulders.clone().sub(h.h).setY(0).normalize(), w = h.h.clone().addScaledVector(toSh, 0.055).add(new THREE.Vector3(0, -0.02, 0));
        items.push(<group key="cuff" position={w} quaternion={qFacing(h.yaw)}><CuffSprite m={pm} s={1.15} /></group>); } } }
  return <>{items}</>;
};

// ---------- 2D overlays ----------
const GRADE_CSS: Record<Stage['grade'], string> = {noir: 'contrast(1.06) saturate(0.95)', flash: 'sepia(0.32) saturate(0.78) contrast(1.02)', duel: 'contrast(1.12) saturate(1.08)', warm: 'saturate(1.08) brightness(1.06)', bakery: 'saturate(1.05)'};
export const filterAt = (f: number) => GRADE_CSS[stage(f).grade];
const Speed: React.FC<{w: number; h: number; k: number; f: number; col: string}> = ({w, h, k, f, col}) => {
  const n = 36, lines = Array.from({length: n}, (_, i) => { const a = (i / n) * Math.PI * 2 + 0.07 * Math.sin(f * 0.7 + i), r0 = Math.min(w, h) * (0.3 + 0.08 * ((i * 7 + f) % 5) / 5), r1 = Math.hypot(w, h);
    return <line key={i} x1={w / 2 + Math.cos(a) * r0} y1={h * 0.45 + Math.sin(a) * r0} x2={w / 2 + Math.cos(a) * r1} y2={h * 0.45 + Math.sin(a) * r1} stroke={col} strokeWidth={(i % 3 === 0 ? 3 : 1.5) * w / 540} strokeOpacity={0.35 * k} />; });
  return <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>{lines}</svg>;
};
export const Overlay: React.FC<{f: number; width: number; height: number}> = ({f, width: W, height: Hh}) => {
  const st = stage(f), k = W / 1080, T = f / 30, nodes: React.ReactNode[] = [];
  if (st.grade === 'flash') nodes.push(<div key="sep" style={{position: 'absolute', inset: 0, background: 'rgba(216,196,158,.14)', mixBlendMode: 'multiply'}} />,
    <div key="vig" style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 55%, rgba(20,14,8,.26) 100%)'}} />);
  if (st.grade === 'duel' && !st.split) nodes.push(<div key="duel" style={{position: 'absolute', inset: 0, background: st.place === 'hall' ? 'rgba(36,123,160,.16)' : 'rgba(201,42,42,.17)', mixBlendMode: 'screen'}} />);
  if (st.split) {   // this pass is one half of the split: cool (Boater, main pass) or crimson (Victor, alt pass); the slash is drawn in both
    const col = ALT ? 'rgba(155,27,48,.30)' : 'rgba(29,91,121,.30)';
    nodes.push(<div key="tint" style={{position: 'absolute', inset: 0, background: col, mixBlendMode: 'multiply'}} />);
    if (ALT) nodes.push(<Speed key="sp" w={W} h={Hh} k={0.7} f={f} col="#ffd0d0" />);
    nodes.push(<svg key="slash" width={W} height={Hh} style={{position: 'absolute', inset: 0}}><line {...SLASH(W, Hh)} stroke="#fff" strokeWidth={9 * k} /></svg>);
  }
  if (st.speed > 0 && !st.split) nodes.push(<Speed key="sp2" w={W} h={Hh} k={st.speed} f={f} col="#ffe0e0" />);
  if (st.stamp >= 0) { const u = st.stamp, sc = u < 0.12 ? 1.9 - 0.9 * sm(u / 0.12) : 1, sh = u < 0.25 ? 6 * Math.sin(u * 90) * (1 - u / 0.25) : 0;
    nodes.push(<div key="stamp" style={{position: 'absolute', left: '50%', top: '40%', transform: `translate(-50%,-50%) translate(${sh * k}px,0) rotate(-12deg) scale(${sc})`, border: `${12 * k}px solid #c92a2a`, borderRadius: 18 * k,
      padding: `${10 * k}px ${40 * k}px`, color: '#c92a2a', fontFamily: FONT, fontSize: 150 * k, letterSpacing: 8 * k, opacity: 0.92, mixBlendMode: 'multiply'}}>CLOSED</div>); }
  if (st.watch >= 0) { const u = st.watch, ticks = Math.min(10, Math.floor(u * 10) + 1), r = 300 * k, a = -Math.PI / 2 + (ticks / 10) * Math.PI * 2;
    nodes.push(<div key="wbg" style={{position: 'absolute', inset: 0, background: `rgba(12,10,8,${0.75 * (1 - sm((u - 0.75) / 0.25))})`}} />,
      <svg key="watch" width={W} height={Hh} style={{position: 'absolute', inset: 0, opacity: 1 - sm((u - 0.8) / 0.2)}}>
        <circle cx={W / 2} cy={Hh * 0.42} r={r} fill="#f3ead2" stroke="#c99a3a" strokeWidth={22 * k} />
        <rect x={W / 2 - 30 * k} y={Hh * 0.42 - r - 70 * k} width={60 * k} height={50 * k} fill="#c99a3a" />
        {Array.from({length: 10}, (_, i) => { const b = -Math.PI / 2 + (i / 10) * Math.PI * 2; return <line key={i} x1={W / 2 + Math.cos(b) * r * 0.78} y1={Hh * 0.42 + Math.sin(b) * r * 0.78} x2={W / 2 + Math.cos(b) * r * 0.92} y2={Hh * 0.42 + Math.sin(b) * r * 0.92} stroke={i < ticks ? '#c92a2a' : '#1a1208'} strokeWidth={14 * k} />; })}
        <line x1={W / 2} y1={Hh * 0.42} x2={W / 2 + Math.cos(a) * r * 0.85} y2={Hh * 0.42 + Math.sin(a) * r * 0.85} stroke="#1a1208" strokeWidth={12 * k} strokeLinecap="round" />
        <text x={W / 2} y={Hh * 0.42 + r * 0.42} textAnchor="middle" fontFamily={FONT} fontSize={120 * k} fill="#1a1208">{ticks}s</text></svg>); }
  if (st.iris > 0 && st.iris < 1) nodes.push(<div key="iris" style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 50% 40%, rgba(0,0,0,0) ${st.iris * 75}%, #000 ${st.iris * 75 + 2}%)`}} />);
  if (st.earlier > 0) nodes.push(<div key="earlier" style={{position: 'absolute', left: W * 0.12, top: Hh * 0.165, opacity: st.earlier, border: `${6 * k}px solid #e8d8b0`, padding: `${6 * k}px ${22 * k}px`, color: '#f3e6c4', fontFamily: FONT, fontSize: 58 * k, letterSpacing: 10 * k, background: 'rgba(40,28,16,.45)'}}>EARLIER</div>);
  if (st.clues > 0) nodes.push(<div key="clues" style={{position: 'absolute', right: W * 0.17, top: Hh * 0.165, display: 'flex', gap: 14 * k}}>{[1, 2, 3].map((n) => {
    const on = n <= st.clues, done = (st.place === 'booth' && n === 1) || (n <= 2 && T >= 45.42 && T < 48.46 && n === 2) || (n === 3 && T >= 47.0 && T < 48.46) || (T >= 48.46 && T < 51.4);
    return <div key={n} style={{width: 64 * k, height: 64 * k, borderRadius: 32 * k, border: `${5 * k}px solid #c99a3a`, background: done ? '#c99a3a' : 'rgba(30,20,10,.5)', color: done ? '#1a1208' : '#f3e6c4', fontFamily: FONT, fontSize: 38 * k, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: on ? 1 : 0.25}}>{n}</div>; })}</div>);
  return <>{nodes}</>;
};
/** the 65-degree slash (white) from upper-right to lower-left, shared by both passes and the compositor */
export const SLASH = (W: number, Hh: number) => { const cx = W * 0.5, cy = Hh * 0.47, a = (65 * Math.PI) / 180, L = Hh; return {x1: cx + Math.cos(a) * L, y1: cy - Math.sin(a) * L, x2: cx - Math.cos(a) * L, y2: cy + Math.sin(a) * L}; };

// ---------- captions: Sentence case, 2-3 words, ivory + black stroke at 72 %, keyword colours ----------
const HL: [string[], string][] = [
  [['black', 'notebook'], '#FF595E'], [['This', 'street', 'is', 'rotten.'], '#FF595E'], [['Just', 'as', 'planned.'], '#FF595E'],
  [['one', 'man...'], '#F4C430'], [['ten', 'seconds,'], '#F4C430'], [['Go', 'ahead,'], '#5BC0EB'], [['unplugged'], '#F4C430'],
];
/** word index -> colour (phrases matched in order; "This street is rotten." only inside Victor's line, "Booth B." only in the last line) */
const WCOL: (string | null)[] = (() => { const out: (string | null)[] = WORDS.map(() => null);
  for (const [ph, col] of HL) for (let i = 0; i + ph.length <= WORDS.length; i++) if (ph.every((w, j) => WORDS[i + j][0] === w)) { for (let j = 0; j < ph.length; j++) out[i + j] = col; break; }
  for (let i = WORDS.length - 2; i >= 0; i--) if (WORDS[i][0] === 'Booth' && WORDS[i + 1][0] === 'B.') { out[i] = out[i + 1] = '#5BC0EB'; break; }
  return out; })();
export const Caption: React.FC<{f: number; width: number; height: number}> = ({f, width, height}) => {
  const t = f / 30; let ci = -1;
  for (let i = 0; i < CAPS.length; i++) if (WORDS[CAPS[i][0]][1] <= t) ci = i;
  if (ci < 0 || t >= FINALE) return null;
  const [a, b] = CAPS[ci], end = WORDS[b][2] + 0.6, next = CAPS[ci + 1] ? WORDS[CAPS[ci + 1][0]][1] : 1e9;
  if (t > Math.min(end, next)) return null;
  const k = width / 1080, u = cl((t - WORDS[a][1]) / 0.09), pop = 0.86 + 0.14 * (1 - Math.pow(1 - u, 3)) + 0.04 * Math.sin(u * Math.PI);
  return (<div style={{position: 'absolute', left: 0, right: 0, top: height * 0.72, transform: `translateY(-50%) scale(${pop})`, textAlign: 'center', fontFamily: FONT, fontSize: 76 * k, lineHeight: 1.1,
    letterSpacing: 0.5 * k, WebkitTextStroke: `${8 * k}px #000`, paintOrder: 'stroke fill', textShadow: `0 ${4 * k}px 0 rgba(0,0,0,.55)`, padding: `0 ${90 * k}px`}}>
    {WORDS.slice(a, b + 1).map((w, i) => <span key={i} style={{color: WCOL[a + i] ?? '#FFFDF5'}}>{(i ? ' ' : '') + w[0].replace(/["\u201c\u201d]/g, '')}</span>)}
  </div>);
};
void SPLIT; void BKS; void BO;
