// Mr. Boater ep.5 solids: the terminal hall (rear wall with door openings, side + front walls, vault, clock plinth) and its furniture.
type Box = [number, number, number, number, number, number, string];
const HALL: Box[] = [
  [-9.2, -6.45, 0, 8.6, -6.25, -5.85, 'rear wall left'], [-4.15, 4.15, 0, 8.6, -6.25, -5.85, 'rear wall centre'], [6.45, 9.2, 0, 8.6, -6.25, -5.85, 'rear wall right'],
  [-6.45, -4.15, 4.4, 8.6, -6.25, -5.85, 'rear wall over left door'], [4.15, 6.45, 4.4, 8.6, -6.25, -5.85, 'rear wall over right door'],
  [-9.3, -8.85, 0, 8.6, -6.2, 10.2, 'left wall'], [8.85, 9.3, 0, 8.6, -6.2, 10.2, 'right wall'], [-9.3, 9.3, 0, 8.6, 9.95, 10.3, 'front wall'],
  [-9.3, 9.3, 8.6, 12.5, -6.2, 10.2, 'vault'],
];
const FURN: Box[] = [
  [-3.1, -1.9, 0, 0.9, -3.05, -2.3, 'podium'], [3.45, 5.35, 0, 0.83, -2.75, -2.05, 'counter'], [-3.8, -3.7, 0, 1.8, -2.5, -2.4, 'law post'],
  [-6.35, -4.45, 0, 1.0, 0.7, 1.3, 'bench'], [-1.3, 1.3, 0.9, 5.0, -6.1, -5.7, 'clock + plinth'],
];
export const SOLIDS: Box[] = [...HALL, ...FURN];
export const LOGIC_SOLIDS: Box[] = [...FURN.filter((b) => b[6] !== 'clock + plinth')];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [
  {key: 'baron_lid0', kind: 'FGBLOCK', why: 'false positive: the high macro camera sits level with Mr. Boater 1.7 m to the side; his hat top falls behind the camera plane and its projection flips (checked: no person is in that frame)'},
  {key: 'keyhole_mac0', kind: 'FGBLOCK', why: 'same near-plane false positive: Hale stands 1.75 m to the side level with the macro camera, outside its 32 deg view (checked on stills)'},
  {key: 'twist0', kind: 'FGBLOCK', why: 'same near-plane false positive: Gus stands 3 m to the side level with the drawer close-up camera, outside its view (checked on stills)'},
  {key: 'finale0', kind: 'FGBLOCK', why: 'near-plane false positive: Gus stands 5 m off to the left of the tracking camera, far outside its view'},
  {key: 'payout0', kind: 'FLOOR', why: 'Hale stands on the raised booth floor (0.28 m) drawn behind the counter'},
  {key: 'payout1', kind: 'FLOOR', why: 'Hale on the booth floor'},
  {key: 'payout1~', kind: 'FLOOR', why: 'Hale on the booth floor'},
];
