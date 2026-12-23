import React from 'react';
import * as THREE from 'three';
import {HarborSet, PersonShadow, useHarbor, type Harbor} from '../../tantoons/harbor/HarborSet';
import {useSunsetHarbor} from '../../tantoons/harbor/look';
import {OarPair, Rope, solveOars} from '../../tantoons/rigs/HeldProps';
import {ropesAt, locksAt} from './episode';
import type {Stage} from './stage';
useSunsetHarbor();
export const AUDIO: {voice: string | null; bed: string | null} = {voice: null, bed: null};
export const NO_MOOD_PRACTICALS = true, FX_LAMPS: any[] = [], FX_SHAFTS: any[] = [];
export const Caption: React.FC<any> = () => null;   // captions are drawn by TantoonsVideo
export const useSetData = () => useHarbor();
type P = {d: Harbor; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod?: unknown};
export const SetBefore: React.FC<P> = ({d, st}) => <HarborSet h={d} s={st.harbor} />;
export const SetAfter: React.FC<P> = ({f, st, cam}) => (<>
  {ropesAt(f, st, cam).map((r, i) => <Rope key={i} pts={r} />)}
  {st.people.map((c, i) => <PersonShadow key={'s' + i} p={c.p} hat={c.who === 'boater'} sit={c.sit} s={c.who === 'nana' ? 0.88 : 1} />)}
  {f >= 168 && <OarPair oars={solveOars(st.people[0], f, cam, locksAt(st))} />}
</>);
