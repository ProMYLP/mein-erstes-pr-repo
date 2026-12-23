# Aussichten in Tueren und Fenstern austauschen: andere Jahreszeit ohne neues Malen.  -> bgfix/
import os,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
P=os.path.dirname(os.path.abspath(__file__))+'/'
def m(sz,polys,cut=(),k=4,bl=.5):
    a=Image.new('L',(sz[0]*k,sz[1]*k)); d=ImageDraw.Draw(a); [d.polygon([(x*k,y*k) for x,y in p],fill=255) for p in polys]; [d.polygon([(x*k,y*k) for x,y in p],fill=0) for p in cut]; return a.resize(sz,Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl))
def put(base,src,box,to,polys,cut=()):     # Ausschnitt box aus src in das Rechteck to einsetzen, nur innerhalb der Oeffnungen
    b=Image.open(P+base).convert('RGB'); s=Image.open(P+src).convert('RGB').crop(box).resize((to[2]-to[0],to[3]-to[1]),Image.LANCZOS); L=b.copy(); L.paste(s,(to[0],to[1])); return Image.composite(L,b,m(b.size,polys,cut))
def tone(im,mul,sat=1.0): a=np.asarray(ImageEnhance.Color(im).enhance(sat)).astype(float)*np.array(mul); return Image.fromarray(a.clip(0,255).astype(np.uint8))
D=[[(462.5,218),(583,218),(583,398),(462.5,398)],[(397.5,219.7),(451,219.7),(451,302),(397.5,302)],[(593.7,219.7),(630,219.7),(630,285.5),(618.7,302),(595,302)]]
V=[[(388.7,133.5),(620.7,133.5),(620.7,397),(388.7,397)]]; pot=[[(384,391),(424,391),(429,401),(384,401)]]
if __name__=='__main__':
    O={'barn_rain':tone(put('bg/barn.png','bgfix/field_rain.png',(560,120,820,320),(394,214,634,400),D),(.80,.82,.88),.85),
       'barn_spring':tone(put('bg/barn.png','bgfix/meadow.png',(150,170,430,387),(394,214,634,400),D),(1.05,1.0,.90),1.08),
       'winspring':tone(put('bg/winopen.png','bgfix/meadow.png',(280,96,536,387),(388,133,621,398),V,pot),(1.2,1.14,1.0),1.05)}
    for n,im in O.items(): im.save(P+f'bgfix/{n}.png'); print(n)
