import json,subprocess,sys
D='/tmp/claude-tool-results/f13fc8c1-79db-5888-a853-e2db27a714bb/'
for k,f in dict(N='toolu_01R6fUAcgaBswDvXwPzJ5KfP-70fe8181.txt',J='toolu_013R3CoW9G9SLUdvh529EXQw-ae567b8d.txt',A='toolu_01W8UmqvyTiPS32UATxpLtck-b6d4606b.txt').items():
    j=json.load(open(D+f));g=j['generation_links'][0]
    r=subprocess.run(['curl','-sS','-L','-o',f'raw_{k}.mp3','-w','%{http_code}',g['download_url']],capture_output=True,text=True);print(k,r.stdout,r.stderr[:200])
    w=j['media'][0]['words'];json.dump(w,open(f'raw_{k}.json','w'));print(j['media'][0]['duration_secs'],w[0].keys());print(' '.join(f"{x.get('text',x.get('word'))}[{x['start']:.2f}-{x['end']:.2f}]" if 'start' in x else str(x) for x in w))
