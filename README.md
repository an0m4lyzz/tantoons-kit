# Tantoons kit

Production rules, QA scripts and shared rigs for the **Tantoons / Mr. Boater** YouTube Shorts, built on the Remotion + React Three Fiber animated-shorts kit.

## What's here
| Path | What |
|---|---|
| `render_episode.sh` | renders an episode: `hybrid` (Blender hook + fast engine) or `fast` (fast engine only), then runs both checks |
| `src/tantoons/harbor/` | first shared set: layout, fast-engine harbor, reflective water, sunset light |
| `src/tantoons/hybrid/` | hybrid player, plan export for Blender, character cards |
| `src/tantoons/captions/` | captions locked to the safe zone |
| `src/tantoons/rigs/` | shared rigs: Mr. Boater, umbrella, pocket watch, hand-locked props (oars, rope) |
| `src/videos/11_harbor_test/` | 10-second test story used to check both modes |
| `tools/` | Blender hook renderer, colour matching, hand-grip and caption check |
| `patches/tantoons-engine.patch` | **the Tantoons engine**: real Mr. Boater, the Ep 4-7 cast, poses and arm fixes, compositions. Replaces the old rear-hair patch and already includes it |
| `.claude/skills/tantoons-bible/` | the rulebook, hook guide, `qa_sheet.sh`, `qa_motion.py`, `hero_stills.sh` |
| `install_skills.sh` | installs the 4 outside skill packs at pinned commits |

## Set up in the kit
Start from a clean animated-shorts-kit v2 (`src/engine/chars/charparts.ts` must have git fingerprint `6ca67bc4`: check with `git hash-object`). The stock kit is not stored here.
```bash
cd animated-shorts-kit/code
cp -r <this repo>/{.claude,src,tools,render_episode.sh} .
git apply <this repo>/patches/tantoons-engine.patch
npm install
bash <this repo>/install_skills.sh                 # outside skills (optional)
bash render_episode.sh 11_harbor_test fast draft
pip install bpy numpy opencv-python-headless       # only for hybrid
bash render_episode.sh 11_harbor_test hybrid draft
```
Without a graphics card, 150 hook frames take about 50 minutes. Interrupted hook renders continue where they stopped.
Licenses: see `THIRD_PARTY_NOTICES.md`. The outside skill packs keep their own (MIT, except remotion-dev/skills, which follows Remotion's license).
