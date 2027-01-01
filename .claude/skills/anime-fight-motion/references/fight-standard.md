ANIME FIGHT ANIMATION REFERENCE PACK & MOTION SPEC
Use this as the choreography, timing, camera, and VFX standard for all fight sequences. Do not default to smooth/floaty linear motion—build every exchange around sharp timing contrast, weight transfer, and instant visual readability.

================================================================
1. CURATED REFERENCE LIBRARY (WHAT TO EXTRACT FROM EACH)
================================================================

[A] Indie 3D Cel-Shaded Fight References (Closest to 3D Keyframe & Engine Workflows)
1. Raichi vs Anne (Blender) — AsaToshi_2nd (38s)
   URL: http://www.youtube.com/watch?v=G6amQUnOPss
   - Extract: Grounded MMA vs. boxing footwork, clean silhouettes, tight guard-breaks, realistic hip pivots, and readable close-quarters framing packed into a short runtime without over-relying on flashy VFX.

2. A sword fight...decided in an instant — DillonGoo (54s)
   URL: http://www.youtube.com/watch?v=1463f0PfvD0
   - Extract: Tension-and-release pacing, sharp camera snaps, stillness-to-explosion contrast, and clean 3D mesh/energy slash trails instead of messy 2D smears.

3. CyberKatsu: Recoded — DillonGoo (5:15)
   URL: http://www.youtube.com/watch?v=RHL7B3CEaWE
   - Extract: Kinetic 3D anime staging, vertical space usage, snappy hit-stops, and cel-shaded lighting that keeps limbs separated from the background.

4. Mage VS Psychic — Grimazure (1:10)
   URL: http://www.youtube.com/watch?v=dTSXf0SZ6_g
   - Extract: Ranged vs. telekinetic spacing, escalating momentum, and environmental debris/knockback feedback.

[B] Pure Choreography & Speed References (Stripped-Down Timing & Weight)
5. How to animate SPEED — Hyun's Dojo Community (57s)
   URL: http://www.youtube.com/watch?v=lNaOY1yJLUg
   - Extract: Spacing contrast, camera lag on dashes, and anticipation holds that sell extreme speed without turning the frame into motion blur.

6. Shock 1, 2, 3 (by Terkoiz) — Hyun's Dojo Community (10:36)
   URL: http://www.youtube.com/watch?v=MoDGzRa1LW0
   - Extract: Weight transfer, recoil recovery, directional camera shake tied strictly to impact vectors, and 1v1 exchanges that read clearly with zero dialogue.

[C] 2D Sakuga & Weight-Transfer References
7. Hand to Hand Fighting Sakuga MAD — Hobbes Sakuga (9:55)
   URL: http://www.youtube.com/watch?v=N1jSmRW2VlQ
   - Extract: Rapid parries, limb-to-limb blocking rhythm, and close-quarters combo flow.

8. Hand to Hand Fighting Sakuga MAD — G O K I L Z O (4:49)
   URL: http://www.youtube.com/watch?v=c1yEM5RyEis
   - Extract: High-impact anime key-animator styles (Weilin Zhang, Vercreek, Yoshimichi Kameda, Keiichiro Watanabe)—snappy pose jumps, heavy impact frames, and bold silhouette framing.

9. Norio Matsumoto Fight Scene Breakdown — Howard Wimshurst (15:12)
   URL: http://www.youtube.com/watch?v=i6Z9m_0-DVo
   - Extract: Grounded foot contact, off-beat combat rhythm (breaking predictable 1-2-3 timing), and body-weight shifts that make punches feel heavy instead of floaty.

10. Fighting Reference Vault (Frame-by-Frame Scrubbing)
    URL: https://animationreference.org/category/fighting

================================================================
2. STRICT COMBAT TIMING & SPACING SPEC (60 FPS TARGET / 24 FPS REF)
================================================================
Rule: NEVER use linear interpolation or uniform ease-in-out on combat strikes. Every significant attack must use an asymmetric 4-beat curve:

1. ANTICIPATION / WIND-UP (10–20 frames @ 60fps | 4–8 frames @ 24fps)
   - Coil hips, torso, and shoulders opposite the strike vector.
   - Hold the silhouette clean and readable just before release so the viewer's eye locks onto the incoming attack.

2. STRIKE / SWING ARC (2–7 frames @ 60fps | 1–3 frames @ 24fps)
   - Fastest spacing in the shot; fist, kick, or weapon travels along a crisp C-arc or S-arc.
   - NO messy drawn smears or blurry smear frames. Sell speed using snappy pose-to-pose acceleration, clean 3D mesh/energy slash arcs, or sharp directional speed lines.

3. IMPACT / HIT-STOP (5–10 frames @ 60fps | 2–4 frames @ 24fps)
   - Hard-freeze both attacker and defender at exact contact.
   - Add 1–3px high-frequency micro-vibration on the target + directional camera jolt + optional 1–2 frame high-contrast impact flash on heavy finishers.

4. FOLLOW-THROUGH & RECOVERY (20–35 frames @ 60fps | 8–14 frames @ 24fps)
   - Momentum carries the attacker past the impact point before feet re-plant for balance.
   - Target slides, skids, or arcs backward with realistic deceleration.
   - Secondary elements (hair, coat/fabric, dust, debris) settle last.

================================================================
3. CAMERA, STAGING & VERTICAL READABILITY RULES
================================================================
- Silent-Readability Test: Every beat must read clearly on mute using pure cause -> contact -> reaction staging.
- Directional Camera Shake: Tie camera recoil strictly to the vector of impact (e.g., strike moving right = brief camera kick right, then dampened settle). No random, constant shaky-cam.
- Framing Rhythm: Alternate tight impact/reaction shots with wider spatial-reset cuts so the viewer never loses track of where fighters stand relative to each other.
- Vertical Frame Discipline (2160x3840 / 9:16): Keep both fighters' silhouettes clean inside the central safe zone; use verticality (jumps, slams, low-angle Dutch tilts, overhead drops) to fill the 9:16 frame instead of cramping wide horizontal shots.
- Off-Beat Pacing: Vary combo rhythms (e.g., fast-fast-PAUSE-heavy) so exchanges feel reactive and unpredictable rather than metronomic.

================================================================
4. WEIGHT, CONTACT & ENVIRONMENTAL FEEDBACK
================================================================
- Anchor feet to the ground plane—zero foot sliding during planted stances or wind-ups.
- Trigger ground/environment reactions on every heavy plant, dash, block, or knockback (dust puffs, floor cracks, sparks on clash, flying debris).
- Sell power scaling through reaction distance and hit-stop duration: light jabs = short hit-stop (3–4 frames @ 60fps) + minor flinch; heavy finishers = long hit-stop (8–12 frames @ 60fps) + camera punch-in + ground skid or wall impact.

================================================================
5. HOW TO APPLY THIS
================================================================
Whenever you write a fight beat sheet, keyframe timeline, or 3D animation/rendering script:
1. Map every strike explicitly into [Anticipation -> Strike Arc -> Hit-Stop -> Follow-Through] with exact 60fps frame counts.
2. Specify camera angle, focal push/pull, and directional recoil vector for every contact frame.
3. Explicitly list environmental feedback (sparks, dust, debris, lighting shift) on every major impact.