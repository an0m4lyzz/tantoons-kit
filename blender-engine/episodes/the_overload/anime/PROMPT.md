# PROMPT: "The Overload", anime rebuild (Brant vs. Krag)

Paste everything below the line into a new chat that can reach this repo, or tell Claude: *"Read `blender-engine/episodes/the_overload/anime/PROMPT.md` and do gate 1."*
Pictures that belong to it: `style.jpg` (the look), `boards.jpg` (every cut). Moving storyboard: `python3 board.py film out.mp4 30`.

---

## 0. The job in three sentences
Rebuild the 40-second Short "The Overload" so that it looks and moves like a hand-drawn anime fight, not like dolls filmed from the side. The story, names, props, spoken words and hit times stay exactly as they are in `BRIEF_the_overload.md`. What changes is the drawing style, the camera, the acting and the weight of every hit.

**What must land with the viewer:** a small stubborn man hits a wall that eats every punch, and keeps hitting until the wall is the one that breaks.

## 1. What was wrong with the first version
Do not repeat any of these.

1. About 14 of 23 shots were the same flat side view, man left, monster right.
2. Between punches Brant always fell back into the same half-kneel guard.
3. Punches came out of the arm. Hips and back foot did nothing.
4. Krag stood like a wall even when he was supposed to be breaking.
5. Almost every shot lasted 2.4 s, so nothing felt faster or slower than the rest.
6. Faces were small and half of many pictures was empty sky.
7. The coil before the last punch was a long still pose.

## 2. Locked. Never change
- Names, looks, setting, props and the 18 spoken lines, word for word, with their start times.
- Every hit time in the brief, the total silence at **36.2 to 36.6 s**, the final hit at **36.6 s**.
- 40.0 s, 2160x3840, 60 fps, and the loop back into frame 1.
- Brant only punches, elbows and shoves. No kicks as attacks.
- No blood, no gore. Sunlit arena. Damage only goes forward: cracks, wreckage and missing panes stay where they happened.
- Captions: word for word, one gold word, 120 px, Y 70 to 75 %.

**New in this version (my additions, not in the brief):** extra cuts inside a beat, drawn backgrounds for a fraction of a second, and the black-shape pictures.

## 3. The anime style
Original look. Do not copy the design, colours, effects or shots of any existing show.

### 3.1 Line
- Thick outer line, thin inner line. Outer line about 1.4 times the old one (`inkw .0066`).
- Line colour is ink `#0D0D12`. Sunlit skin and hair may use a dark warm brown for the inner lines.
- The line gets thicker on the shadow side and where two shapes press together.
- No line may cross an eye.

### 3.2 Shadow
- Two tones only, with a hard edge: light and shadow. No soft gradients on bodies.
- Shadow colour is cool violet-blue (`#8f97cf` over the local colour), never grey.
- **One big shadow shape per picture.** Decide it first: across the face from the brow, under the jaw, down one side of the chest.
- A thin white rim on Krag so he never sinks into the background.

### 3.3 Eyes and faces
- Brant: amber iris, one dark ring, one highlight. Heavy straight brows that nearly touch the lids when he is angry.
- The face changes with every blow: brow, eyes and mouth together. Never one face for longer than 1.2 s.
- Krag has no face. He acts with one slit: flat pale violet = bored, V-shaped orange = angry, tall and white-hot = afraid. His neck does the rest.

### 3.4 Six kinds of picture
| Kind | What it is | When | Limit |
|---|---|---|---|
| **Arena** | Full sunlit set | Default, about 85 % of the film | none |
| **Speed** | The place disappears. Fighters in full colour over flat colour with drawn wedge lines | A blow, a blitz | 0.4 s each (the piston cut may take 1.3 s with the lines redrawn 12 times a second) |
| **Black shape** | Fighters black against a white sun disc. Only visor and cracks burn | Slam 7.6, haymaker 33.4, silence 36.2 | three times in the film |
| **Split strip** | Two close-ups cut by one slanted white line | Eyes against visor, 34.9 | once |
| **Ink frame** | Black, white and one accent colour | 2.7, 4.9, 8.3, 26.6 (2 frames), 36.6 (3 frames) | five times plus the loop snap |
| **Macro** | One thing fills the picture: seam, slit, fist | 9.6, 25.0 | under 1.0 s |

