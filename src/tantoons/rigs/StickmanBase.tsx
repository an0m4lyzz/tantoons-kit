// StickmanBase: the ONE character rig every Tantoons scene uses (live shots, reflections, flashbacks in 3D).
// It is the engine's parented cut-out rig (src/engine/chars/rig.tsx: root > hips > legs(thigh>shin>foot) > torso > arms(upper>fore>hand)
// > neck > head > face/hat, ink under fill, ground-contact blob shadow, back view hides eyes/brows/mouth) plus the Tantoons rules:
//  - castFor():   scene-cast whitelist (nobody outside visibleCast is drawn)
//  - speaks():    mouths move ONLY inside that character's quoted-dialogue ranges (never narrator lines, tags or silent listeners)
//  - rearSafe():  a character seen from behind never talks or shows face extras
//  - handAnchor(): the world grip point of a hand - every held prop is parented to this, never placed by eye
//  - integrate(): deterministic springs/pendulums (pre-integrated from frame 0, so out-of-order Remotion frames agree)
import React from 'react';
import * as THREE from 'three';
import {Character, type PersonP} from '../../engine/chars/rig';
import {charPts, viewOf, type CharPts} from '../../engine/camera/camera';
import type {Who} from '../../engine/chars/charparts';
import {spring, pendulum} from './vendor/motion';

export type {PersonP};
export type V3 = [number, number, number];
/** [startFrame, endFrame) of one character's own quoted line (from the word-level TTS timestamps JSON) */
export type Dialogue = {who: Who; from: number; to: number}[];

/** Scene-cast whitelist: keep only the characters the shot declares. */
export function castFor<T extends {who: Who}>(visibleCast: readonly Who[], people: T[]): T[] {
  const ok = new Set(visibleCast);
  return people.filter((p) => ok.has(p.who));
}

/** true while `who` is speaking one of their own quoted lines at frame f */
export const speaks = (who: Who, f: number, lines: Dialogue) => lines.some((l) => l.who === who && f >= l.from && f < l.to);

/** apply the mouth + rear-view rules to a person for frame f (call on every person before drawing) */
export function rearSafe(c: PersonP, f: number, cam: THREE.Vector3, lines: Dialogue, vel?: THREE.Vector3 | null): PersonP {
  const {view} = viewOf(c, cam, vel);
  const talk = view !== 'back' && speaks(c.who, f, lines);
  return {...c, talk, ...(view === 'back' ? {blush: 0, tears: false, sweat: false} : {})};
}

export type HandAnchor = {h: THREE.Vector3; yaw: number; view: 'front' | 'side' | 'back'; dir: number; pts: CharPts; c: PersonP};
/** world grip point of a character's hand, nudged `fz` m toward the camera so the prop sits in the fist, not behind it */
export function handAnchor(c: PersonP, hand: 'L' | 'R', f: number, cam: THREE.Vector3, vel?: THREE.Vector3 | null, fz = 0.05): HandAnchor {
  const pts = charPts(c, f, cam, vel), v = viewOf(c, cam, vel);
  const toCam = new THREE.Vector3(cam.x - c.p[0], 0, cam.z - c.p[2]).normalize();
  const h = (hand === 'L' ? pts.handL : pts.handR).clone().addScaledVector(toCam, fz);
  return {h, yaw: v.yaw, view: v.view, dir: v.dir, pts, c};
}

/** deterministic damped motion: integrates a spring/pendulum from frame 0 once and caches every frame.
 *  force(f) = target (spring) or push (pendulum) at frame f. Returns value(f). */
export function integrate(kind: 'spring' | 'pendulum', force: (f: number) => number, frames: number, k = 40, d = 6) {
  const out = new Float32Array(frames + 1), s = kind === 'spring' ? spring(k, d) : pendulum(k, d), dt = 1 / 30;
  for (let f = 0; f <= frames; f++) {
    for (let i = 0; i < 4; i++) kind === 'spring' ? (s as ReturnType<typeof spring>).step(force(f), dt / 4) : (s as ReturnType<typeof pendulum>).step(force(f), dt / 4);
    out[f] = kind === 'spring' ? (s as ReturnType<typeof spring>).x : (s as ReturnType<typeof pendulum>).a;
  }
  return (f: number) => out[Math.max(0, Math.min(frames, Math.round(f)))];
}

/** the shared rig. Pass `lines` so the mouth rule is enforced; omit `visibleCast` checks here (do them with castFor at scene level). */
export const StickmanBase: React.FC<{c: PersonP; f: number; cam: THREE.Vector3; vel?: THREE.Vector3 | null; lines?: Dialogue}> = ({c, f, cam, vel, lines}) =>
  <Character c={lines ? rearSafe(c, f, cam, lines, vel) : c} f={f} cam={cam} vel={vel} />;
