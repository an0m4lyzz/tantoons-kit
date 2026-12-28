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
14. Captions 88 px, one gold word.

**Title**

15. 4 to 6 words, says what is seen, no promise the video does not keep. 3 hashtags at most.

**Quality**

16. Real 4K (2160x3840) at 60 fps, uploaded untouched. See `FIX_PLAN.md` for how each old flaw gets fixed.

## Added after The Overload
- Look at every face at 4K before rendering (`zoom.py`), front, profile and extreme close-up. Contact sheets hide hooks in the hair and ribs in flat locks.
- A shot from one fighter's eyes needs its own straight-on staging; the turned-to-lens staging puts an arm over the other's face.
- Encode the sound with `-aac_ms 0 -cutoff 18000` when a big hit follows total silence, or the encoder smears the hit back into it.
- If the speech check mishears a word, hold its soft consonant slightly longer (`hold` in `takes.json`) before touching the speed.
