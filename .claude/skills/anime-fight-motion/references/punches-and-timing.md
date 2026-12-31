# Punches, weight and timing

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

## The climax gets the most detail
1. **Follow the hand.** The camera travels with the fist, and the victim's face waits at the end of the same picture. No sound.
2. **Contact in the same picture.** No cut between the way there and the hit. Knuckles visibly on the jaw, legs almost straight, heel up.
3. **Then the burst, then his face alone** with the fist still in the cheek: one eye squeezed shut, one wide open, teeth, spit in the air. Then the calm eyes of the man who did it. Then the wide one.
4. **Measure the gap** between fist and jaw in every climax shot. Under 8 cm from the middle of the hand is contact.
5. **Take out what blocks the lens** (`trim()`): the hitter's own hair in front of the camera.

## The loop, every time
Plan in one sentence per shot, build it, look at it frame by frame, write the flaws down, fix them, look again. A round is only over when a full look finds nothing new. Check again after the joints are baked, because the bake changes arms. Print the distance between fist and target for every contact: a star in empty air is the most common mistake, and the eye forgives it in a small preview.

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
