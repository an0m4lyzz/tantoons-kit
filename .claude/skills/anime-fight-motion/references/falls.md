# Falls, landings and ready moves

## Falling and landing
Owner, 31 Dec 2026: "it has no real physics, looked like he was floating".

1. **Gravity is not a style choice.** Height and time belong together: 1.6 s in the air means 3.1 m high. Write the start speed first, then the camera and the voice follow it.
2. **A man who is out cold is simulated, not posed** (`rag.py`: weights joined by bones, gravity 9.81, friction, very little bounce). Start it the moment he loses control. Switch the floor on only after he has cleared it.
   Give the simulation weak muscles: `tone=9` for a shocked man, `tone=14` for one who is awake, 0 only for a corpse. `CURL` holds the loose shape, left and right never the same.
3. **Slow motion only near the top and only a little** (not below 80 % of real speed), and the last fall and the landing run in real time.
4. **Parts land one after the other:** back, head, legs, then the coat. One small bounce, then nothing moves.
5. **A man who is awake catches himself:** fold round the hit, fly, feet, knees give in, one hand on the floor, slide until friction stops him. Hands reach for the floor, never out in front.
6. **Getting up:** the hips go over the supporting foot first, then he rises.

## Ready moves
Before drawing a kick, a fall, a dodge or a roll by hand, look in `blender-engine/move-library/` (204 human moves, CC0, already fitted to our rig). Blend them with our own poses, keep our own punches and flinches, and measure the contact before placing the other man.
