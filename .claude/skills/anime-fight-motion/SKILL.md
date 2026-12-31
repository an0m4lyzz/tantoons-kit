---
name: anime-fight-motion
description: How to animate and check character movement in Tantoons fight Shorts so nobody looks stiff or awkward. Use before posing, reviewing or fixing any fight scene.
---

# Anime fight motion

Written after Episode 18, "His Second Hit Came Late", where the hits looked good but the movement between them was called weird or awkward more than once. Read it before posing a fight, and again before every review.

## The main lesson
Awkward movement has two opposite causes. Fighters who stop at every pose look stiff. Fighters who never stop look weightless and panicky. Strong animation is contrast: still, very fast, held, slow. Judge the half second before and after each hit first.

## Rules for movement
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

## Weight and timing: what makes a punch strong
Owner, 31 Dec 2026: "wobbly", "punches look weak", "they look like they're rushing". Wind-up, strike and contact times come from an automatic breakdown of a Black Clover season 2 fist fight; the rest is what worked in Episode 18.

| part of the punch | small hit | big hit |
|---|---|---|
| loaded pose, nearly still | 0.10 to 0.20 s | 0.30 to 0.40 s |
| first inch of the fist to contact, slow first and then very fast | 0.15 s | 0.15 to 0.20 s |
| contact held on screen | 0.10 s | 0.17 to 0.30 s |
| recoil and settling | 0.3 s | 0.6 s and more |

1. **Keep the choreography and the screen time apart.** `pace.py` is the timing sheet: it stretches the loaded pose, speeds up the strike and holds the contact, without touching a pose. Voice, music, effects, captions and cuts all read the same sheet, so nothing drifts apart.
2. **Floor, hips, chest, shoulder, fist.** Hips arrive 0.05 to 0.10 s before the fist. If they all arrive together, it is only an arm.
3. **Higher before, lower after.** A hammer blow starts on the toes with the fist above the ear and ends deep over the front leg.
4. **Arm's length at contact.** A bent arm at contact means he stands too close. Move the body back, not the fist.
5. **One push, no spring.** A hit body goes one way and comes back slowly, once. Never let it swing to and fro. No tremble, no idle bounce above half a step per second.
6. **Hips never jump.** When a leg is too short for a lunge, lift the heel, then drag the toes. Never drop the hips to make the leg fit.
7. **Fewer, heavier punches.** Two committed swings beat three quick ones. Cut a blow before you shorten it.
8. **Running is 3.5 to 4 steps a second with long strides.** Five steps a second looks like panic.
9. **The camera stands still until the blow.** Then one hard kick in one direction, gone in a quarter of a second.
10. **Match the hit to the moment.** A jab holds 0.10 s, the blow that ends the fight gets silence before it and over 2 s after it.
11. **A special effect needs reading time.** At most three pictures, each 0.6 to 0.9 s, each showing one thing. In the black flash: contact, nothing, the burst with both men in frame, his eyes, the wide shot. Eight thick bolts read better than twenty thin ones.

## A trained fist: clean, straight, solid
Owner, 31 Dec 2026: "Vane still has floppy punches", "I want a clean punch that goes along perfectly with the body", "slow first but then fast when you accelerate", "strike solid". Use `force.py`.

1. **Brace, let go, turn to stone.** The body tightens to start the punch, the arm is loose while it flies, and the whole body is hard at contact. One steady speed from start to end looks weak.
2. **The fist owns the path, the body feeds it.** Give the fist one line in the air (`fist()`): it rides with the chest while loaded, speeds up all the way (distance grows with time cubed), touches exactly on the contact frame, drives 10 to 14 cm through the target, and goes home along the same line. Never let a fist lag behind the chest, because the elbow then flies up.
3. **Find the standing spot from the target.** `stand()` puts him where the arm is about 95 % straight at contact. If the fist does not reach, step in and push up from the legs. Never stretch the arm and never let the fist stop beside the target.
4. **Wrist in line with the forearm, other fist on the cheek.** This is what makes him look experienced.
5. **Leave the strike in real time.** Stretch the load before it and the hold after it, never the strike.
6. **The body gives way inside the hold.** Let 0.02 to 0.03 s of the story run on while the picture stands still: cloth and ribs dent (`dent()`), the head goes with the fist. A frozen victim looks unhurt.

