// Step 2 test cameras: wide hall, board 1, board 2, e5-h8 macro, scoreboard.
import {sqWorld} from './places';
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
export const PROPS: Props = {};
const C2 = (() => { const a = sqWorld(2, 'f6'), b = sqWorld(2, 'g7'); return [(a[0] + b[0]) / 2, a[1], (a[2] + b[2]) / 2]; })();   // centre of board 2's e5-h8 corner
export const TAKES: Take[] = [
  {name: 'hall', why: 'wide crane down the aisle', keys: [K(0, 'pos:0,1.4,-1.4,2.4', 'WS', 0, 12, 56, {track: 0})]},
  {name: 'hall_b1', why: 'board 1', keys: [K(2, 'leo', 'MS', 150, 8, 40, {track: 0})]},
  {name: 'hall_b2', why: 'board 2', keys: [K(4, 'boater', 'MS', -150, 8, 40, {track: 0})]},
  {name: 'hall_mac', why: 'e5-h8 macro', keys: [K(5.8, `pos:${C2[0].toFixed(3)},${(C2[1] + 0.03).toFixed(3)},${C2[2].toFixed(3)},0.1`, 'CU', 80, 24, 34, {track: 0})]},
  {name: 'hall_score', why: 'scoreboard', keys: [K(8, 'pos:0,3.4,-7.4,1.9', 'MS', 0, 0, 50, {track: 0})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
