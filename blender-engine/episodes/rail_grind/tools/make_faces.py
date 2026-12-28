# Builds rail_grind/faces.py from the engine's faces.py: same painter, two characters, extra expressions from the sheet.
src=open(r'C:\tantoons\studio\kit\tantoons-kit-blender-engine\blender-engine\engine60\faces.py',encoding='utf-8').read()
def rep(a,b,n=1):
    global src
    assert src.count(a)==n,(src.count(a),a[:70]);src=src.replace(a,b)
rep("# Riven's face, painted fresh","# Kael's and Vexia's faces, painted fresh")
rep("SK=hx('#F2D2BD');SH=hx('#CFA38A');VI=(hx('#8B5CF6'),hx('#c4a8ff'),hx('#4c1d95'),hx('#1c0a3a'));BR=hx('#1b1b26')",
"""# VI: iris, light lower part, upper shade, pupil, ring
WHO=dict(K=dict(SK='#F2CBB0',SH='#C99878',VI=('#BFE3FA','#E2F1FF','#7DD3FC','#12202e','#2f7fb0'),BR='#161822',bw=.55,lash=0.,eye=(.98,.98,.050)),
         V=dict(SK='#EAB89B',SH='#BE8667',VI=('#A3E635','#BEF264','#6fae1c','#0D0D12','#4D7C0F'),BR='#4D7C0F',bw=.30,lash=1.,eye=(1.02,1.18,.056)))
def style(w):
    global SK,SH,VI,BR,BW,LA,EY
    d=WHO[w];SK,SH,BR=hx(d['SK']),hx(d['SH']),hx(d['BR']);VI=tuple(hx(c) for c in d['VI']);BW=d['bw'];LA=d['lash'];EY=d['eye']
style('K')""")
rep("def mixf(a,b,u)","""E['shock']=dict(eo=1.12,sl=-.12,ir=.80,lk=0,ly=0,sq=-.05,by=-.80,ba=-.40,mw=.62,mo=.42,cl=-.35,cr=-.35,mc=.2,te=0,sk=0,fu=0,sw=0)
E['laugh']=dict(eo=.62,sl=.30,ir=1.,lk=0,ly=0,sq=.40,by=-.10,ba=.35,mw=1.10,mo=.95,cl=.95,cr=1.05,mc=.1,te=0,sk=.15,fu=0,sw=0)
E['smug']=dict(eo=.62,sl=.62,ir=1.,lk=0,ly=0,sq=.28,by=.25,ba=.75,mw=.98,mo=.16,cl=.55,cr=1.0,mc=.1,te=1,sk=.30,fu=.2,sw=0)
E['yell']=dict(eo=.72,sl=.85,ir=.92,lk=0,ly=0,sq=.25,by=.45,ba=1.1,mw=1.08,mo=.95,cl=-.10,cr=-.10,mc=.1,te=0,sk=0,fu=1,sw=0)
def mixf(a,b,u)""")
rep("g.set_source_rgb(*VI[2]);g.set_line_width(.024);g.stroke()","g.set_source_rgb(*VI[4]);g.set_line_width(.020);g.stroke()")
# heavier outer lashes for Vexia
rep("    line(g,m_([(o_[0]+.004,o_[1]+.012)","""    if LA:
        for dx,dy,k in((.085,-.075,1.),(.070,-.030,.8),(.030,-.095,.7)):fill(g,m_([(o_[0]-.050,o_[1]-.030),(o_[0]+dx*k+.010,o_[1]+dy*k-.012),(o_[0]-.012,o_[1]+.004)],s),INK)
    line(g,m_([(o_[0]+.004,o_[1]+.012)""")
rep("y=f['by']*.075;a=f['ba']*.085","y=f['by']*.075;a=f['ba']*.085;th=.058*(1-BW)")
rep("(.50,-.185+y-a*.60,.38,-.185+y-a*.45,.125,-.062+y+a*1.05)","(.50,-.185-th*.6+y-a*.60,.38,-.185-th+y-a*.45,.125,-.062-th*.6+y+a*1.05)")
rep("def facetex(f=None,dmg=0,wipe=0.):\n    f=f or E['focus'];","def facetex(w='K',f=None,dmg=0,wipe=0.):\n    style(w);f=f or E['focus'];")
rep("(-.52,-.30),(-.75,-.22)],SH)","(-.52,-.30),(-.75,-.22)] if w=='K' else [(-.75,-.95),(.75,-.95),(.75,-.62),(.50,-.56),(.30,-.52),(.10,-.50),(-.10,-.42),(-.30,-.28),(-.46,-.10),(-.58,.10),(-.75,.20)],SH)")
rep("def eye(g,s,f):","""def eye(g,s,f):   # larger and lower than the engine's default eye
    g.save();g.translate(0,EY[2]);g.scale(EY[0],EY[1]);eye_(g,s,f);g.restore()
def eye_(g,s,f):""")
# nose: one small flat shadow and a hint of a tip, nothing drawn round it
rep("fill(g,[(.004,.10),(.020,.36),(.010,.425),(-.085,.418),(-.035,.33),(-.028,.20)],SH);line(g,[(-.040,.432),(-.010,.458),(.026,.462),(.052,.438)],.015)",
    "fill(g,[(.004,.27),(.016,.37),(.010,.410),(-.046,.404),(-.016,.34)],SH);line(g,[(-.012,.424),(.006,.432,.018,.432,.030,.424)],.011);line(g,[(.030,.10),(.036,.20,.050,.30,.052,.372)],.010,SH)")
# no lines beside the mouth, softer frown lines, no grid on the teeth
a=src.index("        line(g,[(-.115,.395)");b=src.index("    mouth(g,f)\n",a);src=src[:a]+src[b:]
rep("],q),.012*k+.003,(.55,.36,.34))","],q),.007*k+.002,SH)")
a=src.index("        for x in(-.66,-.30,.06,.42,.76)");b=src.index("    else:\n        g.rectangle(-1,y0-.3",a);src=src[:a]+src[b:]
rep("y=f['by']*.075;a=f['ba']*.085;","y=f['by']*.060-.012;a=f['ba']*.066;")
rep("mw=.62,mo=.95,cl=-.2,cr=-.2,mc=.2,te=0,sk=0,fu=0,sw=1)","mw=.66,mo=.62,cl=-.2,cr=-.2,mc=.2,te=0,sk=0,fu=0,sw=0)")
i=src.index("if __name__=='__main__':")
src=src[:i]+"""def atlas(fk=None,fv=None,dk=0,dv=0):return np.ascontiguousarray(np.hstack([facetex('K',fk,dk),facetex('V',fv,dv)]))
if __name__=='__main__':
    import cv2
    cv2.imwrite('still/faces.jpg',np.vstack([np.hstack([cv2.resize(facetex(w,E[k]),(288,420),interpolation=cv2.INTER_AREA) for k in ks]) for w,ks in(('K',('smirk','laugh','angry','shock','talk','focus')),('V',('smug','laugh','angry','shock','yell','focus')))])[:,:,::-1])
"""
open(r'C:\tantoons\studio\rail_grind\faces.py','w',encoding='utf-8').write(src);print('faces.py written',len(src))
