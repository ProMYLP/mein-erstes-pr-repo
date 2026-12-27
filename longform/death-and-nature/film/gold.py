# gruen -> herbstgold:  gold.py ein.png aus.png [nacht]   (Gegenstueck zu gruen.py)
import sys,numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter
a,b=sys.argv[1:3]; x=np.asarray(Image.open(a).convert('RGB')).astype(np.float32)/255; mx=x.max(2); mn=x.min(2); d=mx-mn+1e-6; r,g,bl=x[...,0],x[...,1],x[...,2]
h=np.where(mx==r,((g-bl)/d)%6,np.where(mx==g,(bl-r)/d+2,(r-g)/d+4))*60; s=d/(mx+1e-6); H,W=mx.shape
m=((h>62)&(h<175)&(s>.16)).astype(np.float32); w=np.clip(gaussian_filter(m,.8),0,1)
# Farbton je nach Ort zwischen goldgelb und rotorange, in weichen Flecken; dunkles Gruen wird roetlicher
R=np.random.default_rng(3); n=gaussian_filter(R.standard_normal((H,W)).astype(np.float32),34); n/=n.std(); n2=gaussian_filter(R.standard_normal((H,W)).astype(np.float32),9); n2/=n2.std()
nh=np.clip(34+9*n+4*n2-26*np.clip(.55-mx,0,.5),10,50)/60; v=np.clip(mx*1.24+.05,0,1); ss=np.clip(s*1.12,0,.96); c=v*ss; X=c*(1-abs(nh%2-1)); m0=v-c
o=np.stack([c+m0,X+m0,m0],2); y=x*(1-w[...,None])+o*w[...,None]
if len(sys.argv)>3:   # gelber Himmel -> tiefblaue Nacht (nur sehr helle, ungesaettigt gelbe Flaeche oberhalb der Wiese)
    yy=np.arange(H)[:,None]/H; sky=((h>38)&(h<64)&(mx>.80)&(s<.62)&(s>.05)&(yy<.80)).astype(np.float32); sky=np.clip(gaussian_filter(sky,1.0),0,1); hell=((mx>.93)&(s<.22)).astype(np.float32)*sky
    tief=np.stack([.07+.10*yy*np.ones((H,W)),.11+.17*yy*np.ones((H,W)),.33+.27*yy*np.ones((H,W))],2); wol=np.stack([np.full((H,W),.30),np.full((H,W),.38),np.full((H,W),.62)],2); hell=gaussian_filter(hell,.8)[...,None]; nacht=tief*(1-hell)+wol*hell; y=y*(1-sky[...,None])+nacht*sky[...,None]
Image.fromarray((np.clip(y,0,1)*255+.5).astype(np.uint8)).save(b)
