# everything that differs per episode lives in episode.json; every script reads it from here
import json,os
EP=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'episode.json'),encoding='utf-8'))
FPS=int(EP.get('fps',60));DUR=float(EP['seconds']);NF=int(round(DUR*FPS))
SILENCE=tuple(EP.get('silence') or (0.,0.));HERO_F=int(EP.get('blender_frames',290))
SDUR=float(EP.get('story_seconds',EP['seconds']));SNF=int(round(SDUR*60))   # the choreography's own clock (pace.py)
