// Writes the hook plan for Blender: per frame the engine's own camera, people, props. usage: npx tsx --tsconfig src/videos/<story>/tsconfig.json src/tantoons/hybrid/plan_export.ts <out.json>
import fs from 'fs';
import * as THREE from 'three';
import {camAt, applyCam, viewOf} from '../../engine/camera/camera';
import {stage, velocities} from '../../engine/core/staging';
import {LAYOUT} from '../harbor/layout';
import {HOOK_FRAMES, ropesAt} from '@story/episode';
const a3 = (v: THREE.Vector3) => v.toArray().map((x) => +x.toFixed(5)), cam = new THREE.PerspectiveCamera(40, 9 / 16, 0.05, 450);
const frames = Array.from({length: HOOK_FRAMES}, (_, f) => { const c = camAt(f / 30), st = stage(f) as any, vel = velocities(f, st); applyCam(cam, c);
  return {m: cam.matrixWorld.toArray().map((x) => +x.toFixed(6)), fov: +cam.fov.toFixed(4), focus: +c.focus.toFixed(3), cInf: +c.cInf.toFixed(2), raft: st.harbor.raft, boat: st.harbor.boat,
    people: st.people.map((p: any, i: number) => ({p: p.p, yaw: viewOf(p, c.p, vel[i]).yaw})), ropes: ropesAt(f, st, c.p).map((r: THREE.Vector3[]) => r.map(a3))}; });
fs.writeFileSync(process.argv[2], JSON.stringify({layout: LAYOUT, card: {w: 2.2, h: 2.4, foot: 0.15}, frames})); console.log('plan', frames.length, 'frames');
