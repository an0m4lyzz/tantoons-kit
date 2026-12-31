exec(open('hero.py').read());exec(open('a_cast.py').read());exec(open('a_fall.py').read());exec(open('b_cast.py').read())
if os.path.exists('c_cast.py'):exec(open('c_cast.py').read())
if os.path.exists('d_cast.py'):exec(open('d_cast.py').read())
exec(open('view.py').read())
a=sys.argv
def chk(k,w,a0,hits,strikes=(),skid=(),air=()):P_=_PB[k];s=lambda L:tuple((x[0]-a0,)+tuple(x[1:]) for x in L);an.check(P_,w,CFG[w],cuts=(),hits=[h-a0 for h in hits],skid=tuple((x-a0,y-a0) for x,y in skid),air=tuple((x-a0,y-a0) for x,y in air),strikes=s(strikes),t0=a0)
if a[1]=='check':
    if 'B' in a[2]:vbB(15.);chk('vB','V',TB0,VHB_,((H1,'R'),(H2,'L'),(H4,'R'),(H5,'L'),(TPU,'R')));rbB(15.);chk('rB','R',TB0,RHB_,((H3,'R'),(TGR,'R')),((H2,H2+.2),(H5,13.65),(TPU,17.1)))
    if 'C' in a[2]:vbC(25.);chk('vC','V',TC0-.1,HVC,((20.72,'R'),(D2,'L')));rbC(25.);chk('rC','R',TC0-.1,HRC,(),((20.6,21.4),(24.3,24.7)),(AIRC[0],))
else:
    RP=globals()[a[3]] if a[3]!='-' else None;VP=globals()[a[4]] if a[4]!='-' else None;XS=lambda t:dict(sword=sword(t),pa='broken',dgR='full' if t<15.5 else 'half',th='whole' if t<TBU+1.2 else 'broken')
    bench(a[2],*map(float,a[5:8]),int(a[8]),a[9],int(a[10]))
