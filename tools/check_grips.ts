// Proves held props stay in the hands and captions stay in the safe zone, on every frame. exit 1 on a failure.
// usage: VIDEO=<story> npx tsx --tsconfig src/videos/<story>/tsconfig.json tools/check_grips.ts     (story exports gripsAt + CAPTIONS from episode.ts)
import {camAt} from '../src/engine/camera/camera';
import {stage} from '../src/engine/core/staging';
import {TOTAL} from '../src/engine/core/clock';
import {gripError} from '../src/tantoons/rigs/HeldProps';
import {capBox} from '../src/tantoons/captions/SafeCaption';
import {SAFE} from '../src/tantoons/rigs/design';
import {CAPTIONS, gripsAt} from '@story/episode';
const LIMIT = 0.06; let worst = 0, wf = -1, n = 0, bad = 0;
for (let f = 0; f < TOTAL; f++) { const st = stage(f) as any, cam = camAt(f / 30).p; for (const g of gripsAt(f, st, cam)) { const e = gripError(st.people[g.person], g.hand, f, cam, g.at); n++; if (e > worst) { worst = e; wf = f; } if (e > LIMIT) bad++; } }
console.log(`${bad ? 'FAIL' : 'PASS'}  hand grips: ${n} checked over ${TOTAL} frames, worst gap ${(worst * 100).toFixed(1)} cm at frame ${wf} (limit ${LIMIT * 100} cm)`);
let cb = 0; for (const c of CAPTIONS) { const b = capBox(c.text); if (b.x0 < SAFE.x0 || b.x1 > SAFE.x1 || b.y0 < SAFE.y0 || b.y1 > SAFE.y1) { cb++; console.log('  outside safe zone:', c.text, b); } }
console.log(`${cb ? 'FAIL' : 'PASS'}  captions: ${CAPTIONS.length} inside x ${SAFE.x0}-${SAFE.x1}, y ${SAFE.y0}-${SAFE.y1}`);
process.exit(bad || cb ? 1 : 0);
