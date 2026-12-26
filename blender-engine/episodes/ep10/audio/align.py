import wave,json,re
from pocketsphinx import Decoder,Config
TXT="Lightning blew Kade straight through a steel container! He just grinned and clapped his hands. Giant neon slot reels erupted across the entire dockyard! His rival, Torren, charged a massive bolt, smirking. Game over, gambler. One rule: hit triple sevens, and Kade becomes unbreakable for four straight minutes. Miss, and he's done. Torren swung his crackling anchor, slamming Kade down as the reels locked. Seven. Seven. Seven! Jackpot! Blinding gold light exploded, and loud dance music blasted from the sky! Kade popped up laughing, bouncing to the beat as emerald sparks healed every scratch. Torren fired a point-blank thunderbolt straight into Kade's chest! Kade never stopped dancing. The scorch vanished on the beat. Torren froze, then cracked a wild grin. Wait out the clock? No way. Turn it louder! Kade grooved straight through a storm of lightning and blasted Torren across the yard! Always bet on the fever!"
W=re.sub(r'[^a-z\' ]','',TXT.lower().replace('-',' ')).split()
d=Decoder(samprate=16000)
ex={'kade':'K EY D',"kade's":'K EY D Z','torren':'T AO R AH N','dockyard':'D AA K Y AA R D','gambler':'G AE M B L ER','thunderbolt':'TH AH N D ER B OW L T','unbreakable':'AH N B R EY K AH B AH L','grooved':'G R UW V D','smirking':'S M ER K IH NG','slamming':'S L AE M IH NG','scorch':'S K AO R CH','emerald':'EH M R AH L D','crackling':'K R AE K L IH NG','jackpot':'JH AE K P AA T'}
for w in set(W):
    if d.lookup_word(w) is None:print('add',w);d.add_word(w,ex[w],True)
a=wave.open('v16.wav').readframes(10**9)
d.set_align_text(' '.join(W));d.start_utt();d.process_raw(a,full_utt=True);d.end_utt()
o=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg()];o2=[(re.sub(r'\(\d\)','',w),a_,b) for w,a_,b in o if not w.startswith(('<','['))]
print(len(W),len(o2));json.dump(o2,open('raw_words.json','w'))
print(' '.join(f'{w}@{a_:.2f}-{b:.2f}' for w,a_,b in o))
