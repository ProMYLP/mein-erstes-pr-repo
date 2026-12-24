# Der Festtisch bekommt rundherum mehr Holz, damit die Kamera jedes Essen in die Mitte nehmen kann (Schrift oben, Wort unten)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image, ImageFilter
K=ROOT+'/kurz/'; a=np.asarray(Image.open(K+'bgx/feast.jpg').convert('RGB')).astype(np.float32); h,w=a.shape[:2]; L=288; T=560; U=464; rs=np.random.default_rng(3)
def streck(rows,n):                        # Streifen (k,w,3) auf n Zeilen: die Maserung laeuft senkrecht, darum weich strecken und feines Korn dazu
    k=len(rows); im=Image.fromarray(np.clip(rows,0,255).astype(np.uint8)).resize((rows.shape[1],n),Image.BICUBIC); o=np.asarray(im.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32); g=rs.normal(0,1,(n,rows.shape[1])); g=(g+np.roll(g,1,0)+np.roll(g,2,0))/1.7; return o+g[...,None]*3.2
oben=streck(a[4:60],T); q=a[4:60][::-1]; q=q*(a[-24:-4].mean((0,1))/q.mean((0,1))*1.03); unten=streck(q,U+110); f=np.linspace(0,1,110)[:,None,None]; f=f*f*(3-2*f); a=a.copy(); a[-110:]=a[-110:]*(1-f)+unten[:110]*f; m=np.vstack([oben,a,unten[110:]])
for y in (T,):                          # Naht weich machen
    for i in range(24): q=i/24*.5+.5; m[y-i-1]=m[y-i-1]*q+m[min(len(m)-1,y+i)]*(1-q)
li=m[:,4:56]; re=m[:,-56:-4]; sp=lambda s,flip: np.concatenate([s[:,::-1],s,s[:,::-1],s,s[:,::-1],s],1)
l=sp(li,0)[:,-L:]; l=np.concatenate([li[:,::-1]]*0+[l],1); r=np.concatenate([re[:,::-1],re,re[:,::-1],re,re[:,::-1],re],1)[:,:L]
l=np.concatenate([li,li[:,::-1],li,li[:,::-1],li,li[:,::-1]],1)[:,-L:]
o=np.concatenate([l,m,r],1); Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(K+'bgx/tisch.jpg',quality=94); print(o.shape)
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).resize((576,1024)).save(K+'bg/tisch.png')
