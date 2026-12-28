# measures rendered face colour against the brief's skin hex, for both characters
import sys,os
os.chdir(r'C:\tantoons\studio\rail_grind');sys.path.insert(0,'.')
from look import *
t=atlas(E['focus'],E['focus'])
print('texture cheek  K',t[int(1050*.60),int(720*.72)],' V',t[int(1050*.60),720+int(720*.72)])
for F_,b,n in((KAEL[0],base,'K'),(VEX[1,0],vb,'V')):
    f=Frame();G,L=F_.pose(rig.pose(**b));[f.add(m) for m in L];z=G['hc'][2];r=F_.cfg['head'];h=[m for m in L if m.M[0]==MN['kface' if n=='K' else 'vface']][0]
    print(n,'uv range',h.UV.min(0),h.UV.max(0),'mean normal y on the face side',round(float(h.N[h.P[:,1]<-r*.3][:,1].mean()),2))
    im=draw(f,camera((0,-6,z),(0,0,z),4.),lt(focus=(0,0,z),shadow=.6),t,540,960)
    for x,y in((-.35,-.35),(.35,-.35),(0.,-.62)):k=960/2/(6*np.tan(np.radians(2.)));print('  ',(x,y),im[int(480-y*r*k),int(270+x*r*k)],end='')
    print()