### How heavy it looks (`heavy()`)
| level | when | what you see |
|---|---|---|
| 1 | a touch, a jab, a blocked hit | small star, a few sparks, 0.06 s hold |
| 2 | a real punch | star, ring, dust at the feet, strokes that leave the body on the other side, a dent |
| 3 | one that breaks something | all of that, shockwave, cracks, sweat in the air, long hold, the floor answers |

Pick the level from the scene, not from habit. If every hit is level 3, none of them is heavy.

## Ready moves
Before drawing a kick, a fall, a dodge or a roll by hand, look in `blender-engine/move-library/` (204 human moves, CC0, already fitted to our rig). Blend them with our own poses, keep our own punches and flinches, and measure the contact before placing the other man.

## Falling and landing
Owner, 31 Dec 2026: "it has no real physics, looked like he was floating".

1. **Gravity is not a style choice.** Height and time belong together: 1.6 s in the air means 3.1 m high. Write the start speed first, then the camera and the voice follow it.
2. **A man who is out cold is simulated, not posed** (`rag.py`: weights joined by bones, gravity 9.81, friction, very little bounce). Start it the moment he loses control. Switch the floor on only after he has cleared it.
3. **Slow motion only near the top and only a little** (not below 80 % of real speed), and the last fall and the landing run in real time.
4. **Parts land one after the other:** back, head, legs, then the coat. One small bounce, then nothing moves.
5. **A man who is awake catches himself:** fold round the hit, fly, feet, knees give in, one hand on the floor, slide until friction stops him. Hands reach for the floor, never out in front.
6. **Getting up:** the hips go over the supporting foot first, then he rises.

## The climax gets the most detail
1. **Follow the hand.** The camera travels with the fist, and the victim's face waits at the end of the same picture. No sound.
2. **Contact in the same picture.** No cut between the way there and the hit. Knuckles visibly on the jaw, legs almost straight, heel up.
3. **Then the burst, then his face alone** with the fist still in the cheek: one eye squeezed shut, one wide open, teeth, spit in the air. Then the calm eyes of the man who did it. Then the wide one.
4. **Measure the gap** between fist and jaw in every climax shot. Under 8 cm from the middle of the hand is contact.
5. **Take out what blocks the lens** (`trim()`): the hitter's own hair in front of the camera.

## The loop, every time
Plan in one sentence per shot, build it, look at it frame by frame, write the flaws down, fix them, look again. A round is only over when a full look finds nothing new. Check again after the joints are baked, because the bake changes arms. Print the distance between fist and target for every contact: a star in empty air is the most common mistake, and the eye forgives it in a small preview.

## Acting: every blow has a feeling behind it
Owner's order, 31 Dec 2026: "make the acting have a real emotion", grounded and film-like. Decide the feeling before the pose.

1. **Write one sentence per fighter first.** What does he feel right now, and what does he hide? Example: "Kova is done with this. He is tired, not angry." If the sentence is missing, the punch is only choreography.
2. **Opposites hit harder.** The bigger the effect, the quieter the man who causes it. A calm half-closed eye inside a lightning storm says more than a scream. Keep yelling for someone who is losing.
3. **Breath before the blow.** Breathe in, breathe out, shoulders drop, eyes go down, then act. 0.5 s or more. Music steps back so the breath is heard.
4. **Eyes lead, then the head, then the body.** A look arrives 3 to 5 frames before the head follows. Half-closed lids mean control, white all round the iris means fear.
5. **Small changes, one at a time.** Lid, brow, mouth corner. Never switch the whole face at once except for shock.
6. **Build the blow in close pieces:** face, hand, foot, the victim's eye, the gap, contact. Each piece shows one thing.
7. **Effortless is a body, not a face.** Low shoulders, loose elbow, short path, no shaking. Afterwards he lowers the arm and looks away before the other one has landed.
8. **The victim acts too:** sure of himself, then puzzled, then he sees it, then he tries to guard and is late, then nothing.
9. **Film it like a real camera.** Low and close, a little handheld drift, something in front of the lens. No sweat drops, no symbols, no pose for the viewer.

