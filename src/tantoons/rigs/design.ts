// Tantoons single source of truth: canonical Mr. Boater design, locked hero-prop sizes, safe zone.
// Colours are READ from the engine look table (LOOKS.boater) - never retyped - so live scenes, polaroids and flashbacks can't drift.
import {LOOKS, type Who} from '../../engine/chars/charparts';

export const BOATER_ID: Who = 'boater';
/** Mr. Boater's look, straight from the engine (cream boater + navy band + red feather, ginger curls, freckles,
 *  red-and-cream striped blazer, navy bow tie, brown trousers). Edit LOOKS.boater to change him everywhere. */
export const BOATER = LOOKS[BOATER_ID];
export const lookOf = (who: Who) => LOOKS[who];

/** locked real-world sizes (metres, at the engine's short-legged cast scale). A hero prop is drawn at exactly this size
 *  wherever it is (hand, rail, ground, close-up); only the camera may make it look bigger. */
export const PROP_SIZE = {
  watch: {caseR: 0.0372, thick: 0.0186},          // 0.62 x the 0.06 m model radius used on screen in Ep 6
  umbrella: {shaft: 0.82, canopyR: 0.8, sag: 0.18},  // sized for the big cartoon heads: the Ep 6 one (0.47 m) could not clear a boater brim AND cover the head
  violinCase: {len: 0.62, wide: 0.26},
  crate: {w: 0.5, h: 0.34, d: 0.36},
  ticket: {w: 0.16, h: 0.08},
} as const;

/** fraction of the 9:16 frame where faces, text, clocks, key props, HUD and captions must stay */
export const SAFE = {x0: 0.08, x1: 0.84, y0: 0.14, y1: 0.78} as const;
export const inSafe = (u: number, v: number) => u >= SAFE.x0 && u <= SAFE.x1 && v >= SAFE.y0 && v <= SAFE.y1;

export const FPS = 30;
export const FORMAT = {final: {w: 1080, h: 1920}, draft: {w: 540, h: 960}} as const;
export const RUNTIME_TARGET_S: [number, number] = [58, 64];
/** caption keyword highlight colours */
export const CAPTION_HL = {gold: '#F2C94C', cobalt: '#4A7BFF'} as const;
