---
name: anime-fight-motion
description: Makes Tantoons and Blender characters move with correct human anatomy, weight and emotion. Use before modelling, posing, animating, reviewing or fixing any character movement or fight scene.
---

# Anime fight motion

The owner's standing order: *always execute the right anatomy movement.* Good poses in still pictures hide broken joints, so anatomy is measured in every frame, not judged by eye.

## The five gates, in this order
Never show the next gate's work while an earlier gate is open.

1. **Body.** Turn the model round (0, 40, 90, 150, 180 degrees). Real muscle shapes, V-shaped trunk, no tubes. See `references/anatomy.md`.
2. **Movement on a plain stage.** One sentence of feeling per fighter, then the chain of the action from `references/anatomy.md`. No camera tricks, no effects.
3. **Anatomy pass.** Every pose goes through `bake()`, then `check()` until it is clean. Fix faults in the pose that causes them. Limits only catch what is left. The check also measures speed: a wrung forearm can be inside every limit.
4. **Camera, faces, effects.** New look or cameras never go on top of old movement.
5. **`gate()` in front of every render,** then steps of 0.06 s laid out as pictures, then full-size frames of each contact.

A tool that is not in the render path does not exist. If `bake`, `check` and `gate` are not called by the film command, wire them in first.

## Commands
**Our own cel engine** (needs the engine folder with `rig.py`). Copy `anatomy.py`, `human.py`, `rag.py` from `scripts/` into it.
```python
import anatomy as an
P = an.bake(get_pose, 'B', cast.BR, SECONDS, cuts=CUTS, hits=HITS)          # get_pose(t) -> pose. One corrected pose per film frame
F = an.check(P, 'B', cast.BR, cuts=CUTS, hits=HITS, contacts=[(4.90,'Lel',(x,y,z))], skid=[(3.7,4.3)], air=[(2.9,4.0)], limp=[(2.9,4.0)])
an.gate(F, allow=[(3.75,3.85,'inside the exploding bench')])                # stops the render while a fault is open
```
Only draw from `P`. `allow` is for faults nobody can see, each with a reason, and the owner is told about them.

**Real Blender** (tested with the `bpy` 5.3.1 module, for any upright rig with Mixamo, Unreal/Mesh2Motion or Rigify names):
```bash
blender -b film.blend -P scripts/blender_body.py -- check
blender -b film.blend -P scripts/blender_body.py -- fix fixed.blend
```
It finds wrung forearms, whipping arms, wrong-way elbows and knees, knees that break sideways, broken wrists, twisted trunks and necks, sliding or sunken feet and sudden jumps, and saves a repaired copy. `fists='LR'` inside Python holds fists to the stricter limit. It repairs joints, not feet: after `fix`, check that planted feet still stand. More in `references/blender.md`.

## Rules for movement
Strong animation is contrast: still, very fast, held, slow. A fighter who stops at every pose looks stiff, one who never stops looks weightless. Judge the half second before and after each hit first.

1. **Pass through small poses, hold the three that matter.** Travel between poses on one smooth curve (`flow`, `glide`). Hold the loaded pose, the contact and the end of the recoil. Everything gliding at one speed looks like floating.
2. **Both fighters always have a job.** While one attacks, the other is recovering, loading, looking or falling. If one is waiting, give him an action. In Episode 18 the dodger now throws his own hook, and the shadow interrupts it.
3. **Every strike has four parts:** the weight goes back, the hips fire first, the fist is fastest at contact, and the miss or hit pulls him on past it. A miss makes him stumble forward. He never snaps back upright.
4. **Wind-ups must read as a black shape.** Fist behind the ear, elbow high, chest open, front arm low and aiming. No hand in front of his own face (a salute), no fist hidden behind his head (a hair bun).
5. **A hit moves the body in this order:** hit spot, hips, spine, head, hands, feet. Hips leave first, and hands and feet trail towards the attacker. Then he lands, skids, takes a step and goes down. No hand shooting up, no folding on the spot.
6. **Pushed back means skidding.** The soles slide with him (`skid`) and dust shows it. If the feet stay glued, the hips drop to the floor and he looks like he is sitting down.
7. **Walking is planted feet.** Use `walk`: one foot stays on one spot while the body passes over it, hips and shoulders turn against each other, arms hang at full length. Never let automatic steps fake a stroll, because they march on the spot.
8. **Sprint speed = step length x step rate.** If they do not match, the feet skate. Lean the chest ahead of the feet.
9. **The villain can win by doing less.** A small hand flick that the power obeys says more than another fighting stance.
10. **Keep them an arm's length apart.** If a leg shows through a coat or a chest hides the other fighter, move them before you touch anything else.
11. **Talking needs weight.** One hip carries it, the head tilts, the hand arrives a little late, then moves on the stressed word.
12. **Hitter faces the lens.** Choose the striking arm so that his chest and face look at the camera at contact.
13. **Let go, simulate, take over.** A thrown body is simulated from the last frame of the contact (`rag.py`). He controls himself again only once something stops him.
14. **After a hard blow, one close-up of a face that changes its mind.**
15. **Wound pose above the head.** A giant's wind-up needs his fist higher than his own head and inside the picture.
16. **Key the way back.** Hit and guard need a recovery pose between them: elbow down beside the ribs, then the fist to the chin. The way back takes at least twice as long as the strike.
17. **The hand is the end of the forearm.** Never key a palm that faces the other way in the next pose. The fist never passes through its own shoulder.
18. **The wind-up stays wound** until the strike starts. If chest and hips are already turned before the arm goes, there is no power left. Look at the sign of the twist in mirrored poses.
19. **Limp is not stiff.** Thrown bodies fold round the blow with open hands and bent knees (`rag.py`, `tone=9`). No flagpole arms, no swimmers.
20. **Ride the hit down and land feet first.** The hitter sinks with the target. Soles reach the floor at the moment the body stops falling, and dust and sound start there.
21. **End on the next action.** In the last half second both fighters still move, and one is already loading.

## Before you call it done
- `check()` is clean for every fighter, and every allowed fault is named to the owner with its time.
- Contacts are under 6 cm from their target and visible to the lens, not hidden behind the target.
- Every contact, landing and step has its sound at the same moment.
- You looked at the last 0.7 s in steps of 0.035 s. The end of a clip is where unkeyed arms go wrong.
- You looked at pictures every 0.06 s and at each contact at full size.
- You say plainly what was not checked. Still pictures are not the same as watching it play.
- Show one short finished part first and wait for approval before finishing the rest.

## More, when you need it
| File | For |
|---|---|
| `references/anatomy.md` | Limits, order of the chain for 14 actions, balance, body shape |
| `references/punches-and-timing.md` | Load, strike, hold, fists, heavy and light hits, the climax |
| `references/falls.md` | Gravity, simulated falls, landings, 204 ready moves |
| `references/pro-fight-animation.md` | How professionals blend strikes, with sources, speed limits and causes of twisted arms |
| `references/acting-and-camera.md` | Feeling behind every blow, camera, final polish list |
| `references/blender.md` | Rigs, IK, keys and simulation in Blender itself |
| `references/review-log.md` | Every complaint so far and its rule. Add one line after each review |

The newest copy lives in the GitHub repo an0m4lyzz/tantoons-kit, folder `.claude/skills/anime-fight-motion/`. The engine tools are in `blender-engine/kit/motion/`.
