# sync.py: after every change of pace.py. Writes film length, cuts and silence into episode.json
import json,math
from pace import F
e=json.load(open('episode.json'));D=math.ceil(F(e['story_seconds'])*60-1e-6)/60;e['seconds']=round(D,6);e['cuts']=sorted({round(F(x),6) for x in e['story_cuts'] if x not in e.get('dropped_cuts',[])});e['silence']=[round(F(34.2),6),round(F(34.6),6)];json.dump(e,open('episode.json','w'),indent=1);print('film',D,'s',round(D*60),'frames')
