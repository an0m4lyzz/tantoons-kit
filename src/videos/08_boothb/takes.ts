// Tantoons ep.7 "Booth B" camera. Hall cameras all stand on the +z side (az -35..35): Booth A left, C right, mic centre-left,
// patchboard right-centre (180-degree rule). Booth B cameras: az 180 = from the door/hallway side looking at the window (Victor
// with the studio bokeh behind him); az ~0 = from the window side looking at the door. Overhead inserts on the desk: az 0, el 55-72.
// Every shot has its own angle - the cold-open framings are never reused later.
// ALT (render prop {alt: true}): the second pass for the diagonal split screens = Victor's half.
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {getInputProps} from 'remotion';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {};
const ALT = (() => { try { return !!(getInputProps() as any).alt; } catch { return false; } })();
const NOTE = 'pos:40.62,0.76,-1.0,0.17';           // right page of the desk notebook
const MAIN: Take[] = [
  // ---- ACT 1 ----
  {name: 'hook', why: 'thumbnail hero: low-angle push-in, Boater at the ribbon mic, ON AIR snaps on above him', keys: [K(0, ['boater', 'pos:-0.85,2.42,0.75,0.55'], 'MS', 14, -12, 36, {push: 1.12, track: 0})]},
  {name: 'hook_slam', why: 'whip up into Booth B: overhead, a hand slams the black notebook shut beside the red apple', keys: [K(2.2, 'pos:40.5,0.78,-1.0,0.26', 'CU', -18, 58, 38, {push: 1.06, track: 0})]},
  {name: 'hook_door', why: 'inside Booth B behind Victor: stopwatch on "ten seconds", the door bursts open on "caught", Hale in the doorway, the apple drops', keys: [K(4.0, ['pos:40.6,1.1,-2.4,0.45'], 'MS', 20, 4, 60, {push: 1.05, track: 0})]},
  {name: 'rule', why: 'moody overhead macro: the gold pen writes MILLER\'S TAILOR; CLOSED stamp', keys: [K(R.rule, NOTE, 'CU', 22, 64, 36, {push: 1.06, track: 0})]},
  {name: 'chute', why: 'tilt down the glass chute: the slip rockets into the catch basket', keys: [K(R.chute, 'pos:0,2.35,-3.2,0.55', 'MS', -6, 6, 38, {track: 0}),
    K(R.chute + 0.75, 'pos:0,1.0,-2.95,0.5', 'MS', -6, 14, 38, {move: 'pan', dur: 0.55, track: 0})]},
  {name: 'bakery', why: 'warm cutaway: Grandma worried outside her window, the CLOSED? shadow on the glass', keys: [K(R.bakery, ['gran', 'pos:-40.65,1.15,-0.95,0.8'], 'MS', 8, 4, 40, {push: 1.05, track: 0})]},
  {name: 'booths', why: '24 mm wide symmetrical low angle up at A B C and the three pipes, tilting down to Hale', keys: [K(R.booths, 'pos:0,2.95,-3.2,2.6', 'WS', 0, -8, 68, {track: 0}),
    K(R.booths + 2.4, ['hale', 'pos:0,1.9,-3.1,1.0'], 'MS', 0, 0, 44, {move: 'pan', dur: 1.1, track: 0})]},
  {name: 'apple', why: '50 mm close-up inside Booth B pushing in: the toss, then the line', keys: [K(R.apple, 'victor', 'MCU', 180, 4, 52, {push: 1.12, track: 0})]},
  {name: 'mic', why: 'cool medium on the floor: he walks up to the mic, flips the toggle, thumb to chin', keys: [K(R.mic, 'boater', 'MS', 24, 3, 40, {push: 1.04, track: 0})]},
  {name: 'split1', why: 'split top-left: Boater leaning into the mic (cool)', keys: [K(R.split1, 'boater', 'MS', 28, 2, 34, {sx: -0.2, sy: 0.12, track: 0})]},
  {name: 'result', why: 'stopwatch wipe -> inside Booth B facing the door: it bursts open, Hale strides in holding up the wet-ink notebook', keys: [K(R.result, 'pos:41.0,1.0,-2.5,0.52', 'MS', 10, 4, 54, {push: 1.03, track: 0})]},
  {name: 'result_v', why: 'hard cut on "and Victor froze": behind-the-desk MCU, the apple slips from his fingers', keys: [K(38.4, 'victor', 'MCU', 180, 4, 52, {push: 1.07, track: 0})]},
  // ---- ACT 2 (flashback) ----
  {name: 'pivot', why: 'iris in on his composed eyes', keys: [K(R.pivot, 'boater', 'CU', 8, 2, 30, {push: 1.08, track: 0})]},
  {name: 'peels', why: 'low floor macro down the hallway to BOOTH B: three red peels, his shoe steps in', keys: [K(R.peels, 'pos:40.15,0.18,-3.42,0.42', 'CU', 200, 8, 48, {push: 1.06, track: 0})]},
  {name: 'flicker', why: 'from the floor up at A B C: the slip drops, only B\'s green lamp dips; Boater lower-left looks up', keys: [K(R.flicker, ['boater', 'pos:0,3.45,-3.0,1.6'], 'WS', -10, -6, 50, {track: 0})]},
  {name: 'cuff', why: 'over-the-shoulder macro on Victor\'s wrist: the ink smudge; then his tiny nod', keys: [K(R.cuff, 'pos:1.2,0.97,-0.5,0.2', 'CU', -28, 4, 34, {track: 0})]},
  {name: 'cuff_nod', why: 'hard cut to Mr. Boater\'s tiny knowing nod (a fast pan here swept the lens across the floor)', keys: [K(47.75, 'boater', 'MCU', -12, 2, 34, {track: 0})]},
  {name: 'wire', why: 'push-in on the patchboard: the CITY ANTENNA plug comes out; then he signals Hale', keys: [K(R.wire, 'pos:1.24,1.02,0.7,0.42', 'CU', 10, 6, 36, {push: 1.08, track: 0}),
    K(50.25, ['boater', 'hale'], 'WS', 12, 5, 48, {move: 'arc', dur: 0.9, track: 0})]},
  // ---- ACT 3 ----
  {name: 'bait', why: 'crimson overhead: the pen whips GRANDMA\'S BAKERY across the page', keys: [K(R.bait, NOTE, 'CU', -6, 72, 34, {push: 1.07, track: 0})]},
  {name: 'split2', why: 'split top-left: Boater calm at the mic (cool)', keys: [K(R.split2, 'boater', 'MS', -24, 0, 32, {sx: -0.2, sy: 0.12, track: 0})]},
  {name: 'catch', why: 'whip-tilt down pipe B -> the centre chute -> SMACK into Hale\'s waiting hand', keys: [K(R.catch, 'pos:0,2.35,-3.2,0.45', 'MS', 6, 0, 36, {track: 0}),
    K(57.62, 'pos:0,1.25,-3.0,0.45', 'MS', 6, 6, 38, {move: 'whip', dur: 0.28, track: 0}), K(57.95, ['hale', 'pos:0.2,1.05,-2.9,0.3'], 'MS', -12, 4, 40, {move: 'pan', dur: 0.35, track: 0})]},
  // ---- ACT 4 ----
  {name: 'check', why: 'hero low angle: the lights come up, he lifts the unplugged CITY ANTENNA plug', keys: [K(R.check, 'boater', 'MS', -14, -4, 38, {push: 1.08, track: 0})]},
  {name: 'check_react', why: 'reaction cut back to the behind-desk MCU (same lens as result_v): Victor still frozen, sweating', keys: [K(60.55, 'victor', 'MCU', 180, 4, 52, {push: 1.04, track: 0})]},
  {name: 'check_back', why: 'back on his calm, warm smile: "in Booth B."', keys: [K(61.65, 'boater', 'MCU', 4, -6, 34, {push: 1.05, track: 0})]},
  {name: 'finale', why: 'golden morning at the bakery: the sign flips to OPEN, he strolls past and tips his hat', keys: [K(62.5, ['gran', 'boater'], 'MS', 14, 4, 46, {push: 0.95, track: 0})]},
];
/** the Victor half of the split screens (bottom-right, crimson) */
const ALT_T: Take[] = [
  {name: 'alt_s1', why: 'split bottom-right: Victor\'s eyes widen as the radio crackles; the apple freezes mid-air', keys: [K(R.split1, 'victor', 'MCU', 172, 4, 50, {sx: 0.5, sy: -0.5, track: 0})]},
  {name: 'alt_s2', why: 'split bottom-right: shadowed eyes and the smirk - "Just as planned."', keys: [K(R.split2, 'victor', 'CU', 192, 2, 30, {sx: 0.22, sy: -0.22, track: 0})]},
];
export const TAKES: Take[] = ALT ? [...MAIN.filter((t) => !t.name.startsWith('split')), ...ALT_T].sort((a, b) => a.keys[0].at - b.keys[0].at) : MAIN;
export const KICKS: Kick[] = [{t: 0.1, a: 3, z: 0.02}, {t: 2.58, a: 4, z: 0.03}, {t: 35.72, a: 5, z: 0.04}, {t: 49.05, a: 3, z: 0.02}, {t: 58.36, a: 4, z: 0.03}];
export const WHIPS: Whip[] = [{t: 2.2, s: 1}, {t: 57.62, s: -1}];
export const FLASHES: Flash[] = [{t: 4.0, a: 0.5}];
