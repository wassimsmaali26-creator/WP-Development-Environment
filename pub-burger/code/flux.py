import subprocess,numpy as np,cv2
r=subprocess.run(['ffmpeg','-v','error','-i','final5.mp4','-vf','scale=180:320','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout;F=np.frombuffer(r,np.uint8).reshape(-1,320,180)
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST);M=[];H=[]
for a,b in zip(F[:-1],F[1:]):
    f=D.calc(a,b,None);m=np.hypot(f[...,0],f[...,1]);M.append(m.mean());H.append(f[...,0].mean())
M=np.array(M);H=np.array(H);np.save('flux.npy',np.stack([M,H]));s=np.convolve(M,[.25,.5,.25],'same')
for i in range(2,len(s)-2):
    if s[i]==s[max(0,i-5):i+6].max() and s[i]>1.6:print(f'{(i+.5)/24:.2f}:{s[i]:.1f}/{H[i]:+.1f}',end='  ')
