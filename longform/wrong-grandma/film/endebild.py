# v_ende: gemaltes Kind aus der Haustuer nehmen (dort steht im Film meine gezeichnete, grosse "du"-Figur)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image,ImageFilter
P=ROOT+'/film/'; im=Image.open(P+'voll/v_ende_7.png').convert('RGB'); a=np.asarray(im,dtype=np.float32).copy(); W,H=im.size; f=W/1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=xx/f; Y=yy/f
col=lambda x,y,r=5:np.median(a[int((y-r)*f):int((y+r)*f)+1,int((x-r)*f):int((x+r)*f)+1].reshape(-1,3),0)
li,re,bo=col(1266,850),col(1424,850),col(1428,962); mask=((X>1276)&(X<1421)&(Y>664)&(Y<979)).astype(np.float32)
fl=np.where(X<1337,965-(X-1252)*(19/85),946-(X-1337)*(14/108)); neu=np.where((X<1337)[...,None],li,re); neu=np.where((Y>fl)[...,None],bo,neu)
m=np.asarray(Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)),dtype=np.float32)[...,None]/255; a=a*(1-m)+neu*m
Image.fromarray(np.clip(a,0,255).astype('uint8')).save(P+'bg/v_ende.png'); print(li,re,bo)
