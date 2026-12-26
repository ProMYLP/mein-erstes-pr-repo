# Schule bei Nacht: aus dem gemalten Tagbild (dunkelblau, Fenster und Tuer leuchten, Sterne)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image,ImageFilter,ImageDraw
P=ROOT+'/film/bg/'; im=Image.open(P+'schule.png').convert('RGB'); W,H=im.size; a=np.asarray(im,dtype=np.float32)/255; s=W/1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=xx/s; Y=yy/s; r,g,b=a[...,0],a[...,1],a[...,2]; L=a@np.array([.3,.59,.11],dtype=np.float32)
blur=lambda m,k:np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(k)),dtype=np.float32)/255
def feld(l):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for q in l: d.polygon([(int(x*s),int(y*s)) for x,y in q],fill=255)
    return np.asarray(m,dtype=np.float32)/255
kasten=lambda x,y,x2,y2:[(x,y),(x2,y),(x2,y2),(x,y2)]
him=((b>r+.06)&(b>.62)&(Y<168)&(X>380)&(X<1560)).astype(np.float32); dach=feld([[(974,34),(690,240),(690,290),(1262,290),(1262,240)]]); wol=((L>.74)&(Y<161)&(X>400)&(X<1540)).astype(np.float32)*(1-dach); him=np.clip(blur(np.maximum(him*(1-dach),wol),1.2)*1.25,0,1)
fen=feld([kasten(270,392,468,628),kasten(536,392,656,628),kasten(1306,392,1416,628),kasten(1480,392,1700,632)])*((b>r+.015)&(L>.30)).astype(np.float32); fen=blur(fen,1)
tuer=feld([[(972,408),(1072,408),(1072,718),(972,718)]])*((r>.75)&(g>.6)).astype(np.float32); tuer=blur(tuer,1.2); uhr=((X-974)**2+(Y-238)**2<70**2).astype(np.float32)
z=a*.62+L[...,None]*.38; n=z*np.array([.30,.38,.70],dtype=np.float32)+np.array([.010,.016,.05],dtype=np.float32)
gl=np.exp(-(((X-985)/520)**2+((Y-690)/330)**2)); gw=np.clip(blur(fen,26)*2.2,0,1); n=n*(1+gl[...,None]*np.array([1.9,1.35,.35],dtype=np.float32)+gw[...,None]*np.array([1.5,1.0,.15],dtype=np.float32))
n=n*(1-uhr[...,None]*.55)+a*uhr[...,None]*.42
sky=np.stack([.05+.06*Y/170,.09+.12*Y/170,.26+.22*Y/170],-1); rg=np.random.RandomState(5)
for _ in range(70):
    x,y=rg.uniform(380,1560),rg.uniform(6,160); k=rg.uniform(.7,1.9); sky+=np.exp(-(((X-x)**2+(Y-y)**2)/(2*k*k)))[...,None]*rg.uniform(.35,.9)
n=n*(1-him[...,None])+sky*him[...,None]
n=n*(1-fen[...,None])+(np.array([1.0,.80,.36],dtype=np.float32)*(.55+.55*L[...,None]))*fen[...,None]; n=n*(1-tuer[...,None])+np.clip(a*1.04,0,1)*tuer[...,None]
v=1-.30*np.clip(((X/1920-.5)**2*1.4+(Y/1080-.55)**2*1.2)*2.2,0,1); n*=v[...,None]
Image.fromarray((np.clip(n,0,1)*255).astype('uint8')).save(P+'schule_nacht.png'); print('ok',n.mean())