Speed backgrounds: Brant's blows are crimson `#DC2626` or cobalt `#1D4ED8` with white, gold and ink lines. Krag's blows are near-black violet `#1f1a30` with lavender lines. Fighters cover at least 40 % of the picture, so it never reads as a coloured flash.

### 3.5 Lens
- Wide and close, 58 to 76 degrees, for blows: whatever comes at the lens gets huge, whatever is behind gets small.
- Long and tight, 20 to 34 degrees, for eyes, slit and seam.
- The horizon is tilted 5 to 12 degrees in fight shots, and the tilt changes side at most cuts. It is level only once: in the silence.
- First half: Krag fills more of the picture than Brant and looks down at him. From 20.2 on he is shown bent, off balance or pushed towards the lens. He stays big, but he is no longer in charge.

### 3.6 Effects
- Dust and steam are drawn lobes with an outline and two tones. No fog.
- A hit is: torn star, one broken white ring, a few dark slivers, sparks once the armour is open. The burst sits on the fist and stays smaller than a head.
- Cracks glow white in the middle and orange at the edge, with a hard border. No blur glow.
- No smears, no motion blur. Speed is lines, spacing and one held picture.

### 3.7 Colour
| | Light | Second | Accent |
|---|---|---|---|
| Brant | `#FFFFFF` jacket | `#DC2626` | `#FACC15` trim, `#1D4ED8` pants |
| Krag | `#332A45` shell | `#D8C7FF` rim | `#2DD4BF` gel |
| Cracks | `#FFF4D6` | `#FF6B00` | |
| Arena | `#E8C38E` floor | `#4AA8FF` sky | `#F4F6F8` steel |

Orange belongs to the cracks alone. Nothing else in the film may use it.

## 4. The two fighters as actors
**Brant.** Upright, wide chest, golden spikes, white cuffs that steam. His odd detail: the cuffs. They puff before a real punch, so the viewer learns to read them. He starts out shocked, gets stubborn, gets happy, and goes quiet only once: at "Right there." He moves from the back foot, stays low, never bounces, and always lands one step further forward.

**Krag.** Hunched, ape arms, tiny head between huge shoulders. His odd detail: the slit. First half: he does as little as possible and looks bored. From the first crack at 7.0 he looks down at himself. From 20.2 every blow moves him. At 25.0 he is afraid. At 33.4 he swings blind.

**The turn of the fight must be visible without sound:** 0 to 20 s Brant bounces off Krag. 20 to 36 s Krag bounces off Brant.

## 5. Movement and weight
| Part of a blow | Light | Real | Breaking |
|---|---|---|---|
| Load: weight on the back foot, hips turn away first | 0.10 s | 0.18 s | 0.40 s, never still |
| Strike: hips, chest, shoulder, elbow, fist, in that order | 0.07 s | 0.10 s | 0.12 s |
| Contact held on screen, only the camera shakes | 2 frames | 5 frames | 9 frames, final 20 |
| Fist stays on the surface while the body folds | 0.03 s | 0.08 s | 0.15 s |
| The one who is hit travels | a rock of the shoulders | half a step | off his feet |
| Way back, through a new pose, not the old guard | 0.12 s | 0.20 s | 0.40 s |

1. Hips lead, the hand is last. The fist is closed, straight on the forearm, thumb outside. The other hand guards the chin.
2. The fist stops **on** the shell. Early the shell dents like rubber and springs back. After 11.2 it no longer springs back.
3. A hit body moves in this order: hit spot, hips, spine, head, hands, feet.
4. Brant's feet push: rear heel up, knee in, sole turning. Planted feet do not slide unless he skids, and then dust shows it.
5. No two punches in a row from the same side, height and camera.
6. Uneven rhythm. In a flurry: quick, quick, **gap**, heavy. The gap is where the viewer breathes in.
7. Hair, jacket hem and laces arrive two to four frames late and settle.
8. Falls and flights follow gravity: a real arc, first contact, bounce, slide, stop.

### Where the movement comes from
Ready moves are in `blender-engine/move-library`. Blend into and out of our own poses, never paste.