## Hands and the anatomy of a punch
1. **No open hands in a fight.** A hitting hand is a closed fist, a guard is two fists, an unconscious hand is half curled (`LOOSE`), never flat. An open hand needs a reason in the story.
2. **A fist closes finger by finger**, little finger first, thumb last over the front.
3. **Uppercut, in the order the body fires:** weight sinks on the punching side and the ribs turn away, heel turns, hip turns, ribs follow, elbow stays under the fist, fist rises. Knuckles meet the jaw while the forearm is upright. Then the heels leave the floor.
4. **The fist turns round one axis only:** palm up at the hip, palm towards himself at the top. Two axes make the elbow flip.
5. **Check that the fist touches the jaw,** not the scarf or the chest, at full size in the contact frame.
6. **After the blow the arm comes down in front of him,** elbow under the hand, never across his own face.

### The hand is the end of the forearm (`hands.py`)
Owner, 31 Dec 2026: "it's just the hand that's not going along with everything".

1. **Never let a pose decide alone where a fist points.** The fist follows the forearm: at most about 10 degrees of bend. More than that looks limp or broken.
2. **The forearm twists on one unbroken angle.** About 45 degrees each way for a fist, and never more than 14 degrees in one frame. A palm that flips in one frame is the first thing people notice.
3. **The hand travels on one curve with the chest,** not from pose to pose. Only a strike, a contact or a hand holding something may leave that curve.
4. **The wrist trails a little in a swing and is rigid in a hit.**
5. **A closed fist sits centred on the forearm.** The curled fingers put their mass on the palm side, so a fist drawn at the end of the arm looks bent even when it is straight (`fistaxis()`).
6. **Half open fingers look limp.** Awake fighters close their fists fully. Loose fingers only for a man who is out.
7. **A hand on an edge grips:** fingers over the rim, palm on top. A fist sinks into it.
8. **Never blend a joint across a cut.** The first picture of a shot must not borrow an arm from the shot before.
9. **Look with `handcrop.py`:** it zooms in on both hands from the film camera. Whole-body pictures hide bad wrists.

Order: `human.py` (elbows and knees), then `hands.py` (about ten minutes). Run both again after any change of a pose.

## Rules for the camera
- Keep each fighter on his side of the screen across cuts.
- The camera may move past props, but never film through one. Check the foreground for pipes and pillars.
- A giant attack needs both in frame: the thing towering, and the small fighter looking up at it.
- Put the impact burst on the fist itself, not on a fixed point beside it.
- Edge light is a thin line along the outline. On flat cloth it turns into white smears.

## How to review (do all of it, in this order)
1. **Plain stage:** `stage.py` shows only the acting from the side, with no effects. Effects hide bad acting. If a pose is unclear here, it is wrong.
2. **Measure:** `hipz.py` (20 s) lists every body part that jumps within one frame. `punch.py` prints wind-up, strike speed, contact hold and the order hip, chest, fist for every blow. `wob.py` counts real shaking. `feel.py` lists frozen moments, foot slips and lost balance. Explain or fix every line. Only a contact, a landing or a skid may jump.
3. **Close steps:** `mot.py` at 20 or more frames a second through the film camera, with every image opened.
4. **Full size:** `hq.py` and `crop.py` at the busiest moments. Small previews hide limbs through clothes and bursts beside the fist.
5. **Finished file:** lay out the final video again, check for frozen or black frames, check loudness, and transcribe the sound to prove that every word is heard under the hits.
6. Give an honest score out of 10 with timestamps before fixing. Say what was not checked: still frames are not the same as watching it play.

## Order of work
Pose and time on the plain stage, then camera, then the storyboard film for approval (`blender-engine/anime-factory/animatic.py`: line drawings with the voice, about 3 minutes to make), then smooth the joints (`human.py`, or only a stretch: `human.py 5.0 7.05`), then effects, then sound timed to the new contacts, then the finished render. When movement changes, the sound has to be re-timed too.

Show one short finished part first and wait for approval before finishing the rest.

## Tools
All in `blender-engine/kit/motion/`: `flow.py`, `stage.py`, `feel.py`, `hq.py`, `crop.py`, `part.py`, `pace.py`, `punch.py`, `wob.py`, `hipz.py`, `loads.py` (every strike as six pictures from 0.20 s before to 0.20 s after), `force.py`, `rag.py`, `sync.py` (run it after every change in `pace.py`). Copy them into the new episode's engine folder at the start.

