// Tantoons shared rigs - the only place characters and multi-part hero props come from (see .claude/skills/tantoons-bible).
export * from './design';
export {StickmanBase, castFor, speaks, rearSafe, handAnchor, integrate, type Dialogue, type HandAnchor, type PersonP} from './StickmanBase';
export {MrBoaterRig, drawPortrait, drawBoaterPortrait} from './MrBoaterRig';
export {UmbrellaProp, solveUmbrella, shelter, type UmbrellaSolve} from './UmbrellaProp';
export {PocketWatchProp, watchGaps, LID_MAX, WATCH_MODEL_SCALE, type WatchProps} from './PocketWatchProp';
export {gait, GAIT_PRESETS, type Gait, type GaitKind} from './vendor/gait';
export {clamp, lerp, smooth, ease, minJerk, seeded, wobble} from './vendor/motion';
export {HeldBy, OarPair, solveOars, Rope, gripOf, gripError, type Oar} from './HeldProps';
