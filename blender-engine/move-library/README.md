# move-library: 204 ready human moves for our own fighters

Kicks, falls, dodges, rolls, landings, hits. From [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app), art and animation under **CC0**: free to use and change, also in videos that earn money, no credit needed. Only the movement is used. Faces, bodies and clothes stay ours.

| File | What it is for |
|---|---|
| `movelib.py`, `moves.npz` | `move(name, t, cast.KO)` gives a normal pose of our rig at second `t`. Works for any fighter |
| `sheet.py` | Draws moves on a fighter, eight moments per row: look before you choose |
| `moves_attacks.jpg`, `moves_falls.jpg` | The best ones, already drawn |
| `example/` | "Give Him Space", 4.5 s: dodge, side kick, spinning kick and fall from the library, punch and folding from our own poses |
| `dump.mjs`, `pack.py` | How `moves.npz` was made |

```bash
python3 sheet.py ../episodes/<name>/engine out.jpg K kick-side kick-spin      # K or V, add :mirror for the other side. No names = all fight moves
python3 -c "import movelib; print(movelib.names())"
```

## Which are good
| Use | Verdict |
|---|---|
| **Kicks:** `kick-side`, `kick-roundhouse`, `kick-spin`, `kick-front` | Strong. We had none this clean |
| **Falls:** `death-b` (spins, lands on his front), `death-c`, `death-d`, `hit-knockback-rm`, getting up with `laytoidle` | Strong |
| **Escapes:** `dodge-back-rm`, `roll-rm`, `backflip`, `land-three-point` | Strong |
| **Punches:** `punch-jab`, `punch-cross`, `melee-hook` | Our own are heavier. Keep `force.py` |
| **Flinches:** `hit-head`, `hit-chest` | Too small. Keep ours |

## Rules
1. **Blend, never paste.** Start and end a clip in one of our poses (`to=`, `u=` in the example), or hide the change behind a cut.
2. **`p['limp'] = True`** switches off the automatic feet and joints: the clip has the last word. Then nothing breathes by itself, so do not stay on the last frame of a clip.
3. **Measure the contact** first: foot height and reach are printed in a minute, and they decide where the other man stands and what he does. `kick-spin` arrives at 1.26 m: head height only if he is already folded over.
4. **Mind gravity.** `hit-knockback-rm` is about twice too fast and travels 3.5 m: play it at half speed and scale the travel (`k`).
5. **Coats:** give them wind and flutter during a fall, or they stand up like a skirt.
6. Our hit rules still apply: ink, hold, push-back, silence before the biggest one.
