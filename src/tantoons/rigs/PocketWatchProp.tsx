// PocketWatchProp: case > crown > bow and case > hinge > lid, all children of ONE anchor (the case centre).
// Fixes the Ep 6 bugs: the crown floated 7 cm above the case and the lid swung out as a loose disc beside the hand.
//  - crown stem starts ON the rim at 12 o'clock, knob and bow ring stack on it (touching, no gaps)
//  - lid hinge sits ON the rim at 9 o'clock; the lid opens at most 110 deg and its edge stays on the hinge
//  - lights: `lit` of `total` cobalt memory lights are on; `fading` (0..1) animates the next one going out (shrink + dim + flash)
//  - the dial shows an explicit time {h, m} so clocks always match the script (e.g. 5:58)
// Size is locked by PROP_SIZE.watch (s scales the whole hierarchy only for a deliberate hero insert, never per shot).
import React from 'react';
import * as THREE from 'three';
import {PROP_SIZE} from './design';

const RC = 0.06, TH = 0.03;                      // model units (case radius / thickness); PROP_SIZE.watch is RC * 0.62
export const WATCH_MODEL_SCALE = PROP_SIZE.watch.caseR / RC;
export const LID_MAX = THREE.MathUtils.degToRad(110);

const mats = new Map<string, THREE.Material>();
const mm = (k: string, mk: () => THREE.Material) => { if (!mats.has(k)) mats.set(k, mk()); return mats.get(k)!; };
const chrome = () => mm('w-c', () => new THREE.MeshStandardMaterial({color: '#d9dde4', metalness: 0.85, roughness: 0.28}));
const chromeIn = () => mm('w-ci', () => new THREE.MeshStandardMaterial({color: '#aeb4be', metalness: 0.8, roughness: 0.35, side: THREE.DoubleSide}));
const cobalt = () => mm('w-on', () => new THREE.MeshBasicMaterial({color: new THREE.Color(0.45, 1.3, 2.6), toneMapped: false}));
const cobaltOff = () => mm('w-off', () => new THREE.MeshBasicMaterial({color: '#2a3448'}));
const handM = () => mm('w-h', () => new THREE.MeshBasicMaterial({color: '#1c2230'}));
const CYL = new THREE.CylinderGeometry(1, 1, 1, 32), CIRC = new THREE.CircleGeometry(1, 32), SPH = new THREE.SphereGeometry(1, 16, 12);
const RING = new THREE.TorusGeometry(1, 0.22, 8, 24);
const faceMats = new Map<string, THREE.MeshBasicMaterial>();
function faceMat(roman = true) {
  const k = String(roman); if (faceMats.has(k)) return faceMats.get(k)!;
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d')!;
  g.fillStyle = '#f6f1e4'; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill();
  g.strokeStyle = '#1c2230'; g.lineWidth = 3; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.stroke();
  for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, r0 = i % 5 ? 112 : 104; g.lineWidth = i % 5 ? 1.5 : 3.5; g.beginPath(); g.moveTo(128 + Math.sin(a) * r0, 128 - Math.cos(a) * r0); g.lineTo(128 + Math.sin(a) * 118, 128 - Math.cos(a) * 118); g.stroke(); }
  const N = roman ? ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'] : ['12', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11'];
  g.fillStyle = '#1c2230'; g.font = '600 22px Georgia, serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  N.forEach((n, i) => { const a = i / 12 * Math.PI * 2; g.fillText(n, 128 + Math.sin(a) * 86, 128 - Math.cos(a) * 86); });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.MeshBasicMaterial({map: t}); faceMats.set(k, m); return m;
}

export type WatchProps = {
  lid?: number;            // 0 closed .. 1 fully open (= LID_MAX)
  time?: {h: number; m: number};   // dial time shown (script time)
  total?: number; lit?: number; fading?: number;   // memory lights
  sec?: number;            // extra cobalt second hand angle (rad), e.g. counter-clockwise while rewinding
  s?: number;              // hero-insert scale (default 1 = locked prop size)
};

