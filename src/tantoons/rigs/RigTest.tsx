// RigTest: a 540x960 test card that renders every shared rig so it can be checked by eye before an episode uses it.
// Render: VIDEO=07_fourteenth npx remotion still src/index.ts RigTest out/rigtest.png --frame=<f>
//  f 0-29  : Mr. Boater front with an open umbrella (shaft must pass beside the hat), Nora seen from BEHIND (no face), polaroid
//  f 30-59 : pocket-watch close-up, lid opening, 13 -> 12 lights with the 13th fading
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {useCurrentFrame, useVideoConfig, AbsoluteFill} from 'remotion';
import {StickmanBase, handAnchor, type PersonP} from './StickmanBase';
import {MrBoaterRig, drawBoaterPortrait} from './MrBoaterRig';
import {UmbrellaProp, solveUmbrella} from './UmbrellaProp';
import {PocketWatchProp} from './PocketWatchProp';

const Cam: React.FC<{p: [number, number, number]; at: [number, number, number]}> = ({p, at}) => {
  const {camera} = useThree();
  camera.layers.enable(3); /* NOINK: character art layer (engine/look/ink.ts) */ camera.position.set(...p); camera.lookAt(...at); camera.updateProjectionMatrix(); return null;
};

function polaroidTex() {
  const c = document.createElement('canvas'); c.width = 360; c.height = 420; const g = c.getContext('2d')!;
  g.fillStyle = '#f4ecd8'; g.fillRect(0, 0, 360, 420); g.fillStyle = '#c9a774'; g.fillRect(22, 22, 316, 300);
  g.save(); g.beginPath(); g.rect(22, 22, 316, 300); g.clip();
  drawBoaterPortrait(g, 180, 300, 330, {expr: 'happy'});
  g.restore(); g.fillStyle = '#5a4a36'; g.font = '400 26px sans-serif'; g.textAlign = 'center'; g.fillText('#1 (shared rig)', 180, 386);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

const Scene: React.FC<{f: number}> = ({f}) => {
  const watch = f >= 30;
  const cam = useMemo(() => watch ? new THREE.Vector3(0, 1.0, 0.45) : new THREE.Vector3(-0.2, 1.1, 5.4), [watch]);
  const boater: PersonP = {who: 'boater', p: [-0.35, 0, 0], act: 'idle', expr: 'smirk', view: 'front', armL: [0.4, 0.5, 1, 1, 'fist']};
  const nora: PersonP = {who: 'nora', p: [0.55, 0, -0.2], act: 'idle', expr: 'happy', view: 'back', talk: true};
  const pol = useMemo(() => polaroidTex(), []);
  if (watch) {
    const u = (f - 30) / 29;
    return (<>
      <Cam p={[0, 1.0, 0.42]} at={[0, 1.0, 0]} />
      <ambientLight intensity={1.2} /><directionalLight position={[1, 2, 2]} intensity={2.2} />
      <mesh position={[0, 1, -0.05]}><planeGeometry args={[2, 2]} /><meshBasicMaterial color="#3a2030" /></mesh>
      <group position={[0.03, 1.0, 0]} rotation={[0.15, 0.55, 0]}><PocketWatchProp lid={Math.min(1, u * 1.6)} lit={13} fading={Math.max(0, u * 1.4 - 0.3)} time={{h: 5, m: 58}} s={1.6} /></group>
    </>);
  }
  const a = handAnchor(boater, 'L', f, cam, null), sol = solveUmbrella(a, {s: 1});
  return (<>
    <Cam p={[-0.2, 1.1, 5.4]} at={[-0.2, 1.0, 0]} />
    <ambientLight intensity={1.0} /><directionalLight position={[2, 4, 3]} intensity={2.0} castShadow />
    <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[8, 8]} /><meshStandardMaterial color="#3e4a63" /></mesh>
    <mesh position={[0, 2, -1.5]}><planeGeometry args={[8, 5]} /><meshBasicMaterial color="#22304a" /></mesh>
    <MrBoaterRig c={boater} f={f} cam={cam} />
    <UmbrellaProp u={sol} open={1} />
    <StickmanBase c={nora} f={f} cam={cam} lines={[]} />
    <mesh position={[0.55, 1.75, -0.4]} rotation={[0, -0.1, 0.05]}><planeGeometry args={[0.36, 0.42]} /><meshBasicMaterial map={pol} /></mesh>
  </>);
};

export const RigTest: React.FC = () => {
  const f = useCurrentFrame(), {width, height} = useVideoConfig();
  return (<AbsoluteFill style={{background: '#111'}}>
    <ThreeCanvas width={width} height={height} gl={{antialias: true}} camera={{fov: 38, near: 0.02, far: 100}}><Scene f={f} /></ThreeCanvas>
  </AbsoluteFill>);
};
