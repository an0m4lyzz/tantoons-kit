// UmbrellaProp: hand grip > shaft > canopy as ONE hierarchy anchored to the holder's hand (handAnchor).
// solveUmbrella() aims the shaft so that it NEVER passes through the head or hat (Ep 6: pole through the straw hat) and the
// canopy bottom clears the hat top; shelter() gives the dry zone so rain stops at the canopy instead of streaking over faces.
import React from 'react';
import * as THREE from 'three';
import {PROP_SIZE} from './design';
import type {HandAnchor} from './StickmanBase';

const UP = new THREE.Vector3(0, 1, 0);
export type UmbrellaSolve = {grip: THREE.Vector3; tip: THREE.Vector3; dir: THREE.Vector3; q: THREE.Quaternion; canopyC: THREE.Vector3; R: number;
  /** smallest gap (m) between the shaft and the head / hat silhouette over the head + hat height band. >0 = clear, <0 = the shaft cuts the head */
  clearance: number; rimGap: number; covers: boolean};

/**
 * Solve the shaft for a held umbrella.
 * - grip is locked to the hand.
 * - the canopy centre sits beside-and-above the head: offset from the head axis toward the hand side by (half hat width + margin),
 *   raised so the canopy's lowest point is `gap` above the hat top (feather included).
 * - if the hand is tucked in so the straight shaft would cut the head, the tip is pushed further out until it clears.
 */
export function solveUmbrella(a: HandAnchor, opts: {s?: number; gap?: number; margin?: number; sway?: number} = {}): UmbrellaSolve {
  const s = opts.s ?? 1, gap = opts.gap ?? 0.06, margin = opts.margin ?? 0.03;
  const L = PROP_SIZE.umbrella.shaft * s, R = PROP_SIZE.umbrella.canopyR * s, sag = PROP_SIZE.umbrella.sag * s;   // fixed shaft length; canopy rim hangs `sag` below the tip
  const head = a.pts.head, top = a.pts.top, half = a.pts.rx;                                    // rx = half width incl. hat brim
  const rHead = head.distanceTo(a.pts.chin) - 0.01, brimY = top.y - 0.17;                      // the brim band is only near the hat
  const halfAt = (y: number) => (y >= brimY ? half : rHead);
  const grip = a.h.clone();
  // horizontal unit from the head axis toward the hand (fallback: character's screen-right)
  const toHand = new THREE.Vector3(grip.x - head.x, 0, grip.z - head.z);
  if (toHand.lengthSq() < 1e-6) toHand.set(Math.cos(a.yaw), 0, -Math.sin(a.yaw));
  toHand.normalize();
  const yLo = head.y - rHead, yHi = top.y;                                                       // head + hat band
  const clearOf = (tp: THREE.Vector3) => { let m = Infinity;
    for (let k = 0; k <= 16; k++) { const y = yLo + (yHi - yLo) * k / 16, t = (y - grip.y) / Math.max(1e-4, tp.y - grip.y); if (t < 0 || t > 1) continue;
      const p = grip.clone().lerp(tp, t); m = Math.min(m, Math.hypot(p.x - head.x, p.z - head.z) - halfAt(y)); }
    return m === Infinity ? 1 : m; };
  // tip starts just outside the brim on the hand side; pushed out only as far as needed, and never past the canopy's reach
  let off = half + margin, tip = new THREE.Vector3(), dir = new THREE.Vector3(), clearance = -1;
  const maxOff = R - 0.04;
  const place = (o: number) => { const hx = head.x + toHand.x * o, hz = head.z + toHand.z * o, dh = Math.hypot(hx - grip.x, hz - grip.z);
    tip.set(hx, grip.y + Math.sqrt(Math.max(0.01, L * L - dh * dh)), hz); };   // the shaft keeps its locked length
  for (; off <= maxOff + 1e-6; off += 0.01) {
    place(off);
    clearance = clearOf(tip); if (clearance >= margin) break;
  }
  if (off > maxOff) { off = maxOff; place(off); clearance = clearOf(tip); }
  const rimGap = tip.y - sag - top.y;   // canopy rim above the hat top (feather included)
  dir.copy(tip).sub(grip).normalize();
  const shaftLen = grip.distanceTo(tip), sc = shaftLen / L;
  const q = new THREE.Quaternion().setFromUnitVectors(UP, dir);
  const canopyC = tip.clone().addScaledVector(dir, -sag * 0.5);
  const covers = off + half <= R + 0.04 && rimGap >= gap * 0.5;   // canopy reaches over the far side of the hat and clears its top
  return {grip, tip, dir, q, canopyC, R, clearance, rimGap, covers: covers && sc > 0 && clearance >= 0};
}

/** rain shelter: a drop at world point p is hidden when it is under the canopy disc (inside R, below the canopy, above the ground) */
export const shelter = (u: UmbrellaSolve) => ({c: u.canopyC.clone(), R: u.R, top: u.canopyC.y,
  dry: (p: THREE.Vector3) => p.y < u.canopyC.y && Math.hypot(p.x - u.canopyC.x, p.z - u.canopyC.z) < u.R});

const mats = new Map<string, THREE.Material>();
const m = (k: string, mk: () => THREE.Material) => { if (!mats.has(k)) mats.set(k, mk()); return mats.get(k)!; };
const black = () => m('umb-b', () => new THREE.MeshToonMaterial({color: '#16161c'}));
const blackD = () => m('umb-d', () => new THREE.MeshToonMaterial({color: '#0e0e12', side: THREE.DoubleSide}));
const CYL = new THREE.CylinderGeometry(0.5, 0.5, 1, 12);
const domeG = new Map<number, THREE.BufferGeometry>();
/** sphere cap: top at local y = +1, closed umbrella = narrow cap, open = hemisphere (rim at y = 0) */
const dome = (o: number) => { const k = Math.round(o * 20); if (!domeG.has(k)) { const g = new THREE.SphereGeometry(1, 24, 10, 0, Math.PI * 2, 0, Math.PI * (0.12 + 0.38 * k / 20)); domeG.set(k, g); } return domeG.get(k)!; };
const HOOK = new THREE.TorusGeometry(1, 0.22, 8, 16, Math.PI);

/** The umbrella, drawn from the solve: everything is a child of the grip, so nothing can drift. open 0..1. */
export const UmbrellaProp: React.FC<{u: UmbrellaSolve; open?: number; s?: number}> = ({u, open = 1, s = 1}) => {
  const len = u.grip.distanceTo(u.tip), o = Math.min(1, Math.max(0, open)), sag = PROP_SIZE.umbrella.sag * s;
  return (
    <group position={u.grip} quaternion={u.q}>
      <mesh geometry={CYL} material={black()} position={[0, len / 2, 0]} scale={[0.018 * s, len + 0.04, 0.018 * s]} castShadow />
      <mesh geometry={HOOK} material={black()} position={[0.045 * s, -0.01, 0]} rotation={[0, 0, Math.PI]} scale={0.045 * s} castShadow />
      <mesh geometry={dome(o)} material={blackD()} position={[0, len - sag, 0]} scale={[u.R, sag, u.R]} castShadow />   {/* top exactly at the shaft tip */}
      <mesh geometry={CYL} material={black()} position={[0, len + 0.05 * s, 0]} scale={[0.012 * s, 0.1 * s, 0.012 * s]} />
    </group>);
};
