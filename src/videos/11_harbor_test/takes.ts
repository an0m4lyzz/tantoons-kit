import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
export const PROPS: Props = {};
export const TAKES: Take[] = [
  {name: 'hook', why: 'one flight: strain close-up, round to the knot, back up to show the drifting dock (Blender -> fast engine cut sits inside this move)', keys: [
    K(0, 'boater', 'MS', -30, 7, 42, {push: 1.07, roll: -2, roll1: 1, sx: -0.08}),
    K(1.75, 'boater', 'MS', 16, 4, 41, {move: 'arc', lead: 0.45, dur: 0.95, push: 1.03, sx: -0.16}),
    K(2.95, 'boater', 'WS', -12, 25, 43, {move: 'pullpush', lead: 0.35, dur: 1.15, sy: 0.24}),
    K(4.5, 'boater', 'FS', -6, 17, 42, {move: 'dolly', lead: 0.2, dur: 1.3, push: 1.06})]},
  {name: 'row', why: 'rowing hard; up high to show the taut rope, back in on his face, then out again for the deadpan (camera stays near the bow so both oars read)', keys: [
    K(5.6, 'boater', 'MS', -14, 13, 43, {push: 1.05, settle: [0.08, 0.3], roll: -2, roll1: 1, sy: 0.05}),
    K(6.7, 'boater', 'WS', 9, 29, 43, {move: 'pullpush', lead: 0.3, dur: 0.75, push: 1.1, sx: -0.1, sy: 0.1}),
    K(7.7, 'boater', 'MS', -7, 8, 41, {move: 'pullpush', lead: 0.3, dur: 0.65, push: 1.06, sy: 0.05}),
    K(8.75, 'boater', 'WS', -13, 24, 42, {move: 'pullpush', lead: 0.3, dur: 0.8, push: 1.18, sy: 0.12})]},
];
export const KICKS: Kick[] = [], WHIPS: Whip[] = [], FLASHES: Flash[] = [];
