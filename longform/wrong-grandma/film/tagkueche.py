# Tag-Kueche ohne Regenstriche: Zeichnung aus dem Abendbild, nur Licht und Farben aus dem Tagbild (Guided Filter mit Farbbild als Fuehrung)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image; from scipy.ndimage import uniform_filter
P=ROOT+'/film/'; I=np.asarray(Image.open(P+'bg/kueche.png').convert('RGB'),dtype=np.float64)/255; p=np.asarray(Image.open(P+'alt/kueche_tag_v2.png').convert('RGB'),dtype=np.float64)/255
def gf(I,p,r,eps):
    b=lambda x:uniform_filter(x,size=(2*r+1,2*r+1),mode='reflect'); mI=np.stack([b(I[...,i]) for i in range(3)],-1); S=np.empty(I.shape[:2]+(3,3))
    for i in range(3):
        for j in range(3): S[...,i,j]=b(I[...,i]*I[...,j])-mI[...,i]*mI[...,j]+(eps if i==j else 0)
    Si=np.linalg.inv(S); out=np.empty_like(p)
    for c in range(3):
        mp=b(p[...,c]); cov=np.stack([b(I[...,i]*p[...,c])-mI[...,i]*mp for i in range(3)],-1); A=np.einsum('...ij,...j->...i',Si,cov); B=mp-(A*mI).sum(-1); out[...,c]=sum(b(A[...,i])*I[...,i] for i in range(3))+b(B)
    return out
o=gf(I,p,9,.0012); H,W=o.shape[:2]; yy,xx=np.mgrid[0:H,0:W]*1920/W; m=np.clip(1.9-np.maximum(abs(xx-428)/42,abs(yy-300)/62)*1.4,0,1)[...,None]; o=o*(1-m)+p*m  # Wandlampe gibt es nur im Abendbild
Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save(P+'bg/kueche_tag.png'); print('ok',o.mean(),p.mean())
