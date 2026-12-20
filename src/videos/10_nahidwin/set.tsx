// Tantoons ep.8 "Nah, I'd Win": the Art Deco chess conservatory set + per-frame board states + held props + 2D overlays.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {charPts} from '../../engine/camera/camera';
import {WORDS, CAPS} from './timeline';
import {stage, type Stage} from './stage';
import {HALL, TABLE, tableAt, tableYaw, onTable, chalSeat, ENDGAME, simulPieces, type V3} from './places';
import {usePropMats, type PM, M, box, cyl, cone, plane, circ, ChessTable, Chair, Pendant, Scoreboard, Banner, PrizeEasel, Envelope, CheckProp, FlashCamera, FONT, cl, sm} from './props';
type P = {d: SD; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod?: any};
export const AUDIO: {voice: string | null; bed: string | null} = {voice: null, bed: null};
export const FX_LAMPS: [number, number, number][] = [];
export const FX_SHAFTS: [number, number][] = [];
export const NO_MOOD_PRACTICALS = true;
export const NIGHT = {sun: '#6a5a78', amb: '#2e2630', sky: '#2c2430', ground: '#1a1214', rim: '#ffd9a0', fog: '#140e10', tint: '#d8c8c0'};

type SD = PM;
export const useSetData = () => usePropMats();

/** the hall shell: herringbone parquet, teal velvet drapes between gilt pilasters, dark coffered ceiling, scoreboard + banner on the rear wall */
const Hall: React.FC<{m: PM}> = ({m}) => {
  const [x0, x1, z0, z1] = HALL.FLOOR, W = x1 - x0, D = z1 - z0;
  return (
    <group>
      <mesh geometry={plane} material={m.parquet} rotation={[-Math.PI / 2, 0, 0]} position={[(x0 + x1) / 2, 0, (z0 + z1) / 2]} scale={[W, D, 1]} receiveShadow />
      <mesh geometry={plane} material={m.drape} position={[0, HALL.H / 2, HALL.BACK_Z]} scale={[W, HALL.H, 1]} />
      {[-1, 1].map((sx) => <mesh key={sx} geometry={plane} material={m.drape} position={[sx * HALL.SIDE_X, HALL.H / 2, (z0 + z1) / 2]} rotation={[0, -sx * Math.PI / 2, 0]} scale={[D, HALL.H, 1]} />)}
      <mesh geometry={plane} material={m.ceil} position={[0, HALL.H, (z0 + z1) / 2]} rotation={[Math.PI / 2, 0, 0]} scale={[W, D, 1]} />
      {[-7.5, -4.5, -1.5, 1.5, 4.5, 7.5].map((x) => <group key={x}>   {/* gilt pilasters with stepped Deco capitals */}
        <M m={m.wallTrim} p={[x, HALL.H / 2, HALL.BACK_Z + 0.12]} s={[0.42, HALL.H, 0.2]} />
        <M m={m.brass} p={[x, HALL.H / 2, HALL.BACK_Z + 0.23]} s={[0.05, HALL.H, 0.03]} />
        {[0, 1, 2].map((k) => <M key={k} m={m.brass} p={[x, HALL.H - 0.5 - k * 0.12, HALL.BACK_Z + 0.24]} s={[0.46 - k * 0.1, 0.05, 0.05]} />)}
      </group>)}
      <M m={m.wallTrim} p={[0, 0.16, HALL.BACK_Z + 0.1]} s={[W, 0.32, 0.18]} />
      <group position={HALL.SCORE}><Scoreboard m={m} /></group>
      <group position={HALL.BANNER}><Banner m={m} /></group>
      {/* velvet rope rail in front of the horseshoe (the crowd stands beyond it) */}
      {[-4.6, -2.3, 2.3, 4.6].map((x) => <group key={x}><M g={cyl} m={m.brass} p={[x, 0.45, 3.2]} s={[0.03, 0.9, 0.03]} /><M g={cyl} m={m.brass} p={[x, 0.02, 3.2]} s={[0.12, 0.04, 0.12]} /></group>)}
      {[[-4.6, -2.3], [2.3, 4.6]].map(([a, b], i) => <mesh key={i} geometry={new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(new THREE.Vector3(a, 0.86, 3.2), new THREE.Vector3((a + b) / 2, 0.62, 3.2), new THREE.Vector3(b, 0.86, 3.2)), 20, 0.02, 8)} material={m.velvet} />)}
    </group>
  );
};

