import cv2,numpy as np
I=[cv2.imread(f'/tmp/cast_{k}.png') for k in 'abcd'];cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack(I[:2]),cv2.resize(np.hstack(I[2:]),(1680,840))]),[1,92])
