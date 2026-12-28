# the user's front-facing expressions with a grid in face units (x: -.8..8, y: -1.0 up .. 1.15 chin)
import cv2,numpy as np
S=cv2.imread(r'../refs/4dc66b5e-image.jpg');k=S.shape[1]/2576
# name: centre x, eye-line y, chin y in 2576-wide coordinates
R=dict(K_focus=(2317,449,566),K_shock=(1492,429,563),K_angry=(1084,452,575),V_focus=(2316,1107,1213),V_shock=(1492,1077,1213),V_angry=(1082,1112,1230))
def cell(n,W=640):
    cx,ey,cy=R[n];u=(cy-ey)/.94;x0,x1,y0,y1=-.85,.85,-1.05,1.15;H=int(W*(y1-y0)/(x1-x0));M=np.float32([[(x1-x0)*u*k/W,0,(cx+x0*u)*k],[0,(y1-y0)*u*k/H,(ey+(y0-.06)*u)*k]])
    im=cv2.warpAffine(S,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
    for i in range(-8,9):
        x=int((i*.1-x0)/(x1-x0)*W);cv2.line(im,(x,0),(x,H),(0,0,255) if i==0 else (255,160,60),1)
        if i%2==0:cv2.putText(im,f'{i/10:.1f}',(x+2,10),0,.36,(0,0,255),1)
    for i in range(-10,12):
        y=int((i*.1-y0)/(y1-y0)*H);cv2.line(im,(0,y),(W,y),(0,0,255) if i==0 else (255,160,60),1);cv2.putText(im,f'{i/10:.1f}',(2,y-2),0,.36,(0,0,255),1)
    cv2.putText(im,n,(W-110,H-8),0,.5,(0,0,0),1);return im
n=list(R);cv2.imwrite(r'C:\tantoons\studio\temp\gridK.jpg',np.hstack([cell(q) for q in n[:3]]),[1,95]);cv2.imwrite(r'C:\tantoons\studio\temp\gridV.jpg',np.hstack([cell(q) for q in n[3:]]),[1,95]);print('ok',S.shape)
