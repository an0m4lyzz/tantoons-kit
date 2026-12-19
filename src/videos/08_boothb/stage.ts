// Tantoons ep.7 "Booth B": staging per frame. Times are ABSOLUTE seconds (T = f / 30, identity timeline) taken from the real
// voice (audio_manifest.json), so mouths, props and lights line up with the words. Places: the radio hall (H), Booth B + the
// hallway behind it (BO), Grandma's bakery (BK), and flat-lay overhead inserts on Booth B's desk.
// Rules (Tantoons Bible): every shot declares its cast (only those are pushed), mouths move only inside the character's own
// quoted line (TALK windows), held props are parented to hand anchors in set.tsx, no recycled hook framing.
import {TOTAL, shotAt, cl, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {MeterP} from '../../engine/kits/downtown/street';
import {SHOT_REAL as R} from './timeline';
import {H, BO, BR, bo, bk, BKS} from './places';
export {TOTAL, shotAt};
type Act = PersonP['act']; type Ex = PersonP['expr'];
export type Place = 'hall' | 'booth' | 'bakery' | 'insert';
export type Held = {who: string; item: 'notebook' | 'pen' | 'apple' | 'slip' | 'plug' | 'loupe'; hand: 'R' | 'L'; open?: number; text?: string; prog?: number; wet?: boolean; up?: number; tag?: boolean; face?: 'cam' | 'up'};
export type Stage = {people: PersonP[]; cars: any[]; carts: any[]; meters: MeterP[]; things: Record<string, any>; extra: string[]; held: Held[];
  place: Place;
  onAir: number;                       // ON AIR sign 0..1
  lamps: [number, number, number];     // booth desk lamps A, B, C brightness (B flickers on every drop)
  patch: {cityIn: number; needle: number; boothOn: number; cityLamp: number};
  plugK: number;                       // 0 = city plug in its jack; 0..1 = being pulled into Boater's hand; 1 = in his hand
  slip: {seg: 'B' | 'A' | 'C' | 'centre' | 'out' | 'hand'; u: number; who?: string} | null;   // the complaint slip travelling the chutes
  apple: {mode: 'hand' | 'toss' | 'freeze' | 'drop' | 'desk' | 'gone'; who?: string; u?: number} | null;
  notebookDesk: {open: number; text: string; prog: number; wet: boolean} | null;   // the notebook lying on Booth B's desk
  insert: {kind: 'write' | 'slam'; prog: number; text: string; wet: boolean; open: number; hand: V3; apple: boolean} | null;   // overhead flat-lay
  door: number;                        // Booth B door open 0..1
  peels: boolean;
  sign: {k: number};                   // bakery door sign flip: 0 = CLOSED, 1 = OPEN
  closedShadow: number;                // the looming "CLOSED?" shadow on Grandma's window
  hallLight: number;                   // 0 = noir spot only .. 1 = warm studio lights fully on (act 4)
  // 2D overlay cues (set.tsx Overlay)
  grade: 'noir' | 'flash' | 'duel' | 'warm' | 'bakery';
  stamp: number;                       // seconds since the CLOSED stamp hit (-1 none)
  watch: number;                       // stopwatch wipe progress 0..1 (-1 none)
  iris: number;                        // pivot iris 0..1
  earlier: number;                     // "EARLIER" stamp opacity
  clues: number;                       // clue counter 0..3
  speed: number;                       // speed-line strength 0..1
  split: 'boater' | 'victor' | null;   // which side of the diagonal split this frame belongs to (composited after render)
};

// ---------- voice windows (absolute s, from audio_manifest.json) ----------
export const TALK: Record<string, [number, number][]> = {
  victor: [[23.199, 26.199], [55.056, 56.526]],
  boater: [[29.588, 31.268], [31.768, 33.718], [59.39, 62.25]],
};
const talking = (who: string, T: number) => (TALK[who] ?? []).some(([a, b]) => T >= a - 0.03 && T < b);
export const DROPS = [31.488, 54.776, 59.01];   // silence drops (music + voice out)
export const FINALE = 62.5;                     // the silent bakery tag starts
export const SPLIT = {s1: [31.86, 34.14] as [number, number], s2: [55.16, 56.706] as [number, number]};

// ---------- places of people ----------
export const P_ = {
  boaterMic: [H.MIC[0] + 0.42, 0, H.MIC[2] + 0.12] as V3,      // beside the mic, leaning in
  boaterPatch: [H.PATCH[0] - 0.75, 0, H.PATCH[2] + 0.6] as V3,
  haleBasket: [H.BASKET[0] + 0.62, 0, H.BASKET[2] + 0.42] as V3,   // right of the basket: his right hand reaches the spout
  victorSeat: bo(BR.SEAT[0], 0, BR.SEAT[2]),
  victorStand: bo(BR.SEAT[0] + 0.15, 0, BR.SEAT[2] + 0.05),
  victorTease: bo(0.4, 0, -1.75),
  haleDoor: bo(BR.DOOR_X - 0.42, 0, BR.Z0 + 0.55),
  boaterHallway: bo(-0.25, 0, -3.55),
  victorLobby: [0.95, 0, -0.6] as V3, boaterLobby: [-0.35, 0, 1.6] as V3,
  granWin: bk(-0.65, 0, BKS.FACADE_Z + 0.5),   // just outside her window, looking up the street
  granDoor: bk(BKS.DOOR_X - 0.55, 0, BKS.FACADE_Z + 0.42),
  boaterStroll0: bk(2.6, 0, 1.35), boaterStroll1: bk(1.75, 0, 1.25),
};
const lerp = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const sm = (x: number) => { const t = cl(x); return t * t * (3 - 2 * t); };
const SCL: Record<string, number> = {boater: 1, victor: 1.09, hale: 1.06, gran: 0.85};
const walkT = (t: number, t0: number, t1: number, a: V3, b: V3, who: string) => {
  const k = cl((t - t0) / (t1 - t0)), d = Math.hypot(b[0] - a[0], b[2] - a[2]), v = d / (t1 - t0);
  return {p: lerp(a, b, k), pace: v / (0.61 * (SCL[who] ?? 1)), moving: t >= t0 && t < t1 && d > 0.01};
};
/** B-lamp flicker: 100 -> 35 -> 100 % twice in 0.4 s after a drop at tDrop */
const flick = (T: number, tDrop: number) => { const u = T - tDrop; if (u < 0 || u > 0.42) return 1; return 1 - 0.65 * Math.max(0, Math.sin(u / 0.42 * Math.PI * 2)) ** 0.6; };
/** slip timing on the chute: drops from Booth B's slot at t0; 0.32 s down pipe B, 0.22 s down the centre chute, out the spout */
const slipAt = (T: number, t0: number): Stage['slip'] => { const u = T - t0; if (u < 0) return null; if (u < 0.32) return {seg: 'B', u: u / 0.32}; if (u < 0.54) return {seg: 'centre', u: (u - 0.32) / 0.22};
  if (u < 0.8) return {seg: 'out', u: (u - 0.54) / 0.26}; return {seg: 'hand', u: 1}; };

export function stage(f: number): Stage {
  const s = shotAt(f), T = f / 30, P: PersonP[] = [], Mt: MeterP[] = [];
  const st: Stage = {people: P, cars: [], carts: [], meters: Mt, things: {}, extra: [], held: [], place: 'hall', onAir: 0, lamps: [0.55, 1, 0.55],
    patch: {cityIn: 1, needle: 0.6 + 0.12 * Math.sin(T * 9) * Math.sin(T * 2.3), boothOn: 1, cityLamp: 1}, plugK: 0, slip: null, apple: null, notebookDesk: null, insert: null,
    door: 0, peels: true, sign: {k: 0}, closedShadow: 0, hallLight: 0, grade: 'noir', stamp: -1, watch: -1, iris: 0, earlier: 0, clues: 0, speed: 0, split: null};
  const push = (who: string, p: V3, list: [number, Act, Ex?][], o: Partial<PersonP> = {}) => {   // list times are ABSOLUTE seconds
    P.push({who: who as any, p, ...seq(T * 30, list.map(([a, b, c]) => [a * 30, b, c]) as any), talk: talking(who, T), ...o}); return P[P.length - 1]; };
  const victorBooth = (list: [number, Act, Ex?][], o: Partial<PersonP> = {}) => push('victor', P_.victorSeat, list, {gaze: bo(BR.NOTE[0], 0.8, BR.NOTE[2]), ...o});
  switch (s.name) {
    // ================= ACT 1: noir radio thriller =================
    case 'hook': {
      if (T < 2.2) {   // A: low push-in on Mr. Boater at the mic, thumb to chin; ON AIR snaps on at 0.1 s
        st.onAir = T >= 0.1 ? 1 : 0;
        push('boater', P_.boaterMic, [[-9, 'think', 'calm']], {gaze: [H.MIC[0], 1.3, H.MIC[2]], lean: 0.05});
      } else if (T < 4.0) {   // B: overhead insert on Booth B's desk: a gloved hand slams the black notebook shut beside the apple
        st.place = 'insert'; st.grade = 'noir';
        const k = sm((T - 2.55) / 0.22); st.insert = {kind: 'slam', prog: 1, text: "MILLER'S TAILOR", wet: false, open: 1 - k, hand: [0, 0.03 + 0.05 * (1 - k), -0.02], apple: true};
      } else {   // C: the tease. Victor (back to us) at his desk; a stopwatch ticks on "ten seconds"; on "caught" the door bursts open in white light, Hale's silhouette fills it, Victor jolts and drops the apple
        st.place = 'booth'; st.door = sm((T - 5.66) / 0.2); st.things.noRadio = 1;
        if (T >= 4.66 && T < 5.56) st.watch = (T - 4.66) / 0.9;
        const jolt = 5.86;
        push('victor', P_.victorTease, T < jolt ? [[-9, 'idle', 'smug']] : [[-9, 'idle', 'shock']], {gaze: bo(BR.DOOR_X, 1.5, BR.Z0), armR: [0.26, 0.3, -1, 1, 'open'], sweat: T > jolt, view: 'back'});
        if (T > 5.7) push('hale', bo(BR.DOOR_X, 0, BR.Z0 - 0.35), [[-9, 'idle', 'smirk']], {gaze: P_.victorTease});
        st.apple = T < jolt + 0.05 ? {mode: 'hand', who: 'victor'} : {mode: 'drop', who: 'victor', u: T - jolt - 0.05};
        st.notebookDesk = {open: 0, text: '', prog: 0, wet: false};
      }
      break; }
    case 'rule': {   // overhead insert: the gold pen writes MILLER'S TAILOR; the CLOSED stamp slams over it on "shut down"
      st.place = 'insert';
      const prog = sm((T - R.rule - 0.1) / 1.4);
      st.insert = {kind: 'write', prog, text: "MILLER'S TAILOR", wet: true, open: 1, hand: [0, 0, 0], apple: true};
      if (T >= 9.55) st.stamp = T - 9.55;
      break; }
    case 'chute': {   // tilt down the glass chute: a slip rockets down pipe B into the catch basket (WHOOSH-CLANK)
      st.lamps[1] = flick(T, 11.0);
      st.slip = slipAt(T, 11.0); if (st.slip && st.slip.seg === 'hand') st.slip = {seg: 'out', u: 1};
      break; }
    case 'bakery': {   // Grandma worried at her window; a "CLOSED?" shadow slides across the glass
      st.place = 'bakery'; st.grade = 'bakery';
      push('gran', P_.granWin, [[-9, 'clasp', 'worried']], {gaze: bk(0.2, 1.2, 2.5)});
      st.closedShadow = sm((T - R.bakery - 0.2) / 0.9);
      break; }
    case 'booths': {   // wide establishing: A, B, C up on the mezzanine, three pipes into one chute; Hale can't prove a thing
      const a = 16.2, b = 16.6, c = 17.0, shake = 19.1;
      const gz: V3 = T < a ? [H.BASKET[0], 1.0, H.BASKET[2]] : T < b ? [H.BOOTH_X[0], 3.4, -3.0] : T < c ? [0, 3.4, -3.0] : T < shake ? [H.BOOTH_X[2], 3.4, -3.0] : [H.BASKET[0] + 1.5, 1.3, 1.0];
      push('hale', P_.haleBasket, [[-9, 'holdUp', 'worried'], [shake, 'shrug', 'worried']], {gaze: gz, armR: T < shake ? [0.36, 0.34, -1, 1, 'fist'] : undefined});
      if (T < shake) st.held.push({who: 'hale', item: 'slip', hand: 'R', face: 'cam'});
      break; }
    case 'apple': {   // inside Booth B: the toss (hand -> gravity arc -> hand), then "This street is rotten. I'm cleaning it up."
      st.place = 'booth'; st.notebookDesk = {open: 1, text: '', prog: 0, wet: false};
      const toss0 = 21.85, toss1 = 22.55;
      victorBooth([[-9, 'idle', 'smug'], [23.0, 'idle', 'smirk'], [24.6, 'idle', 'smug']], {gaze: T < 23.1 ? bo(BR.SEAT[0] + 0.1, 1.5, BR.SEAT[2] + 0.2) : 'cam' as any,
        armR: [0.26, 0.3 + (T > toss0 - 0.1 && T < toss0 + 0.08 ? 0.05 * Math.sin((T - toss0 + 0.1) / 0.18 * Math.PI) : 0), -1, 1, 'open']});
      st.apple = T >= toss0 && T < toss1 ? {mode: 'toss', who: 'victor', u: (T - toss0) / (toss1 - toss0)} : {mode: 'hand', who: 'victor'};
      if (T > 24.2) {   // a second lazy toss under the line
        const t0 = 24.3, t1 = 24.95; if (T >= t0 && T < t1) st.apple = {mode: 'toss', who: 'victor', u: (T - t0) / (t1 - t0)};
      }
      break; }
    case 'mic': {   // he steps to the mic, flips the toggle (ON AIR flashes), thumb to chin: "Grandma's bakery stays open."
      const w = walkT(T, R.mic, R.mic + 1.3, [H.MIC[0] + 1.6, 0, H.MIC[2] + 0.6], P_.boaterMic, 'boater');
      const flip = 28.3;
      st.onAir = T >= flip ? 1 : 0;
      push('boater', w.p, w.moving ? [[-9, 'walk', 'calm']] : [[R.mic + 1.3, 'idle', 'calm'], [28.6, 'think', 'calm']],
        {pace: w.moving ? w.pace : undefined, gaze: [H.MIC[0], 1.35, H.MIC[2]], lean: T > 28.6 ? 0.05 : 0});
      break; }
    case 'split1': {   // DIAGONAL SPLIT (composited): top-left cool frame = Boater at the mic; bottom-right crimson frame = Victor in Booth B
      st.split = 'boater'; st.onAir = 1; st.grade = 'duel';
      push('boater', P_.boaterMic, [[-9, 'think', 'calm']], {gaze: [H.MIC[0], 1.35, H.MIC[2]], lean: 0.07});
      st.notebookDesk = {open: 1, text: '', prog: 0, wet: false};
      victorBooth([[-9, 'idle', 'smug'], [32.2, 'idle', 'surprised']], {gaze: bo(BR.RADIO[0], 0.9, BR.RADIO[2]), armR: [0.26, 0.3, -1, 1, 'open'], view: 'front'});
      st.apple = T < 32.0 ? {mode: 'toss', who: 'victor', u: cl((T - 31.6) / 0.8)} : {mode: 'freeze', who: 'victor', u: 0.5};   // frozen mid-air at his eyes widen
      st.things.radioCrackle = 1;
      break; }
    case 'result': {   // stopwatch wipe (10 ticks in 0.45 s) -> push through Booth B's flung-open door: Hale holds the wet-ink notebook + slip; Victor freezes
      st.place = 'booth';
      if (T < R.result + 0.45) st.watch = (T - R.result) / 0.45;
      st.door = sm((T - 35.7) / 0.2) + 0.06 * Math.sin(cl((T - 35.9) / 0.6) * Math.PI * 3) * (1 - cl((T - 35.9) / 0.6));   // bursts open on "door flew open"
      const hw = walkT(T, 35.95, 36.6, bo(0.78, 0, -3.5), bo(1.0, 0, -2.3), 'hale'), vR = bo(0.52, 0, -0.5);   // Hale strides in once the door is clear; Victor behind the desk
      push('hale', hw.p, hw.moving ? [[-9, 'walk', 'proud']] : [[-9, 'idle', 'proud'], [36.85, 'holdUp', 'smirk']], {pace: hw.moving ? hw.pace : undefined, gaze: vR, armR: [0.13, 0.3, -1, 1, 'fist'], armL: [0.28, 0.32, -1, 1, 'fist']});
      if (T < 38.4) {   // after the cut to Victor's desk MCU Hale stands beside that lens: his props would graze the frame edge
        st.held.push({who: 'hale', item: 'notebook', hand: 'R', open: 1, text: "GRANDMA'S BAKERY", prog: 1, wet: true, face: 'cam'});
        st.held.push({who: 'hale', item: 'slip', hand: 'L', face: 'cam'}); }
      st.things.noRadio = T < 38.4 ? 1 : 0;   // the door-side lens sits right over the radio; the desk MCU keeps it
      push('victor', vR, [[-9, 'idle', 'smug'], [38.5, 'idle', 'shock']], {gaze: T < 38.4 ? bo(0.4, 0.75, -1.0) : bo(0.54, 1.1, -2.4), sweat: T > 38.6, armR: [0.3, T < 38.75 ? 0.32 : 0.12, -1, 1, 'open']});
      st.apple = T < 38.75 ? {mode: 'hand', who: 'victor'} : {mode: 'drop', who: 'victor', u: T - 38.75};
      break; }
    // ================= ACT 2: the clue flashback (sepia-slate, EARLIER) =================
    case 'pivot': {   // iris in on his composed eyes; EARLIER stamp; clue numbers 1 2 3 tick in
      st.grade = 'flash'; st.iris = sm((T - R.pivot) / 0.5); st.earlier = sm((T - R.pivot - 0.25) / 0.35); st.clues = cl(Math.floor((T - R.pivot - 0.5) / 0.3) + 1, 0, 3);
      push('boater', [H.MIC[0] + 0.6, 0, H.MIC[2] + 0.4], [[-9, 'idle', 'calm']], {gaze: [0, 3.2, -3.0]});
      break; }
    case 'peels': {   // low floor macro down the hallway to BOOTH B's door: three red apple peels; his shoe steps in and pauses
      st.place = 'booth'; st.grade = 'flash'; st.earlier = 1; st.clues = 3;
      const w = walkT(T, R.peels + 0.3, R.peels + 1.2, bo(1.6, 0, -3.62), bo(0.62, 0, -3.62), 'boater');
      push('boater', w.p, w.moving ? [[-9, 'walk', 'calm']] : [[-9, 'idle', 'calm']], {pace: w.moving ? w.pace : undefined, gaze: bo(BR.DOOR_X, 0.05, BR.Z0 - 0.3), view: w.moving ? undefined : 'side', dir: 1});
      st.notebookDesk = {open: 0, text: '', prog: 0, wet: false};
      break; }
    case 'flicker': {   // from the floor looking up at A B C: a slip THUNKs down the centre chute; only B's green lamp dips twice
      st.grade = 'flash'; st.earlier = 1; st.clues = 3;
      const drop = 45.85; st.slip = slipAt(T, drop - 0.32); if (st.slip && st.slip.seg === 'hand') st.slip = {seg: 'out', u: 1};
      st.lamps = [0.55, flick(T, drop), 0.55];
      push('boater', [H.MIC[0] + 0.1, 0, H.MIC[2] + 0.9], [[-9, 'idle', 'calm']], {gaze: T < drop + 0.1 ? [0, 1.4, -3.0] : [0, 3.6, -3.2]});
      break; }
    case 'cuff': {   // macro on Victor's wrist as he straightens his ascot: the ink smudge on the white cuff; focus racks to Boater's nod
      st.grade = 'flash'; st.earlier = 1; st.clues = 3;
      push('victor', P_.victorLobby, [[-9, 'idle', 'smug']], {gaze: [P_.victorLobby[0] - 1.5, 1.5, P_.victorLobby[2] + 1], armR: [0.3, 0.42, -1, 1, 'fist']});
      push('boater', P_.boaterLobby, [[-9, 'idle', 'calm']], {gaze: P_.victorLobby});
      st.things.nod = T > 47.85 ? sm((T - 47.85) / 0.2) * (1 - sm((T - 48.15) / 0.2)) : 0;
      break; }
    case 'wire': {   // the patchboard: he pulls the CITY ANTENNA plug (needle dies, red bulb out, only BOOTH B ONLY glows); signals Hale
      st.grade = T < 51.0 ? 'flash' : 'noir'; st.earlier = T < 51.0 ? 1 - sm((T - 50.6) / 0.4) : 0; st.clues = 3;
      const grip = 48.8, pull = 49.05, sig = 50.4;
      st.plugK = T < grip ? 0 : T < pull ? 0.001 : sm((T - pull) / 0.25);
      st.patch.cityIn = T < pull ? 1 : 0; st.patch.needle = T < pull ? st.patch.needle : st.patch.needle * (1 - sm((T - pull) / 0.35));
      st.patch.cityLamp = T < pull + 0.05 ? 1 : 0; st.patch.boothOn = T < pull + 0.1 ? 0.3 : 1;
      push('boater', P_.boaterPatch, [[-9, 'idle', 'calm'], [sig, 'point', 'calm'], [sig + 0.8, 'idle', 'calm']],
        {gaze: T < sig ? [H.PATCH[0], 1.0, H.PATCH[2]] : P_.haleBasket, armR: T < sig || T > sig + 0.8 ? [0.33, T < grip ? 0.42 : 0.42 + 0.04 * sm((T - pull) / 0.25), -1, sm((T - 48.45) / 0.3), 'fist'] : undefined});
      if (st.plugK > 0) st.held.push({who: 'boater', item: 'plug', hand: 'R'});
      push('hale', [-0.35, 0, -1.25], [[-9, 'idle', 'neutral'], [sig + 0.35, 'idle', 'smirk']], {gaze: P_.boaterPatch, bg: true});   // mid-floor, clear of the console; he takes his post at the basket after the signal
      break; }
    // ================= ACT 3: the mind-game duel (cobalt vs crimson) =================
    case 'bait': {   // crimson overhead insert: the gold pen whips GRANDMA'S BAKERY across the page, radial speed lines
      st.place = 'insert'; st.grade = 'duel'; st.speed = 1;
      const prog = sm((T - R.bait - 0.25) / 2.3);
      st.insert = {kind: 'write', prog, text: "GRANDMA'S BAKERY", wet: true, open: 1, hand: [0, 0, 0], apple: false};
      st.patch.cityIn = 0; st.plugK = 1;
      break; }
    case 'split2': {   // DIAGONAL SPLIT: Boater calm at the mic (cool) | Victor's shadowed eyes + smirk: "Just as planned." (crimson)
      st.split = 'boater'; st.grade = 'duel'; st.onAir = 1; st.patch.cityIn = 0; st.plugK = 1;
      push('boater', P_.boaterMic, [[-9, 'think', 'calm']], {gaze: [H.MIC[0], 1.35, H.MIC[2]], lean: 0.07});
      st.notebookDesk = {open: 1, text: "GRANDMA'S BAKERY", prog: 1, wet: true};
      victorBooth([[-9, 'idle', 'grin']], {gaze: 'cam' as any, armR: [0.2, 0.34, -1, 1, 'fist'], view: 'front'});
      st.held.push({who: 'victor', item: 'pen', hand: 'R'});
      break; }
    case 'catch': {   // whip-tilt down pipe B -> the centre chute -> the slip lands SMACK in Hale's open waiting hand
      st.grade = 'duel'; st.patch.cityIn = 0; st.plugK = 1;
      const t0 = 57.35; st.slip = slipAt(T, t0); if (st.slip && st.slip.seg === 'hand') st.slip = {seg: 'hand', u: 1, who: 'hale'};
      st.lamps[1] = flick(T, t0);
      push('hale', P_.haleBasket, [[-9, 'idle', 'neutral'], [t0 + 0.85, 'idle', 'proud']], {gaze: [H.CHUTE_OUT[0], 1.0, H.CHUTE_OUT[2]], armR: [0.36, 0.42, -1, 1, T < t0 + 0.8 ? 'open' : 'fist']});
      if (st.slip && st.slip.seg === 'hand') st.held.push({who: 'hale', item: 'slip', hand: 'R', face: 'up'});
      break; }
    // ================= ACT 4: checkmate =================
    case 'check': {
      st.grade = 'warm'; st.patch.cityIn = 0; st.plugK = 1;
      if (T < 60.55 || (T >= 61.65 && T < FINALE)) {   // hero low angle: he lifts the unplugged CITY ANTENNA plug on its cord into the light
        st.hallLight = sm((T - 59.05) / 0.35);
        push('boater', P_.boaterPatch, [[-9, 'idle', 'calm'], [59.5, 'idle', 'smirk']], {gaze: 'cam' as any, armR: [0.4, 0.38, -1, 1, 'fist']});
        st.held.push({who: 'boater', item: 'plug', hand: 'R', tag: true});
        push('hale', P_.haleBasket, [[-9, 'idle', 'smirk']], {gaze: P_.boaterPatch, bg: true});
      } else if (T < FINALE) {   // reaction slash: Booth B doorway - Victor stares, Hale taps the wet-ink notebook against his palm
        st.place = 'booth'; st.door = 0; st.hallLight = 1;   // (the door + Hale sit behind this lens; leaving them out keeps the door leaf and his notebook from grazing the frame edge)
        push('victor', bo(0.52, 0, -0.5), [[-9, 'idle', 'shock']], {gaze: bo(0.54, 1.1, -2.4), sweat: true});
        st.apple = null;   // he dropped it at 38.75 (it rolled off under the desk)
      } else {   // FINALE (silent): Grandma flips her sign to OPEN; he strolls past the sunny window and tips his hat
        st.place = 'bakery'; st.grade = 'warm'; st.hallLight = 1;
        push('gran', P_.granDoor, [[-9, 'idle', 'happy'], [62.75, 'present', 'happy'], [63.4, 'idle', 'closed']], {gaze: P_.boaterStroll1});
        st.sign.k = sm((T - 62.9) / 0.3);
        const w = walkT(T, FINALE, 63.55, P_.boaterStroll0, P_.boaterStroll1, 'boater');
        push('boater', w.p, w.moving ? [[-9, 'walk', 'happy']] : [[63.55, 'tipHat', 'happy'], [64.55, 'idle', 'happy']], {pace: w.moving ? w.pace : undefined, gaze: 'cam' as any});
      }
      break; }
  }
  autoGaze(P, Mt);
  return st;
}
