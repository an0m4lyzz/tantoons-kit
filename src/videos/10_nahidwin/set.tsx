// Tantoons ep.8 "Nah, I'd Win": the Art Deco chess conservatory set + per-frame board states + held props + 2D overlays.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {charPts} from '../../engine/camera/camera';
import {WORDS, CAPS} from './timeline';
import {stage, type Stage, T_, PANEL, SPLIT12} from './stage';
import {shotAt} from '../../engine/core/clock';
import {getInputProps} from 'remotion';
import {HALL, TABLE, tableAt, tableYaw, onTable, chalSeat, ENDGAME, simulPieces, type V3} from './places';
import {usePropMats, type PM, M, box, cyl, cone, plane, circ, ChessTable, Chair, Pendant, Scoreboard, Banner, PrizeEasel, Envelope, CheckProp, FlashCamera, FONT, cl, sm} from './props';
type P = {d: SD; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod?: any};
export const AUDIO: {voice: string | null; bed: string | null} = {voice: '10_nahidwin/voice.wav', bed: null};
export const ALT = (() => { try { return !!(getInputProps() as any).alt; } catch { return false; } })();   // second pass: the Board 2 (bottom) half of the stacked split (shot 12B)
export const FX_LAMPS: [number, number, number][] = [];
export const FX_SHAFTS: [number, number][] = [];
export const NO_MOOD_PRACTICALS = true;
export const NIGHT = {sun: '#6a5a78', amb: '#2e2630', sky: '#2c2430', ground: '#1a1214', rim: '#ffd9a0', fog: '#140e10', tint: '#d8c8c0'};

type SD = PM;
export const useSetData = () => usePropMats();

const CROWD: [number, number, number][] = [[-4.2, 3.9, 1.0], [-3.5, 4.2, 1.06], [-2.8, 3.8, 0.95], [-1.9, 4.3, 1.04], [-1.0, 3.9, 0.98], [1.0, 3.9, 1.02], [1.8, 4.25, 0.96], [2.7, 3.85, 1.05], [3.5, 4.2, 0.98], [4.3, 3.9, 1.03]];
/** glowing copy arc HIGH above the tables (apex 1.5 m over the boards, clear of every head and the caption band), from one board to the other */
const CopyArc: React.FC<{m: PM; a: NonNullable<Stage['arc']>}> = ({m, a}) => {
  const A = tableAt(a.from), B = tableAt(a.to), y0 = TABLE.TOP + 0.25;
  const curve = useMemo(() => new THREE.QuadraticBezierCurve3(new THREE.Vector3(A[0], y0, A[2]), new THREE.Vector3((A[0] + B[0]) / 2, y0 + 1.1, (A[2] + B[2]) / 2 - 0.4), new THREE.Vector3(B[0], y0, B[2])), [a.from, a.to]);
  const u = cl(a.u), head = 1 - Math.pow(1 - cl(u * 1.25), 3), tail = cl((u - 0.55) / 0.45);   // Razor Snap: the line zips out, then retracts into the target
  const n = 48, i0 = Math.floor(tail * n), i1 = Math.max(i0 + 2, Math.floor(head * n));
  const pts = curve.getSpacedPoints(n).slice(i0, i1 + 1);
  const geo = useMemo(() => pts.length > 1 ? new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 0.035, 10) : null, [i0, i1, a.from]);
  if (!geo) return null;
  const tip = curve.getPointAt(Math.min(1, head));
  const mat = a.col === 'white' ? m.arcWhite : m.arcGold;
  return <group><mesh geometry={geo} material={mat} renderOrder={8} /><mesh geometry={plane} material={a.col === 'white' ? m.glowGold : m.glowGold} position={[tip.x, tip.y, tip.z]} scale={0.6} renderOrder={9} /></group>;
};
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
          {!st.things.schem && <Pendant m={m} drop={HALL.H - 2.35} cone={coneM} glow={glowM} spread={0.62} />}
          <pointLight position={[0, -(HALL.H - 1.5), 0]} color={col} intensity={k * 5} distance={4.2} decay={2} />
        </group>; })}
      {/* warm gilded stage beams down the aisle */}
      {L.gold > 0 && [[-1.2, -2.6], [1.2, -2.6], [0, -4.6]].map(([x, z], i) => <group key={i} position={[x, HALL.H, z]}>
        <mesh geometry={cone} material={m.coneGold} position={[0, -HALL.H / 2, 0]} scale={[0.8, HALL.H, 0.8]} renderOrder={6} />
      </group>)}
      <pointLight position={[0, 3.4, -6.4]} color="#ffd9a0" intensity={6 * L.gold} distance={7} decay={2} />
      {/* the exhibition crowd behind the velvet rope (soft dark silhouettes); they jump on the cheer */}
      {(st.things.crowdBase || st.crowd) ? CROWD.map(([x, z, h], i) => { const j = st.crowd ? Math.abs(Math.sin((st.things.T ?? 0) * 9 + i * 1.7)) * 0.12 : 0;
        return <mesh key={'cr' + i} geometry={plane} material={m.crowdSil} position={[x, 0.82 * h + j, z]} scale={[0.62 * h, 1.64 * h, 1]} />; }) : null}
      {st.arc && <CopyArc m={m} a={st.arc} />}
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

