# zoom.py out t x y  t x y ... : 900x800 crops of the 4K frame. x y = centre in percent
import show,cv2,numpy as np,sys
o=[];a=sys.argv[2:]
for k in range(0,len(a),3):
    t=float(a[k]);x,y=int(float(a[k+1])*21.6-450),int(float(a[k+2])*38.4-400);x=min(max(0,x),2160-900);y=min(max(0,y),3840-800);o.append(show.frame(t,2160,3840,1)[y:y+800,x:x+900,::-1])
n=4;o+=[o[0]*0]*((-len(o))%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,90])
