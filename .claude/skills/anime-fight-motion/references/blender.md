# Working in Blender itself

Only the joint check and repair below were tested here (Blender 5.3.1, a test figure with Unreal and with Mixamo names). The rest is standard practice: test it on the real file.

## Rig
- Rest pose upright (T or A), scale applied, elbows and knees bent about 2 to 5 degrees the natural way so that IK knows where to go.
- Knee pole target in front of the knee, elbow pole behind and below. Move the pole with the toes and with the trunk, never leave it standing in the world.
- IK for feet on the floor and hands on things, FK for free swings. Switch at a frame where both match.
- IK stretch off for people.

## Keys
- Block in stepped keys: loaded, contact, end of recoil. Then hips, then trunk, then arms, then head.
- Hands and head arrive 2 to 4 frames after the chest. Hair and cloth later still.
- Curves: slow into the load, straight and steep into the contact, long and soft out of the recoil. Same handle type everywhere looks like floating.
- Quaternions for shoulders and hips. Check that neighbouring keys have the same sign, or the limb takes the long way round.

## Throws and falls
- Rigid bodies for the limbs, joined by joints with limits, or our own `rag.py`. Start speed comes from the contact, gravity stays 9.81, real scale in metres.
- Bake the simulation to keys, then run `blender_body.py`.

## Check and repair
```python
import blender_body as bb
arm = bpy.data.objects['Brant']
bb.check(arm, fists='LR', hits=(162,), skid=range(222, 260))
bb.fix(arm, fists='LR'); bb.check(arm, fists='LR')
```
- `fix` bakes what is visible into plain keys, switches constraints off and brings each joint into its range. A pose inside the limits moved 0.0 mm in the test. Keep the original file.
- Other bone names: `names=dict(hips=..., chest=..., head=..., uparmL=..., forearmL=..., handL=..., thighL=..., shinL=..., footL=..., and the same with R)`.
- `cuts=(155, 259)` (first frame of every shot) keeps smoothing and jump tests from crossing a cut. Give it to `check` and `fix`.
- `fix` also evens out the roll of the forearms (`unspin`). In the self-test an arm wrung at 3300 degrees a second came out clean.
- `blender_body.punch(arm, frame, 'R')` tells whether a punch comes from the body: hips turn at least 12 degrees, chest at least 25, in the order hips, chest, fist, and the fist is still fast on contact.
- Give `cuts` only where time itself jumps. Where the action runs on through a camera cut leave it empty, or a limb that jumps on the cut stays hidden.
- Self-test: `python test_body.py` with the `bpy` module.