export const filterAt = (f: number) => {
  const t = f / 30, n = shotAt(f).name;
  if (t >= PANEL[0] && t < PANEL[1]) return 'grayscale(1) contrast(2.1) brightness(1.08)';   // Pass A: stark ink B&W
  if (['pivot', 'colors', 'copyW', 'copyB'].includes(n) || (n === 'lapse' && t < SPLIT12[0])) return 'saturate(0.55) sepia(0.22) hue-rotate(-8deg) brightness(0.98) contrast(1.05)';   // Act 3 slate-gold schematic
  if (n === 'tip') return 'saturate(1.08) sepia(0.12) brightness(1.04)';   // Act 4 warm amber
  return '';
};
const HUDF = FONT;
const Pill: React.FC<{k: number; txt: string; col: string; x: number; y: number; right?: boolean}> = ({k, txt, col, x, y, right}) => (
  <div style={{position: 'absolute', [right ? 'right' : 'left']: x, top: y, padding: `${10 * k}px ${22 * k}px`, borderRadius: 40 * k, background: 'rgba(14,10,14,.78)', border: `${4 * k}px solid ${col}`,
    fontFamily: HUDF, fontSize: 34 * k, color: '#FFFDF5', letterSpacing: 1 * k, whiteSpace: 'nowrap', boxShadow: `0 0 ${24 * k}px ${col}`}}>{txt}</div>);
