// Sunset harbor light for the fast engine, tuned to the Blender hook (same sun side, pink sky, warm haze). Import once from a story's set.tsx.
import {LOOK_GRADE, LOOK_COLOUR, LOOK_LIGHT, LOOK_FOG, LOOK_BG, LOOK_CHAR_TINT, LOOK_HALO} from '../../engine/look/look';
export const SUNSET = {sun: [-6.7, 5.3, 5.2] as [number, number, number], fog: '#eda184', bg: '#e08f97', tint: '#ffeedd'};
export function useSunsetHarbor() {
  Object.assign(LOOK_LIGHT.golden, {sun: '#ffc6a2', sunI: 3.7, sunOff: SUNSET.sun, skyFill: '#d2b0bd', groundFill: '#8f7274', hemiI: 1.2, amb: '#b8a0b8', ambI: 0.24, rim: '#ffcfa8', rimI: 0.35, bounce: '#ffc8a8', bounceI: 0.3, shadowRadius: 2.2});
  { const g = LOOK_GRADE.golden as any; Object.assign(g, {sat: g.sat.map((v: number) => v * 0.8), vig: [0.12, 0.5]}); } if (LOOK_COLOUR) LOOK_COLOUR.golden.vib = [-0.12, 0.08, 0.3, 0.5];
  Object.assign(LOOK_FOG.golden, {color: SUNSET.fog, near: 16, far: 190}); (LOOK_BG as any).golden = SUNSET.bg; (LOOK_CHAR_TINT as any).golden = SUNSET.tint; (LOOK_HALO as any).golden = {color: '#ffd7a8', opacity: 0.0};
}
