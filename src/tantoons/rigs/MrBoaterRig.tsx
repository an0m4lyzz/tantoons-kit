// MrBoaterRig: the series hero, always from the shared rig. Two outputs from ONE source:
//  - <MrBoaterRig> in 3D scenes (the engine cut-out rig with who = 'boater')
//  - drawPortrait() / drawBoaterPortrait() for 2D canvases (memory polaroids, flashback cards, posters, thumbnails).
//    The portrait is composited from the SAME part textures the 3D rig uses (bodyTex / headTex / hatTex / eyes / brows / mouth /
//    accessories / limbs), at the same rig offsets - so he can never wear a different outfit inside a photo again (Ep 6 bug).
import React from 'react';
import * as THREE from 'three';
import {SK, EXPR, FACE, bodyTex, headTex, hatTex, eyesTex, browsTex, mouthTex, accTex, limbTex, handTex, type Who, type Expr, type PartTex, type InkFill} from '../../engine/chars/charparts';
import {StickmanBase, type PersonP, type Dialogue} from './StickmanBase';
import {BOATER_ID, lookOf} from './design';

export const MrBoaterRig: React.FC<{c: Omit<PersonP, 'who'>; f: number; cam: THREE.Vector3; vel?: THREE.Vector3 | null; lines?: Dialogue}> = ({c, f, cam, vel, lines}) =>
  <StickmanBase c={{...c, who: BOATER_ID}} f={f} cam={cam} vel={vel} lines={lines} />;

type G = CanvasRenderingContext2D;
/** draw one rig part (anchor at rig-space point x,y metres; y up) onto a 2D canvas whose rig origin (hips) is at (ox, oy) px */
function part(g: G, p: PartTex, x: number, y: number, ox: number, oy: number, ppm: number, rot = 0, sx = 1) {
  const img = (p.tex as THREE.CanvasTexture).image as CanvasImageSource; if (!img) return;
  g.save(); g.translate(ox + x * ppm, oy - y * ppm); if (rot) g.rotate(-rot);
  g.scale(sx, 1); g.drawImage(img, -p.ax * ppm, -p.ay * ppm, p.w * ppm, p.h * ppm); g.restore();
}
const pair = (g: G, t: InkFill, x: number, y: number, ox: number, oy: number, ppm: number, rot = 0, sx = 1) => { part(g, t.ink, x, y, ox, oy, ppm, rot, sx); part(g, t.fill, x, y, ox, oy, ppm, rot, sx); };

/**
 * Front-view portrait of any cast member, built from the live rig's own parts.
 * (cx, footY) = canvas px of the point between the feet; heightPx = on-canvas height of hips-to-hat-top region scale.
 * Draws arms relaxed at the sides; legs optional (polaroids usually crop at the waist).
 */
export function drawPortrait(g: G, who: Who, cx: number, hipY: number, ppm: number, opts: {expr?: Expr; legs?: boolean; look?: number} = {}) {
  const L = lookOf(who), S = L.scale ?? 1, hk = L.headK ?? 1, q = ppm * S, ex = EXPR[opts.expr ?? 'happy'];
  const skin = FACE, ua = limbTex('arm', SK.UA, skin), fa = limbTex('fore', SK.FA, skin), hand = handTex('open', false, skin);
  if (opts.legs) { const th = limbTex('leg', SK.T), sh = limbTex('shin', SK.S); for (const s of [-1, 1]) { pair(g, th, s * SK.HX, 0, cx, hipY, q); pair(g, sh, s * SK.HX, -SK.T, cx, hipY, q); } }
  // arms (behind the body edge, like the rig's front z-order: legs < body < arms)
  part(g, bodyTex(who, 'front'), 0, 0, cx, hipY, q);
  for (const s of [-1, 1]) {
    const a = 0.1 * s, shX = s * SK.SX, shY = SK.SY;
    pair(g, ua, shX, shY, cx, hipY, q, a);
    const ex2 = shX + Math.sin(a) * SK.UA, ey = shY - Math.cos(a) * SK.UA;
    pair(g, fa, ex2, ey, cx, hipY, q, a * 0.6);
    pair(g, hand, ex2 + Math.sin(a * 0.6) * SK.FA, ey - Math.cos(a * 0.6) * SK.FA, cx, hipY, q, a * 0.6);
  }
  const hx = 0, hy = SK.NECK + SK.HC * hk;
  part(g, headTex(who, 'front'), hx, hy, cx, hipY, q);
  const lk = opts.look ?? 0;
  part(g, eyesTex(ex.e, lk * 2.2), hx + lk * 0.024, hy - 0.004, cx, hipY, q);
  part(g, browsTex(ex.b), hx + lk * 0.014, hy + 0.066, cx, hipY, q);
  part(g, mouthTex(ex.m, 'M'), hx + lk * 0.016, hy - 0.112, cx, hipY, q);
  part(g, accTex(who), hx, hy, cx, hipY, q);
  const hat = hatTex(who, 'front'); if (hat) part(g, hat, hx, hy, cx, hipY, q);
}
/** Mr. Boater portrait for polaroids / flashbacks (same parts as the 3D rig) */
export const drawBoaterPortrait = (g: G, cx: number, hipY: number, ppm: number, opts?: {expr?: Expr; legs?: boolean; look?: number}) => drawPortrait(g, BOATER_ID, cx, hipY, ppm, opts);
