# Example: The Low Lie

5.1 s, 60 fps, 5 shots, no dialogue. Kova shows a hook to the ribs, Vane covers, the real punch comes over the top. Played on the roof from Episode 18. A practice piece for this folder, not an episode.

```bash
python3 make.py ~/low1 feint_v1.py                          # the first staging
python3 make.py ~/low3 feint.py                             # the staging that was finished
(cd ~/low3/audio && python3 <this folder>/mix.py)           # sound
python3 ../animatic.py ~/low3 storyboard.mp4                # storyboard, under a minute
(cd ~/low3 && python3 human.py && python3 hands.py)         # smooth the joints, about 15 minutes on 2 cores
python3 film.py ~/low3 finished.mp4                         # 1080x1920, about 8 minutes on 2 cores
```

## What the storyboard changed, before any long render
| Shot | What was wrong | Fix |
|---|---|---|
| 1 | Both small, seen flat from the side | Camera round to Kova's shoulder, Vane's face visible, 0.12 s shorter |
| 2 | Kova's own back hid the fake punch, so there was no trick | Camera on the side of the taped fist, the fist really shoots forward |
| 3 | Close-up without the arms: nobody could see him cover his ribs | Wider, the arms go down inside the shot |
| 4 | The fist stopped half a metre short of his face | A bug in the distance calculation, fixed in both versions |
| 4 | He was half out of the picture after the hit | Tighter angle, shorter push-back |
| 5 | Vane's back filled the picture | Seen from behind Kova: Vane down on one knee, face to us |

A camera behind a pillar also showed up at once in the storyboard.

## What it did not show
Found later, in the finished look: Vane's face stayed calm during the hit, the impact star covered his face, and pipes stood in the foreground. The storyboard is for story, staging and timing. The full-size look at the big hit is still needed.
