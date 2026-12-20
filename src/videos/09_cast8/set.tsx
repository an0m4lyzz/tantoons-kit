// Mr. Boater ep.5 set: the grand-terminal auction hall (engine/kits/terminal) + story props: Lot #19 on Gus's trolley, the 1912 key
// (held / thrown / in the keyhole), the photo, cash, Clara's $13 + stub, bid paddle, gavel, cane, opera glasses, the signed blueprints,
// camera-facing bid cards. Flashback = brass-sepia grade + "15 MINUTES EARLIER" stamp (iris-in) + 1-2-3 tally; SOLD stamp; the
// station-law sum; the reveal dims the room edges.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {Terminal, useTerminalMats, T, type TM} from '../../engine/kits/terminal/terminal';
import {shotAt} from '../../engine/core/clock';
import {charPts, viewOf} from '../../engine/camera/camera';
import {LOOKS} from '../../engine/chars/charparts';
import {usePropMats, Trunk, Trolley, Key, Photo, Cash, StubAndBills, Paddle, Gavel, Cane, OperaGlasses, Blueprint, type PM} from './props';
import {isFlashback, stage, type Stage} from './stage';
export const AUDIO: {voice: string | null; bed: string | null} = {voice: null, bed: null};
export const useSetData = () => { const m = useTerminalMats(), pm = usePropMats(); return Object.assign(m, {pm}) as TM & {pm: PM}; };
type P = {d: TM; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};

const AFTER_SALE = ['toss', 'keyhole', 'twist', 'finale'];   // the LOT #19 board is cleared away once the lot is sold and paid out
export const SetBefore: React.FC<P> = ({d, f, st}) => <Terminal m={d} f={f} sun={st.sun} clock={st.clock} hide={['chalk', 'podium']} />;

/** world point of a hand (or both hands) of a person in frame f, pushed a little toward the camera */
const handAt = (st: Stage, who: string, hand: 'R' | 'L' | 'both', f: number, cam: THREE.Vector3, vel: (THREE.Vector3 | null)[], fz = 0.04) => {
  const i = st.people.findIndex((q) => q.who === who); if (i < 0) return null;
  const c = st.people[i], q = charPts(c, f, cam, vel[i]);
  const h = hand === 'both' ? q.handL.clone().add(q.handR).multiplyScalar(0.5) : hand === 'L' ? q.handL.clone() : q.handR.clone();
  const toCam = new THREE.Vector3(cam.x - c.p[0], 0, cam.z - c.p[2]).normalize();
  return {h: h.add(toCam.multiplyScalar(fz)), yaw: Math.atan2(cam.x - c.p[0], cam.z - c.p[2]), c, q};
};
const ITEM: Record<string, {dy: number; fz: number}> = {stub: {dy: 0.0, fz: 0.05}, cash: {dy: 0.02, fz: 0.07}, paddle: {dy: 0.0, fz: 0.04}, gavel: {dy: 0.0, fz: 0.06}, cane: {dy: 0.0, fz: 0.03},
  glasses: {dy: 0.02, fz: 0.09}, key: {dy: 0.0, fz: 0.05}, photo: {dy: 0.06, fz: 0.07}, trunk: {dy: -0.12, fz: 0.18}, bp: {dy: 0.0, fz: 0.1}};
