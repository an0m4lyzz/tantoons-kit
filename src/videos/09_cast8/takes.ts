// Mr. Boater ep.5 camera: scroll-stopper hook (gavel kick, whip to Mr. Boater, flash-forward), then one idea per take; no two
// consecutive framings alike (low angle / crane / macro / over-the-shoulder / whip-pans / tilt-up macro / push-ins / pull-back).
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T, W} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {};
const TRUNK0 = 'pos:-0.4,0.53,-2.32,0.26', CLOCK = 'pos:0,3.1,-5.84,1.5', PLATE = 'pos:0,1.8,-5.79,0.42', KEYH = 'pos:0,1.12,-5.78,0.2';
const t = (shot: string, word: string, d = 0) => R[shot] + W(shot, word) / 30 + d;
const XS = [-3.6, -2.4, -1.2, 0, 1.2, 2.4, 3.6];
export const TAKES: Take[] = XS.map((x, i) => ({name: 'hook', why: 'cast sheet', keys: [K(i * 1.0, `pos:${x},1.05,-0.8,0.62`, 'MS', 0, 3, 38, {track: 0})]}));
export const KICKS: Kick[] = [] && [{t: R.hook + 0.07, a: 4, z: 0.03}, {t: t('hook', 'pushed', -0.03), a: 5, z: 0.04}, {t: t('gavel', 'down.', -0.04), a: 6, z: 0.05}, {t: R.twist + 0.03, a: 2, z: 0.02}];
export const WHIPS: Whip[] = [] && [{t: t('hook', 'pushed', -0.07), s: 1}, {t: R.war, s: -1}, {t: t('war', 'Then,', -0.07), s: 1}, {t: t('war', '"Three', -0.07), s: -1}];
export const FLASHES: Flash[] = [] && [{t: t('hook', 'and', -0.07), a: 0.4}, {t: R.rewind, a: 0.5}, {t: R.toss, a: 0.35}, {t: R.twist, a: 0.3}];
