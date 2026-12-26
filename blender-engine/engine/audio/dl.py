import json,sys,glob,subprocess
j=json.load(open(sys.argv[1]));n=0
for m in j['media']:
    f=f'{sys.argv[2]}{n+1}.mp3';n+=1;subprocess.run(['curl','-sS','-L','-o',f,m['url']]);print(f,m['prompt'],m['duration_secs'])
