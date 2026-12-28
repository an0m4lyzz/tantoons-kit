f=r'C:\tantoons\studio\rail_grind\cast.py';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep(";chinshade(P,'nink',G,dict(c,nw=c['nw']*1.025),1.66,.10)","",2);rep("nshade='kshade',nink='nink',","nshade='kshade',");rep("nshade='vshade',nink='nink',","nshade='vshade',")
s=s.replace("I=dict(nshade=0,nink=0,","I=dict(nshade=0,")
rep("mat('kshade','#A87A5E','#946850'","mat('kshade','#8a5f49','#7a523f'");rep("mat('vshade','#9E6B4F','#8A5B42'","mat('vshade','#82543f','#724836'")
rep("tank='ktank',","tank='ktank',strap='ktank',");rep("KAI=dict(","KAI=dict(strap=0,");rep("ribbon(P,'tank',C_,np.interp(u,[0,2,4","ribbon(P,'strap',C_,np.interp(u,[0,2,4")
a=s.index("    for x,y,z,x1,y1,z1 in((-.66,-.86,.86");b=s.index("    rt=A([.04,.46,1.14])");s=s[:a]+s[b:]
rep("pc=hc+fn*.006+nn*.030","pc=hc+fn*.020+nn*.030")
open(f,'w',encoding='utf-8').write(s)
f=r'C:\tantoons\studio\rail_grind\act.py';s=open(f,encoding='utf-8').read()
rep("'#38BDF8',1.5,.9)","'#38BDF8',1.3,.32)");rep("'#FF1E42',1.2,.9)","'#FF1E42',1.1,.45)")
rep(".66),27,-6)",".62),33,-6)");rep(".68),27,5)",".62),33,5)");rep(".86),29,6)",".80),35,6)");rep(".88),28,-5)",".80),35,-5)")
open(f,'w',encoding='utf-8').write(s);print('patch5 ok')
