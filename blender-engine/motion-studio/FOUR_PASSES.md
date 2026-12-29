# Four looks at every shot

| Look | One question | Row in `passes.py` |
|---|---|---|
| 1 Sketch | Is it clear what happens and where to look? | SKETCH and SHAPE |
| 2 Colour | Does the eye land on the fighter? | COLOUR |
| 3 Light | Do I believe the space? | LIGHT |
| 4 Final | Does it hold up at 100 %? | FINAL, then `zoom.py` |

**Read the sheet from the top. The first row that looks wrong is where the problem is.** Fix it there. Never hide a staging problem under speed lines, debris or shake.

Name the **weakest** thing, fix that one, look again. Not five at once.

## Before any code: six lines per shot
```text
Shot:    one sentence, with something that is different at the end
Hero:    the one thing people remember, and how tall it is in the frame (a third at least)
Frame:   start, end, burst or hold, which way the action goes
Camera:  where it stands, one move, and the reason for it
Colour:  who owns the strongest colour in this shot
Light:   where the sun is, what stays darker
```
If two shots in a row have the same six lines, one of them is not needed.

## 1 Sketch
- Cover the captions. Can a stranger say what is happening in two seconds?
- **SHAPE row:** both poses read in black, and there is background between the two bodies. If they merge, move the camera round 20-30 degrees or open the arms.
- Make it as small as a thumbnail. Is the fighter still the first thing you see?
- The pale blue wash is effects. It may not cover a face or the point of contact.
- Something changes inside the shot, and there is a short rest before it.
- Heads inside X 8-84 %, faces clear of Y 70-75 %. `shotcheck.py` measures both.

## 2 Colour
- The strongest colour sits on a fighter or on the hit, never on the set.
- Count the main colours. More than four: two of them do the same job.
- Fighter and background differ in brightness, not only in hue. `shotcheck.py` measures it.
- Far things drift towards the sky colour. Near things are stronger.

## 3 Light
- Point at the sun. Every shadow agrees with it, also after a cut.
- Feet have a dark contact shadow or they float.
- Every body has a light side and a dark side. All one tone = still flat.
- Only things that make light may glow.

## 4 Final
- 4K crops of face, hand and edge (`zoom.py`).
- Is the sketch still visible, or did effects bury it?
- Take one effect away. If nobody would miss it, leave it out.
- Watch it at full speed, at quarter speed, and muted.
- Look at the last second twice. Does it end, or does it just stop?

## It looks wrong. Where is the problem?
| You see | Go back to |
|---|---|
| "I don't know where to look" | sketch or colour |
| "They look like toys" | sketch: camera too high, lens too wide, big things move too fast |
| "Like a sticker on a background" | light: contact shadow, sky colour on far things |
| "Everything glows and it is still dull" | light: too many sources |
| "The hit has no power" | sketch: nothing stops before or after it |
| "Pretty, but boring" | sketch: nothing changes in the shot |
| "It slides like a phone app" | motion: even spacing, no wind-up, no settle |

## Faces
- Eyes move first, the head follows about 0.2 s later.
- A blink every 3 to 5 s, never on a fixed beat, and one on a big head turn.
- Turn the head 40 degrees both ways. Still the same person?
- The mouth shuts on M, B and P and in every pause.

## Where our rules win over theirs
| They say | We do |
|---|---|
| Finish with film grain | No grain. YouTube's compression turns it to mush |
| Let part of the picture get lost in the dark | Bright fighters always. Our dark videos lost viewers |
| Smear frames, motion blur | No smears, no blur. Speed is drawn with lines |
| Draw characters 12 times a second | Full 60 fps |
| Rest 0.6-1.2 s after the big moment | The body settles, but the camera moves on. Nobody stands still for 0.6 s, and the film cuts 0.3-0.5 s after the last line |
| Hold the last screen 1.5 s | Hard cut into frame 1 |
| Voice 12 dB over the music | Our own mix rules in `PRODUCTION_SPEC.txt` |

Order when rules disagree: the episode brief, `PRODUCTION_SPEC.txt`, `kit/NEXT_VIDEO_RULES.md`, then this folder.
