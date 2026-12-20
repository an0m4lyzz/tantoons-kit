// Tantoons ep.8 "Nah, I'd Win" camera: 14 shots, one idea per take, no recycled hook framing; keys are word-locked (stage.ts T_).
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {getInputProps} from 'remotion';
import {SHOT_REAL as R} from './timeline';
import {sqWorld, sorenAt} from './places';
import {T_, P_, SPLIT12} from './stage';
export const PROPS: Props = {};
const ALT = (() => { try { return !!(getInputProps() as any).alt; } catch { return false; } })();
/** centre of the e5-h8 corner of board n (the smothered-mate square block) */
const corner = (n: number, r = 0.13, A = 'f6', B = 'g7') => { const a = sqWorld(n, A), b = sqWorld(n, B); return `pos:${((a[0] + b[0]) / 2).toFixed(3)},${(a[1] + 0.035).toFixed(3)},${((a[2] + b[2]) / 2).toFixed(3)},${r}`; };
const head = (p: number[], y: number, r = 0.32) => `pos:${p[0].toFixed(3)},${y},${p[2].toFixed(3)},${r}`;
const MAIN: Take[] = [
  {name: 'hook', why: '1A thumbnail: low split-depth push - Mr. Boater foreground right, blindfolded Soren beyond under the 99-0 glow', keys: [K(0, ['boater', 'soren'], 'MS', 72, -4, 34, {push: 1.08, track: 0})]},
  {name: 'hook_mac', why: '1B whip-tilt: oblique low macro over the e5-h8 corner - the White knight drops toward the boxed king', keys: [K(2.3, corner(2, 0.16, 'f7', 'h8'), 'CU', 100, 16, 32, {push: 1.06, track: 0})]},
  {name: 'hook_flash', why: '0.5 s flash-forward: Soren, blindfold down, wide-eyed', keys: [K(T_.hookFlash, head(sorenAt(2), 1.42, 0.3), 'CU', 160, 2, 36, {track: 0})]},
  {name: 'hall', why: '24 mm crane gliding down the aisle under SOREN: 99 - 0', keys: [K(R.hall, 'pos:0,1.4,-2.0,1.5', 'WS', 0, 16, 58, {track: 0}), K(7.6, 'pos:0.2,1.2,-3.4,0.8', 'WS', 0, 9, 50, {move: 'dolly', dur: 2.2, track: 0})]},
  {name: 'reporter', why: '3A 50 mm side medium: the reporter leans in with the bellows camera', keys: [K(R.reporter, 'reporter', 'MS', -40, 4, 40, {push: 1.05, track: 0})]},
  {name: 'nah', why: '3B/3C 85 mm close-up: his left hand tugs the blindfold down; hard snap into the B&W freeze panel', keys: [K(R.nah, head(P_.sorenInterview, 1.36, 0.3), 'CU', -6, 2, 34, {push: 1.04, track: 0})]},
  {name: 'prize', why: '50 mm push-in on the $1,000 easel', keys: [K(R.prize, 'pos:3.66,1.15,-3.80,0.62', 'MS', -34, 3, 40, {push: 1.12, track: 0})]},
  {name: 'seat1', why: 'Board 1 (cobalt): Leo, the envelope, the glasses', keys: [K(R.seat1, 'leo', 'MS', 150, 8, 38, {track: 0})]},
  {name: 'seat2', why: 'hard cut to Board 2 (crimson): Mr. Boater folds his hands, glances left', keys: [K(R.seat2, 'boater', 'MS', -150, 8, 38, {track: 0})]},
  {name: 'mate2', why: 'MOVE 21: low two-shot over Board 2 - Soren grins over the board, Mr. Boater calm', keys: [K(R.mate2, ['soren', 'boater'], 'MS', 118, 4, 38, {track: 0})]},
  {name: 'mate2_mac', why: 'the slam: e5-h8 corner macro, knight g5-f7, the king tips', keys: [K(26.55, corner(2, 0.17, 'f7', 'h8'), 'CU', 118, 20, 32, {track: 0})]},
  {name: 'twin', why: '7A after the hush: macro over Board 1 corner - Leo slides the quiet knight', keys: [K(R.twin, corner(1, 0.15, 'g6', 'g7'), 'CU', -60, 20, 32, {track: 0})]},
  {name: 'twin_s', why: '7B whip-pull: violet medium on Soren from inside the horseshoe - the blindfold torn down, chalk-pale', keys: [K(31.55, head(sorenAt(1), 1.3, 0.42), 'MCU', 150, 4, 40, {track: 0})]},
  {name: 'twin_c', why: '7C warm pull-back: Leo with the $1,000 check, the crowd erupts behind the rope', keys: [K(T_.cheer, 'leo', 'MS', 170, 12, 42, {push: 0.94, track: 0})]},
  {name: 'pivot', why: 'iris rises off Mr. Boater\'s calm eyes', keys: [K(R.pivot, 'boater', 'CU', -150, 6, 32, {track: 0})]},
  {name: 'colors', why: '28 mm overhead isometric schematic of the whole horseshoe', keys: [K(R.colors, 'pos:1.2,0.6,0.9,0.82', 'WS', 90, 40, 50, {track: 0})]},
  {name: 'copyW', why: 'overhead push bridging Board 2 (right) and Board 1 (left)', keys: [K(R.copyW, 'pos:1.2,0.6,0.9,0.8', 'WS', 90, 42, 50, {push: 1.05, track: 0})]},
  {name: 'copyB', why: '15 deg lower angled perspective over the front horseshoe', keys: [K(R.copyB, 'pos:1.2,0.6,0.9,0.8', 'WS', 82, 36, 50, {track: 0})]},
  {name: 'lapse', why: '12A symmetric centre push, MOVE 1 -> 21', keys: [K(R.lapse, 'pos:1.2,0.6,0.9,0.82', 'WS', 90, 38, 50, {push: 1.1, track: 0})]},
  {name: 'lapse_b', why: '12B stacked split: Board 1 corner (top half)', keys: [K(SPLIT12[0], corner(1, 0.15, 'g6', 'g7'), 'CU', -60, 22, 30, {sy: 0.34, track: 0})]},
  {name: 'awe', why: '50 mm slow push on Soren between the blue (left) and red (right) lamps', keys: [K(R.awe, head(P_.aisleFront, 1.32, 0.34), 'MCU', 0, 2, 42, {push: 1.1, track: 0})]},
  {name: 'tip', why: '85 mm warm medium close on Mr. Boater; eases back over the last 1.5 s to reveal Soren (left) and Leo (right)', keys: [K(R.tip, 'boater', 'MCU', 0, 3, 36, {track: 0}), K(61.9, ['boater', 'sorenBare', 'leo'], 'MS', 0, 4, 40, {move: 'dolly', dur: 1.5, track: 0})]},
];
const ALT_T: Take[] = [{name: 'lapse_b', why: '12B stacked split: Board 2 corner (bottom half, ALT pass)', keys: [K(SPLIT12[0], corner(2, 0.15, 'g6', 'g7'), 'CU', 118, 22, 30, {sy: -0.5, track: 0})]}];
export const TAKES: Take[] = ALT ? MAIN.map((t) => ALT_T.find((a) => a.name === t.name) ?? t) : MAIN;
export const KICKS: Kick[] = [{t: T_.hookSlam, a: 4, z: 0.03}, {t: T_.bare, a: 2, z: 0.015}, {t: T_.mate2 + 0.05, a: 4, z: 0.04}, {t: T_.twinMate + 0.05, a: 4, z: 0.04}];
export const WHIPS: Whip[] = [{t: 2.3, s: 1}, {t: 31.55, s: -1}];
export const FLASHES: Flash[] = [{t: 4.75, a: 0.5}, {t: T_.panel, a: 0.35}];
