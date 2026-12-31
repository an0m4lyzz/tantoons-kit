# What the owner disliked, and the rule that prevents it

## Add to this file
After each review by the owner, add one line: what she disliked, the real cause, the rule that prevents it.
- 31 Dec 2026, The Overload opening: "I still see some flaws, make sure to always execute the right anatomy movement". Cause: 60 anatomy faults in 5.6 s that still pictures did not show me (bent fists, a trunk twisted 82 degrees, a neck turned 110 degrees, stretched limbs, elbows that flipped). `human.py` existed and was never called, and the skeleton file ignored the feet in the simulated fall. Rule: every pose goes through `bake()`, every film through `check()` and `gate()`. A tool that is not in the render path does not exist.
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
