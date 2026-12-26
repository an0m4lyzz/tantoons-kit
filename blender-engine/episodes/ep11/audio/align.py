import wave,json,re
from pocketsphinx import Decoder,Config
TXT="Two worlds collided overhead, tearing the city apart! Vael opened his hands. A whole galaxy swallowed the sky! Morvath laughed, and swung once. The galaxy split in half! Red blades tore across Vael's white jacket. Morvath stepped forward, grinning. Bigger just means easier to hit. You're finished. Vael brushed dust off his collar and smirked. Who said I need a big one? He clapped, crushing the entire galaxy down into his palm! Tiny. Unbreakable. Morvath hit it a hundred times. Not one scratch. One final strike. Whoever's slower, loses. Morvath lunged... Too slow. Vael beat him by zero point zero one seconds! The galaxy burst, and blasted Morvath straight through a ruined tower! Victory. Until the smoke glowed gold... and an armored titan opened its single blazing eye."
W=re.sub(r'[^a-z\' ]','',TXT.lower().replace('-',' ')).split()
d=Decoder(samprate=16000)
ex={'vael':'V EY L',"vael's":'V EY L Z','morvath':'M AO R V AE TH','smirked':'S M ER K T','unbreakable':'AH N B R EY K AH B AH L','lunged':'L AH N JH D','titan':'T AY T AH N','glowed':'G L OW D'}
for w in set(W):
    if d.lookup_word(w) is None:print('add',w);d.add_word(w,ex[w],True)
a=wave.open('v16.wav').readframes(10**9)
d.set_align_text(' '.join(W));d.start_utt();d.process_raw(a,full_utt=True);d.end_utt()
o=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg()];o2=[(re.sub(r'\(\d\)','',w),a_,b) for w,a_,b in o if not w.startswith(('<','['))]
print(len(W),len(o2));json.dump(o2,open('raw_words.json','w'))
print(' '.join(f'{w}@{a_:.2f}-{b:.2f}' for w,a_,b in o))
