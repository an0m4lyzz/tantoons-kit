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
P = an.bake(get_pose, 'B', cast.BR, SECONDS, cuts=(), hits=HITS)            # get_pose(t) -> pose. One corrected pose per film frame
F = an.check(P, 'B', cast.BR, cuts=(), hits=HITS, strikes=[(2.70,'L')], contacts=[(4.90,'Lel',(x,y,z))], skid=[(3.7,4.3)], air=[(2.9,4.0)], limp=[(2.9,4.0)])
an.gate(F, allow=[(3.75,3.85,'inside the exploding bench')])                # stops the render while a fault is open
```
**Check every fighter, also the one nobody complained about.** `cuts` stays empty while the action runs on through a camera cut: a limb that jumps on a cut still jumps, and she sees it. List a cut only where time itself jumps. `strikes` names every punch with its arm, and the check then asks: hips first, then chest, then fist? Still fast at contact? Straight wrist?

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
15. **The wound fist is seen.** Either higher than his own head, or dragged low and wide behind him like a wrecking ball. Always inside the picture, with the other hand reaching out and measuring the target. Never across his own chest or face.
16. **Key the way back.** Hit and guard need a recovery pose between them: elbow down beside the ribs, then the fist to the chin. The way back takes at least twice as long as the strike.
17. **The hand is the end of the forearm.** Never key a palm that faces the other way in the next pose. The fist never passes through its own shoulder.
18. **The wind-up stays wound** until the strike starts. If chest and hips are already turned before the arm goes, there is no power left. Look at the sign of the twist in mirrored poses.
19. **Limp is not stiff.** Thrown bodies fold round the blow with open hands and bent knees (`rag.py`, `tone=9`). No flagpole arms, no swimmers.
20. **Ride the hit down and land feet first.** The hitter sinks with the target. Soles reach the floor at the moment the body stops falling, and dust and sound start there.
21. **End on the next action.** In the last half second both fighters still move, and one is already loading.
22. **A heavy punch has seven beats:** step in (the floor breaks), sink and coil, hips turn, chest follows, the fist sweeps through low and wide, contact, drive. After the contact picture the fist pushes on and carries him 30 to 40 cm until his feet leave the floor. Only then he flies. Use `chain()`: hips 0.035 to 0.05 s and chest about 0.02 s ahead of the arm.
23. **Body and arm meet on contact.** The shoulder on the punching side drops and comes forward, the forearm points at the target, the back heel turns up. If only the arm moves, pose it again from the feet.
24. **"Every punch" means many punches.** Show what the line says. In a combination each blow loads the next one: left lands with the right side wound back. About 0.24 s apart, a real wind-up only before the last and biggest.
25. **One ink picture per big hit.** Paper or night, one accent colour, held 5 or 6 frames at 60 fps. Never black and white in turns: she has already called fast flashes a fault.
26. **Flights are flat and fast.** 0.5 s for 3.5 m reads as power, 0.8 s as floating. The camera stays with the hitter for his follow-through, then has to chase.
27. **The distance is solved, not keyed.** For every blow the hitter's place comes from the contact point, his shoulder and the length of his arm. Step in on the wind-up, never key a fixed gap. Example: `film2_brant.py`, `xsolve`.
28. **Follow the arm home.** A swing can miss cleanly and still cut through a head on the way back. Measure the gap between his arms and the other body for the whole move (`clearance.py`). A big arm comes home close to its own chest.
29. **Ten punches, four cameras.** Two or three blows for one angle, then a new one: past the giant's hip, over the hitter's shoulder, floor level, from the roof. The cut sits between two blows, never on one.
30. **A foot moves only when the body has left it behind** by about 21 cm, one foot at a time. Smaller limits look like tap dancing, bigger ones like the splits. Every step on screen gets its own sound.
31. **A held man fights the hand.** Two seconds of hanging still is dead time: he kicks, twists, tears at the grip, then loads.
32. **Test the seam.** Where two separately made parts meet, run the checker over the last half second of one and the first of the other. Forearm roll is the first thing to jump. For a loop, the last picture has the body of the first one.
33. **Hips never blink.** When a running foot is late, the leg solver drops the hips for one frame. Smooth the height of the hips over about 5 frames and let the heel lift instead (`tail()` in the Heavy Crown film). Test with `jump.py`: hips may only jump on a hit, a landing or a cut.
34. **The hips leave before the hit pose.** With `chain()` the lower body reads its key about 0.045 s early. Place the pose of the man who is hit that much later, or he folds before he is touched.
35. **He faces the way he will land.** Plan the end of a flight first. A man who has to sit in a throne is hit in the chest, so he turns round before the contact, not in the air.
36. **A weapon has one angle.** Key the angle of a long blade in the plane the fighter looks along, and let both hands reach for the grip. After it is stuck, the hands follow the blade.
37. **Light the fighters, not the hall.** Pillars and walls throw no shade on people. If both fighters look dark on the lens side, check the cast shadow first.
38. **Props tell the trap.** Show the hook, the winding, the tightening and the strain in their own pictures, so the twist is understood without the narrator.
39. **In the air and in the water he turns.** Nobody hangs upright and waits. Every flight has a somersault, a tumble or a spin that starts at the blow and ends in the landing pose. Two chained bodies tumble as one piece.
40. **Water is a floor that gives way.** Push off something (a piling, the other fighter) and the speed comes from there. Arms trail, hair and coat stream against the speed, legs scull, and bubbles are left where the body has been, not where it is.
41. **Know which way the head turns.** In this rig `hp` above zero looks DOWN, below zero looks up. Put the eyes on the opponent in every pose, above all when one is higher than the other.
42. **Hands that touch are solved, not keyed.** A shove, a slap, a collar grab: give the hand the real point on the other body with `reach()`, and let the strength of it rise and fall over 0.1 s.
43. **The knockout needs the face.** Side view, elbow under the fist, fist under the chin, the head snaps back but the face stays readable, the burst sits behind the fist. Then the pull back.
44. **A top view needs its own check.** Long thin parts of the set that run behind the lens can draw a black bar. Look at one big picture of every top-down shot.
45. **Cover the loop.** If the last picture cannot have the bodies of the first one, something big (a wave, smoke, cloth) crosses the whole frame in the last half second.

### The fight standard (owner, 1 Jan 2027). It wins over older numbers
Full text: `references/fight-standard.md`. Every blow gets four beats, written down in frames at 60 a second before it is animated:

| Beat | Frames | What happens |
|---|---|---|
| Wind-up | 10 to 20 | coiled against the blow, outline clear, then HELD |
| Strike | 2 to 7 | fastest movement of the shot, on an arc, no smears |
| Hit-stop | 5 to 10 (light 3 to 4, finisher 8 to 12) | both stand still, the victim trembles 1 to 3 pixels |
| Follow-through | 20 to 35 | momentum carries on, victim skids or flies, hair, coat and dust settle last |

46. **Two clocks.** Film time never stops, so voice and music keep their place. Body time creeps in the wind-up, stands still at the hit and catches up after it (`timing.py`: `WIND`, `STOP`). Draw the true body between two stored frames (`between`), or it stutters.
47. **Freeze the reaction, not the touch.** The picture stands still 0.05 s after contact, when the head has snapped or the belly has folded. Exactly at contact the victim still looks calm.
48. **The camera is kicked by the blow.** It moves the way the blow goes, swings back once and is still (`recoil`). No shaking without a cause.
49. **Measure it.** `python3 beats.py` prints wind-up, strike and hit-stop of every blow. Fix what is outside the table or say why (a blow thrown out of a run has a short wind-up).
50. **Break the rhythm.** Fast, fast, pause, heavy. After two or three tight pictures one wider picture shows where both stand.
51. **Mute test.** Cause, contact, reaction must be clear without sound. Every heavy plant, block or knockback moves the surroundings (dust, cracks, sparks, splinters, bubbles).
52. **Shock lines never cross a body.** The shock of a blow is a crown of torn slivers (`fx.ring`), and wide arcs stand behind both fighters. A closed white hoop or a line over a face hides the acting.
53. **Plan on paper first.** For every blow in a script write: the four frame counts, camera angle and push, direction of the recoil, and what moves in the surroundings.

### From the reference films (2 Jan 2027, details in `references/reference-films.md`)
54. **Save the distance.** Blows inside a combination move the victim a hand's width or lift him a little. Only the finisher sends him far. If every hit launches somebody, none is heavy.
55. **The hitter stops first.** After a heavy hit he stands still in a clean outline while the victim is still moving. Stillness beside motion is what looks fast.
56. **Say where you are going.** Before a dash, hold a deep leaning pose that points the way. Then the dash may be nearly invisible.
57. **Losing balance has three steps:** the blow, arms flung out to catch balance, a breath with bent knees. Somebody who rolls puts out a hand and a foot to stop.
58. **Hands go home.** After a light hit or a miss the fist returns to the chin before the next one starts.
59. **Land on something.** Each big fall uses a thing in the set (rail, bench, grating, wall), and the thing shows it.
60. **One view through a fighter's eyes per film,** under one second, just before the finisher.
61. **The fight is about one thing** everybody can see: an object, a mark, a clue. Close-up of it early, and again when it turns the fight.
62. **The end of a fight is a face.** Hit, then the eyes lose focus, then the knees go. Not all at once.

Two tricks from the films go against the owner's standard, so they stay out unless she says yes: a kick that reaches full length in ONE frame (our minimum is 2), and showing the same contact twice from two cameras (we never cut on a contact).

## Before you call it done
- `check()` is clean for every fighter with `cuts=()` and every punch listed in `strikes`, and every allowed fault is named to the owner with its time.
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
| `references/fight-standard.md` | The owner's fight standard with her reference list. Read it before planning a fight |
| `references/reference-films.md` | What the nine reference films teach, and how far the notes can be trusted |
| `references/review-log.md` | Every complaint so far and its rule. Add one line after each review |

The newest copy lives in the GitHub repo an0m4lyzz/tantoons-kit, folder `.claude/skills/anime-fight-motion/`. The engine tools are in `blender-engine/kit/motion/`.