export const Overlay: React.FC<{f: number; width: number; height: number}> = ({f, width, height}) => {
  const t = f / 30, n = shotAt(f).name, k = width / 1080, out: React.ReactNode[] = [], st = stage(f);
  const pop = (tt: number) => tt < 0 ? 0 : tt < 0.25 ? 1 + 0.3 * Math.sin((tt / 0.25) * Math.PI) * (1 - tt / 0.25) : 1;
  // flashbulb white pop (0.14 s)
  if (st.things.flash > 0) out.push(<div key="fl" style={{position: 'absolute', inset: 0, background: '#fffdf2', opacity: 0.85 * st.things.flash}} />);
  // the blindfold tug: an ivory smear streaks from the eyes down to the collar (CU framing is fixed in this shot)
  if (st.things.tug > 0) { const u = sm(st.things.tug), y = 0.555 + 0.3 * u;
    out.push(<div key="tg" style={{position: 'absolute', left: 0.08 * width, width: 0.85 * width, top: (y - 0.035 - 0.15 * Math.sin(u * Math.PI)) * height, height: (0.07 + 0.15 * Math.sin(u * Math.PI)) * height,
      borderRadius: 40 * k, background: 'linear-gradient(rgba(243,234,214,0) 0%, rgba(243,234,214,.55) 60%, rgba(243,234,214,.95) 100%)', opacity: 1 - 0.6 * u, filter: `blur(${10 * k}px)`}} />); }
  // 2-pass manga freeze: halftone speed lines + Pass B colour accents ABOVE the B&W pass (amber eye glints + the title)
  if (t >= PANEL[0] && t < PANEL[1]) {
    const u = t - PANEL[0];
    out.push(<div key="sl" style={{position: 'absolute', inset: 0, background: `repeating-conic-gradient(from 0deg at 43% 52%, rgba(0,0,0,.0) 0deg 4deg, rgba(0,0,0,.55) 4deg 5deg)`, mixBlendMode: 'multiply',
      WebkitMaskImage: 'radial-gradient(ellipse 60% 40% at 43% 54%, transparent 70%, black 100%)', maskImage: 'radial-gradient(ellipse 60% 40% at 43% 54%, transparent 70%, black 100%)'}} />);
    out.push(<div key="ht" style={{position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(0,0,0,.35) 30%, transparent 32%)', backgroundSize: `${14 * k}px ${14 * k}px`, mixBlendMode: 'multiply',
      WebkitMaskImage: 'radial-gradient(ellipse 60% 40% at 43% 54%, transparent 80%, black 110%)', maskImage: 'radial-gradient(ellipse 60% 40% at 43% 54%, transparent 80%, black 110%)'}} />);
    for (const [ex, ey] of EYES) out.push(<div key={'ey' + ex} style={{position: 'absolute', left: ex * width, top: ey * height, width: 96 * k, height: 96 * k, transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * Math.sin(u * 9)})`, borderRadius: '50%',
      background: 'radial-gradient(circle, rgba(255,214,120,.95) 0%, rgba(244,160,40,.55) 35%, rgba(244,160,40,0) 70%)', mixBlendMode: 'screen'}} />);
    out.push(<div key="ttl" style={{position: 'absolute', left: '50%', top: 0.2 * height, transform: `translate(-50%,0) rotate(-4deg) scale(${pop(u)})`, fontFamily: HUDF, fontSize: 120 * k, color: '#FFE08A',
      WebkitTextStroke: `${10 * k}px #141414`, paintOrder: 'stroke fill', textShadow: `0 0 ${30 * k}px rgba(255,190,60,.8)`, whiteSpace: 'nowrap'}}>"Nah, I'd win."</div>);
  }
  // HUD pills (Board identity) - seat shots, schematic
  if (n === 'seat1') out.push(<Pill key="p1" k={k} txt="BOARD 1 • LEO (W)" col="#2E86FF" x={0.1 * width} y={0.15 * height} />);
  if (n === 'seat2') out.push(<Pill key="p2" k={k} txt="BOARD 2 • MR. BOATER (B)" col="#E03131" x={0.1 * width} y={0.15 * height} right />);
  if (n === 'colors' || n === 'copyW' || n === 'copyB') {
    out.push(<Pill key="c1" k={k * 0.9} txt="BOARD 1 • LEO (WHITE)" col="#2E86FF" x={0.07 * width} y={0.175 * height} />);
    out.push(<Pill key="c2" k={k * 0.9} txt="BOARD 2 • MR. BOATER (BLACK)" col="#E03131" x={0.06 * width} y={0.505 * height} />);
  }
  // EARLIER tag (Act 3)
  if (['colors', 'copyW', 'copyB'].includes(n) || (n === 'lapse' && t < SPLIT12[0])) { const u = Math.min(1, (t - 37.1) / 0.3);
    out.push(<div key="ea" style={{position: 'absolute', left: 0.12 * width, top: 0.105 * height, opacity: u, padding: `${10 * k}px ${22 * k}px`, border: `${5 * k}px double #f4dca0`, borderRadius: 6 * k, background: 'rgba(30,26,34,.6)',
      fontFamily: HUDF, fontSize: 38 * k, color: '#f8e8c0', letterSpacing: 2 * k}}>EARLIER — HOW IT WORKED</div>); }
  // move counter (brass), upper right safe zone
  if (st.things.counter) out.push(<div key="mv" style={{position: 'absolute', right: 0.17 * width, top: 0.15 * height, transform: `scale(${pop(t - (n === 'mate2' ? 24.8 : [47.7, 48.6, 49.5, 50.3][[1, 7, 14, 21].indexOf(st.things.counter)] ?? 0))})`,
    padding: `${8 * k}px ${20 * k}px`, borderRadius: 10 * k, background: 'linear-gradient(#e8c66a, #b8892e)', border: `${4 * k}px solid #5a3a10`, fontFamily: HUDF, fontSize: 44 * k, color: '#2a1a08'}}>MOVE {st.things.counter}{st.things.counter === 21 ? '!' : ''}</div>);
  // schematic pulse ring on the board that moves first (Board 2) then Board 1
  if (st.things.pulse) out.push(<div key="pl" style={{position: 'absolute', left: (st.things.pulse === 2 ? 0.55 : 0.46) * width, top: (st.things.pulse === 2 ? 0.615 : 0.33) * height, width: 230 * k, height: 230 * k, transform: 'translate(-50%,-50%)', borderRadius: '50%',
    border: `${8 * k}px solid rgba(255,215,110,${0.5 + 0.4 * Math.sin(t * 10)})`, boxShadow: `0 0 ${40 * k}px rgba(255,215,110,.8)`}} />);
  // 12B stacked split: violet flash on the horizontal seam (the halves are composited in ffmpeg)
  if (t >= SPLIT12[0] && t < SPLIT12[1]) { const v = t >= T_.twinMate ? Math.max(0, 1 - (t - T_.twinMate) / 0.6) : 0;
    out.push(<div key="sp" style={{position: 'absolute', top: height / 2 - 6 * k, left: 0, right: 0, height: 12 * k, background: '#f4ead6', boxShadow: `0 0 ${30 + 60 * v}px rgba(132,94,194,${0.6 + 0.4 * v})`}} />);
    out.push(<Pill key="s1" k={k * 0.85} txt="BOARD 1 • LEO" col="#2E86FF" x={0.07 * width} y={0.105 * height} />);
    out.push(<Pill key="s2" k={k * 0.85} txt="BOARD 2 • MR. BOATER" col="#E03131" x={0.07 * width} y={0.59 * height} />);
    if (v > 0) out.push(<div key="sv" style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 50% 45%, rgba(132,94,194,${0.45 * v}) 0%, rgba(132,94,194,0) 70%)`}} />); }
  // violet convergence wash (7B) / iris (pivot)
  if (n === 'twin' && st.lamps.violet > 0) out.push(<div key="vi" style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, rgba(132,94,194,.0) 30%, rgba(80,40,140,.45) 100%)'}} />);
  if (n === 'pivot') { const u = Math.min(1, (t - 36.22) / 0.55), r = 4 + 130 * u;
    out.push(<div key="ir" style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 50% 40%, rgba(0,0,0,0) ${r * 0.6}%, #120a12 ${r * 0.6 + 0.8}%)`}} />); }
  if (n === 'twin' || n === 'awe' || n === 'tip') out.push(<div key="vg" style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 55%, rgba(10,6,4,.35) 100%)'}} />);
  return <>{out}</>;
};
/** screen positions (fractions) of Soren's two eyes in the freeze-panel lens - measured on the hero still */
export const EYES: [number, number][] = [[0.313, 0.583], [0.589, 0.577]];
// captions: Sentence/Title case words from the script, ivory with a 4 px stroke at y = 72 %; keyword colours per the brief
const ICE = '#4FC3F7', GOLD = '#F4C430';
const HL: [string[], string][] = [[['Blindfolded'], ICE], [['Soren'], ICE], [['Nah,', "I'd", 'win.'], ICE], [['checkmate', 'himself.'], ICE], [['beat', 'the', 'best.'], ICE],
  [['ninety-nine'], GOLD], [['One', 'thousand', 'dollars'], GOLD], [['Twenty-one', 'moves'], GOLD], [['Board', 'One'], GOLD], [['Board', 'Two'], GOLD], [['Stand', 'proud.'], GOLD]];