/** one table of the horseshoe in its own frame; boards 3-10 get a dark seated silhouette and simplified play */
const TableAt: React.FC<{m: PM; n: number; st: Stage}> = ({m, n, st}) => {
  const c = tableAt(n), yaw = tableYaw(n), b = st.boards[n] ?? {pieces: n <= 2 ? ENDGAME : simulPieces(n)};
  return (
    <group position={c} rotation={[0, yaw, 0]}>
      <ChessTable m={m} n={n} b={b} />
      <group position={[0, 0, TABLE.OUTSIDE + 0.1]}><Chair m={m} /></group>
      {n > 2 && <mesh geometry={plane} material={m.silhouette} position={[0, 0.86, TABLE.OUTSIDE + 0.12]} rotation={[0, Math.PI, 0]} scale={[0.6, 0.8, 1]} />}
      {n === 1 && st.things.envelope && <group position={[0.34, TABLE.TOP + 0.003, 0.24]} rotation={[0, 0.3, 0]}><Envelope m={m} /></group>}
    </group>
  );
};

export const SetBefore: React.FC<P> = ({d, st}) => {
  const m = d, L = st.lamps;
  return (
    <group>
      <Hall m={m} />
      {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((n) => <TableAt key={n} m={m} n={n} st={st} />)}
      <group position={HALL.EASEL} rotation={[0, -0.6, 0]}><PrizeEasel m={m} checkGone={!!st.things.checkGone} /></group>
      {/* Board 1 cobalt + Board 2 crimson pendants (colour can sweep to violet at the twin mate) */}
      {[1, 2].map((n) => { const c = tableAt(n), k = n === 1 ? L.blue : L.red, vio = L.violet;
        const coneM = vio > 0.5 ? m.coneViolet : n === 1 ? m.coneBlue : m.coneRed, glowM = vio > 0.5 ? m.glowViolet : n === 1 ? m.glowBlue : m.glowRed;
        const col = new THREE.Color(n === 1 ? '#2E86FF' : '#E03131').lerp(new THREE.Color('#845EC2'), cl(vio));
        return <group key={n} position={[c[0], HALL.H, c[2]]}>
          <Pendant m={m} drop={HALL.H - 2.35} cone={coneM} glow={glowM} spread={0.62} />
          <pointLight position={[0, -(HALL.H - 1.5), 0]} color={col} intensity={k * 5} distance={4.2} decay={2} />
        </group>; })}
      {/* warm gilded stage beams down the aisle */}
      {L.gold > 0 && [[-1.2, -2.6], [1.2, -2.6], [0, -4.6]].map(([x, z], i) => <group key={i} position={[x, HALL.H, z]}>
        <mesh geometry={cone} material={m.coneGold} position={[0, -HALL.H / 2, 0]} scale={[0.8, HALL.H, 0.8]} renderOrder={6} />
      </group>)}
      <pointLight position={[0, 3.4, -6.4]} color="#ffd9a0" intensity={6 * L.gold} distance={7} decay={2} />
    </group>
  );
};

export const SetAfter: React.FC<P> = ({d, st, cam, f, vel}) => {
  const out: React.ReactNode[] = [];
  st.held.forEach((h, i) => {
    const j = st.people.findIndex((q) => q.who === h.who); if (j < 0) return;
    const c = st.people[j], q = charPts(c, f, cam, vel[j]), hp = h.hand === 'L' ? q.handL.clone() : h.hand === 'both' ? q.handL.clone().add(q.handR).multiplyScalar(0.5) : q.handR.clone();
    const toC = new THREE.Vector3(cam.x - c.p[0], 0, cam.z - c.p[2]).normalize(), yaw = Math.atan2(toC.x, toC.z);
    hp.add(toC.multiplyScalar(0.05));
    const body = h.item === 'camera' ? <FlashCamera m={d} flash={h.flash ?? 0} /> : h.item === 'check' ? <CheckProp m={d} s={h.s ?? 0.9} /> : h.item === 'envelope' ? <group rotation={[Math.PI / 2, 0, 0]}><Envelope m={d} /></group> : null;
    out.push(<group key={'h' + i} position={[hp.x, hp.y + (h.dy ?? 0), hp.z]} rotation={[0, yaw, 0]}>{body}</group>);
  });
  return <>{out}</>;
};

export const filterAt = (_f: number) => '';
export const Overlay: React.FC<{f: number; width: number; height: number}> = () => null;
export const Caption: React.FC<{f: number; width: number; height: number}> = () => null;
void WORDS; void CAPS; void onTable; void chalSeat; void sm; void circ; void FONT;
