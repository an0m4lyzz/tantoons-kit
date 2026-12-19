// Tantoons ep.7 "Booth B": locked geography (180-degree rule - every hall camera stands on the +z side looking -z, so Booth A is
// always LEFT, Booth C RIGHT, the mic centre-left and the patchboard right-centre; the booths are up on the back-wall mezzanine).
import type {V3} from '../../engine/core/clock';
export const H = {
  FLOOR: [-9, 9, -4.2, 13] as [number, number, number, number],   // x0 x1 z0 z1
  BACK_Z: -4.2, MEZ_Y: 2.72, MEZ_T: 0.16, MEZ_Z: -2.55,             // mezzanine slab top / thickness / front edge
  BOOTH_X: [-2.7, 0, 2.7] as [number, number, number], BOOTH_W: 2.1, BOOTH_H: 2.05, GLASS_Z: -2.78,
  MERGE: [0, 1.78, -3.2] as V3,                                     // the three feeder pipes meet here
  BASKET: [0, 0, -2.9] as V3, BASKET_TOP: 0.96,                     // catch basket on its pedestal (top rim height)
  CHUTE_OUT: [0, 1.16, -3.0] as V3,                                 // the spout over the basket
  MIC: [-0.85, 0, 1.25] as V3,                                      // ribbon mic (centre-left)
  PATCH: [1.55, 0, 0.55] as V3, PATCH_RY: -0.42,                    // patchboard (right-centre), turned toward the mic
  ONAIR: [-0.85, 2.42, 0.75] as V3,                                 // the ON AIR sign hangs over the mic
  TEA: [0, 0, 0],                                                   // (unused)
};
export const feederTop = (i: number): V3 => [H.BOOTH_X[i], H.MEZ_Y - H.MEZ_T, -3.2];
/** Booth B interior + the mezzanine hallway behind it (built far from the hall) */
export const BO: V3 = [40, 0, 0];
export const BR = {X0: -1.0, X1: 1.9, Z0: -3.0, Z1: 0.8, H: 2.2,          // room box (local): back wall (door wall) at Z0, the smoked window at Z1
  DOOR_X: 0.75, DOOR_W: 0.82, DOOR_H: 1.95,                                // door in the back wall
  DESK: [0.62, 0, -1.02] as V3, DESK_W: 1.15, DESK_D: 0.5, DESK_H: 0.74,   // desk (Victor sits on its window side, facing -z)
  SEAT: [0.62, 0, -0.52] as V3, LAMP: [0.15, 0.74, -1.12] as V3, RADIO: [1.08, 0.74, -1.1] as V3, SLOT: [1.24, 0.74, -0.86] as V3,
  NOTE: [0.55, 0.745, -1.0] as V3,                                         // notebook spine on the desk
  HALL_Z0: -5.6,                                                           // hallway behind the door wall
};
export const bo = (x: number, y: number, z: number): V3 => [BO[0] + x, BO[1] + y, BO[2] + z];
/** Grandma's bakery street (far from both) */
export const BK: V3 = [-40, 0, 0];
export const BKS = {FACADE_Z: -1.0, WIN: [-0.65, 1.15, -0.98] as V3, WIN_W: 1.9, WIN_H: 1.15, DOOR_X: 1.05, DOOR_W: 0.8, DOOR_H: 1.85, SIGN: [1.05, 1.32, -0.93] as V3};
export const bk = (x: number, y: number, z: number): V3 => [BK[0] + x, BK[1] + y, BK[2] + z];
