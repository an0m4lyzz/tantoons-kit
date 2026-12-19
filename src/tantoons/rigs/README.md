# Tantoons shared rigs

The only source for characters and multi-part hero props (rules: `.claude/skills/tantoons-bible/SKILL.md`).

| File | What |
|---|---|
| `design.ts` | canonical Mr. Boater (read from `LOOKS.boater`), locked `PROP_SIZE`, safe zone, formats |
| `StickmanBase.tsx` | the engine cut-out rig + `castFor` (visibleCast), `speaks`/`rearSafe` (mouth rule), `handAnchor` (grip point), `integrate` (deterministic springs) |
| `MrBoaterRig.tsx` | `<MrBoaterRig>` for 3D, `drawPortrait` / `drawBoaterPortrait` for polaroids and flashbacks, composited from the SAME rig textures |
| `UmbrellaProp.tsx` | `solveUmbrella` (shaft never cuts head or hat, fixed shaft length, canopy clears the hat) + `UmbrellaProp` + `shelter` (rain dry zone) |
| `PocketWatchProp.tsx` | case > crown > bow and case > hinge > lid hierarchy, script-time dial, memory lights with fade-out |
| `vendor/` | `gait.ts`, `motion.ts` from JDhruv14/line-art-animation (MIT) |
| `RigTest.tsx` | visual test card: `VIDEO=07_fourteenth npx remotion still src/index.ts RigTest out/rigtest.png --frame=10` (frames 30-59 = watch) |

Not yet wired into an existing episode: Ep 6 still uses its own `props.tsx` and polaroid drawing. New episodes import from here.
Rain masking: pass `shelter(u)` into the episode's rain so drops stop at the canopy (the bridge kit's `Rain` needs a `dry` prop added when first used).
