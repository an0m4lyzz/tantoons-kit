exec(open('film.py').read().split("if __name__")[0]);warm();o=[]
def ad(w,F,a0,a1):
    for L,j in(('L',2),('R',3)):
        for i in range(1,len(F.o)):
            a,b=F.o[i-1],F.o[i];t=F.t0+i/60
            if a and b and a[j]>0 and b[j]==0 and a0<t<a1:o.append((round(t,3),w,L))
ad('V',VF,2.7,TB0);ad('V',vfb(),TB0,TC0);ad('V',vfc(),TC0,33.2);ad('R',rfeet2(),6.9,TB0);ad('R',rfb(),TB0,TPU);ad('R',rfc(),TC0,33.9);rEN(40.);ad('R',_FE[0],WK1,42.5)
q=[t for t in np.arange(WK0,WK1,1/120) if int(wph(t))!=int(wph(t-1/120))];o+=[(round(float(t),3),'R','L') for t in q]
o.sort();json.dump(o,open('audio/steps.json','w'));print('ttr',ttr(),len(o));print('V',[x[0] for x in o if x[1]=='V']);print('R',[x[0] for x in o if x[1]=='R'])
