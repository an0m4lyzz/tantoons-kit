import wave,json,re
from pocketsphinx import Decoder,Config
TXT="The titan opened its eye, and everything it saw turned to gold! Vael threw his galaxy. It froze solid in mid air. Morvath burst from the tower, grinning. Two against one! Vael ran straight up a skyscraper, gold chasing his heels! He couldn't hit it. He couldn't even look at it. So he landed on a rooftop spire... and stopped running. He hung one last galaxy over the city. Cars floated. Ten thousand windows ripped loose! Morvath's eyes went wide. Don't look up! Too late. Vael snapped. Every window became a mirror. The titan saw itself. One golden statue. Then dust. Vael smiled. He'd won. But his galaxy was gone... and Morvath was already moving! This time, Vael was slower. By zero point zero one seconds. He dropped to one knee. Morvath held out his hand. One each. Best of three?"
W=re.sub(r'[^a-z\' ]','',TXT.lower().replace('-',' ')).split()
d=Decoder(samprate=16000)
ex={'vael':'V EY L',"vael's":'V EY L Z','morvath':'M AO R V AE TH',"morvath's":'M AO R V AE TH S','rooftop':'R UW F T AA P','skyscraper':'S K AY S K R EY P ER','smirked':'S M ER K T','unbreakable':'AH N B R EY K AH B AH L','lunged':'L AH N JH D','titan':'T AY T AH N','glowed':'G L OW D'}
for w in set(W):
    if d.lookup_word(w) is None:print('add',w);d.add_word(w,ex[w],True)
a=wave.open('v16.wav').readframes(10**9)
d.set_align_text(' '.join(W));d.start_utt();d.process_raw(a,full_utt=True);d.end_utt()
o=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg()];o2=[(re.sub(r'\(\d\)','',w),a_,b) for w,a_,b in o if not w.startswith(('<','['))]
print(len(W),len(o2));json.dump(o2,open('raw_words.json','w'))
print(' '.join(f'{w}@{a_:.2f}-{b:.2f}' for w,a_,b in o))