const Held: React.FC<{pm: PM; h: Stage['held'][number]; st: Stage; f: number; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]}> = ({pm, h, st, f, cam, vel}) => {
  const j0 = st.people.findIndex((q) => q.who === h.who), away = j0 >= 0 && h.item === 'trunk' && viewOf(st.people[j0], cam, vel[j0]).view === 'back';   // walking away: the box is in front of him, beyond his body
  const D = ITEM[h.item], a = handAt(st, h.who, h.hand ?? 'R', f, cam, vel, away ? -0.34 : h.fz ?? D.fz); if (!a) return null;
  let at = a.h.add(new THREE.Vector3(0, h.dy ?? D.dy, 0));
  if (h.item === 'glasses') { const toCam = cam.clone().sub(a.q.eyes).setY(0).normalize(); at = a.q.eyes.clone().add(toCam.multiplyScalar(0.07)); }   // held up to the eyes
  let body: React.ReactNode = null;
  switch (h.item) {
    case 'stub': body = <group rotation={[0.1, 0, 0.15]}><StubAndBills m={pm} /></group>; break;
    case 'cash': body = <group rotation={[0.3, 0, 0]}><Cash m={pm} thick={0.055} s={1.1} /></group>; break;
    case 'paddle': body = <Paddle m={pm} />; break;
    case 'gavel': body = <group rotation={[0, 0, 0.35]}><Gavel m={pm} /></group>; break;
    case 'cane': body = <Cane m={pm} />; break;
    case 'glasses': body = <OperaGlasses m={pm} />; break;
    case 'key': body = <group rotation={[0, 0, 0.6]}><Key m={pm} s={1.6} /></group>; break;
    case 'photo': body = <group rotation={[0.05, 0, -0.08]}><Photo m={pm} s={1.15} /></group>; break;
    case 'trunk': body = <group position={[0, -0.18, 0]}><Trunk m={pm} lid={0} photo={false} key19={false} /></group>; break;
    case 'bp': body = <group position={[0, 0.06, 0]}><Blueprint m={pm} u={h.u ?? 0} /></group>; break;
  }
  return <group position={[at.x, at.y, at.z]} rotation={[0, a.yaw, 0]}>{body}</group>;
};
export const SetAfter: React.FC<P> = ({d, st, cam, f, vel}) => {
  const pm = (d as any).pm as PM;
  const out: React.ReactNode[] = [];
  if (st.trolley) out.push(<group key="tr" position={st.trolley.p} rotation={[0, st.trolley.ry, 0]}><Trolley m={pm} /></group>);
  if (st.trunk) out.push(<group key="tk" position={st.trunk.p} rotation={[0, st.trunk.ry ?? 0, 0]}><Trunk m={pm} lid={st.trunk.lid} photo={st.trunk.photo ?? true} key19={st.trunk.key ?? true} /></group>);
  st.held.forEach((h, i) => out.push(<Held key={'h' + i} pm={pm} h={h} st={st} f={f} cam={cam} vel={vel} />));
  if (st.keyFly) { const a = handAt(st, st.keyFly.a, 'R', f, cam, vel), b = handAt(st, st.keyFly.b, 'R', f, cam, vel);
    if (a && b) { const k = st.keyFly.k, p = a.h.clone().lerp(b.h, k).add(new THREE.Vector3(0, 0.5 * Math.sin(Math.PI * k), 0)); out.push(<group key="kf" position={[p.x, p.y, p.z]} rotation={[k * 12, a.yaw, k * 7]}><Key m={pm} s={1.6} /></group>); } }
  if (st.cashFly) { const a = handAt(st, st.cashFly.a, 'R', f, cam, vel, 0.07), b = handAt(st, st.cashFly.b, 'both', f, cam, vel, 0.07);   // Hale passes the cash over the counter
    if (a && b) { const k = st.cashFly.k, e = k * k * (3 - 2 * k), p = a.h.clone().lerp(b.h, e).add(new THREE.Vector3(0, 0.12 * Math.sin(Math.PI * k), 0));
      out.push(<group key="cf" position={[p.x, p.y, p.z]} rotation={[0.3, a.yaw, 0]}><Cash m={pm} thick={0.055} s={1.1} /></group>); } }
  // the key in the 1912 keyhole (turns), and the rolled blueprints waiting in the drawer
  if (st.clock.keyIn > 0.01) { const z = T.KEYHOLE[2] + 0.18 - 0.16 * st.clock.keyIn + st.clock.drawer * 0.34;
    out.push(<group key="kh" position={[T.KEYHOLE[0], T.KEYHOLE[1], z]} rotation={[-Math.PI / 2, st.clock.keyTurn, 0]}><group rotation={[0, 0, Math.PI]}><Key m={pm} s={1.4} /></group></group>); }
  if (st.clock.drawer > 0.05 && !st.held.some((h) => h.item === 'bp')) out.push(<group key="bpd" position={[0, T.KEYHOLE[1] + 0.03, T.KEYHOLE[2] - 0.14 + st.clock.drawer * 0.34]} rotation={[0, 0, Math.PI / 2]}>
    <mesh geometry={new THREE.CylinderGeometry(0.035, 0.035, 0.4, 16)} material={pm.roll} castShadow /></group>);
  return <>{out}</>;
};