| Moment | Move | Note |
|---|---|---|
| 2.9 Brant thrown | `hit-knockback-rm` | 0.62 speed, own arc on top |
| 3.7 into the bench | `tumbling` or own fall | shoulder first, bench breaks on contact |
| 4.62 leap | start of `sprint` into own elbow pose | low and long, not high |
| 7.6 slam | `two-handed-overhead-slam` | loading half only, own hands on top |
| 14.1 duck | `dodge-left` | knees, not back |
| 26.7 guard blown open | `idle-shield-break` | on Krag |
| 27.8 knees give | `tired-hunched` | only the first 0.4 s |
| 31.5 shove | `push` | contact part only |
| 36.6 launch | `death-c`, turned upright | limbs trail downwards |
| 39.0 landing | `land-three-point` | touches the floor at 39.1 |
| All punches and flinches | our own poses | heavier than the library |

## 6. The cracks: four stages, one direction
1. **7.0** one hairline on the rib. It pulses once. Krag looks down.
2. **11.2** forks to four branches across the upper chest.
3. **22.6** a web over chest, shoulders and forearms. Gets brighter exactly on "His chest glows brighter!"
4. **29.8** about 70 % of the torso and the jaw seam, white-hot. Flakes lift off and float.

At 36.6 the outer shell comes off as curved plates and the dark core shows.

## 7. The cuts
Angles are the ones in `cuts.py`, already tested on the real models. "Low" = below the knee. K = Krag, B = Brant.

| # | Time | Picture | What happens and what it is for |
|---|---|---|---|
| 1 | 0.00 | Arena, low behind B's hip, tilted | Fist already sunk in the chest. K towers. **He is huge and it did nothing** |
| 2 | 1.02 | Over K's shoulder, looking down at B | K tilts his head. B's face drops. Small man, big problem |
| 3 | 1.90 | Low behind B | K winds up until his arm leaves the picture. B's guard snaps shut at 2.4 |
| 4 | 2.64 | **Speed, violet** + ink at 2.70 | Backhand through the guard |
| 5 | 2.90 | Behind the bench, B flies at us | Real arc, K stays far away and small. Bench breaks at 3.7 |
| 6 | 3.90 | Floor level in the splinters | Boot slams on a plank at 4.2, he leaves the picture at 4.6. **No rest** |
| 7 | 4.62 | Low under K's shoulder + ink at 4.90 | Elbow into the shoulder, K's upper body whips 20 degrees |
| 8 | 5.40 | Past K's hip on B's face | Hooks at 5.7 and 6.1, B enjoys it |
| 9 | 6.30 | Low behind B, other side | 6.5 gut, 7.0 rib: **first crack**. Both look at it |
| 10 | 7.60 | **Black shape** | K jumps back and lifts both fists. Only the crack and the slit burn |
| 11 | 8.24 | **Speed, crimson** + ink at 8.30 | Fist meets fists. Nobody gives way |
| 12 | 8.62 | From the roof, straight down | Dust ring, floor crack, two panes fall past the lens at 9.1 |
| 13 | 9.60 | Macro on the seam, slow push in | It pulses with the words "It stores hits, not forever." |
| 14 | 10.40 | Low, close on B's shoulder | Slit flickers, fist lands at 11.2, crack forks |
| 15 | 11.60 | Whole court, high | The only wide shot. Wreckage, cracks, falling glass. K takes his first step back |
| 16 | 13.00 | High diagonal | Swat at 13.6, B drops under it at 14.1 |
| 17 | 14.30 | Floor, looking up | Two hooks into the side seams, 14.6 and 15.1 |
| 18 | 15.40 | Over K's shoulder | Hook at 15.7, steam |
| 19 | 15.92 | **Speed, crimson** | Hook at 16.1 |
| 20 | 16.32 | Low behind B | Hook at 16.5 |
| 21 | 16.72 | **Speed, cobalt** | Hook at 16.9. **Four blows, four pictures, each closer** |
| 22 | 17.10 | B's own eyes | Two giant hands close over the lens |
| 23 | 17.80 | Floor, looking up | Wrist caught at 18.0, hoisted at 18.5. Legs stay coiled |
| 24 | 19.30 | Tight on the caught wrist | Cuff slams the seam at 19.6, fingers open, drop at 20.0 |
| 25 | 20.20 | Past K's hip, low | Lands wide at 20.4, first two pistons, K rocks. **The fight turns here** |
| 26 | 21.30 | **Speed, crimson**, K's own eyes | Fists come straight at the lens at 21.5, 21.9, 22.3 |
| 27 | 22.60 | Floor, sliding along | K driven back, boots spit orange sparks |
| 28 | 23.90 | Behind K, he is pushed at us | 24.4 and 24.8, each blow brings his back closer |
| 29 | 25.00 | Long lens on the slit | It goes tall and white. He is afraid |
| 30 | 25.95 | Behind B's fist + ink at 26.60 | Guard closes at 26.0, blown open at 26.6, arms fly wide |
| 31 | 27.40 | Low side | Knees give 27.8, B sinks under him 28.3 |
| 32 | 28.50 | Floor, almost straight up | Three rising blows lift his heels: 28.7, 29.1, 29.5 |
| 33 | 29.80 | Quarter orbit | K spins off balance, flakes float in the sun |
| 34 | 31.30 | Behind B | Two palms at 31.5, K slides into the light beam |
| 35 | 32.20 | From the cocked fist round to the face | He sinks lower every frame, cuffs roar, floor board bends |
| 36 | 33.40 | **Black shape** | The haymaker comes out of the sun |
| 37 | 34.55 | In front of B | Fist passes one inch **over** the hair, hair follows it |
| 38 | 34.90 | **Split strip** | Amber eyes, white slit. "Right there." Two heartbeats |
| 39 | 35.72 | Floor, close | Back knee loads, fist drops to the boards |
| 40 | 36.20 | **Black shape on sky blue, level** | Total silence. Fist three inches under the jaw. Only a slow push in |
| 41 | 36.60 | Floor, straight up + ink, 3 frames | Uppercut. Hold 20 frames, then the shell comes off |
| 42 | 37.30 | Climbing with him | Past the girders at 37.4, plates tumble by the lens |
| 43 | 37.90 | Under the roof | Through the glass at 38.0. "Nothing holds forever." |
| 44 | 39.00 | Low front | Three-point landing at 39.1, grin at 39.3, glass rain |
| 45 | 39.45 | Same camera as cut 1 | Punch at 39.6, white snap at 40.0, straight into frame 1 |

