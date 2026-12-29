# Example: The Trap That Bursts

5.6 s, 60 fps, 5 shots, no dialogue. Number 7 from `SHOT_IDEAS.md`, played by Cole and Zara on the pier from The Wet Fuse. A practice piece for this folder, not an episode.

```bash
python3 make.py ~/trap                          # copies The Wet Fuse's engine and adds burst.py
(cd ~/trap/audio && python3 <this folder>/mix.py)
python3 film.py ~/trap trap.mp4                 # 1080x1920, about 3.5 min on 2 cores
python3 film.py ~/trap views.mp4 --views        # sketch, colour, light and final side by side
```

## What the four looks changed
| Look | What was wrong | Fix |
|---|---|---|
| Sketch | His head stuck out of the pile | He goes down with the deck |
| Sketch | She stood stiff at the right edge | Turned away from the pile, weight on one hip, further in |
| Shape | Planks cut Cole into pieces | No plank may pass between the lens and a fighter (`fly()`) |
| Shape | He punched with his back to us | Same punch with the far hand, face open |
| Motion strip | Planks appeared in the sky | They are torn out of the deck and arc over onto him |
| Motion strip | He landed twice | Cut at the top of the jump |
| `motioncheck.py` | The knock at 2.42 s shook the whole picture in one frame | Camera bump cut to a quarter |

Ideas used: 7 (long hold, then the pop), 5 (her eyes move first, the head 12 frames later, with `feel.py`), 17 (she leaves to the right and comes in from the left).
