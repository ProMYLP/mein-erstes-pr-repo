# Weiden und Buesche am Ufer sind im gemalten Bild fast weiss: nachtgruen einfaerben (nur helle, farblose Stellen; Himmel, Mond und Sterne bleiben)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image,ImageDraw,ImageFilter
P=ROOT+'/film/'; im=Image.open(P+'alt/fluss_u_weiss.png').convert('RGB'); a=np.asarray(im,dtype=np.float32); W,H=im.size; s=W/1920; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=xx/s; Y=yy/s
M=Image.new('L',(W,H),0); d=ImageDraw.Draw(M)
for p in ([(105,600),(120,360),(250,240),(420,270),(560,215),(720,240),(860,400),(860,600)],[(1105,600),(1105,400),(1180,300),(1260,210),(1400,160),(1540,110),(1720,180),(1860,340),(1880,600)]): d.polygon([(int(x*s),int(y*s)) for x,y in p],fill=255)
M=np.asarray(M.filter(ImageFilter.GaussianBlur(3)),dtype=np.float32)/255; unten=np.clip((Y-430)/14,0,1)*(Y<604); M=np.maximum(M,unten)
mn,mx=a.min(2),a.max(2); sat=(mx-mn)/np.maximum(mx,1); w=np.clip((mn-112)/34,0,1)*np.clip((.235-sat)/.05,0,1)*M
w=np.asarray(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.8)),dtype=np.float32)/255
L=a.mean(2)/215; fern=np.clip((Y-520)/40,0,1)*(1-np.clip(np.abs(L-1.02)*0,0,1)); neu=np.stack([L**1.6*62,L**1.6*112,L**1.6*108],-1); o=a*(1-w[...,None])+neu*w[...,None]
Image.fromarray(np.clip(o,0,255).astype('uint8')).save(P+'bg/fluss_u.png'); print('ok',w.mean())
