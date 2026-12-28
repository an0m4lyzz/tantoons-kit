execute without any mistakes.

<pasted_content id="cb92">
document:
================================================================================
TANTOONS PRODUCTION BRIEF (PATCHED v2) — EPISODE: "THE RAIL GRIND" (KAEL VS. VEXIA)
TARGET ENGINE: HYBRID 3D PIPELINE (BLENDER HERO 0:00.00–0:05.00 + FAST 3D CEL 0:05.10–0:40.00)
RUNTIME: 40.00 SECONDS EXACT (2,400 FRAMES @ 60FPS | 1080x1920 VERTICAL 9:16)
================================================================================

1. PROJECT GOAL, HYPE DNA & ENGINE PIPELINE
- Core Concept: High-octane, 100% original anime-action boss duel capturing the exact movement rhythm, tension, and hype of an iconic midair laser-surf reversal: crisscrossing straight laser lances -> airborne trap with zero footing -> diagonal colossal mega-beam -> calm 15% slo-mo kinetic core ignition -> low-crouch magnetic rail grind down the enemy's own beam -> upright-camera inverted flip over her hands -> 0.40s dead-silence hang -> snap-tight 3.10s 3-angle rapid-fire anime replay KO -> tight landing + seamless sentence-bridge loop.
- Target Audience: US Male 13–34 Shorts audience. Engineered for 75–85%+ Stayed to Watch, 95–105%+ APV, and 1.15x+ replays to break past the 1K–1.4K ceiling. Must read 100% clearly on MUTE while delivering theatrical audio impact with sound ON.
- Monetization Safety: 100% family-friendly & monetization-safe. ZERO blood, gore, wounds, dismemberment, or chest holes. Sell brutal impact exclusively via progressive battle damage (scorch scuffs, singed hems, loosened hair, rigid-swapped shattered gauntlets), Ink/White/Cyan-Gold hit-stops, shockwaves, dust plumes, and heavy knockback.
- Hybrid 2-Engine Pipeline (STRICT COLOR-MATCH):
  * 0:00.00–0:05.00 (Frames 0–300): BLENDER HERO OPENING (Eevee/Grease Pencil cel pipeline for cinema-grade Frame 1 scroll-stopper).
  * 0:04.70–0:05.10 (Frames 282–306): FULL-SCREEN TEXTURED DEBRIS WIPE (4 full opaque frames at peak: 0:04.80–0:04.87, Frames 288–292) — a jagged glowing obsidian monolith slab + crimson sparks + dark ash sheet sweeping left-to-right across 100% of frame to mask the engine handoff. STRICT BAN on flat solid-color screen flashes.
  * 0:05.10–0:40.00 (Frames 306–2400): FAST 3D CEL-SHADED ENGINE (Three.js / WebGL / Remotion / Panda3D / OpenGL custom cel-shader) locked to the EXACT same Hex Palette, lighting azimuth, and #0D0D12 outline weight as Blender so Frame 307 matches Frame 281 seamlessly.

