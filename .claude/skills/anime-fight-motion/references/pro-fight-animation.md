# How professionals animate a fight, and what we do with it

Collected 31 Dec 2026, after the owner said: "his whole arm twisted last second, so many flaws, find references on how to actually blend fights". Each point says what the source teaches and which rule or test of ours follows from it. Paid workshops were only readable as lesson descriptions.

## 1. Between strike and guard: blending
| Source | What it teaches | Our rule |
|---|---|---|
| [The 12 principles in games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games) | Body leads, the bent arm drags behind and snaps out last. Quick out, slow back to idle. Parts never start or stop together | Offsets: hips 0, chest +2, upper arm +4, fist +6 frames at 60 fps. The way back takes at least twice as long as the strike |
| [Cascadeur on strikes](https://cascadeur.com/blog/general/separation-and-compensation-principle-in-strikes-animation) | Body mass travels smoothly although the strike is sharp. Heavy: body winds up first, nearly stops, the limb takes over. Quick: body turns against the limb at the same moment | Choose per blow: heavy = one after the other, quick = against each other. Never both halves at half strength |
| [Gnomon, Jason Shum](https://www.thegnomonworkshop.com/blog/combat-animation-for-games-with-jason-shum) | Three passes: key poses (load, hit, settle), breakdowns, arcs. The last pass makes the quality | Do not call a shot finished before the arc pass: fist, elbow, knee and head each on one line |
| [Gnomon, Peter Dang](https://thegnomonworkshop.com/workshops/animating-a-complex-fight-action-sequence-in-maya) | Thumbnails and filmed reference first. Most movement behaves like a bouncing ball. Contacts must not slide. A believable camera operator | Hips follow gravity arcs in every jump and landing |

**The recovery is a pose of its own.** Key it: elbow comes down beside the ribs, then the fist to the chin. If you only key "hit" and "guard", the computer finds the shortest way, and that way goes through a broken arm.

## 2. Arms that wring, flip or whip
- Cause one: hands keyed with a palm direction in every pose. Two keys that disagree turn the forearm half a circle between them. The hand is the end of the forearm: measure the roll from the thumb-up neutral of that forearm, smooth that one number (`bake` does it).
- Cause two: the fist passes close to its own shoulder. The elbow then has no clear side and jumps. Keep the fist in front of the shoulder and let the elbow travel round the outside.
- Cause three: a pole target that is too near or crosses the arm line ([SideFX forum](https://www.sidefx.com/forum/post/346706), [Blender Artists](https://blenderartists.org/t/help-elbow-ik-flips-when-bending-the-upper-body/1648054)). Keep it far out and move it with the chest.
- In Blender: quaternions for arms, or run the Euler filter in the graph editor. `blender_body.py` finds and repairs what is left.

Limits per joint are not enough. The twist she saw was inside every limit. **Speed has to be measured too:**

| Test | Limit at 60 fps | Why |
|---|---|---|
| Forearm roll | 12 degrees a frame (720 a second) | faster reads as wringing |
| Upper arm swing outside a strike | 14 degrees a frame | a recovery is slower than a blow |
| Upper arm swing in a strike | 26 degrees a frame | [boxers](https://core.ac.uk/download/189160975.pdf) peaked near 1070 a second = 18, plus room for anime |
| Elbow above the shoulder with the hand hanging | never outside a strike | "chicken wing" |
| Feet that stay in place while the hips drop | never | floating |

## 3. Punches in numbers
From motion capture of boxers ([study 1](https://core.ac.uk/download/189160975.pdf), [study 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7739747)):
- A jab takes about 0.4 s from the first movement to contact, a lead hook clearly longer. Most of that is loading.
- Straight punches: shoulder first, elbow opens last. Hooks and uppercuts: the elbow stays near 90 degrees and the shoulder arrives last. Never straighten the arm in a hook.
- Fist speed at contact: 8 to 12 m/s, which is 13 to 20 cm a frame at 60 fps.
- Beginners push from shoulder and trunk more than elite boxers do. A shoulder-only punch looks untrained.

## 4. The man who is hit
- [Sword fight tutorial](https://www.animationmentor.com/blog/tutorial-animate-sword-fights-battle-sequences/): cause and effect must be plain. The blow slows down when it meets the body, and the stumble continues its direction. The first smooth version always feels too slow at contacts and falls, so tighten it there.
- A shocked body is not a rag and not a plank. Simulate with weak muscles (`rag.py`, `tone=9`): it folds round the blow, hands open, knees come up, arms trail. `tone=0` gives a swimmer with one arm pointing at the ceiling.
- The attacker rides the target down. If the shoulder drops and his elbow stays up in the air, he hangs on a wire.
- The contact point faces the lens. If the target's own shoulder hides it, move the contact, not the flash.

## 5. A fight is a conversation
[Fight scene logic](https://polycount.com/discussion/201003/the-logic-of-fight-scene-design): each exchange is attack, answer, answer to that. The answer can be: hit first, dodge and return, block and return, use his force, deflect and return, take it and use the push. The return comes at once, or both go back to a stand-off.
- Write every exchange as one line: *who, what, how the other answers*. Two blows in a row without an answer is a mistake.
- The last picture of a clip is the first picture of the next action: one of them is already loading.

## 6. Making 3D look drawn
[Guilty Gear Xrd, GDC talk](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) and [timing and spacing](https://fullfrontal.moe/animation-fundamentals-timing-and-spacing/):
- Every shown frame is posed by hand, without automatic in-betweens, and limbs are scaled for perspective. Each character has its own light. Our cel look follows the light and outline ideas.
- They avoid physics simulation because it looks like 3D. We simulate falls, so treat the result as a first draft: check silhouettes, fix hands and knees by pose targets (`CURL`).
- Spacing gives the energy, not the number of drawings. Close steps read as real, wide steps as sudden.
- Not used by us yet: characters on twos with the camera on ones. The owner's rule is 60 fps, so ask her before trying it.

## 7. Sound follows the picture
Whenever a contact moves, its sound moves with it. In The Overload the landing thump came 0.2 s before the feet, and there were footsteps during the flight.
