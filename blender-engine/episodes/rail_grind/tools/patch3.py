f=r'C:\tantoons\studio\rail_grind\cast.py';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("[.05,.105,.180,.292,.402,.492,.568,.612,.632,.630,.552,.420,.265,.03]","[.07,.140,.214,.316,.416,.500,.572,.614,.632,.630,.552,.420,.265,.03]")
rep("[.04,.080,.142,.246,.358,.458,.550,.604,.626,.626,.550,.420,.265,.03]","[.05,.108,.172,.268,.372,.468,.554,.606,.626,.626,.550,.420,.265,.03]")
# hair: uneven, swept to his left, flatter blades, long frosted ends
a=s.index("KH=[]   #");b=s.index("KB=[");s=s[:a]+'''KH=[];_q=np.random.RandomState(11)   # base, middle, tip in head units (-y is the face), width, frosted share
def _row(xs,yb,ym,yt,z0,dz,w,f,sw):
    for x in xs:
        x=x+_q.uniform(-.05,.05);e=_q.uniform(-.16,.16);z=z0-dz*x*x+e;KH.append(((x*.84,yb,.74),(x*1.18+sw*.25,ym,.62*z+.36),(x*1.50+sw,yt+_q.uniform(-.10,.10),z),w*_q.uniform(.90,1.12),f*_q.uniform(.85,1.2) if f else 0.))
_row((-.66,-.44,-.20,.06,.32,.58),-.48,-.96,-.62,1.84,.80,.24,.44,.26);_row((-.74,-.50,-.22,.08,.38,.66),-.24,-.58,-.18,2.00,.80,.26,.40,.28);_row((-.72,-.42,-.10,.24,.56),.02,-.10,.30,1.98,.80,.27,.36,.24);_row((-.64,-.28,.12,.50),.26,.46,.84,1.70,.60,.27,.30,.18)
for s_ in(-1,1):KH+=[((s_*.52,-.30,.72),(s_*1.06,-.52,1.02),(s_*1.36,-.52,1.16),.23,.34),((s_*.54,-.06,.68),(s_*1.10,-.12,.98),(s_*1.46,-.02,1.02),.24,.30),((s_*.54,.26,.68),(s_*1.06,.36,.94),(s_*1.32,.58,.92),.24,.0),((s_*.54,-.16,.60),(s_*.98,-.26,.68),(s_*1.14,-.22,.46),.19,.0),((s_*.54,.18,.56),(s_*.96,.26,.64),(s_*1.10,.40,.40),.20,.0)]
for x in(-.60,-.20,.20,.60):KH.append(((x*.8,.46,.72),(x*1.1,.98,.98),(x*1.2,1.20,1.00-.10*abs(x)+.08*(x>0)),.26,.0))
for x in(-.72,-.36,.0,.36,.72):KH.append(((x*.8,.46,.60),(x*1.05,.92,.60),(x*1.0,.94,.22-.08*(x==0)),.22,.0))
'''+s[b:]
rep("h[0],h[1],h[2],h[3],h[4],.46,sag(i))","h[0],h[1],h[2],h[3],h[4],.32,sag(i))")
rep("lo+(1.24-lo)*sin(f)","lo+(1.46-lo)*sin(f)")
# shoulders: the trapezius runs on into the arm, no cut
rep("P['skin'].add(*tube([a,(a+b)/2+CM@A([0,.004,.008]),b],[(.046,.062),(.050,.070),(.054,.066)],fw,16,False))","P['skin'].add(*tube([a,(a+b)/2+CM@A([0,.004,.004]),b+CM@A([-s*.010,0,-.004]),b+CM@A([s*.030,0,-.024]),b+CM@A([s*.052,0,-.050])],[(.046,.062),(.049,.070),(.050,.068),(.040,.056),(.020,.030)],fw,16))")
# tank: a real neckline and flat straps lying on the skin
rep("CM@A([0,-1.,0]),.086)","CM@A([0,-1.,0]),.050)")
a=s.index("    for s in(1,-1):   # shoulder straps");b=s.index("    for s in(1,-1):   # pecs");s=s[:a]+'''    for s in(1,-1):   # shoulder straps, flat on the skin, front to back over the trapezius
        Q=A([ts.at(5.6,an(s,.80),.002)[0],ts.at(6.5,an(s,.80),.006)[0],G['ch']+CM@A([s*.116,-.090,-.004]),G['ch']+CM@A([s*.112,-.068,.034]),G['ch']+CM@A([s*.110,-.020,.058]),G['ch']+CM@A([s*.110,.034,.058]),G['ch']+CM@A([s*.112,.074,.032]),G['ch']+CM@A([s*.116,.094,-.004]),ts.at(6.5,an(s,PI-.80),.006)[0],ts.at(5.6,an(s,PI-.80),.002)[0]])
        u=np.linspace(0,len(Q)-1,28);C_=np.stack([np.interp(u,range(len(Q)),Q[:,k]) for k in range(3)],1);C_[1:-1]=(C_[:-2]+C_[1:-1]*2+C_[2:])/4;ribbon(P,'tank',C_,np.interp(u,[0,1.5,4.5,7.5,9],[.050,.040,.033,.042,.054]),np.repeat((CM@A([1.,0,0]))[None],28,0),.007)
'''+s[b:]
rep("mat('vfin','#DC2626','#7F1D1D',rim=.5)","mat('vfin','#DC2626','#7F1D1D',rim=.12)")
open(f,'w',encoding='utf-8').write(s)
f=r'C:\tantoons\studio\tools\make_faces.py';s=open(f,encoding='utf-8').read()
rep("eye=(1.05,1.30,.055)","eye=(1.03,1.16,.050)");rep("eye=(1.08,1.48,.060)","eye=(1.06,1.36,.058)")
open(f,'w',encoding='utf-8').write(s);print('patch3 ok')