--------------------------------------------------------------------------------
2. HOUSE CEL-SHADER, BIOME & EXACT HEX COLOR PALETTE
--------------------------------------------------------------------------------
SHADER LAW (NON-NEGOTIABLE):
- Bold matte-black ink outlines (#0D0D12), constant screen-space thickness (3.5px outer silhouette, 1.8px inner crease lines).
- STRICT flat 2-tone cel shading ONLY: 1 clean base color + 1 crisp hard-edged shadow tone (step-function terminator). ZERO muddy gradients, ZERO soft airbrushing, ZERO washed-out milky bloom haze hiding impacts.
- Proportions: Heroic 6.5-to-7-head anime-action athletic builds (stylish, dangerous, sharp angular eyes, clean bright cel faces — NEVER chibi, goofy, or bulbous).

BIOME: "FRACTURED OBSIDIAN SKY-RING"
- Circular floating arena of cracked matte-obsidian stone tiles and jagged outer monolith pillars suspended high above a deep indigo-violet nebula.
- Lighting Lock: Cool overhead nebula rim light (upper-left 11 o'clock) + reactive dynamic key lights from Kael's Silver-Cyan Core and Vexia's Crimson/Acid-Lime plasma beams.
- Continuous Ambient Motion: Slow-drifting violet nebula cloud layers, zero-G floating rock chips around the ring perimeter, and rising amber/crimson embers.

EXACT HEX COLOR PALETTE (LOCK ACROSS BOTH ENGINES):
[INK & IMPACT SYSTEM]
- Ink Outline Black:         #0D0D12
- Impact Pure White:         #FFFFFF
- Impact Accent Gold:        #FACC15 (also exact Caption Highlight Gold)

[KAEL — THE CALM ASCENDANT]
- Hair Base / Shadow:        #161822 / #0B0C12
- Hair Frost-Silver Tips:    #DCE8F5 / #94A8C4
- Eyes (Calm Silver Glow):   #E2F1FF (iris ring #7DD3FC)
- Skin Base / Shadow:        #F2CBB0 / #C99878
- Torn Charcoal Tank:        #2B2F3A / #181B22
- Burnt-Amber Combat Sash:   #D97706 / #92400E
- Slate Tactical Pants:      #334155 / #1E293B
- Striker Boots:             #14161D / #090A0F
- Forearm Emitter Cuffs:     #CBD5E1 (metal) + #38BDF8 (active cyan ring)
- Polarized Kinetic Core:    #FFFFFF (center) -> #38BDF8 (mid) -> #0284C7 (rim)

[VEXIA — THE OVERDRIVE PRODIGY]
- Hair Base / Shadow:        #A3E635 (electric acid-lime) / #4D7C0F
- Shaved Temples:            #1F242D
- Eyes (Feral Lime Glow):    #BEF264 (pupil #0D0D12)
- Skin Base / Shadow:        #EAB89B / #BE8667
- Cropped Obsidian Vest:     #1E1B24 / #0F0D14
- Crimson Shoulder Fins:     #DC2626 / #7F1D1D
- Sternum Reactor Clasp:     #FF1E42 (core) + #FACC15 (outer bezel)
- Tactical Leggings / Pipe:  #27272A / #A3E635 (neon-lime side stripe)
- Emitter Gauntlets:         #B91C1C (plates) + #FF2A4B (palm emitter vents)
- Bare Forearm Wraps (Post-Swap): #3F3F46 (dark cloth wrap) + #18181B (scorch scuffs)
- Laser Lances & Mega-Beam:  #FFFFFF (inner hot core) -> #FF1E42 (crimson body) -> #A3E635 (crackling acid-lime containment crust)

[BIOME — FRACTURED OBSIDIAN SKY-RING]
- Sky Nebula Deep / Mid:     #0E0A1F / #2E1065
- Nebula Cloud Ribbon:       #5B21B6 / #7C3AED
- Obsidian Floor Tile Base:  #262633 / #161620
- Glowing Crack Magma/Glow:  #991B1B (heated fissures from Vexia's blast)

--------------------------------------------------------------------------------
3. CHARACTER RIGGING, ANTI-BUG LOCKS & PROGRESSIVE BATTLE DAMAGE STATE MACHINE
--------------------------------------------------------------------------------
RIGGING & ANTI-GLITCH LAWS (MANDATORY):
1. Compact athletic necks (STRICT BAN on stretched cylinder necks). Chunky, readable hair locks rooted FLUSH to scalp mesh (ZERO floating detached black strips).
2. Visible Physical VFX Emitter Anchors:
   - Kael: Twin silver-cyan forearm cuffs — all Polarized Kinetic Core energy, magnetic repulsion arcs, and cannon fire emit visibly FROM these cuffs/palms.
   - Vexia: Twin angular crimson-plated fingerless emitter gauntlets + glowing sternum reactor clasp — all laser lances and the mega-beam emit visibly FROM her palm vents with pulsing feed lines from her sternum reactor.
3. ACTING & POSE LOCK: STRICT BAN on symmetrical idle stands, "invisible lawn-chair" hovers, mannequin stiff limbs, "patty-cake" upright punching, claw-hands, or T-pose knockbacks. Shift hip weight asymmetrically, angle shoulders 20–30° off-camera, twist through real athletic momentum, and blend expressions smoothly (never put a friendly smile on a lethal attack).
4. BEAM-SURF POSE LOCK (SCENE 5–6 — NO BEAR-CRAWL / NO SHIN CLIPPING):
   - Pose Kael in a TIGHT LOW SURFER CROUCH: torso angled 35° forward, hips dropped low, knees bent high with BOOTS TUCKED 18 INCHES CLEAR ABOVE THE BEAM CRUST.
   - Lock BOTH PALMS firmly onto the TOP surface of his 2-foot-wide Polarized Kinetic Core. The glowing cyan orb (hovering on a visible 3-inch magnetic repulsion air-gap) is the ONLY object touching the beam's upper crust.
5. INVERTED FLIP QUATERNION & CAMERA LOCK (SCENE 7 — NO DOUBLE-INVERSION / NO GIMBAL FLIP):
   - Keep the camera STRICTLY UPRIGHT (0° horizon, max 8° Dutch tilt) throughout Scene 7 so Kael's upside-down body reads instantaneously against Vexia's upright face.
   - Interpolate Kael's 180° flip strictly with QUATERNION SLERP (STRICT BAN on Euler XYZ rotation interpolation). Drive his inverted hair locks and burnt-amber sash using deterministic baked downward gravity bone offsets (ZERO unstable live cloth sim).
6. RIGID GAUNTLET MESH-SWAP LOCK (SCENE 8 — NO SKINNED VERTEX SPAGHETTI):
   - Do NOT attempt dynamic vertex-shattering on skinned gauntlets.
   - Inside Hit-Stop #1 on EXACT FRAME 2041 (0:34.02), execute a clean rigid mesh-swap: toggle intact skinned crimson gauntlet sub-meshes `visible=False`, toggle pre-modeled scuffed dark bare-wrap forearm sub-meshes `visible=True`, and spawn 20 detached rigid pre-fractured crimson armor chunks launching radially outward with angular velocity.

PROGRESSIVE BATTLE DAMAGE & 1:1 SPATIAL CONTINUITY LOG (MUST PERSIST ACROSS CUTS):
- State 0 (0:00.00–0:01.65): Both clean. Monolith #1 is sheared diagonally on Frame 1 (0:00.02) and stays sheared in ALL subsequent wide shots.
- State 1 (0:01.66–0:08.49): Kael's right tank collar is singed/frayed from the near-miss laser lance; thin white smoke wisps off his shoulder.
- State 2 (0:08.50–0:34.01): Spiderweb floor cracks beneath Vexia's stance glow dull crimson (persist when she skids back at 0:24.80 and in wide shot at 0:35.63).
- State 3 (0:34.02–0:40.00): Vexia's intact gauntlets are swapped OFF on Frame 2041 -> scuffed bare forearm wraps stay visible across Angle 2 and Angle 3; heavy dark matte soot scuffs on her vest/cheeks, loosened lime hair strands, ZERO blood. Twin glowing molten boot trenches stay carved across the obsidian floor in Angle 2, Angle 3, and Scene 9's landing.

--------------------------------------------------------------------------------
4. AUDIO ARCHITECTURE, VOICE CASTING & ZERO-DEFECT MIXING LAW
--------------------------------------------------------------------------------
VOICE CASTING (CONSISTENT CHANNEL IDENTITY):
- TANTOONS NARRATOR: Lock to the exact consistent Tantoons channel Narrator voice profile/seed (crisp, punchy, cinematic US male action storyteller). Enters at 0:00.15 so returning viewers recognize the channel in under 1 second.
- KAEL: Low, calm, razor-dry US young adult baritone (zero yelling; quiet deadpan intensity).
- VEXIA: High-energy, sharp, feral, smug-to-panicked US young adult female alto.

MANDATORY TTS & MIXING RULES (ZERO-DEFECT GATE):
1. RAW TTS PADDING: Generate every voice clip with EXACTLY 150ms of pure digital silence padded at BOTH front and back. STRICT BAN on aggressive front `silenceremove` filters (zero clipped starting consonants/words). All timestamps in Section 7 are pre-spaced so even full padded raw stems have 100ms–500ms of clean separation and ZERO overlap.
2. ZERO EM-DASH STALLS IN RAW TTS: Feed the exact punctuation-clean `RAW TTS INPUT` strings (periods/commas only, ZERO em-dashes) to TTS so engines never inject unpredictable 450ms pauses. Render the stylized `DISPLAY CAPTION` strings synced to actual word timestamps via Whisper forced alignment.
3. PACING COMPLIANCE: All 13 lines are locked strictly within 2.61–3.00 words/second with 200ms–850ms breathing buffers before every hard scene cut. Do NOT time-stretch TTS past 1.05x.
4. SIDECHAIN DUCKING: Apply -3.5dB smooth sidechain ducking (attack 25ms, release 180ms) on ALL music and heavy sub-bass SFX whenever any voice stem is active. Frame 1 stone shear peak clears by 0:00.12 BEFORE Line 1 speech begins at 0:00.15.
5. EXACT 0.40s DEAD-SILENCE DROP: From 0:33.60 to 0:34.00 (Frames 2016–2040), hard-mute 100% of master audio (voice, music, wind, plasma hum, ambience) to pure digital silence (< -60.0 dBFS RMS) right before the inverted point-blank blast.
6. 100% ORIGINAL AUDIO: Synthesize all SFX procedurally (razor laser lances, FM plasma crackle, metallic magnetic-rail grind screech, sub-bass risers, armor/obsidian shatter, deep anime bass-cannon thump) and score with 100% original royalty-free hybrid orchestral + synth-pulse anime combat music (150 BPM; drops to sub-drone at 0:12.00 slo-mo, explodes into choir + electric guitar riff at 0:18.30 beam grind, hard-cuts to void at 0:33.60, detonates into massive brass/taiko climax at 0:34.00).

--------------------------------------------------------------------------------
5. SHORTS SAFE ZONE, BEAM CONTRAST & ZERO-BLEED CAPTION SPECIFICATION
--------------------------------------------------------------------------------
- VISUAL SAFE ZONE: Keep ALL faces, eyes, macro emitter props, impacts, and captions strictly inside X: 8%–84%, Y: 14%–78%.
- BEAM FRAMING CONTRAST LOCK (SCENES 3–6): Route the mega-beam DIAGONALLY from lower-left (X: 15%, Y: 88%) to upper-right (X: 85%, Y: 18%) and cap beam diameter at 35%–42% of frame width. This preserves dark obsidian/nebula backdrop behind the Y: 70%–74% caption band and keeps Kael heroically legible on small phone screens.
- CAPTION RULES:
  * Font: Bold geometric sans-serif (Montserrat ExtraBold / Poppins Black), Sentence case, pure white (#FFFFFF) base text, crisp 5px #0D0D12 outline, rendered over a subtle 65%-opacity matte-ink rounded backing pill (`rgba(13,13,18,0.65)`, 14px horizontal padding, 6px vertical padding) so white text NEVER washes out over sparks or beam edges.
  * Highlight Rule: EXACTLY ONE keyword per line colored Accent Gold (#FACC15) with subtle 1.08x pop-scale on word onset.
  * Position & Length: Anchored strictly at Y: 70%–74%, centered within X: 10%–82%. EVERY caption is pre-capped at <= 40 characters (strictly 1–2 short lines; ZERO 3-line overflow).
  * Zero-Bleed Frame Lock: Appears on the EXACT frame the first word sounds; disappears on the EXACT frame the final syllable ends. ZERO cross-cut bleed, ZERO lingering tail.

--------------------------------------------------------------------------------
6. SECOND-BY-SECOND MASTER PRODUCTION SCRIPT (0:00.00 – 0:40.00)
--------------------------------------------------------------------------------

=== SCENE 1: THE STRAIGHT LASER CAGE (BLENDER HERO OPENING) ===
TIME: 0:00.00 – 0:04.70 | FRAMES: 0 – 282 | SPEED: 100% (micro-dip to 65% at 0:01.60–0:02.10)
ENGINE: Blender Hero Opening (high-detail cel-shaded Eevee + Grease Pencil outlines)

[CAMERA & FRAMING — 1:1 STRAIGHT-LINE HOOK]
- 0:00.00–0:00.12 (Frames 0–7 — ZERO FADE-IN, ZERO BLACK FRAMES): Opens ALREADY MID-SHATTER. Low-angle handheld tracking shot inside the Fractured Obsidian Sky-Ring. Two razor-straight crisscrossing crimson-and-acid-lime LASER LANCES (strictly ruler-straight beams — matching Line 1's "straight line" 1:1!) slice diagonally across foreground, shearing Monolith #1 cleanly in half on Frame 1 (0:00.02) as glowing obsidian chunks erupt past the lens.
- 0:01.40–0:02.30: Whip-pan right to tight angled close-up on Kael (shoulders angled 25° off-camera). At 65% speed, he micro-tilts his chin 4 inches right as a ruler-straight crimson lance grazes past, singeing his right tank collar into smoking fray (Damage State 1). Calm silver eyes never blink.
- 0:02.30–0:04.70: Camera drops low behind Kael's boots as he weaves between two crisscrossing straight laser lances, plants one foot on a tilting falling monolith slab, and vaults explosively 40 feet upward into the open violet nebula sky. Snap-cut at 0:03.30 to Vexia below snapping both crimson gauntlets across her torso, firing four converging straight laser lances upward to box off Kael's jump arc.

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Razor obsidian splinters, incandescent crimson-lime spark needles, slanted manga speed-lines along frame edges (ZERO floating O-rings/donuts).
- Reactive Props/Env: Sheared top half of Monolith #1 tumbling off the ring into the nebula; Kael's burnt-amber sash and frost-tipped hair whipping violently; white smoke curling off singed collar.
- Camera & Body: Kinetic push-in + 12° Dutch tilt + crisp vertical impact shake on Frame 1 monolith shear (0:00.02) and vault kick-off (0:03.00).

[DIALOGUE & CAPTIONS]
- 0:00.15 – 0:01.95 (Frames 9–117 | 1.80s | 5 words = 2.78 wps | Raw Pad: 0:00.00–0:02.10)
  * SPEAKER: NARRATOR
  * RAW TTS INPUT: "Never fire a straight line."
  * DISPLAY CAPTION (In: F9, Out: F117): Never fire a [GOLD:straight] line.
- 0:02.35 – 0:04.35 (Frames 141–261 | 2.00s | 6 words = 3.00 wps | Raw Pad: 0:02.20–0:04.50)
  * SPEAKER: VEXIA (Expression: LAUGH -> SMIRK, fierce predatory teeth)
  * RAW TTS INPUT: "Run all you want, you're trapped!"
  * DISPLAY CAPTION (In: F141, Out: F261): Run all you want—you're [GOLD:trapped!]
  *(Clean 350ms speech buffer before 0:04.70 wipe)*

[SFX & MUSIC]
- 0:00.00–0:00.12: Immediate Frame-1 stone shear crack + laser-lance snap transient peaking at 0:00.02 and rolling off cleanly by 0:00.12 so Narrator enters crystal clear at 0:00.15; high-energy synth-orchestra beat drops seamlessly underneath (-3.5dB ducked).
- 0:01.65: Sharp fabric-singe hiss + razor Doppler laser zip past Kael's ear.
- 0:03.00: Heavy stone kick-launch boom + four sharp crisscrossing laser snaps.

--------------------------------------------------------------------------------

=== TRANSITION WIPE: TEXTURED ENGINE HANDOFF ===
TIME: 0:04.70 – 0:05.10 | FRAMES: 282 – 306 | SPEED: 100%
- 0:04.70–0:04.80 (F282–288): Jagged glowing sheared obsidian monolith chunk blasts diagonally left-to-right across camera, trailed by dense dark volcanic ash and sharp crimson-lime sparks.
- 0:04.80–0:04.87 (F288–292 — 4 FULL OPAQUE FRAMES): Textured rock surface + cel-inked fracture lines + ember streaks cover 100% of 1080x1920 frame. ENGINE SWITCH EXECUTES HERE (Blender -> Fast 3D Cel Engine).
- 0:04.87–0:05.10 (F292–306): Rock slab clears right edge into Fast 3D Cel Engine matched 1:1 on hex values, nebula gradient, and #0D0D12 outline weight.
- SFX: Close-mic boulder whoosh + gritty sub-bass thud. ZERO dialogue, ZERO captions.

--------------------------------------------------------------------------------

=== SCENE 2: THE MIDAIR TRAP (CLIFF-KILLER ESCALATION) ===
TIME: 0:05.10 – 0:08.50 | FRAMES: 306 – 510 | SPEED: 100%
ENGINE: Fast 3D Cel-Shaded Engine

[CAMERA & FRAMING]
- 0:05.10–0:06.50: Dramatic high-angle crane shot orbiting behind Kael's shoulder—looking steeply down 40 feet to the fractured sky-ring far below. Clearly establishes MUTE-READABLE STAKES: Kael hangs suspended midair at jump apex with ZERO floor, ZERO pillars, and ZERO footing to dodge.
- 0:06.50–0:08.50: Hard whip-tilt straight down to fierce low-angle hero shot of Vexia. She plants both boots wide into the obsidian floor—spiderweb cracks burst outward glowing dull crimson beneath her soles (Damage State 2). She snaps her chin up with a ruthless SMIRK, pulls both glowing crimson gauntlets back to her sternum reactor, and floods her arms with crackling acid-lime and crimson plasma rings.

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Updraft nebula embers, stinging lime static arcs snapping off Vexia's gauntlets, flying obsidian pebbles levitating off cracked tiles from energy pressure.
- Reactive Props/Env: Kael's sash snapping in high-altitude wind; Vexia's towering acid-lime ponytail whipping upward as her aura erupts; distant sheared Monolith #1 visibly broken on the ring edge (1:1 continuity).
- Camera & Body: 45° aerial orbit around airborne Kael -> fast vertical whip-pan down -> rapid dolly-zoom push-in on Vexia's charging gauntlets with building tremor (0:07.65–0:08.50).

[DIALOGUE & CAPTIONS]
- 0:05.50 – 0:07.65 (Frames 330–459 | 2.15s | 6 words = 2.79 wps | Raw Pad: 0:05.35–0:07.80)
  * SPEAKER: VEXIA (Expression: SMIRK -> ANGRY primal grin)
  * RAW TTS INPUT: "Zero footing! Try dodging in midair!"
  * DISPLAY CAPTION (In: F330, Out: F459): Zero footing! Try dodging in [GOLD:midair!]
  *(Clean 850ms buffer before 0:08.50 blast cut — filled with primal charge turbine whine + ground-shatter crunch)*

[SFX & MUSIC]
- 0:05.10: High-altitude wind rush + tense rising metallic chord.
- 0:06.60: Heavy boot-stomp seismic stone crack.
- 0:07.65–0:08.50: Escalating plasma turbine shriek + crackling electric-arc build peaking sharply at Frame 510.

--------------------------------------------------------------------------------

=== SCENE 3: THE DIAGONAL COLOSSAL MEGA-BEAM ===
TIME: 0:08.50 – 0:12.00 | FRAMES: 510 – 720 | SPEED: 100%

[CAMERA & FRAMING — DIAGONAL CONTRAST LOCK]
- 0:08.50–0:10.20: Explosive low worm's-eye angle right over Vexia's shoulder. She thrusts both crimson gauntlets skyward—detonating a colossal straight MEGA-BEAM (blinding white inner core, roaring crimson plasma body, jagged crackling acid-lime containment crust) routed DIAGONALLY from lower-left (X: 15%, Y: 88%) to upper-right (X: 85%, Y: 18%), capped cleanly at 35%–42% of frame width so dark obsidian/nebula backdrop stays crisp behind the Y: 70%–74% caption band! Broken obsidian tiles blast upward in a roaring funnel.
- 0:10.20–0:12.00: Snap-cut to dramatic high-angle view behind Kael's shoulders looking straight down the diagonal barrel of the oncoming crimson-lime beam wall—rushing upward straight at him with zero space left to sidestep.

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Blinding lime lightning whips, sheared obsidian chips rocketing upward past camera, high-velocity radial plasma sparks.
- Reactive Props/Env: Obsidian floor tiles buckling and glowing crimson beneath Vexia; violent shockwave gusts flattening Kael's hair and sash upward.
- Camera & Body: Heavy violent rumble-shake on ignition (0:08.50), rapid upward diagonal crane chase tracking the beam crest, then fast dolly-out away from Kael as the beam closes in.

[DIALOGUE & CAPTIONS]
- 0:09.10 – 0:11.65 (Frames 546–699 | 2.55s | 7 words = 2.75 wps | Raw Pad: 0:08.95–0:11.80)
  *(Offset 0.60s past 0:08.50 ignition sub-bass peak for crystal-clear voice!)*
  * SPEAKER: NARRATOR
  * RAW TTS INPUT: "No ground. No cover. Pure lethal mass."
  * DISPLAY CAPTION (In: F546, Out: F699): No ground. No cover. Pure [GOLD:lethal] mass.
  *(Clean 350ms speech buffer before 0:12.00 slo-mo cut)*

[SFX & MUSIC]
- 0:08.50: Monumental bass-cannon ignition boom + continuous roaring jet-plasma column (sidechain ducked -3.5dB under Narrator at 0:09.10).
- 0:11.70: Quick high-pass filter vacuum suck signaling incoming slow-motion drop.

--------------------------------------------------------------------------------

=== SCENE 4: 15% SUPER SLO-MO IGNITION & MAGNETIC RAIL IQ TWIST ===
TIME: 0:12.00 – 0:18.00 | FRAMES: 720 – 1080 | SPEED: RAMP 100% -> 15% SUPER SLO-MO

[CAMERA & FRAMING — MUTE-READABLE MAGNETIC AIR-GAP MACRO]
- 0:12.00–0:14.80: Hard snap into 15% SUPER SLO-MO. Tight dramatic close-up on Kael's face bathed in crimson-lime glare from below. ZERO panic. Calm silver eyes snap focused; translucent silver-cyan heat haze ignites silently off his shoulders and frost-tipped hair.
- 0:14.80–0:16.00: Smooth slow-mo orbit down to Kael's torso and forearms (angled 30° off-camera). He twists athletically, pulls both wrists to his right hip, and activates his silver-cyan forearm emitter cuffs—condensing a dense, 2-foot-wide spinning sphere of pure white-cyan light (the Polarized Kinetic Core) between his palms.
- 0:16.00–0:18.00 (CRITICAL MUTE-READABLE IQ TWIST MACRO — NOT A GENERIC SHIELD!): Tight macro shot splitting the frame diagonally: bottom half is the oncoming jagged acid-lime crust of Vexia's beam; top half is Kael's spinning cyan Polarized Core inches away. Show TWO unmistakable physical cues:
  1) A crisp, luminous **3-INCH MAGNETIC REPULSION AIR-GAP** hovering cleanly between Kael's cyan orb and the beam's lime crust (visibly pushing back like repelling neodymium magnets—zero burning through).
  2) Concentric cyan polarity rings snapping into lockstep frequency with the beam's crust as stray lime plasma sparks skid sideways cleanly at 45°!

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Floating slow-motion lime plasma droplets, crisp rising silver-cyan heat-haze motes, razor micro-sparks skidding cleanly off the 3-inch magnetic air-gap.
- Reactive Props/Env: Kael's frayed collar smoke drifting glacially upward; burnt-amber sash undulating in crisp slow-motion arcs; crimson beam core churning just feet below.
- Camera & Body: Ultra-smooth slow-mo 120° arc around Kael's poised airborne crouch into tight macro push-in on the glowing 3-inch magnetic air-gap.

[DIALOGUE & CAPTIONS]
- 0:12.40 – 0:14.80 (Frames 744–888 | 2.40s | 7 words = 2.92 wps | Raw Pad: 0:12.25–0:14.95)
  * SPEAKER: NARRATOR
  * RAW TTS INPUT: "Wait. He is not blocking the beam."
  * DISPLAY CAPTION (In: F744, Out: F888): Wait. He is not [GOLD:blocking] the beam.
- 0:15.30 – 0:17.50 (Frames 918–1050 | 2.20s | 6 words = 2.73 wps | Raw Pad: 0:15.15–0:17.65)
  * SPEAKER: NARRATOR
  * RAW TTS INPUT: "He matches polarity. Plasma turns solid."
  * DISPLAY CAPTION (In: F918, Out: F1050):
    He matches [GOLD:polarity].
    Plasma turns solid.
  *(Exact 2-line split, 20 + 19 chars — ZERO 3-line overflow! Clean 500ms buffer before 0:18.00 speed-snap cut)*

[SFX & MUSIC]
- 0:12.00: Music drops into deep sub-bass heartbeat pulse + crystalline silver chime shimmer + slowed underwater bass rumble of the beam.
- 0:15.00: High-tech magnetic resonance hum rising sharply as polarity locks.
- 0:17.10: Crisp metallic magnetic-repulsion "zing-skid" clicks + rising snare-roll tension peaking at Frame 1080.

--------------------------------------------------------------------------------

=== SCENE 5: THE ICONIC BEAM GRIND (LOW SURFER CROUCH — PEAK VIRAL CLIP) ===
TIME: 0:18.00 – 0:24.00 | FRAMES: 1080 – 1440 | SPEED: SNAP 15% -> 125% KINETIC SNAP

[CAMERA & FRAMING — LOW SURFER CROUCH & CYAN SKI-GROOVES]
- 0:18.00–0:18.65 (THE CONTACT SLAM): Speed explodes from 15% to 125% kinetic snap! Kael snaps forward onto the top lip of the diagonal mega-beam and slams his 2-foot Polarized Core onto the upper acid-lime crust at Frame 1098 (0:18.30). A crisp 2-frame Ink/White/Cyan micro-flash erupts as **TWIN INCANDESCENT CYAN SKI-GROOVES** carve immediately down the beam's upper surface behind him with a blinding rooster-tail of cyan-and-crimson rail sparks!
- 0:18.65–0:21.40 (THE SURF — HERO COVER SHOT AT F1200 / 0:20.00): Iconic low-angle dynamic anime tracking shot locked 4 feet off Kael's right flank. Enforce exact RIG POSE LOCK: Kael rides in a **TIGHT LOW SURFER CROUCH** (torso angled 35° forward, hips dropped, knees bent high with boots held 18 INCHES CLEAR ABOVE the beam crust, both palms locked firmly onto the top of his glowing cyan orb hovering on the 3-inch magnetic air-gap). Silver-cyan wake ribbons burn out of the twin carved ski-grooves as he surfs straight down the diagonal length of Vexia's beam while his frayed tank and amber sash whip straight back!
- 0:21.40–0:24.00 (REACTION CUT): Hard snap-cut down to tight front close-up on Vexia's face bathed in wild lime/cyan reflection. Her cocky SMIRK collapses instantly into wide-eyed SHOCKED disbelief as she sees Kael's cyan comet carving straight down her own attack toward her!

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Blistering directional torrent of cyan & crimson grinding sparks whipping past lens, crisp horizontal anime speed-lines framing top/bottom edges.
- Reactive Props/Env: Twin glowing cyan ski-grooves burning visibly down the mega-beam's upper crust; beam rippling under Kael's magnetic wake; Vexia's hair and crimson shoulder fins shuddering violently under recoil.
- Camera & Body: High-octane low-track sweeping across the diagonal beam ridge with 16° Dutch tilt, then hard snap-zoom onto Vexia's stunned eyes.

[DIALOGUE & CAPTIONS]
- 0:18.75 – 0:20.95 (Frames 1125–1257 | 2.20s | 6 words = 2.73 wps | Raw Pad: 0:18.60–0:21.10)
  *(Offset 0.45s past 0:18.30 contact slam transient!)*
  * SPEAKER: NARRATOR
  * RAW TTS INPUT: "Her own beam becomes his rail."
  * DISPLAY CAPTION (In: F1125, Out: F1257): Her own beam becomes his [GOLD:rail.]
- 0:21.55 – 0:23.65 (Frames 1293–1419 | 2.10s | 6 words = 2.86 wps | Raw Pad: 0:21.40–0:23.80)
  * SPEAKER: VEXIA (Expression: SHOCKED, brows spiked, jaw tight)
  * RAW TTS INPUT: "No way, he's riding my blast?!"
  * DISPLAY CAPTION (In: F1293, Out: F1419): No way—he's [GOLD:riding] my blast?!
  *(Clean 350ms speech buffer before 0:24.00 cut)*

[SFX & MUSIC]
- 0:18.30: MASSIVE musical climax drop (driving orchestral choir + hyper-fast electric guitar + pounding taiko drums) + visceral metallic rail-grind screech + plasma jet whoosh!
- 0:21.40: Continuous grinding rail roar in background (ducked -3.5dB under Vexia's voice).

--------------------------------------------------------------------------------

=== SCENE 6: 360° OVERDRIVE ACCELERATION & GUARD BREAK ===
TIME: 0:24.00 – 0:29.00 | FRAMES: 1440 – 1740 | SPEED: 120% -> 100%

[CAMERA & FRAMING]
- 0:24.00–0:26.70: Snap to Vexia stomping harder—her sternum reactor overloads bright white-red, pumping double output into her trembling gauntlets as she tries to blow him off the beam. Her boots physically skid backward 2 feet across the cracked obsidian floor (kicking up glowing crimson sparks & dust) from sheer recoil. Jagged acid-lime plasma spikes surge up the beam crust.
- 0:26.70–0:29.00: Blistering 180°-to-360° orbital whip-pan locking onto Kael in his low surfer crouch. He drops his shoulder, carves a sharp snowboard S-curve right around a surging lime spike without losing a millisecond of speed, and accelerates from 40 feet out to 10 feet out in a blazing cyan streak—forearm cuffs glowing white-hot as his Polarized Core swells 30% brighter. Tight flash-cut to Kael's calm silver eyes locked straight through the smoke onto Vexia's sternum reactor.

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Screaming sheets of crimson/cyan sparks, flying stone chips from Vexia's skidding boots, streaking wind-shear ribbons.
- Reactive Props/Env: Vexia's crimson shoulder fins venting dark overheat smoke; mega-beam pulsing thicker and erratic; nebula whipping violently during the orbital sweep.
- Camera & Body: High-G orbital tracking sweep around Kael's low carve -> rapid crash-zoom down the beam straight toward Vexia's panicked silhouette.

[DIALOGUE & CAPTIONS]
- 0:24.40 – 0:26.20 (Frames 1464–1572 | 1.80s | 5 words = 2.78 wps | Raw Pad: 0:24.25–0:26.35)
  * SPEAKER: VEXIA (Expression: ANGRY / desperate grit)
  * RAW TTS INPUT: "Push back! Burn him down!"
  * DISPLAY CAPTION (In: F1464, Out: F1572): Push back! Burn him [GOLD:down!]
  *(Clean 500ms speech buffer before 0:26.70 orbital cut!)*
- 0:26.95 – 0:28.70 (Frames 1617–1722 | 1.75s | 5 words = 2.86 wps | Raw Pad: 0:26.80–0:28.85)
  * SPEAKER: KAEL (Expression: FOCUSED, razor-calm deadpan)
  * RAW TTS INPUT: "Too slow. Closing the gap."
  * DISPLAY CAPTION (In: F1617, Out: F1722): Too slow. Closing the [GOLD:gap.]
  *(450ms clear between raw pads L9->L10; 300ms clean speech buffer before 0:29.00 vault cut!)*

[SFX & MUSIC]
- 0:24.00: Overloaded plasma surge scream + gritty stone-boot skid scrape.
- 0:26.70: High-pitch jet-carve whoosh + ascending harmonic synth riser climbing toward climax.

--------------------------------------------------------------------------------

=== SCENE 7: THE UPRIGHT-CAMERA INVERTED VAULT + EXACT 0.40s DEAD-SILENCE DROP ===
TIME: 0:29.00 – 0:34.00 | FRAMES: 1740 – 2040 | SPEED: 115% -> 20% SLO-MO -> 5% NEAR-FREEZE

[CAMERA & FRAMING — UPRIGHT CAMERA + QUATERNION INVERTED HANG]
- 0:29.00–0:31.70 (THE VAULT): Eight feet in front of Vexia's outstretched gauntlets, Kael plants his glowing kinetic orb hard off the beam's upper lip and launches into a razor-tight forward tuck somersault (driven strictly by QUATERNION SLERP) straight over her outstretched beam-firing arms! Camera stays STRICTLY UPRIGHT (0° horizon, subtle 8° Dutch tilt) tracking smoothly upward then panning right as Vexia's panicked eyes snap upward too late.
- 0:31.70–0:33.60 (20% SLO-MO UPRIGHT-CAMERA INVERTED HANG): Because the camera stays upright, Kael reads INSTANTLY UPSIDE-DOWN in midair 12 inches in front of Vexia's upright upper torso—frost-tipped hair and burnt-amber sash hanging cleanly downward via baked gravity bone offsets (ZERO face clipping!). He thrusts both wrists forward cleanly (palms held 8 INCHES CLEAR of her sternum reactor — ZERO mesh clipping!) as his Polarized Kinetic Core condenses down to a blinding, hyper-dense white-cyan pinpoint star.
- 0:33.60–0:34.00 (Frames 2016–2040 — **EXACT 0.40s DEAD-SILENCE DROP**): Speed drops to 5% near-freeze on an iconic upright side-three-quarter close-up: upright Vexia's wide dilated acid-lime pupils staring straight into inverted Kael's blinding cyan pinpoint star inches from her chest; micro-sparks crawl 2 pixels across frame; stark #0D0D12 shadows frame both faces inside Safe Zone X: 14%–80%, Y: 20%–72%.

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Sweeping cyan-white arc trail tracing Kael's flip, suspended slow-motion sparks and glowing ash motes crawling silently across the dead-silence frame.
- Reactive Props/Env: Vexia's mega-beam sputtering wildly off-axis as her arms lock out beneath him; Kael's inverted sash and hair draped cleanly downward; frantic red warning flicker on Vexia's sternum reactor.
- Camera & Body: Upright dynamic tracking pan -> smooth slow-mo lock -> micro-creeping 2% push-in during the 0.40s dead silence.

[DIALOGUE & CAPTIONS]
- 0:29.35 – 0:31.25 (Frames 1761–1875 | 1.90s | 5 words = 2.63 wps | Raw Pad: 0:29.20–0:31.40)
  * SPEAKER: NARRATOR
  * RAW TTS INPUT: "Straight over her own guard."
  * DISPLAY CAPTION (In: F1761, Out: F1875): Straight [GOLD:over] her own guard.
- 0:32.05 – 0:33.20 (Frames 1923–1992 | 1.15s | 3 words = 2.61 wps | Raw Pad: 0:31.90–0:33.35)
  * SPEAKER: KAEL (Expression: FOCUSED, lethal quiet whisper)
  * RAW TTS INPUT: "Point-blank. Checkmate."
  * DISPLAY CAPTION (In: F1923, Out: F1992): Point-blank. [GOLD:Checkmate.]
  *(Clean 250ms drop into 0:33.60 pure digital silence!)*

[SFX & MUSIC]
- 0:29.00: Whip-air acrobatic snap whoosh + rising high-tension string swell.
- 0:32.00: Rapid high-pitch energy-compression whine pinching inward toward a single point.
- **0:33.60 – 0:34.00 (EXACT 0.40s): 100% PURE DIGITAL SILENCE (< -60.0 dBFS RMS). ZERO voice, ZERO music, ZERO beam hum, ZERO wind, ZERO static.**

--------------------------------------------------------------------------------

=== SCENE 8: SNAP-TIGHT 3-ANGLE ANIME REPLAY KO (3.10s TOTAL — ZERO DIALOGUE) ===
TIME: 0:34.00 – 0:37.10 | FRAMES: 2040 – 2226 | SPEED: 100% WITH 2–3 FRAME HIT-STOPS

[RAZOR-SHARP 3-STEP SOLD IMPACT + RAPID-FIRE 3-ANGLE ANIME REPLAY]
*(STRICT BAN on washed-out milky bloom haze. ZERO blood/gore. ZERO palm-into-chest mesh clipping.)*

- **ANGLE 1 — TIGHT SIDE DETONATION (0:34.00 – 0:34.75 | F2040–2085 | 0.75s):**
  * 0:34.00–0:34.05 (Frames 2040–2043 — 3-FRAME HIT-STOP #1): High-contrast **Ink Black (#0D0D12) + Pure White (#FFFFFF) + Electric Cyan (#38BDF8)** flash with razor radial manga smear/speed lines! Kael's inverted palms stay 8 inches clear of Vexia's torso as a violent white-cyan shock-ring explodes straight into her sternum reactor.
  * **RIGID MESH-SWAP ON EXACT FRAME 2041 (0:34.02):** Toggle Vexia's intact skinned crimson gauntlets `visible=False`, toggle pre-modeled scuffed dark bare-wrap forearms `visible=True`, and spawn 20 detached rigid pre-fractured crimson armor shards exploding radially outward!
  * 0:34.05–0:34.75: Roaring 12-foot cyan-white kinetic cannon blasts point-blank through her guard! Sternum clasp sparks dead, acid-lime ponytail blows horizontally straight back, matte soot scuffs coat her vest/cheeks as she launches backward in an athletic arched recoil (NEVER T-pose).

- **ANGLE 2 — ANIME REPLAY #2: LOW GROUND TRENCH (0:34.75 – 0:35.60 | F2085–2136 | 0.85s):**
  * 0:34.75–0:34.78 (Frames 2085–2087 — 2-FRAME HIT-STOP #2): Crisp Ink Black + Pure White + Accent Gold (#FACC15) flash resetting blast peak 0.12s back in hyper-snappy anime triple-replay rhythm!
  * 0:34.78–0:35.60: Ultra-low camera scraping 6 inches above the obsidian tiles as the cyan blast drives Vexia backward—her boots carve **TWIN GLOWING MOLTEN TRENCHES** across the stone floor (scuffed bare forearm wraps clearly visible in 1:1 continuity!) while shattered tiles and cel-inked dust plumes erupt symmetrically left and right.

- **ANGLE 3 — ANIME REPLAY #3: HIGH CRANE WIDE RING-OUT (0:35.60 – 0:37.10 | F2136–2226 | 1.50s):**
  * 0:35.60–0:35.63 (Frames 2136–2138 — 2-FRAME HIT-STOP #3): Third crisp Ink Black + Pure White + Electric Cyan impact flash!
  * 0:35.63–0:37.10: Sweeping high-altitude wide crane shot showing the ENTIRE Fractured Obsidian Sky-Ring (sheared Monolith #1 + glowing molten floor trenches clearly visible in 1:1 continuity!). The colossal 20-foot cyan pillar stretches clean across the arena, shearing a fresh jagged V-notch out of the far obsidian rim as Vexia rockets completely off the sky-ring into the indigo nebula in a spinning comet of smoke, armor flecks, and dying lime sparks.

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: 20 rigid flying crimson gauntlet shards, blinding white-cyan shock-needles, violent obsidian debris slabs, dense cel-inked dust plumes.
- Reactive Props/Env: Entire ring vibrating; outer floating rocks blown radially outward; nebula illuminated bright cyan along the beam corridor.
- Camera & Body: Violent 3-beat impact camera shake on F2040, F2085, and F2136 -> blistering ground-track -> majestic sweeping pull-back crane wide.

[DIALOGUE & CAPTIONS]
- ZERO SPOKEN DIALOGUE / ZERO CAPTIONS (0:34.00–0:37.10) for pure visceral visual & sonic triple-impact!

[SFX & MUSIC]
- 0:34.00: EARTH-SHATTERING sub-bass anime cannon boom + rigid armor-shatter crunch + explosive brass/choir/taiko climax!
- 0:34.75: Second razor-tight bass-drop re-trigger + grinding obsidian trench roar!
- 0:35.60: Third massive deep shockwave boom + roaring distant sky-cannon echo fading sharply into nebula wind by 0:37.00.

--------------------------------------------------------------------------------

=== SCENE 9: TIGHT LANDING & HARD-CUT SENTENCE-BRIDGE LOOP (2.90s TOTAL) ===
TIME: 0:37.10 – 0:40.00 | FRAMES: 2226 – 2400 | SPEED: 100%

[CAMERA & FRAMING — ZERO LINGERING OUTRO / TIGHT 0.35s LOOP SEAM]
- 0:37.10–0:38.45 (1.35s): Fast crane swoop down through settling cel-inked dust toward the smoking ring edge (twin molten trenches & freshly V-notched rim clearly visible behind him). Kael completes his flip and drops cleanly onto one knee on the obsidian tiles—silver-cyan steam hissing off his forearm cuffs, singed tank collar intact (1:1 continuity).
- 0:38.45–0:39.80 (1.35s): Sharp confident push-in to tight mid-close-up on Kael's calm silver eyes (Safe Zone X: 20%–80%, Y: 18%–68%)—suddenly, two razor-straight crimson-and-acid-lime laser reflections glint sharply across his irises from off-screen right!
- 0:39.80–0:40.00 (Frames 2388–2400 — **0.20s / 12-FRAME WHIP-SNAP HARD CUT**): Lightning-fast 12-frame horizontal whip-pan with motion-smear speed lines as twin straight crimson-lime laser lances slash in from the right edge -> **HARD CUT AT EXACT FRAME 2400 (0:40.00)** snapping seamlessly straight back into Frame 0's mid-shatter laser cage! (ZERO lingering pause, ZERO fade-out.)

[3 CONTINUOUS MOTION CHANNELS]
- Foreground Particles: Drifting glowing cyan/amber ash motes, rising cuff steam wisps, sudden incoming straight crimson-lime spark streaks at 0:39.80.
- Reactive Props/Env: Kael's burnt-amber sash and frost-tipped hair fluttering briskly in post-blast wind; distant nebula glowing faint cyan where Vexia vanished.
- Camera & Body: Fast crane swoop-down -> assertive dolly push-in -> violent 12-frame whip-pan snap directly into loop seam.

[DIALOGUE & CAPTIONS]
- 0:38.45 – 0:39.80 (Frames 2307–2388 | 1.35s | 4 words = 2.96 wps | Raw Pad: 0:38.30–0:39.95)
  * SPEAKER: NARRATOR (Rising suspense cadence — seamless 0.35s audio bridge directly into 0:00.15 "Never fire a straight line.")
  * RAW TTS INPUT: "She broke one rule."
  * DISPLAY CAPTION (In: F2307, Out: F2388): She broke one [GOLD:rule—]
  *(Speech finishes 200ms before EOF -> 0.20s whip-snap + 0.15s intro pad = exact 0.35s natural spoken bridge into Frame 9!)*

[SFX & MUSIC]
- 0:37.10: Crisp one-knee stone landing thud + cuff steam hiss + low pulsing synth sustain.
- 0:39.80–0:40.00: Rapid 12-frame laser-lance whip-whoosh accelerating straight into Frame 0's stone-shear crack for a 100% seamless audio loop!

--------------------------------------------------------------------------------
7. MASTER CAPTION & RAW TTS SYNC TABLE (ZERO-BLEED FRAME-EXACT REFERENCE)
--------------------------------------------------------------------------------
| #  | Speaker  | Speech In / Out (F)   | Raw Pad Window  | Dur   | WPS  | Raw TTS Input (No Em-Dash)               | Display Caption (Y: 70%–74%, <=40 Chars, 1 Gold)  |
|----|----------|-----------------------|-----------------|-------|------|------------------------------------------|---------------------------------------------------|
| 01 | NARRATOR | 0:00.15–0:01.95 (9-117)    | 0:00.00–0:02.10 | 1.80s | 2.78 | Never fire a straight line.              | Never fire a [GOLD:straight] line.                |
| 02 | VEXIA    | 0:02.35–0:04.35 (141-261)  | 0:02.20–0:04.50 | 2.00s | 3.00 | Run all you want, you're trapped!        | Run all you want—you're [GOLD:trapped!]           |
| 03 | VEXIA    | 0:05.50–0:07.65 (330-459)  | 0:05.35–0:07.80 | 2.15s | 2.79 | Zero footing! Try dodging in midair!     | Zero footing! Try dodging in [GOLD:midair!]       |
| 04 | NARRATOR | 0:09.10–0:11.65 (546-699)  | 0:08.95–0:11.80 | 2.55s | 2.75 | No ground. No cover. Pure lethal mass.   | No ground. No cover. Pure [GOLD:lethal] mass.     |
| 05 | NARRATOR | 0:12.40–0:14.80 (744-888)  | 0:12.25–0:14.95 | 2.40s | 2.92 | Wait. He is not blocking the beam.       | Wait. He is not [GOLD:blocking] the beam.         |
| 06 | NARRATOR | 0:15.30–0:17.50 (918-1050) | 0:15.15–0:17.65 | 2.20s | 2.73 | He matches polarity. Plasma turns solid. | He matches [GOLD:polarity].\nPlasma turns solid.  |
| 07 | NARRATOR | 0:18.75–0:20.95 (1125-1257)| 0:18.60–0:21.10 | 2.20s | 2.73 | Her own beam becomes his rail.           | Her own beam becomes his [GOLD:rail.]             |
| 08 | VEXIA    | 0:21.55–0:23.65 (1293-1419)| 0:21.40–0:23.80 | 2.10s | 2.86 | No way, he's riding my blast?!           | No way—he's [GOLD:riding] my blast?!              |
| 09 | VEXIA    | 0:24.40–0:26.20 (1464-1572)| 0:24.25–0:26.35 | 1.80s | 2.78 | Push back! Burn him down!                | Push back! Burn him [GOLD:down!]                  |
| 10 | KAEL     | 0:26.95–0:28.70 (1617-1722)| 0:26.80–0:28.85 | 1.75s | 2.86 | Too slow. Closing the gap.               | Too slow. Closing the [GOLD:gap.]                 |
| 11 | NARRATOR | 0:29.35–0:31.25 (1761-1875)| 0:29.20–0:31.40 | 1.90s | 2.63 | Straight over her own guard.             | Straight [GOLD:over] her own guard.               |
| 12 | KAEL     | 0:32.05–0:33.20 (1923-1992)| 0:31.90–0:33.35 | 1.15s | 2.61 | Point-blank. Checkmate.                  | Point-blank. [GOLD:Checkmate.]                    |
| 13 | NARRATOR | 0:38.45–0:39.80 (2307-2388)| 0:38.30–0:39.95 | 1.35s | 2.96 | She broke one rule.                      | She broke one [GOLD:rule—]                        |

--------------------------------------------------------------------------------
8. MANDATORY AUTOMATED PYTHON QA GATE (RUN BEFORE SHIPPING MP4)
--------------------------------------------------------------------------------
Claude MUST write and run an automated Python QA verification script prior to shipping the final MP4 and automatically fix any failed check:
1. AUDIO RAMP-IN, STEM OVERLAP & SILENCE CHECK:
   - Verify ZERO raw TTS clips have sample-0 non-zero clipping (confirm 150ms pure digital silence front & back on all 13 stems).
   - Verify ZERO overlapping dialogue stems (including full 150ms pad windows) across all 13 lines.
   - Verify exact 0.40s digital silence drop at 0:33.60–0:34.00 (F2016–2040) measures strictly < -60.0 dBFS RMS on the final mixed audio track.
   - Verify master loudness sits cleanly at -14.0 LUFS integrated (+/- 0.5 LU), true peak <= -1.0 dBTP, with music/SFX ducked -3.5dB under active VO.
2. WORD-FOR-WORD STT, OVERFLOW & CUT-BOUNDARY CHECK:
   - Run automated STT (Whisper) on the voice bus/final mix and assert 100% word-for-word match against all 13 lines in Section 7.
   - Assert ZERO caption frame crosses a scene cut boundary and ZERO caption renders more than 2 lines or exits X: 10%–82%, Y: 70%–74%.
3. VISUAL 4x4 CONTACT SHEET INSPECTION (`qa_sheet.png` — 16 LABELED TILES):
   - Export `qa_sheet.png` containing these EXACT 16 frames and visually inspect EVERY tile for rig clipping, stretched necks, floating hair, milky bloom haze, bear-crawl surfing, double-inverted camera, gauntlet vertex stretching, continuity breaks, or Safe Zone violations (X: 8%–84%, Y: 14%–78%):
     [01] F0001 (0:00.02 — Mid-shatter Frame 1: straight laser lance shearing Monolith #1, zero black)
     [02] F0100 (0:01.67 — Kael chin micro-tilt + singed collar Damage State 1)
     [03] F0290 (0:04.83 — 100% opaque textured obsidian debris wipe peak)
     [04] F0312 (0:05.20 — Fast 3D Engine color-match check vs Blender)
     [05] F0450 (0:07.50 — Vexia charge smirk + glowing crimson floor cracks)
     [06] F0560 (0:09.33 — Diagonal mega-beam 35–42% width + dark pill caption legibility)
     [07] F0840 (0:14.00 — 15% slo-mo Kael silver-cyan ignition close-up)
     [08] F1005 (0:16.75 — IQ Twist macro: crisp 3-inch glowing magnetic repulsion air-gap)
     [09] F1098 (0:18.30 — Polarized Core slam onto crust + twin cyan ski-grooves carving)
     [10] F1200 (0:20.00 — Peak Beam Grind low surfer crouch: boots 18" clear above beam)
     [11] F1350 (0:22.50 — Vexia SHOCKED expression close-up)
     [12] F1960 (0:32.67 — Upright-camera inverted hang: Kael upside-down, palms 8" clear)
     [13] F2041 (0:34.02 — Hit-stop #1 Ink/White/Cyan + rigid gauntlet mesh-swap check)
     [14] F2110 (0:35.17 — Angle 2 molten boot trenches + scuffed bare forearms continuity)
     [15] F2185 (0:36.42 — Angle 3 wide ring-out + sheared monolith/trench continuity)
     [16] F2399 (0:39.98 — 12-frame whip-snap loop bridge frame)
4. HERO COVER FRAME EXPORT (`hero_cover.png`):
   - Export 1 razor-sharp, 1080x1920, CAPTION-FREE PNG of Frame 1200 (0:20.00 — Kael in his tight low surfer crouch riding his blinding cyan Polarized Core down the diagonal crimson-and-acid-lime mega-beam with twin glowing cyan ski-grooves and spark plume against the dark violet nebula) and log its exact timestamp on delivery.

--------------------------------------------------------------------------------
9. UPLOAD PACKAGE FOOTER (TANTOONS US BREAKOUT LAUNCH)
--------------------------------------------------------------------------------
- 3 US HIGH-CTR TITLE OPTIONS (4–6 Words, Conflict/Curiosity Hooks):
  1. "He Surfed Her Own Laser Beam"
  2. "Never Fire a Straight Beam"
  3. "She Trapped Him Midair... Huge Mistake"
- HERO COVER FRAME TARGET:
  * Exact Frame: 0:20.00 (Frame 1200, caption-free `hero_cover.png`) — low-crouch Kael riding his blinding cyan orb right down the diagonal crimson-lime beam against the dark violet nebula. Instant visual hook at thumbnail scale.
- CLEAN HASHTAGS (3 MAX):
  `#anime #animation #shorts`
- PINNED COMMENT DEBATE PROMPT (Replays Short while viewers argue):
  "Be honest — matching the beam's polarity to surf it is pure 200 IQ, or should pure plasma have vaporized him on contact? 👇"
- TARGET US PEAK UPLOAD SCHEDULE:
  * 6:00 AM – 8:00 AM PHT (5:00 PM – 7:00 PM US Eastern / 2:00 PM – 4:00 PM US Pacific during Standard Time; shift 1 hour earlier to 5:00 AM – 7:00 AM PHT during US Daylight Saving Time).
================================================================================
</pasted_content id="cb92">
