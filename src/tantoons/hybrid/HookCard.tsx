// Draws one character of the hook, alone on a transparent card, exactly as the hook camera sees it. Blender places the card in its 3D set,
// so the hook always uses the REAL rig (never a redrawn Mr. Boater). Card = 2.2 x 2.4 m, feet at 0.15 m above the bottom edge.
import React from 'react';
import * as THREE from 'three';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {useCurrentFrame, getInputProps} from 'remotion';
import {Character, setCharTint} from '../../engine/chars/rig';
import {stage, velocities} from '../../engine/core/staging';
import {camAt} from '../../engine/camera/camera';
import {NOINK} from '../../engine/look/ink';
export const CARD = {w: 2.2, h: 2.4, foot: 0.15, px: 400};
const Aim: React.FC<{p: number[]; yaw: number}> = ({p, yaw}) => { const {camera} = useThree(), c = camera as THREE.OrthographicCamera, y = p[1] + CARD.h / 2 - CARD.foot;
  c.left = -CARD.w / 2; c.right = CARD.w / 2; c.top = CARD.h / 2; c.bottom = -CARD.h / 2; c.near = 0.1; c.far = 20; c.zoom = 1; c.layers.enable(NOINK); c.position.set(p[0] + Math.sin(yaw) * 5, y, p[2] + Math.cos(yaw) * 5); c.lookAt(p[0], y, p[2]); c.updateProjectionMatrix(); return null; };
export const HookCard: React.FC = () => { const f = useCurrentFrame(), i = Number((getInputProps() as any).person ?? 0), st = stage(f), c = st.people[i], cam = camAt(f / 30).p, vel = velocities(f, st)[i]; if (!c) return null; setCharTint(new THREE.Color('#ffffff'));
  const yaw = Math.atan2(cam.x - c.p[0], cam.z - c.p[2]);
  return <ThreeCanvas orthographic width={880} height={960} gl={{alpha: true, antialias: true, toneMapping: THREE.NoToneMapping}}><Aim p={c.p} yaw={yaw} /><Character c={c} f={f} cam={cam} vel={vel} /></ThreeCanvas>; };
