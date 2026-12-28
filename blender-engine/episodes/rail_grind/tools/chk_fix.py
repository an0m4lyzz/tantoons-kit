import cv2,numpy as np,os
os.chdir('C:/tantoons/studio/rail_grind');v=cv2.VideoCapture('out/Tantoons_The_Rail_Grind.mp4');W=[509,510,511,512,513,514,515,2084,2085,2086,2087,2088,2089,2094];T=[];i=0
while i<=2094:
    v.grab()
    if i in W:
        q=cv2.resize(v.retrieve()[1],(270,480),interpolation=cv2.INTER_AREA);cv2.putText(q,f'F{i}',(6,22),0,.6,(0,0,0),4);cv2.putText(q,f'F{i}',(6,22),0,.6,(255,255,255),1);T.append(q)
    i+=1
cv2.imwrite('still/final_fix.jpg',np.vstack([np.hstack(T[:7]),np.hstack(T[7:])]),[1,92])
