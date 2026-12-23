# nettoie le grain dans la seule zone 3D de la capture (menus intacts), comme le debruitage d'apercu de Blender
import cv2,numpy as np,sys
for n in sys.argv[1:]:
    x=cv2.imread(f'bl3/brut/{n}.jpg');v=x[66:1290,0:1985].copy();y=cv2.medianBlur(v,3);d=cv2.fastNlMeansDenoisingColored(y,None,7,7,5,15)
    m=np.ones(v.shape[:2],np.float32);m[:110,:420]=0;m[:,:75]=0;m[:260,1880:]=0;m=cv2.GaussianBlur(m,(0,0),6)[...,None];x[66:1290,0:1985]=(d*m+v*(1-m)).astype(np.uint8);cv2.imwrite(f'bl3/lumiere/{n}.jpg',x,[cv2.IMWRITE_JPEG_QUALITY,92])
