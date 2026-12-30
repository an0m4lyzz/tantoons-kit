# Order of work

Stop and look after steps 3, 4 and 5. A wrong shot list is fixed in a minute, a wrong render in a night. The Gemini brief stays the boss: names, props and script do not change here.

1. **One line.** What do we know at the end that we did not know at the start? No answer, no episode.
2. **Model sheet, six lines per fighter.** Shape of the outline in one word. Hair. Eyes. Clothes. **One odd detail** (one red sock, a crooked clip). Five colours as hex. Always work from this sheet, never from the last shot: small errors add up.
3. **Shot table.** Time, size, camera, who moves where, sound, and **what is new for the viewer**. A shot whose reason is "looks cool" goes. Draw the floor plan from above with every camera on it.
4. **Three stills per shot:** first, most extreme, last. In grey, before any effects. If the extreme pose does not read as a black shape, change the pose, not the effect.
5. **Colour strip.** One bar of five colours per shot, side by side. The big moment gets a colour nothing before it had.
6. **Movement.** Body first, face second, hair and cloth last.
7. **Hits.** `hits.py`. One final, two or three big, the rest small.
8. **Sound.** Quiet 4-8 drawings before the biggest hit; ours is 0.35-0.45 s, once.
9. **Review.** `review.py`, then the last look below.

## Directing
- Keep the line between the fighters. Left stays left until a shot shows the change.
- Movement goes through the cut: leave right, come in left.
- The first frame after a cut has to be readable at once. One place to look, and it is near where the last shot ended.
- Something can count down in every shot: light, air, a crack, bullets. It is a clock without a clock.
- Watch it once without sound. Whoever loses the plot has found a missing shot.
- A new piece of information needs 1.5 s. A blow or a held breath can be shorter.

## Line, colour, light
- Three line weights: outside thick, inside thinner, face finest. Line colour is a dark version of the fill; full black only for ink panels.
- Two tones per colour and one accent. The accent belongs to the thing that matters, nothing else.
- One main light per place. It does not change sides across a cut.
- 160 px wide and grey: who is where? If you have to search, make the background lighter behind the fighter.

## Face
- Eyes first, brows about 7 frames later, head about 12. Hair last, slightly too far.
- Blink 5 closing, 5 shut, 7 opening. Change expression through a blink.
- Never both sides of the face the same way.
- Mouth closes on M, B, P and in every pause. The brow moves before the voice.

## Last look
- [ ] Every extreme pose reads as a black shape
- [ ] Five fingers, no crossed joints, planted feet stay put
- [ ] Lines do not crawl on still things
- [ ] Mouth shut when silent
- [ ] Props: same hand, same number, before and after the cut
- [ ] Every face in `4_faces.jpg` is the same person
- [ ] Every hit in `3_hits.jpg` shows wind-up, contact and result
- [ ] Sound and picture within 1 frame on hits
- [ ] -14 LUFS, peak under -1 dB
- [ ] Name the three weakest things. Fix the worst. Look again. Three rounds.

## When it looks wrong
| It looks | Usually |
|---|---|
| floaty | no wind-up, or everything lasts equally long |
| weak | no freeze, or the result of the blow is missing |
| plastic | too many tones, soft shadows, glow everywhere |
| generated | both arms do the same, all moves the same speed |
| messy | effect covers the contact point, two accents fight |
| like someone else | drawn from the last shot instead of the sheet |
