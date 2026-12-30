# anime-studio

What we took from the Anime Studio skill (seeconever, MIT, see `LICENSE-anime-studio.txt`) and its 18 tool pages, rebuilt for Tantoons fight Shorts. Read on 30 Dec 2026. Everything here is written new for our engine; no clips, characters or pictures were copied.

| File | What it is for |
|---|---|
| `hits.py` | Hits that land: ink, a real freeze where only the camera shakes, then the film catches up. The film gets no longer, so voice, music and captions stay put. |
| `review.py` | One command, four sheets and a report: grey test, colours per shot, every hit frame by frame, every face in a row, sound on hits, cuts on the beat. |
| `WORKFLOW.md` | The order of work, the model sheet, the shot table, line and colour rules, the last look. |
| `TOOLS_18.md` | The 18 free tools: what we use, what waits, what we skip, and why. |
| `SHOT_IDEAS.md` | 18 fight-shot ideas for our own characters. |

```
python review.py film.mp4 ../episodes/the_wet_fuse_2 out 150      # 150 = music tempo, leave it out if there is none
```
New episodes from `kit/new_episode.py` have `hits.py` built in. List the hits in `episode.json`, an empty list changes nothing:
```json
"hits": {"4.40": "big", "8.50": "small", "22.20": "big", "34.60": "final"}
```

## Hit timing at 60 fps
| | ink | freeze | catch-up | use it for |
|---|---|---|---|---|
| small | 2 | 3 | 10 | quick exchange, or somebody speaks right after |
| big | 3 | 10 | 26 | two or three times a film |
| final | 3 | 17 | 40 | once |

- The skill gives an honest hit 34 drawings at 24 fps: 8 wind-up, 1 smear, 2 impact, 6 freeze, 17 settle. At 60 fps that is about 20, 2, 5, 15, 42.
- Our old hits had 2 frames of ink and no freeze. At 60 fps that is 0.03 s, and nobody sees the blow.
- Ink stays at 2-3 frames (permanent rule). The freeze after it is in full colour.
- The catch-up always ends before the next cut. If there is no room, `hits.py` says so and leaves that hit alone.
- `hits.py` warns when a fighter speaks inside the window, because the lips would lag.
- Sounds that belong to flying pieces start up to a third of a second later than before. Listen once after switching it on.

## Tested on The Wet Fuse
| Test | Result |
|---|---|
| New timing on two hits | works, the blow is finally readable. Built into the ready copy of The Wet Fuse (five hits) |
| Drawn one-frame smear behind a kick | looked like a stuck-on block. Thrown away. Speed stays lines and pose |
| Movement on twos | not used: it breaks our 60 fps rule |
| `review.py` | found that 0:06.65 had little bass punch of its own (fixed); first seven shots share one overall colour; all faces match |
