# Rules for the next video (from reviewing all 16)

**First 10 seconds: this is where viewers leave (about 0:05 to 0:08)**
1. Frame 1: a fighter's face or body in mid-action, large and bright. No empty set, no abstract object, no text-only idea.
2. First word by 0:00.35.
3. A second surprise at about 0:05: a new angle, a hit or a reversal. Never a talking stand, a sky or a title-style pause there.
4. No white, yellow, pink or blue screen for longer than a hit-stop.
5. A new angle or beat at least every 2.6 s.

**Whole video**

6. 38 to 48 seconds. One trick, explained in one sentence. Two characters.
7. No rule lists, clue hunts, number puzzles or "here's why" flashbacks. Show the trick while it happens.
8. No shot over 4 seconds. No fighter hanging, walking or standing for more than 0.6 s without a new action.
9. Each episode stands alone. No "Part 2" that needs Part 1.
10. End on the final hit plus one short line, then cut within 0.5 s. No slow sad ending.

**Look**

11. Fighters brighter than the background. Dark hero = light set or a strong rim light. Dark sets are fine, dark people are not.
12. Fighters fill at least a third of the screen height, except one wide shot that shows the trap.
13. Weight on one hip, shoulders turned. No hands on hips, no straight legs facing the camera.
14. Captions 120 px, one row at a time, phrase by phrase as spoken, one gold word, always inside Y 70-75 %.

**Title**

15. 4 to 6 words, says what is seen, no promise the video does not keep. 3 hashtags at most.

**Quality**

16. Real 4K (2160x3840) at 60 fps, uploaded untouched. See `FIX_PLAN.md` for how each old flaw gets fixed.

## Added after The Overload
- Look at every face at 4K before rendering (`zoom.py`), front, profile and extreme close-up. Contact sheets hide hooks in the hair and ribs in flat locks.
- A shot from one fighter's eyes needs its own straight-on staging; the turned-to-lens staging puts an arm over the other's face.
- Encode the sound with `-aac_ms 0 -cutoff 18000` when a big hit follows total silence, or the encoder smears the hit back into it.
- If the speech check mishears a word, hold its soft consonant slightly longer (`hold` in `takes.json`) before touching the speed.

## Added after The Overload polish patch
- **Contact:** a fist, elbow or palm stops on the surface. If the shell gives, the shell bends; the fist never sinks in. Put the contact on the camera side so the viewer sees it.
- **Knockback is a body falling**, not a slide: airborne, shoulder first, roll, boots digging in, crash.
- **No blur, no smears.** Speed is drawn: tapered radial lines, a white shock ring, a 2-frame stop on every hit, ink only on the biggest ones.
- **Damage only goes forward:** wreckage, missing panes, floor cracks and roof holes stay where they happened, in every later shot. Put them where later cameras will see them.
- **Glow in stages:** hairline, branches, web, blinding. Set the stage per hit; never one sticker for the whole fight.
- **The big break swaps the model:** the outer shell comes off and the core shows. Shards are curved plates, not cubes.
- **No more than two side-on shots in a row.** Next one: hip-high from behind the giant, on the floor tracking, knee-high looking up, or an orbit.
- **Cocked fists keep moving:** the coil sinks a little every frame until it fires.
- **The end is the beginning:** last punch has the first frame's angle, side and direction.
- **Voices:** the hero is younger and brighter than the narrator. The narrator gets faster and more breathless as the fight builds. Never put a hit on top of a line's first consonant (B, P, T): start the line a few frames earlier.
- **A monster needs a real roar.** Measure it: it should sit 5 dB or more over everything else in 300-2500 Hz.

## Added after The Wet Fuse
- **Pose the cover, don't grab it.** The best frame of the fight often hides the hero behind his own arm. `cover.py` re-stages that exact moment: throw the punch with the far hand, clear debris off both faces, shock rings behind the fighters.
- **Check captions against bodies before rendering.** Put the brief's timing in `words.json`, burn the captions on one frame per phrase, and tilt the camera until no face sits at 70-75 %.
- **A fighter who holds a pose needs a moving camera.** After the big hit the lens leaves with the one who flies away.
- **Keep the sea in the bed:** wind above, a low hush below. Any quarter second under -32 dB sounds like a mistake, except the scripted silence.
- **Water kills edges:** everything under the surface is low-passed, and only the last hit cuts through at full brightness.
- **Record the voices first when the queue is free.** Render every second nobody speaks in while waiting; captions and sound are added at the join.

## Added after studying anime-studio (30 Dec)
- **A hit needs a freeze.** Ink 2-3 frames, then a full-colour freeze where only the camera shakes, then the film catches up. List the hits in `episode.json`: `"hits": {"22.20": "big", "34.60": "final"}`. One `final`, two to four `big`, the rest `small`. See `anime-studio/README.md`.
- **Leave room after a hit before the next cut:** small 0.25 s, big 0.65 s, final 1.0 s. No fighter speaks in that window.
- **The burst must stay smaller than the fighters.** The freeze holds it for a third of a second, so both faces and the contact have to be visible next to it.
- **One odd detail per fighter** and five fixed colours, always drawn from the model sheet.
- **Every shot tells something new.** If the reason is "looks cool", it goes.
- **Change light or place at least once in the first 12 seconds.** The Wet Fuse did not.
- **The third blow of three is the loudest.** Put 0.07 s of air in front of it.
- Run `anime-studio/review.py` on every finished film and look at all four sheets.

## Added after His Second Hit Came Late
- **Movement rules now live in `.claude/skills/anime-fight-motion/SKILL.md`**, with the tools in `kit/motion/`. The short version: never stop at a pose, both fighters always have a job, judge the half second before and after each hit on the plain stage first.
