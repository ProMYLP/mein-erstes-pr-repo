# gemaltes Bild p_schuh (1440x2560): roter Schuh statt brauner Sandale, Socke ohne Zehennaegel.   python3 flick_schuh.py alt.jpg neu.jpg
# Masse: Ausschnitt ab 640,1560, doppelt gross gezaehlt
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from scipy.interpolate import CubicSpline
im=Image.open(sys.argv[1]).convert('RGB'); A=np.asarray(im).astype(np.float32); H,W=A.shape[:2]
f=lambda L:[(640+x/2,1560+y/2) for x,y in L]
def poly(L,weich=1.0):
    m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in f(L)],fill=255); m=m.resize((W,H),Image.LANCZOS); return np.asarray(m.filter(ImageFilter.GaussianBlur(weich)) if weich else m).astype(np.float32)/255
# 1. Naegel und Kratzer weg: weich aus den hellen Nachbarn fuellen
N=[[(132,440),(165,424),(205,430),(224,455),(205,480),(168,492),(134,486)],[(216,504),(262,490),(296,508),(300,545),(284,566),(236,552),(214,546)],[(335,536),(368,518),(408,534),(414,570),(404,606),(352,604),(334,594)],[(486,506),(510,508),(552,530),(570,560),(566,608),(520,608),(486,596)],[(540,446),(560,424),(600,388),(636,388),(632,404),(588,424),(556,448)],[(674,548),(720,560),(722,600),(690,604),(675,590)]]
M=np.zeros((H,W),bool)
for L in N: M|=poly(L,0)>.5
hell=(A.min(2)>205); B=A.copy(); y0,y1,x0,x1=1700,1900,680,1040; sub=B[y0:y1,x0:x1]; m=M[y0:y1,x0:x1]; q=hell[y0:y1,x0:x1]&~m
idx=nd.distance_transform_edt(~q,return_distances=False,return_indices=True); sub[m]=sub[idx[0],idx[1]][m]
for _ in range(400):
    g=nd.uniform_filter(sub,(3,3,0)); sub[m]=g[m]
    sub[m]=np.maximum(sub[m],225)
B[y0:y1,x0:x1]=sub
# 2. Sandale rot
S=poly([(60,600),(68,570),(115,527),(150,560),(200,580),(262,602),(322,620),(400,650),(475,620),(520,648),(600,650),(665,616),(720,648),(800,642),(860,612),(960,572),(1050,502),(1130,412),(1200,352),(1270,292),(1302,257),(1400,276),(1448,315),(1452,540),(1302,636),(1292,578),(1236,612),(1100,716),(950,803),(760,860),(560,883),(350,873),(180,823),(76,773)],0)
mx=B.max(2); mn=B.min(2); sat=(mx-mn)/np.maximum(mx,1); braun=np.clip((sat-.18)/.14,0,1)*np.clip((mx-26)/30,0,1)*S
v=np.clip(mx/255*1.22,0,1); hl=np.clip((mx/255-.62)/.25,0,1); R=np.stack([v,v*(.15+.30*hl),v*(.19+.22*hl)],2)*255
B=B*(1-braun[...,None])+R*braun[...,None]
im=Image.fromarray(np.clip(B,0,255).astype(np.uint8))
# 3. zwei Zehenlinien sauber nachziehen
K=4; x0,y0=720,1700; w,h=120,190
c=im.crop((x0,y0,x0+w,y0+h)).resize((w*K,h*K),Image.LANCZOS); d=ImageDraw.Draw(c); f=lambda p:((560+p[0]-x0)*K,(1400+p[1]-y0)*K)
def ell(cx,cy,a,b,col): x,y=f((cx,cy)); d.ellipse([x-a*K,y-b*K,x+a*K,y+b*K],fill=col)
for e in ((196,411,8,7),(193,404,7,6),(200,424,9,9)): ell(*e,(251,251,252))
for e in ((254,428,8,8),(252,440,7,8),(252,455,7,7)): ell(*e,(249,249,251))
def kurve(P,r0,r1):
    P=np.array(P,float); t=np.linspace(0,1,len(P)); s=CubicSpline(t,P); 
    for u in np.linspace(0,1,260): x,y=f(s(u)); r=(r0+(r1-r0)*min(1,u*1.6))*K; d.ellipse([x-r,y-r,x+r,y+r],fill=(6,5,6))
kurve([(249,328),(218,368),(190,404),(180,428),(185,458)],.9,2.7); kurve([(307,336),(276,364),(251,398),(243,436),(246,470)],.9,2.7)
im.paste(c.resize((w,h),Image.LANCZOS),(x0,y0)); im.save(sys.argv[2],quality=95,subsampling=0)
