// Mr. Boater ep.5 light: clean cathedral daylight through the glass vault and the tall left windows for the whole present-day story,
// a brass-sepia grade for the flashback (set.tsx filterAt), the reveal dims the room edges (set.tsx Overlay vignette).
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'day']];
export const INTERIOR = {shots: [] as string[], centre: [0, 0] as [number, number], pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.3, 0] as [number, number, number], lampPt: [0, 2.25, 0] as [number, number, number], cool: [0, 2.2, 0] as [number, number, number], warm: [0, 2.7, 0] as [number, number, number]};
/** no blue hour in this story */
export const MOOD = (_f: number) => 0;
