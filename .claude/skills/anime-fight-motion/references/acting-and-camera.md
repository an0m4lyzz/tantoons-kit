# Acting, camera and final polish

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

## Rules for the camera
- Keep each fighter on his side of the screen across cuts.
- The camera may move past props, but never film through one. Check the foreground for pipes and pillars.
- A giant attack needs both in frame: the thing towering, and the small fighter looking up at it.
- Put the impact burst on the fist itself, not on a fixed point beside it.
- Edge light is a thin line along the outline. On flat cloth it turns into white smears.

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
