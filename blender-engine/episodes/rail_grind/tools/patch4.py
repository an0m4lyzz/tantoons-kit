# match the expression sheet: narrower eyes, stronger jaw, ink shadow under the chin, lower swept hair, fitted tank straps
f=r'C:\tantoons\studio\rail_grind\cast.py';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("[.07,.140,.214,.316,.416,.500,.572,.614,.632,.630,.552,.420,.265,.03]","[.10,.190,.268,.366,.456,.528,.584,.616,.632,.630,.552,.420,.265,.03]")
rep("[.05,.108,.172,.268,.372,.468,.554,.606,.626,.626,.550,.420,.265,.03]","[.07,.140,.212,.310,.408,.492,.562,.608,.626,.626,.550,.420,.265,.03]")
rep("mat('kshade'","mat('nink','#0D0D12','#0D0D12',soft=1,recv=0,rim=0);mat('kshade'")
rep("nshade='kshade',","nshade='kshade',nink='nink',");rep("nshade='vshade',","nshade='vshade',nink='nink',")
s=s.replace("I=dict(nshade=0,","I=dict(nshade=0,nink=0,")
rep("chinshade(P,'nshade',G,c,1.22,.34)","chinshade(P,'nshade',G,c,1.10,.40);chinshade(P,'nink',G,dict(c,nw=c['nw']*1.025),1.66,.10)",2)
# hair: lower, one slim streak only
rep(",1.84,.80,.24,.44,.26)",",1.56,.55,.24,.40,.34)");rep(",2.00,.80,.26,.40,.28)",",1.72,.60,.26,.36,.36)");rep(",1.98,.80,.27,.36,.24)",",1.70,.60,.27,.32,.32)");rep(",1.70,.60,.27,.30,.18)",",1.48,.50,.27,.26,.24)")
rep("lo+(1.46-lo)*sin(f)","lo+(1.34-lo)*sin(f)")
rep("((-.22,-.54,1.02),(-.50,-1.02,1.02),(-.72,-.74,.30),.150,1.)","((-.22,-.54,1.02),(-.50,-1.02,1.02),(-.70,-.74,.34),.120,0.)")
rep("((.30,-.50,1.02),(.66,-.94,1.00),(.74,-.66,.34),.150,1.)","((.30,-.50,1.02),(.66,-.94,1.00),(.74,-.66,.38),.085,1.)")
# straps follow the chest: each point carries its own sideways direction
a=s.index("    for s in(1,-1):   # shoulder straps");b=s.index("    for s in(1,-1):   # pecs");s=s[:a]+'''    for s in(1,-1):   # shoulder straps, wrapped to the chest, front to back over the trapezius
        X1=CM@A([1.,0,0]);Q=[];D_=[]
        def on(t,a,o):Q.append(ts.at(t,an(s,a),o)[0]);D_.append(nz(ts.at(t,an(s,a+.05))[0]-ts.at(t,an(s,a-.05))[0])*s)
        def ov(x,y,z):Q.append(G['ch']+CM@A([s*x,y,z]));D_.append(X1)
        on(4.9,.62,-.006);on(5.6,.64,.002);on(6.4,.68,.004);ov(.108,-.076,.024);ov(.106,-.030,.054);ov(.106,.030,.056);ov(.108,.076,.028);on(6.4,PI-.68,.004);on(5.6,PI-.64,.002);on(4.9,PI-.62,-.006)
        Q=A(Q);D_=A(D_);u=np.linspace(0,len(Q)-1,34);I_=lambda q:np.stack([np.interp(u,range(len(q)),q[:,k]) for k in range(3)],1);C_=I_(Q);W_=I_(D_)
        for _ in range(2):C_[1:-1]=(C_[:-2]+C_[1:-1]*2+C_[2:])/4;W_[1:-1]=(W_[:-2]+W_[1:-1]*2+W_[2:])/4
        ribbon(P,'tank',C_,np.interp(u,[0,2,4,5,7,9],[.046,.040,.034,.034,.040,.046]),W_,.006)
'''+s[b:]
open(f,'w',encoding='utf-8').write(s)
f=r'C:\tantoons\studio\tools\make_faces.py';s=open(f,encoding='utf-8').read()
rep("eye=(1.03,1.16,.050)","eye=(.98,.98,.050)");rep("eye=(1.06,1.36,.058)","eye=(1.02,1.18,.056)")
rep('E[\'laugh\']=dict(','E[\'shock\']=dict(eo=1.12,sl=-.12,ir=.80,lk=0,ly=0,sq=-.05,by=-.80,ba=-.40,mw=.62,mo=.42,cl=-.35,cr=-.35,mc=.2,te=0,sk=0,fu=0,sw=0)\nE[\'laugh\']=dict(')
# side line of the nose, as on the sheet
rep(".030,.424)],.011)\")",".030,.424)],.011);line(g,[(.030,.10),(.036,.20,.050,.30,.052,.372)],.010,SH)\")")
open(f,'w',encoding='utf-8').write(s);print('patch4 ok')