export const filterAt = (f: number) => isFlashback(shotAt(f).name) ? 'sepia(0.5) saturate(0.9) hue-rotate(-6deg) contrast(1.06) brightness(1.03)' : '';
const FONT = '"Archivo Black", Impact, sans-serif';
export const Overlay: React.FC<{f: number; width: number; height: number}> = ({f, width, height}) => { if (f >= 0) return null;
  const s = shotAt(f), k = width / 1080, st = stage(f), out: React.ReactNode[] = [];
  const pop = (tt: number) => tt < 0 ? 0 : tt < 0.25 ? 1 + 0.35 * Math.sin((tt / 0.25) * Math.PI) * (1 - tt / 0.25) : 1;
  if (isFlashback(s.name)) {
    out.push(<div key="v" style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(40,26,10,0.55) 100%)'}} />);
    out.push(<div key="t" style={{position: 'absolute', left: 0.09 * width, top: 0.15 * height, padding: `${10 * k}px ${22 * k}px`, border: `${5 * k}px double #fff4d8`, borderRadius: 6 * k,
      fontFamily: FONT, fontSize: 42 * k, color: '#fff4d8', letterSpacing: 3 * k, textShadow: `0 ${4 * k}px 0 #241726`, background: 'rgba(36,23,38,0.35)'}}>15 MINUTES EARLIER</div>);
    if (st.iris < 1) { const r = 6 + 120 * st.iris; out.push(<div key="i" style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 50% 36%, rgba(0,0,0,0) ${r * 0.6}%, #120a12 ${r * 0.6 + 1}%)`}} />); }
  }
  if (st.tally > 0) { const n = st.tally;
    out.push(<div key="ty" style={{position: 'absolute', right: 0.09 * width, top: 0.148 * height, display: 'flex', gap: 12 * k}}>
      {[1, 2, 3].map((i) => <div key={i} style={{width: 74 * k, height: 74 * k, borderRadius: 37 * k, fontFamily: FONT, fontSize: 46 * k, lineHeight: `${74 * k}px`, textAlign: 'center',
        background: i <= n ? '#f2c23a' : 'rgba(246,236,210,0.35)', color: '#241726', border: `${5 * k}px solid #241726`, transform: `scale(${i === n ? 1.12 : 1})`, opacity: i <= n ? 1 : 0.55}}>{i}</div>)}
    </div>); }
  { const live = st.cards.filter((c) => c.t >= 0 && c.t < (c.life ?? 1.6)).sort((a, b) => a.t - b.t)[0];   // newest bid / info card, top centre
    if (live) { const sc = pop(live.t), op = Math.min(1, ((live.life ?? 1.6) - live.t) / 0.15), col = live.col ?? '#F4C430';
      out.push(<div key="card" style={{position: 'absolute', left: '50%', top: 0.085 * height, transform: `translate(-50%, 0) rotate(-3deg) scale(${sc})`, opacity: op,
        padding: `${10 * k}px ${30 * k}px`, borderRadius: 16 * k, border: `${7 * k}px solid ${col}`, background: '#FFFDF5', boxShadow: `0 ${8 * k}px 0 rgba(36,23,38,0.55)`,
        fontFamily: FONT, fontSize: 66 * k, color: '#241726', letterSpacing: 1 * k, whiteSpace: 'nowrap'}}>{live.txt}</div>); } }
  if (st.sold >= 0) { const sc = pop(st.sold);
    out.push(<div key="sold" style={{position: 'absolute', left: '50%', top: 0.545 * height, transform: `translate(-50%, 0) rotate(-6deg) scale(${sc})`, padding: `${14 * k}px ${34 * k}px`,
      border: `${8 * k}px solid #B82424`, borderRadius: 10 * k, fontFamily: FONT, fontSize: 70 * k, color: '#B82424', background: 'rgba(255,250,236,0.92)', letterSpacing: 4 * k, whiteSpace: 'nowrap'}}>SOLD · $3,000</div>); }
  if (st.eq >= 0) { const sc = pop(st.eq);
    out.push(<div key="eq" style={{position: 'absolute', left: '50%', top: 0.6 * height, transform: `translate(-50%, 0) scale(${sc})`, padding: `${12 * k}px ${26 * k}px`, borderRadius: 14 * k,
      fontFamily: FONT, fontSize: 46 * k, color: '#241726', background: '#FFFDF5', border: `${6 * k}px solid #F4C430`, whiteSpace: 'nowrap'}}>$3,000 − $20 = <span style={{color: '#2e7a3a'}}>$2,980</span> → STUB #19</div>); }
  if (st.dim > 0) out.push(<div key="dim" style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 38%, rgba(20,10,4,${0.42 * st.dim}) 100%)`}} />);
  return <>{out}</>;
};
