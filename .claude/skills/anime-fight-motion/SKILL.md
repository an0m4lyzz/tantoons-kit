---
name: anime-fight-motion
description: How to animate and check character movement in Tantoons fight Shorts so nobody looks stiff or awkward. Use before posing, reviewing or fixing any fight scene.
---

# Anime fight motion

Written after Episode 18, "His Second Hit Came Late", where the hits looked good but the movement between them was called weird or awkward more than once. Read it before posing a fight, and again before every review.

## The main lesson
Awkward movement almost never sits in the hit. It sits in the half second before and after it: fighters freeze, wait for each other, or stop at every pose. Judge the gaps first.

## Rules for movement
1. **Never stop at a pose.** Run every body part through its poses on one smooth curve (`flow`, `glide`). A body rests only at an extreme, or when stillness is the point of the shot.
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

## Rules for the camera
- Keep each fighter on his side of the screen across cuts.
- The camera may move past props, but never film through one. Check the foreground for pipes and pillars.
- A giant attack needs both in frame: the thing towering, and the small fighter looking up at it.
- Put the impact burst on the fist itself, not on a fixed point beside it.
- Edge light is a thin line along the outline. On flat cloth it turns into white smears.

## How to review (do all of it, in this order)
1. **Plain stage:** `stage.py` shows only the acting from the side, with no effects. Effects hide bad acting. If a pose is unclear here, it is wrong.
2. **Measure:** `feel.py` lists frozen moments, foot slips, steps that go nowhere, lost balance and sudden snaps. Explain or fix every line. A strike may snap and a skid may slide.
3. **Close steps:** `mot.py` at 20 or more frames a second through the film camera, with every image opened.
4. **Full size:** `hq.py` and `crop.py` at the busiest moments. Small previews hide limbs through clothes and bursts beside the fist.
5. **Finished file:** lay out the final video again, check for frozen or black frames, check loudness, and transcribe the sound to prove that every word is heard under the hits.
6. Give an honest score out of 10 with timestamps before fixing. Say what was not checked: still frames are not the same as watching it play.

## Order of work
Pose and time on the plain stage, then camera, then smooth the joints (`human.py`, or only a stretch: `human.py 5.0 7.05`), then effects, then sound timed to the new contacts, then the finished render. When movement changes, the sound has to be re-timed too.

Show one short finished part first and wait for approval before finishing the rest.

## Tools
All in `blender-engine/kit/motion/`: `flow.py`, `stage.py`, `feel.py`, `hq.py`, `crop.py`, `part.py`. Copy them into the new episode's engine folder at the start.

## Add to this file
After each review by the owner, add one line: what she disliked, the real cause, the rule that prevents it.
- 30 Dec 2026, Ep 18: "one angle, weird movements when being hit". Cause: folding on the spot without travel. Rules 5 and 6.
- 30 Dec 2026, Ep 18: "some of their movement is still awkward". Cause: poses eased to a full stop at every key, and fighters waited for each other. Rules 1 and 2.

## Lessons, 31 Dec 2026 (black flash on the last blow of "His second hit came late")
- A late hit has three beats: the palm lands dry (3 ink frames), nothing for about 8 frames, then the burst. The body only snaps at the burst, so the automatic flinch (`jl`) has to sit on the burst, not on the contact.
- The hand that sets up the final blow must be readable in every frame of its climb. Elbow under the hand, camera low and in front, never behind the arm.
- Big effects stand still in colour and move in shape: background rays fixed, lightning re-drawn 15 times a second. Red that flickers over the whole picture is hard on the eyes and hides the action.
- Look at an arm that jumps in the side view with `BAKE=1` first: a palm that turns a half circle between two keys makes the elbow flip over.
