# How each flaw gets fixed

| Flaw we keep making | Fix in the next video | Who checks |
|---|---|---|
| Viewers leave at 0:05-0:08 | Put the first big hit or reversal at 0:05, with a new angle on the same frame. The threat line plays over action, never over a stand | `retention.py` (movement at 0:04.5-0:08) and by eye |
| Too long (56-78 s) | Lock the script at 38-48 s before animating. About 65-95 spoken words, so the action has room. Cut any line that explains what the picture already shows | `retention.py` |
| Too much explaining | One trick, one sentence, said while it happens. If a friend cannot repeat it after one viewing, simplify it | By eye, at script stage |
| Too dark | Light the fighters first: strong key light plus coloured rim, background one step darker than the skin. Check a still at phone size before animating | `retention.py` (first 8 s and whole film) |
| Washed-out one-colour screens | Flashes last 2-3 frames. Haze stays behind the fighters | `retention.py` |
| Stiff poses | Every pose starts from a bent knee, one hip loaded, shoulders turned 20-30 degrees. Look at each pose as a black shape: if it does not read, redo it | Pose sheet, by eye |
| Standing, hanging or talking still | A new action every 0.6 s: shift, breath, grip, cloth, head turn. The other fighter reacts during lines | `retention.py`, `qa.py` |
| Tiny fighters in wide shots | One wide shot to show the trap, 1.5 s at most, then back to a third of the screen or more | By eye on the sheet |
| Long beam or run shots | Split into three angles under 1.5 s each: front, side, over the shoulder | `cuts` in `episode.json` |
| Small captions | 120 px with a pill, one row, phrase by phrase | `caps.py` refuses under 112 |
| Slow ending | Last hit, one short line, cut within 0.5 s, last frame leads into the first | `retention.py` |
| Long titles | 4-6 words about what is seen | `retention.py` |
| Blurry on YouTube | Real 4K at 60 fps, high bitrate, uploaded untouched | `qa.py` |

Order of work: script and length, then the first 10 seconds, then light and pose stills, then the rest. No full render before the stills pass.
