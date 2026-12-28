import show,cv2,sys
for a in sys.argv[2:]:
    t=float(a);cv2.imwrite(f'still/{sys.argv[1]}_{a}.jpg',show.frame(t,810,1440,2)[:,:,::-1])
