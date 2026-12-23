---
name: tantoons-bible
description: Permanent production rules for every Tantoons / Mr. Boater YouTube Short (format, canonical design, rigs, z-order, acting, captions, mandatory visual QA). Read before writing, staging, rendering or delivering any Tantoons episode.
---

# Tantoons Bible

These rules apply to every episode. A render that breaks one of them is not finished.
They were written after the Ep 6 ("The Fourteenth Try") review, which found floating watch parts, an umbrella pole through the hat, rain over the umbrella, failed loops that never showed the failure, and a Mr. Boater who looked different inside the memory photos.

## 1. Format and safe zone
- Output 1080×1920 (9:16), 30 fps, H.264. Target runtime **58–64 s**. Over 64 s needs a reason in the episode notes.
- Faces, text, clocks, props that matter, HUD and captions stay inside **x = 8 %–84 %, y = 14 %–78 %** of the frame. The right strip (YouTube buttons) and the bottom strip (title and caption overlay) stay clear.
- Loudness −14 LUFS integrated, true peak ≤ −1 dBFS. No black frames. No **unplanned** silence ≥ 0.4 s (the planned twist drops in rule 11.4 are the only exception).

## 11. Pipeline rules (added Dec 19 2026, before the next episode)
1. **Match the existing stack.** Tantoons episodes render with **Remotion + React Three Fiber (Three.js)** in `/home/claude/kit/animated-shorts-kit/code` (`VIDEO=<story> npx remotion render src/index.ts Video`). The cut-out character rig is `src/engine/chars/rig.tsx`; story files live in `src/videos/<NN_name>/` (`timeline.ts`, `stage.ts`, `takes.ts`, `set.tsx`, `props.tsx`). Everything in `src/tantoons/rigs/` is built in that same stack (TSX components and Three.js groups that plug into a story's `set.tsx`). Characters are only ever drawn by this rig: never Python-drawn, Blender-modelled or SVG-only ones. (The Blender hook in section 12 uses cards rendered FROM this rig, so it follows the rule.) Before adding anything new, inspect how the current episode renders and copy that pattern.
2. **Fast draft, then final export.** Every episode is locked to **30 fps**. QA drafts render at **540×960** and both checks run on that draft: `bash render_episode.sh <story> hybrid|fast draft`. (Episodes made before section 12 keep using the `Preview` / `Video` compositions.) The full **1080×1920** render (`... final`) (chunked, with resume) happens only after a QA pass finds no visual bugs, then QA runs once more on the final file.
3. **Hero-moment stills.** Alongside the 2-second contact sheets, always export four full-size stills and inspect each one closely: **0.5 s** (hook), **2.0 s** (hook), **the twist reveal** (exact second from the script timestamps), and **the final frame**. Use `bash .claude/skills/tantoons-bible/scripts/hero_stills.sh <video.mp4> <twist_seconds> [out_dir]`.
4. **Audio and voice lock.**
   - One narrator voice for every episode: the ElevenLabs voice used so far for Mr. Boater stories. Record its `voice_id` in the episode notes; don't switch voices between episodes.
   - Before building any scene, generate the line containing "Mr. Boater" and listen for a clear **"Boater"** (not "Boder"). Fix with spelling or a pronunciation override first.
   - Music ducks cleanly under speech (sidechain or volume automation, no pumping).
   - Before each major twist, a deliberate **0.3–0.4 s** drop to true silence (voice and music both out), placed from the timestamps.
   - Normalize the final mix to **−14 LUFS** integrated, true peak ≤ −1 dBFS.

## 2. Mr. Boater: canonical design (fixed, never restyled)
The look lives in **one place**: `LOOKS.boater` in `src/engine/chars/charparts.ts` (saved in `patches/tantoons-engine.patch`). Everything else reads from it through `src/tantoons/rigs/design.ts` (`BOATER`). Never retype these colours in an episode file.

| Part | Canon |
|---|---|
| Hat | cream straw boater `#f3e4b9`, navy band `#26355a`, **red feather** `#c8432a` |
| Hair / face | ginger curly forelock and curl sideburns `#b9572a`; freckles; white ball head with dark ink outline |
| Torso | red-and-cream **striped blazer** (`#f1e7d2` with `#b8432f` stripes), navy bow tie |
| Legs | brown trousers `#6a4a34`, dark-brown shoes `#4a2a1c` |
| Build | stick limbs, ink layer under fill layer; scale 1.00 |

The kit's stock `youngman` (mustard vest, boater, slick hair) is **not** Mr. Boater and must never be used for him.
Originality check (Dec 2026): no existing character with this combination was found. If one turns up, change the design here and in `LOOKS.boater`, nowhere else.

Side characters follow `src/engine/chars/TANTOONS_CAST.md` (new original cast each episode, never a stock kit id).

## 3. Single source of truth for characters and props
- Every character and every multi-part prop comes from `src/tantoons/rigs/` (which wraps the engine rig). **Polaroids, flashbacks, posters, reflections and live scenes all use the same rig or the same `drawBoaterPortrait()` / `drawPortrait()` canvas function.** Never draw an alternate outfit by hand.
- Hero props have **locked real-world sizes** in `PROP_SIZE` (`design.ts`). A prop never changes size between a hand, a rail, the ground or a close-up. Only the camera changes.

## 4. Parent–child transforms only
- Multi-part props are built as one hierarchy with one anchor:
  - watch: case → crown (on the rim at 12 o'clock) → bow; case → hinge (on the rim at 9 o'clock) → lid. The lid opens at most 110°.
  - umbrella: hand grip → shaft → canopy (at the shaft tip). The handle is locked to the hand anchor.
  - held props: torso → arm → hand → prop. Use `HeldBy`, `OarPair` or `Rope` from `src/tantoons/rigs/HeldProps.tsx`: they take their grip points from the hand joint every frame. Never place a carried prop at a world position that merely "looks right". `tools/check_grips.ts` must PASS (every held point within 6 cm of the hand, every frame).
- Umbrellas use `UmbrellaProp`, which solves the shaft angle so the **shaft never passes through the head or hat** and the canopy clears the hat top.
- No sub-part may have its own world position.

## 5. Rear-view heads
When a character faces away (`view: 'back'`), eyes, brows, mouth, freckles and blush are **not drawn**. Hair is drawn as the back of the head, so no chin or mouth pokes out under the hair. The engine rig already does this (`!back`); never bypass it with a manual face layer.

## 6. Z-order stack (bottom to top)
1. background 3D world
2. road lane stripes
3. puddles (**always above** lane stripes; a puddle cuts the paint)
4. elliptical ground-contact shadows
5. background actors and vehicles (check curb clearance: a vehicle never overlaps a person)
6. midground actors
7. held props
8. umbrella canopies
9. rain: drops **stop at canopies** (use `shelter()` from `UmbrellaProp`) and never streak across a face under an umbrella
10. foreground parallax frame
11. HUD and captions

## 7. Scene cast whitelist
Every shot declares `visibleCast: Who[]`. Use `castFor(shot.visibleCast, people)` and everyone else is hidden. In close-ups and climax beats, only the characters in the beat are visible: no side character smiling behind the hero.

## 8. Audio first, then acting
0. Read `HOOKS.md` in this folder before writing the first 5 seconds.
1. Write the script. Generate the narration (ElevenLabs) and the **word-level timestamps JSON** first. Check that the voice says "Mr. **Boater**" (not "Boder"); fix with spelling or a pronunciation override before animating.
2. Build captions from the timestamps: **Sentence case**, proper nouns capitalised ("Mr. Boater", "Nora"), one keyword per caption highlighted gold `#F2C94C` or cobalt `#4A7BFF`. Caption text must match the spoken words exactly. Draw them with `SafeCaption` (Archivo Black, keeps the case, shrinks to stay inside the safe zone).
3. **Mouths move only for quoted dialogue spoken by that character** (`speaks()` in `StickmanBase`). Never on narrator lines, narrator tags ("she whispered"), or silent listeners.
4. **Animate the verb.** Every narrated physical event (splash, slide, snap, catch, tip the hat, erase a memory) is shown as cause → motion → result on screen. No cutting to a static aftermath, no teleporting props.
5. Failed attempts show the failure happening.
6. Expressions match the beat. Every sad or twist close-up gets an expression check before rendering: no smiles on a sacrifice, no bored eyes on a wistful line.
7. **Never recycle hook clips.** The cold open (0–3 s) uses its own angle and framing; the same moment later in the story uses a different camera.
8. Never swing the camera across empty space. Every move lands on a subject.
9. **Visible clocks, counters and HUD numbers match the script** (if the line says 5:58, the clock shows 5:58).
10. A narrated item must exist on screen: if the script names a character doing something ("the sweeper slid a broom"), that character is in the shot doing it.

## 9. Mandatory QA loop (never skip)
Before any render is delivered or scheduled:
1. Run `bash .claude/skills/tantoons-bible/scripts/qa_sheet.sh <video.mp4> [out_dir] [fps]` (default 1 frame every 2 s, 4×4 grids with MM:SS stamps) on the 540×960 draft, plus `hero_stills.sh` for the four hero moments (rule 11.3).
   Run `python3 .claude/skills/tantoons-bible/scripts/qa_motion.py <video.mp4>` on the same draft. Fix a FAIL with story action, reactions or a new angle, never with camera wiggle. It measures motion only and does not replace looking.
2. Open **every** sheet image and check it against sections 3–8 above. Also run a denser pass (`fps=2`) over every action beat (catches, splashes, hand-offs).
3. Watch the action beats in motion, not just stills.
4. List every defect with its timestamp, fix it, re-render the affected chunks, and run the QA again on the new file.
5. Only deliver when a full pass finds nothing. Tell the user honestly about anything left in.

## 10. Publishing (unchanged rules)
- Never schedule or post without the user's explicit OK.
- No copyrighted music. Descriptions include: `Voice, music & sound effects: ElevenLabs (elevenlabs.io)`.
- Post time: 11 PM Asia/Manila unless she says otherwise. YouTube Short, FILM_ANIMATION, not made for kids.

## 12. Hybrid engine: two render modes, one set of rules
| Mode | Use it for | What renders |
|---|---|---|
| **hybrid** | hero episodes | Blender hook for 0:00-0:05 (`HOOK_FRAMES = 150`), fast engine after |
| **fast** | quick uploads | fast engine (Remotion + Three.js) from start to end |

1. Command: `bash render_episode.sh <story> hybrid|fast draft|final`. Same story files for both modes.
2. **The fast engine plans everything.** Camera, poses, dock, boat and ropes are exported to Blender (`hybrid/plan_export.ts`) and characters arrive as cards from the real rig (`HookCard`). Never pose, redraw or restyle anything inside Blender.
3. **Shared layout.** Set positions and colours live once, in `src/tantoons/harbor/layout.ts`; both renderers read it. A new set needs the same pair: one layout file, one fast set, one Blender builder.
4. **The cut sits inside a moving shot**, never on a shot change: same camera move before and after, an 8-frame dissolve, and `tools/match_hook.py` easing the hook's colours over the last 1.2 s. Check frames 140-160 one by one.
5. Fast-engine water uses `harbor/water.ts`: soft reflections. No drawn white rings and no hard highlight patches.
6. Motion: something moves in every frame, and the view changes about every 2 s with a camera move, not a cut. Each move still lands on a subject (rule 8.8). Mr. Boater stays the recurring lead; side characters follow section 2.
7. Copying another channel's characters, scripts or shots is not allowed, whatever kit a tool came from.