**Rhythm:** 2 calm cuts, burst, open, burst, open. Never more than four fast cuts in a row, and after every heavy hit the picture stays at least 0.25 s.

## 8. Sound
- Keep the voices. Re-time only the hits to the new contacts.
- Early hits: dull rubber, no ring. Each crack stage adds more ceramic and glass, so the ear hears the armour fail.
- Black-shape pictures: sound drops to one low note plus the glow's crackle.
- Speed pictures: a dry whip before the blow, never music alone.
- 36.2 to 36.6: digital silence. 36.6: the loudest moment of the film.
- Target -14 LUFS, true peak under -1 dB, `-aac_ms 0 -cutoff 18000`.

## 9. Never
Smears, motion blur, soft glow. Closed hoops round a hit. A fist inside a body. A fighter waiting for his turn. Two pictures in a row from the same side and height. The same guard twice in 5 seconds. Lines or debris across a face. Straight-legged poses. An empty coloured screen. Damage that heals. An existing character, logo or attack from another show.

## 10. Order of work, with gates
| Gate | What is made | Goes on when |
|---|---|---|
| **1** | Moving storyboard, 40 s, with voices | the owner says yes |
| **2** | Plain stage: movement only, no effects, checked with `stage.py`, `feel.py`, `mot.py` | no frozen moments, foot slips or snaps without a reason |
| **3** | First 5.4 s finished in the real look | the owner says yes |
| **4** | All poses and joints finished, then effects, then hand-checked faces at 4K | every cut looked at in full size |
| **5** | Sound on the new contacts, captions | speech check hears all 71 words |
| **6** | 2160x3840, 60 fps, `qa.py`, `qa_sheet.png`, cover | everything passes, and an honest score out of 10 with timestamps |

Show problems with times. Say what was not checked. Do not start gate 4 before gate 3 is approved: that render takes hours.

## 11. Delivered at the end
Film, cover at **0:23.3** without text, `qa_sheet.png`, title "His Punch Did Zero Damage" (or "Trading Blows With a Giant" / "He Launched Him Through Glass"), the description and pinned question from the brief, `#anime #animation #shorts`, everything pushed to GitHub.
