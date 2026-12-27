# macht aus Herbstbaeumen (orange/gelb) sommergruene:  gruen.py ein.png aus.png [x0 x1 ...] ; nur Farbtoene 14..52 Grad mit genug Saettigung
import sys,numpy as np; from PIL import Image; import colorsys
a,b=sys.argv[1:3]; im=Image.open(a).convert('RGB'); x=np.asarray(im).astype(np.float32)/255; mx=x.max(2); mn=x.min(2); d=mx-mn+1e-6; r,g,bl=x[...,0],x[...,1],x[...,2]
h=np.where(mx==r,((g-bl)/d)%6,np.where(mx==g,(bl-r)/d+2,(r-g)/d+4))*60; s=d/(mx+1e-6); m=(h>float(sys.argv[3]) )&(h<float(sys.argv[4]))&(s>float(sys.argv[5]))&(mx>.18)
if len(sys.argv)>6:
    M=np.zeros_like(m); H,W=m.shape
    for q in sys.argv[6:]: x0,y0,x1,y1=[float(v) for v in q.split(',')]; M[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]=1
    m&=M.astype(bool)
from scipy.ndimage import gaussian_filter; w=np.clip(gaussian_filter(m.astype(np.float32),.8),0,1)[...,None]
import os; Z=float(os.environ.get("ZIEL","92")); nh=(Z+(h-30)*.7)/60; v=mx*.86; ss=np.clip(s*.78,0,1); c=v*ss; X=c*(1-np.abs(nh%2-1)); m0=v-c; z=np.zeros_like(c); i=nh.astype(int)
R=np.select([i==0,i==1,i==2,i==3,i==4],[c,X,z,z,X],c); Gg=np.select([i==0,i==1,i==2,i==3,i==4],[X,c,c,X,z],z); B=np.select([i==0,i==1,i==2,i==3,i==4],[z,z,X,c,c],X); n=np.stack([R+m0,Gg+m0,B+m0],2)
Image.fromarray((np.clip(x*(1-w)+n*w,0,1)*255+.5).astype(np.uint8)).save(b)