## Add to this file
After each review by the owner, add one line: what she disliked, the real cause, the rule that prevents it.
- 31 Dec 2026, The Overload storyboard: "pure slop, no emotion, no physics, anatomy so bad". Cause: new cameras were laid over old movement, and it was shown to her with the flaws only listed. Rules: never show a new look on old movement. Fix body, then movement, then camera. A thrown man is simulated from the last frame of the contact (`rag.py`), and he takes over again only when he touches something. After every hard blow one close-up of a face that changes its thought. Turn the hitter so that his chest and face look at the lens at contact. Run `jump.py`: only hits may jump.
- 30 Dec 2026, Ep 18: "one angle, weird movements when being hit". Cause: folding on the spot without travel. Rules 5 and 6.
- 31 Dec 2026, Ep 18: "wobbly, weak punches, rushing, black flash too fast". Cause: contacts held for only 1 frame, flinches that swung like a spring, hips that jumped 6 cm when a leg was too short, holds removed everywhere, five black flash pictures in 1.2 s. Rules in Weight and timing.
- 31 Dec 2026, Ep 18: "no audio for the first line". Cause: a line without a take only printed "missing" in the log. Never deliver while `build_voice.py` lists a missing line.
- 31 Dec 2026, Ep 18: "close the hands", "make the acting have a real emotion". Cause: an open palm for the last blow and a face without a feeling. Rules in Acting and Hands.
- 31 Dec 2026, Ep 18: "floppy punches, floppy landing, looked like he was floating". Cause: fists that followed the body late, fighters standing too close or too far for their arm, falls drawn by hand in slow motion. Rules in A trained fist, Falling and landing, The climax.
- 31 Dec 2026, Ep 18: "the hand is not going along with everything". Cause: fingers and palm had their own directions in every pose, so wrists sat at their limit and flipped up to 170 degrees in one frame. Rules in The hand is the end of the forearm.
- 30 Dec 2026, Ep 18: "some of their movement is still awkward". Cause: poses eased to a full stop at every key, and fighters waited for each other. Rules 1 and 2.

## Lessons, 31 Dec 2026 (black flash on the last blow of "His second hit came late")
- A late hit has three beats: the palm lands dry (3 ink frames), nothing for about 15 frames, then the burst. The body only snaps at the burst, so the automatic flinch (`jl`) has to sit on the burst, not on the contact.
- The hand that sets up the final blow must be readable in every frame of its climb. Elbow under the hand, camera low and in front, never behind the arm.
- Big effects stand still in colour and move in shape: background rays fixed, lightning re-drawn about 5 times a second, so the eye can follow one shape. Red that flickers over the whole picture is hard on the eyes and hides the action.
- Look at an arm that jumps in the side view with `BAKE=1` first: a palm that turns a half circle between two keys makes the elbow flip over.

## Final polish list, 31 Dec 2026 (what was still wrong in a film that already felt finished)
Go through it at full size, 8 pictures a second, before every final render.
- **Gestures match the words.** "Twice" is two fingers with the thumb tucked over the folded ones. A loose thumb counts as a third finger.
- **No closed hoops.** A shock ring around a punch reads as a floating hoop. Use a crown of torn slivers (`ring` in fx.py). No circles on an empty floor.
- **Light stands behind people.** A beam drawn in front of a fighter looks like a pane of glass and washes out his face.
- **Nothing crosses a face:** speed lines, star spikes, flying stones, cracks in the wall that end above the hair (they look like antennae).
- **Nobody is cut by the edge of the picture.** If a back or a fist leaves the frame, lower `S['fill']` (.80 to .83).
- **Cloth on a falling body** needs weight against the wind (wind about .5, flutter on). With strong wind the coat stands up like planks.
- **A fist at rest close to the other man** disappears into his coat. Pull it back to the own chest.
- **Light changes in a run** stay small. Big jumps look like flicker.
- **The last picture is still a picture.** No dark frames after the wipe: the wipe finishes on the very last frame.
- **No holes in the sound.** `qa.py audio` lists quarter seconds below -32 dB: fill them with feet, cloth, breath or one held note. Only the scripted silence is silent.
- **4K shows new faults:** check some full-size crops (hatching in the edge light, thick black bars from the outline of very long boxes) before rendering everything.