const WCOL: (string | null)[] = (() => { const out: (string | null)[] = WORDS.map(() => null);
  for (const [ph, col] of HL) for (let i = 0; i + ph.length <= WORDS.length; i++) if (ph.every((w, j) => WORDS[i + j][0].replace(/[.,]$/, '') === w.replace(/[.,]$/, '')) && (ph.length > 1 || ph[0] !== 'Soren' || true)) {
    for (let j = 0; j < ph.length; j++) out[i + j] = col; if (ph[0] !== 'Soren' && ph[0] !== 'Board') break; }
  return out; })();
export const Caption: React.FC<{f: number; width: number; height: number}> = ({f, width, height}) => {
  const t = f / 30; let ci = -1;
  if (t >= PANEL[0] && t < PANEL[1]) return null;   // the freeze panel carries its own title
  for (let i = 0; i < CAPS.length; i++) if (WORDS[CAPS[i][0]][1] <= t) ci = i;
  if (ci < 0) return null;
  const [a, b] = CAPS[ci], end = WORDS[b][2] + 0.6;
  if (WORDS[a][1] >= PANEL[0] - 0.3 && WORDS[a][1] < PANEL[1]) return null;   // the quote lives on the panel only
  const next = CAPS[ci + 1] ? WORDS[CAPS[ci + 1][0]][1] : 1e9;
  if (t > Math.min(end, next)) return null;
  const k = width / 1080, u = cl((t - WORDS[a][1]) / 0.09), pp = 0.86 + 0.14 * (1 - Math.pow(1 - u, 3)) + 0.04 * Math.sin(u * Math.PI);
  return (<div style={{position: 'absolute', left: 0, right: 0, top: height * (t >= SPLIT12[0] && t < SPLIT12[1] ? 0.5 : 0.72), transform: `translateY(-50%) scale(${pp})`, textAlign: 'center', fontFamily: FONT, fontSize: 76 * k, lineHeight: 1.1,
    letterSpacing: 0.5 * k, color: '#FFFDF5', WebkitTextStroke: `${8 * k}px #141414`, paintOrder: 'stroke fill', textShadow: `0 ${4 * k}px 0 rgba(0,0,0,.55)`, padding: `0 ${90 * k}px`}}>
    {WORDS.slice(a, b + 1).map((w, i) => <span key={i} style={{color: WCOL[a + i] ?? '#FFFDF5'}}>{(i ? ' ' : '') + w[0].replace(/\.\.\.$/, '…')}</span>)}
  </div>);
};
void WORDS; void onTable; void chalSeat; void sm; void circ; void HALL;
