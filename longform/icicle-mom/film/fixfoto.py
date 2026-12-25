# Kleine Reparaturen an gemalten Bildern (Farben und Flecken), danach Fotos nach bg/ kopieren.  python3 fixfoto.py
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import os,shutil,numpy as np; from PIL import Image,ImageFilter
P=ROOT+'/'; F=P+'film/foto/'; B=P+'film/bg/'
def hsv(a):
    a=a/255.; mx=a.max(2); mn=a.min(2); d=mx-mn+1e-9; r,g,b=a[...,0],a[...,1],a[...,2]; h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60; return h,np.where(mx>0,d/(mx+1e-9),0),mx
def rgb(h,s,v):
    h=(h%360)/60; i=np.floor(h).astype(int); f=h-i; p,q,t=v*(1-s),v*(1-s*f),v*(1-s*(1-f)); i%=6; ch=lambda *x: np.choose(i,x); return np.stack([ch(v,q,p,p,t,v),ch(t,v,v,q,p,p),ch(p,p,t,v,v,q)],2)*255
soft=lambda m,r=1.2: np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
def recolor(a,box,cond,fn,r=1.2):      # nur im Rechteck, nur wo cond(h,s,v) gilt
    x0,y0,x1,y1=box; q=a[y0:y1,x0:x1]; h,s,v=hsv(q); m=soft(cond(h,s,v),r)[...,None]; a[y0:y1,x0:x1]=q*(1-m)+rgb(*fn(h,s,v))*m
lade=lambda f: np.asarray(Image.open(f).convert('RGB')).astype(np.float32).copy()
def speichere(a,f): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f); print(os.path.basename(f),'ok',flush=True)
rot=lambda h,s,v: ((h>342)|(h<14))&(s>.55)&(v>.25)
# Eiswagen: das Kind links im roten Pulli saehe aus wie "du" -> violetter Pulli
a=lade(F+'wagen_7.png'); recolor(a,(296,452,404,540),rot,lambda h,s,v: (h*0+268,s*.72,v)); speichere(a,B+'f_wagen.png')
# Hochzeit: Papas rote Augen -> dunkelbraun
a=lade(F+'hochzeit_7.png'); [recolor(a,b_,lambda h,s,v: ((h>318)|(h<24))&(s>.24)&(v<.99),lambda h,s,v: (h*0+22,s*.7,v*.40),.7) for b_ in ((727,205,741,223),(774,196,793,211))]; speichere(a,B+'f_hochzeit.png')
for n in ('schnee','eimer','rennen','klein','familie'): shutil.copy(F+n+'_7.png',B+'f_'+n+'.png')
for n,q in (('tuer','tuer_7'),('eis','eis_7'),('pfann','tuer2_7')): shutil.copy(P+f'ideen/vs/{q}.png',B+'f_'+n+'.png')
if os.path.exists(F+'umarmung_neu.png'): shutil.copy(F+'umarmung_neu.png',B+'f_umarmung.png')
# Kueche am Abend: Schneeflocken auf der Zimmerwand wegnehmen (nur kleine helle Punkte, Lampe bleibt)
k=B+'kitchen_eve.png'; o=F+'kitchen_eve_roh.png'
if not os.path.exists(o): shutil.copy(k,o)
a=lade(o); x0,y0,x1,y1=552,72,1031,521; q=a[y0:y1,x0:x1].copy(); im=Image.fromarray(q.astype(np.uint8)); m=np.asarray(im.filter(ImageFilter.MedianFilter(25))).astype(np.float32); d=np.abs(q-m).max(2)>13; d=np.asarray(Image.fromarray((d*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)))>0
yy,xx=np.mgrid[y0:y1,x0:x1]; d&=~((xx>575)&(xx<735)&(yy<206)); d&=(xx>556)&(xx<1026)&(yy>76)&(yy<516); w=soft(d,1.)[...,None]; q=q*(1-w)+(m+np.random.default_rng(3).normal(0,2.2,m.shape[:2])[...,None])*w; a[y0:y1,x0:x1]=q
for cx,cy in ((613,100),(719,110),(729,199)):
    d_=-18 if cx<700 else 18; p_=a[cy-7:cy+8,cx-7+d_:cx+8+d_].copy(); r_=a[cy-10:cy+11,cx-10:cx+11]; rg=np.concatenate([r_[:3].reshape(-1,3),r_[-3:].reshape(-1,3),r_[:,:3].reshape(-1,3),r_[:,-3:].reshape(-1,3)]); p_+=np.median(rg,0)-np.median(p_.reshape(-1,3),0); yy_,xx_=np.mgrid[-7:8,-7:8]; w_=np.clip((8-np.hypot(yy_,xx_))/3,0,1)[...,None]; a[cy-7:cy+8,cx-7:cx+8]=a[cy-7:cy+8,cx-7:cx+8]*(1-w_)+p_*w_
speichere(a,k)
# Sturm-Zimmer: gemalter Schnee lag auch im Zimmer -> altes Zimmer nehmen und nur die beiden Scheiben aus dem neuen Bild einsetzen
k=B+'bedroom_storm.png'; o=F+'bedroom_storm_roh.png'
if not os.path.exists(o): shutil.copy(k,o)
a=lade(B+'bedroom.png'); s=lade(o)
for x0,y0,x1,y1 in ((504,96,640,349),(668,96,798,349)): a[y0:y1,x0:x1]=s[y0:y1,x0:x1]
a*=np.array([.84,.88,.95],np.float32); speichere(a,k)
