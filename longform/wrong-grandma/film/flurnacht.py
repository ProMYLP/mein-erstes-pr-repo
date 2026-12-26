# Flur bei Nacht: aus dem gemalten Flur (Lampenlicht herausrechnen, blau abdunkeln, Mondlicht vom Fenster auf die Wand)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image,ImageFilter,ImageDraw
P=ROOT+'/film/bg/'; im=Image.open(P+'flur.png').convert('RGB'); W,H=im.size; a=np.asarray(im,dtype=np.float32)/255
lum=a.mean(2); g=np.asarray(Image.fromarray((lum*255).astype('uint8')).filter(ImageFilter.GaussianBlur(70)),dtype=np.float32)/255
row=g.mean(1,keepdims=True); f=np.clip(row/np.maximum(g,.05),.45,1.9)**.9           # nur waagrecht ausgleichen, oben/unten bleibt der Unterschied
b=np.clip(a*f[...,None],0,1); L=b@np.array([.3,.59,.11],dtype=np.float32)
b=b*.45+L[...,None]*.55                                                              # Farben fast weg
night=b*np.array([.36,.45,.80],dtype=np.float32)*1.02+np.array([.012,.018,.05],dtype=np.float32)
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); s=W/1920                             # Fensterlicht: zwei mal zwei schraege Felder
for i in (0,1):
    for j in (0,1):
        x=1330+i*190+j*46; y=210+j*210; d.polygon([(int(X*s),int(Y*s)) for X,Y in ((x,y),(x+164,y+18),(x+206,y+204),(x+42,y+186))],fill=255)
m=np.asarray(m.filter(ImageFilter.GaussianBlur(5)),dtype=np.float32)/255; m2=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(60)),dtype=np.float32)/255
night=night*(1+m[...,None]*1.15+m2[...,None]*.55)+m[...,None]*np.array([.03,.06,.10],dtype=np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.34*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.2)*2.2,0,1); night*=v[...,None]
Image.fromarray((np.clip(night,0,1)*255).astype('uint8')).save(P+'flur_nacht.png'); print('ok',night.mean())
