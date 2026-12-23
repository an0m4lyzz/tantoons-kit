// Props that live in the hands. Every grip point comes from handAnchor() (the same joint the drawn fist uses), every frame, in every view.
// A prop solves its own shape FROM the grips, so a hand can never slip off it. gripError() is what tools/check_grips.ts measures.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {handAnchor, type PersonP} from './StickmanBase';
import {LAYOUT} from '../harbor/layout';
import {lookToon} from '../../engine/look/look';
type Cam = THREE.Vector3; type V = THREE.Vector3; const Y = new THREE.Vector3(0, 1, 0);
const C = LAYOUT.colors, M: Record<string, THREE.Material> = {}, mat = (c: string) => (M[c] ??= lookToon({color: c}));

/** any single-hand prop: children are drawn in the fist, +y up, facing the viewer */
export const HeldBy: React.FC<React.PropsWithChildren<{c: PersonP; hand: 'L' | 'R'; f: number; cam: Cam; vel?: V | null; rot?: [number, number, number]}>> = ({c, hand, f, cam, vel, rot = [0, 0, 0], children}) => {
  const a = handAnchor(c, hand, f, cam, vel); return <group position={a.h} rotation={[0, a.yaw, 0]}><group rotation={rot}>{children}</group></group>; };

export type Oar = {grip: V; lock: V; tip: V; dir: V; side: -1 | 1};
/** oars: handle end in the fist, shaft through the oarlock, blade beyond. `locks` = world oarlocks for screen-left / screen-right */
export function solveOars(c: PersonP, f: number, cam: Cam, locks: [V, V], len = 2.05, vel?: V | null): Oar[] {
  return (['L', 'R'] as const).map((h, i) => { const grip = handAnchor(c, h, f, cam, vel).h, lock = locks[i], dir = lock.clone().sub(grip).normalize(); return {grip, lock, dir, tip: grip.clone().addScaledVector(dir, len), side: (i ? 1 : -1) as -1 | 1}; }); }
const cyl = new THREE.CylinderGeometry(1, 1, 1, 10), box = new THREE.BoxGeometry(1, 1, 1);
export const OarPair: React.FC<{oars: Oar[]; len?: number}> = ({oars, len = 2.05}) => <>{oars.map((o, i) => (
  <group key={i} position={o.grip} quaternion={new THREE.Quaternion().setFromUnitVectors(Y, o.dir)}>
    <mesh geometry={cyl} material={mat(C.beam)} position={[0, len / 2 - 0.12, 0]} scale={[0.028, len - 0.2, 0.028]} castShadow />
    <mesh geometry={box} material={mat(C.yel)} position={[0, len - 0.16, 0]} scale={[0.19, 0.46, 0.035]} castShadow /><mesh geometry={box} material={mat(C.red)} position={[0, len - 0.36, 0]} scale={[0.195, 0.08, 0.04]} />
  </group>))}</>;

/** rope through any list of points; pass hand anchors for the held points */
export const Rope: React.FC<{pts: V[]; r?: number}> = ({pts, r = 0.026}) => { const g = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'centripetal'), 40, r, 7), [pts]); return <mesh geometry={g} material={mat(C.rope)} castShadow />; };
export const gripOf = (c: PersonP, h: 'L' | 'R', f: number, cam: Cam, vel?: V | null) => handAnchor(c, h, f, cam, vel).h;
/** distance (m) between the drawn hand and the point where the prop says it is held; must stay under 0.06 (half a fist) */
export const gripError = (c: PersonP, h: 'L' | 'R', f: number, cam: Cam, held: V, vel?: V | null) => handAnchor(c, h, f, cam, vel, 0).h.distanceTo(held);