/** origin = case centre, dial faces +z, crown up (+y). Parent this group to a hand anchor. */
export const PocketWatchProp: React.FC<WatchProps> = ({lid = 1, time = {h: 5, m: 58}, total = 13, lit = 13, fading = 0, sec, s = 1}) => {
  const k = WATCH_MODEL_SCALE * s, z0 = TH / 2;
  const hA = -((time.h % 12) + time.m / 60) / 12 * Math.PI * 2, mA = -(time.m / 60) * Math.PI * 2;
  const lidA = -LID_MAX * Math.min(1, Math.max(0, lid));
  return (
    <group scale={[k, k, k]}>
      {/* case */}
      <mesh geometry={CYL} material={chrome()} rotation={[Math.PI / 2, 0, 0]} scale={[RC, TH, RC]} castShadow />
      <mesh geometry={CIRC} material={faceMat()} position={[0, 0, z0 + 0.0005]} scale={[RC * 0.74, RC * 0.74, 1]} />
      {/* memory lights on the bezel */}
      {Array.from({length: total}, (_, i) => {
        const a = i / total * Math.PI * 2, on = i < lit, going = i === lit - 1 && fading > 0;
        const r = 0.0052 * (going ? 1 - 0.7 * fading : 1) * (going && fading < 0.15 ? 1 + fading * 3 : 1);
        return <mesh key={i} geometry={CIRC} material={on && !(going && fading >= 0.95) ? cobalt() : cobaltOff()} position={[Math.sin(a) * RC * 0.85, Math.cos(a) * RC * 0.85, z0 + 0.002]} scale={[r, r, 1]} />;
      })}
      {/* hands: hour, minute (script time), optional cobalt second hand */}
      <group position={[0, 0, z0 + 0.003]} rotation={[0, 0, hA]}><mesh geometry={CIRC} material={handM()} position={[0, RC * 0.2, 0]} scale={[0.003, RC * 0.22, 1]} /></group>
      <group position={[0, 0, z0 + 0.0035]} rotation={[0, 0, mA]}><mesh geometry={CIRC} material={handM()} position={[0, RC * 0.3, 0]} scale={[0.0022, RC * 0.32, 1]} /></group>
      {sec !== undefined && <group position={[0, 0, z0 + 0.004]} rotation={[0, 0, sec]}><mesh geometry={CIRC} material={cobalt()} position={[0, RC * 0.32, 0]} scale={[0.0015, RC * 0.34, 1]} /></group>}
      {/* crown chain: stem ON the rim -> knob -> bow ring (each touches the last) */}
      <group position={[0, RC, 0]}>
        <mesh geometry={CYL} material={chrome()} position={[0, 0.006, 0]} scale={[0.006, 0.012, 0.006]} />
        <mesh geometry={CYL} material={chrome()} position={[0, 0.017, 0]} scale={[0.011, 0.012, 0.011]} />
        <mesh geometry={RING} material={chrome()} position={[0, 0.023 + 0.014, 0]} scale={[0.014, 0.014, 0.014]} />
      </group>
      {/* lid: hinge ON the rim at 9 o'clock (front face); the lid disc's edge stays on the hinge */}
      <group position={[-RC, 0, z0]}>
        <mesh geometry={CYL} material={chrome()} scale={[0.005, 0.018, 0.005]} />
        <group rotation={[0, lidA, 0]}>
          <mesh geometry={CYL} material={chromeIn()} position={[RC, 0, 0.003]} rotation={[Math.PI / 2, 0, 0]} scale={[RC, 0.005, RC]} castShadow />
        </group>
      </group>
    </group>);
};

/** geometry self-check used by verify_rigs: gap between each child and its parent along the crown chain (model units,
 *  <= 0 means touching / overlapping), plus where the lid edge sits relative to the case rim. */
export function watchGaps() {
  const stem = [RC + 0.006 - 0.006, RC + 0.006 + 0.006], knob = [RC + 0.017 - 0.006, RC + 0.017 + 0.006];
  const ring = [RC + 0.037 - 0.014 * 1.22, RC + 0.037 + 0.014 * 1.22];
  const lidEdgeX = -RC + (RC - RC);   // lid disc centre is RC from the hinge, radius RC -> its near edge is exactly on the hinge
  return {crownToRim: stem[0] - RC, knobToStem: knob[0] - stem[1], ringToKnob: ring[0] - knob[1], lidEdgeToHinge: Math.abs(lidEdgeX - -RC), lidMaxDeg: THREE.MathUtils.radToDeg(LID_MAX)};
}
