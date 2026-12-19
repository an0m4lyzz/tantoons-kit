# Tantoons kit

Production rules, QA scripts and shared rigs for the **Tantoons / Mr. Boater** YouTube Shorts, built on the Remotion + React Three Fiber animated-shorts kit.

## What's here
| Path | What |
|---|---|
| `.claude/skills/tantoons-bible/SKILL.md` | permanent rules for every episode (format, canon Mr. Boater, parenting, z-order, cast whitelist, audio-first acting, pipeline, mandatory QA) |
| `.claude/skills/tantoons-bible/scripts/qa_sheet.sh` | contact sheets (1 frame / 2 s, 4x4, MM:SS stamps) |
| `.claude/skills/tantoons-bible/scripts/hero_stills.sh` | full-size stills at 0.5 s, 2.0 s, the twist and the final frame |
| `src/tantoons/rigs/` | shared rigs: StickmanBase, MrBoaterRig (+ shared portrait for polaroids), UmbrellaProp, PocketWatchProp, RigTest card |
| `patches/engine-rear-hair-and-rigtest.patch` | engine fix (long hair covers the back of the head) + registers the RigTest composition |
| `install_skills.sh` | installs the 4 outside skill packs at pinned commits (see `.claude/skills/SOURCES.txt`) |

## Set up in the kit
```bash
cd animated-shorts-kit/code
cp -r <this repo>/.claude <this repo>/src .        # rules, scripts, rigs
git apply <this repo>/patches/engine-rear-hair-and-rigtest.patch
bash <this repo>/install_skills.sh                 # outside skills
VIDEO=07_fourteenth npx remotion still src/index.ts RigTest out/rigtest.png --frame=10
```
The outside skill packs are installed by script rather than copied here, so this repo holds only Tantoons' own work and stays small. Their licenses live in their own repos (MIT, except remotion-dev/skills, which follows Remotion's license).
