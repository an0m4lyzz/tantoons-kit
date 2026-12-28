# floor without rim light, effects recoloured to the obsidian palette, lance reflections in the eyes
d='C:/tantoons/studio/rail_grind/'
def ed(n,L):
    s=open(d+n,encoding='utf-8').read()
    for a,b in L:assert s.count(a)>=1,(n,a[:80]);s=s.replace(a,b)
    open(d+n,'w',encoding='utf-8').write(s)
ed('world.py',[("rim=.12)","rim=0)")])
ed('fx.py',[("from world import Chunks,rocks_,RT,rotv,PB,PA,S0","from world import Chunks,rocks_,RT,rotv"),
 ("EM,EH,VI,VC,WH,CR,AM=L_('#FF5500',1.2),L_('#FFAE00',1.3),L_('#8B5CF6',1.15),L_('#DDD6FE'),A([1.,1,1]),L_('#F0302a'),L_('#FF9E00',1.2);INKC=L_('#0D0D12');DUST=L_('#443936');ASH=L_('#6e6460')",
  "EM,EH,VI,VC,WH,CR,AM=L_('#FF1E42',1.15),L_('#FF9A3C',1.2),L_('#8B5CF6',1.15),L_('#DDD6FE'),A([1.,1,1]),L_('#FF1E42',1.1),L_('#FF9E00',1.2);LI,CY,CD,GO=L_('#A3E635',1.1),L_('#38BDF8',1.1),L_('#0284C7'),L_('#FACC15',1.1);INKC=L_('#0D0D12');DUST=L_('#3a3650');ASH=L_('#5f5a78')"),
 ("mat('du1','#4a4042','#2a2428',rim=.5,recv=0);mat('du2','#5d4f4c','#342b2d',rim=.5,recv=0);mat('du3','#2f2a30','#1b181d',rim=.5,recv=0);","mat('du1','#403c55','#262238',rim=.5,recv=0);mat('du2','#514c6b','#2f2b45',rim=.5,recv=0);mat('du3','#2a2740','#19172a',rim=.5,recv=0);"),
 ("mat('deb','#2a282b','#131215',rim=.40,recv=0);mat('deb2','#3a3739','#1b191c',rim=.40,recv=0);mat('deb3','#1f1d20','#0e0d10',rim=.40,recv=0);mat('deb4','#4a4545','#262325',rim=.30,recv=0)","mat('deb','#262633','#12121a',rim=.40,recv=0,fog=0);mat('deb2','#36364c','#1a1a28',rim=.40,recv=0,fog=0);mat('deb3','#1c1c28','#0d0d14',rim=.40,recv=0,fog=0);mat('deb4','#494766','#24223a',rim=.30,recv=0,fog=0)"),
 ("du1=(L_('#2c272b'),L_('#463d3f')),du2=(L_('#332d30'),L_('#4f4545')),du3=(L_('#1d1a20'),L_('#302a30'))","du1=(L_('#28243a'),L_('#454060')),du2=(L_('#332e49'),L_('#57517a')),du3=(L_('#1a1828'),L_('#2d2944'))"),
 ("(L_('#1b191c'),-.12,2.75),(L_('#272427'),-.10,2.55)","(L_('#15151f'),-.12,2.75),(L_('#20202d'),-.10,2.55)"),
 ("L_('#0b0a0c'),1.,0)","L_('#991B1B') if len(gr)%3 else L_('#0b0a0c'),1.,0)"),("('#3b3638','#141215','#575050')","('#33304a','#12121a','#57517a')"),("np.where((np.arange(n)%2)[:,None]==0,EH,EM),1.,0)\n","np.where((np.arange(n)%2)[:,None]==0,LI,EM),1.,0)\n")])
ed('visage.py',[("fu=0.,bd=0.,bl=0.,lk=0.,ly=0.,fg=0.,cr=0.);d.update(k)","fu=0.,bd=0.,bl=0.,lk=0.,ly=0.,fg=0.,cr=0.,lz=0.);d.update(k)"),
 ("disc(cx+rx*.40,cy-ry*.42,rx*.24,ry*.24);g.set_source_rgb(1,1,1);g.fill();g.restore()","disc(cx+rx*.40,cy-ry*.42,rx*.24,ry*.24);g.set_source_rgb(1,1,1);g.fill()\n        if f['lz']>.02:   # two straight lances mirrored in the iris\n            disc(cx,cy,rx,ry);g.clip();z=(1-f['lz'])*rx*1.6\n            for a_,b_ in((.55,-.30),(-.35,.42)):\n                for w_,c_ in((.034,'#A3E635'),(.024,'#FF1E42'),(.009,'#FFFFFF')):line(g,[(cx+rx*1.3+z,cy+ry*(b_-a_)),(cx-rx*1.3+z,cy+ry*(b_+a_))],w_,hx(c_))\n        g.restore()")])
print('patch10 ok')
