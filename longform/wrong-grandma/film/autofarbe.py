# Omas Auto im Flussbild ist mintgruen, nicht rot: nur im Kasten um das Auto umfaerben
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image,ImageFilter
P=ROOT+'/film/'; im=Image.open(P+'voll/v_fluss_7.png').convert('RGB'); a=np.asarray(im,dtype=np.float32); x0,y0,x1,y1=980,356,1094,418
b=a[y0:y1,x0:x1]; R,G,B=b[...,0],b[...,1],b[...,2]; m=((R>G+26)&(R>60)&(G<175)).astype(np.float32); m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)),dtype=np.float32)/255
L=(R*.45+G*.45+B*.1)/130; neu=np.stack([L*118,L*196,L*176],-1); b2=b*(1-m[...,None])+np.clip(neu,0,235)*m[...,None]; a=a.copy(); a[y0:y1,x0:x1]=b2
o=Image.fromarray(np.clip(a,0,255).astype('uint8')); o.save(P+'bg/v_fluss.png'); o.crop((900,300,1200,460)).resize((1200,640),Image.LANCZOS).save(P+'g1.jpg',quality=90)
