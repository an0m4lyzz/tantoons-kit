# face redesign: closer to the expression sheet, away from the stiff mask look
f=r'C:\tantoons\studio\tools\make_faces.py';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("bw=.80,lash=0.)","bw=.55,lash=0.,eye=(1.05,1.30,.055))");rep("bw=.62,lash=1.)","bw=.30,lash=1.,eye=(1.08,1.48,.060))")
rep("global SK,SH,VI,BR,BW,LA","global SK,SH,VI,BR,BW,LA,EY");rep("LA=d['lash']","LA=d['lash'];EY=d['eye']")
rep("""(-.52,-.30),(-.75,-.22)] if w=='K' else [(-.75,-.95),(.75,-.95),(.75,-.52),(.50,-.46),(.36,-.40),(.18,-.44),(.02,-.34),(-.14,-.22),(-.28,-.06),(-.44,.14),(-.60,.34),(-.75,.44)],SH)""",
    """(-.52,-.30),(-.75,-.22)] if w=='K' else [(-.75,-.95),(.75,-.95),(.75,-.62),(.50,-.56),(.30,-.52),(.10,-.50),(-.10,-.42),(-.30,-.28),(-.46,-.10),(-.58,.10),(-.75,.20)],SH)""")
i=s.index("i=src.index(\"if __name__")
s=s[:i]+'''rep("def eye(g,s,f):","""def eye(g,s,f):   # larger and lower than the engine's default eye
    g.save();g.translate(0,EY[2]);g.scale(EY[0],EY[1]);eye_(g,s,f);g.restore()
def eye_(g,s,f):""")
# nose: one small flat shadow and a hint of a tip, nothing drawn round it
rep("fill(g,[(.004,.10),(.020,.36),(.010,.425),(-.085,.418),(-.035,.33),(-.028,.20)],SH);line(g,[(-.040,.432),(-.010,.458),(.026,.462),(.052,.438)],.015)",
    "fill(g,[(.004,.27),(.016,.37),(.010,.410),(-.046,.404),(-.016,.34)],SH);line(g,[(-.012,.424),(.006,.432,.018,.432,.030,.424)],.011)")
# no lines beside the mouth, softer frown lines, no grid on the teeth
a=src.index("        line(g,[(-.115,.395)");b=src.index("    mouth(g,f)\\n",a);src=src[:a]+src[b:]
rep("],q),.012*k+.003,(.55,.36,.34))","],q),.007*k+.002,SH)")
a=src.index("        for x in(-.66,-.30,.06,.42,.76)");b=src.index("    else:\\n        g.rectangle(-1,y0-.3",a);src=src[:a]+src[b:]
rep("y=f['by']*.075;a=f['ba']*.085;","y=f['by']*.060-.012;a=f['ba']*.066;")
rep("mw=.62,mo=.95,cl=-.2,cr=-.2,mc=.2,te=0,sk=0,fu=0,sw=1)","mw=.66,mo=.62,cl=-.2,cr=-.2,mc=.2,te=0,sk=0,fu=0,sw=0)")
'''+s[i:]
open(f,'w',encoding='utf-8').write(s)
f=r'C:\tantoons\studio\rail_grind\cast.py';s=open(f,encoding='utf-8').read()
rep("class Fig:   #","""_Z=rig.ZW[0];JAWK=(_Z,[.05,.105,.180,.292,.402,.492,.568,.612,.632,.630,.552,.420,.265,.03]);JAWV=(_Z,[.04,.080,.142,.246,.358,.458,.550,.604,.626,.626,.550,.420,.265,.03])   # slimmer, pointed chins
class Fig:   #""")
rep("    c=KA;G=body(c,p)","    rig.ZW=JAWK;c=KA;G=body(c,p)");rep("    c=VX;G=body(c,p)","    rig.ZW=JAWV;c=VX;G=body(c,p)")
open(f,'w',encoding='utf-8').write(s);print('face patch ok')
