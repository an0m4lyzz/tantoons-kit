import show,cv2,numpy as np,sys   # zoom.py t x y ... : 900x800 crops of the 4K frame
o=[];a=sys.argv[1:]
for k in range(0,len(a),3):
    t,x,y=float(a[k]),int(a[k+1]),int(a[k+2]);o.append(show.frame(t,2160,3840,1)[y:y+800,x:x+900,::-1])
cv2.imwrite('still/e.jpg',np.hstack(o))
