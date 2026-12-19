// Tantoons ep.7 solids: hall walls, mezzanine, mic stand, patchboard, basket; Booth B room walls + desk; bakery facade.
import {H, BO, BR, BK, BKS} from './places';
type Box = [number, number, number, number, number, number, string];
const o = BO, k = BK;
export const SOLIDS: Box[] = [
  [-7, 7, 0, 9, H.BACK_Z - 0.2, H.BACK_Z, 'hall back wall'], [-4.7, 4.7, H.MEZ_Y - H.MEZ_T, H.MEZ_Y, H.BACK_Z, H.MEZ_Z, 'mezzanine'],
  [H.MIC[0] - 0.17, H.MIC[0] + 0.17, 0, 1.45, H.MIC[2] - 0.17, H.MIC[2] + 0.17, 'mic stand'],
  [H.PATCH[0] - 0.6, H.PATCH[0] + 0.6, 0, 1.4, H.PATCH[2] - 0.3, H.PATCH[2] + 0.3, 'patchboard'],
  [H.BASKET[0] - 0.22, H.BASKET[0] + 0.22, 0, 1.0, H.BASKET[2] - 0.22, H.BASKET[2] + 0.22, 'basket'],
  [o[0] + BR.X0, o[0] + BR.DOOR_X - BR.DOOR_W / 2, 0, BR.H, o[2] + BR.Z0 - 0.05, o[2] + BR.Z0 + 0.05, 'booth door wall L'],
  [o[0] + BR.DOOR_X + BR.DOOR_W / 2, o[0] + BR.X1, 0, BR.H, o[2] + BR.Z0 - 0.05, o[2] + BR.Z0 + 0.05, 'booth door wall R'],
  [o[0] + BR.DOOR_X - BR.DOOR_W / 2, o[0] + BR.DOOR_X + BR.DOOR_W / 2, BR.DOOR_H, BR.H, o[2] + BR.Z0 - 0.05, o[2] + BR.Z0 + 0.05, 'booth door lintel'],
  [o[0] + BR.DESK[0] - BR.DESK_W / 2, o[0] + BR.DESK[0] + BR.DESK_W / 2, 0, BR.DESK_H, o[2] + BR.DESK[2] - BR.DESK_D / 2, o[2] + BR.DESK[2] + BR.DESK_D / 2, 'booth desk'],
  [k[0] - 4.5, k[0] + 4.5, 0, 4.4, k[2] + BKS.FACADE_Z - 0.3, k[2] + BKS.FACADE_Z, 'bakery facade'],
];
export const LOGIC_SOLIDS: Box[] = [SOLIDS[2], SOLIDS[3], SOLIDS[8]];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [
  {key: 'result0', kind: 'FGBLOCK', why: 'near-plane false positive: Victor stands level with the in-room camera 1.2 m to its side, outside its 54 deg view (checked on stills f1060-1140: only the door + Hale in frame)'},
  {key: 'result_v0', kind: 'FGBLOCK', why: 'same near-plane false positive: Hale stands 1 m to the side of the behind-desk camera, outside its view (checked on stills f1160-1200)'},
  {key: 'result_v0', kind: 'OCCL', why: 'same near-plane false positive as above: Hale is not in this frame'},
];
