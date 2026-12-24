# cs.py ziel.jpg spalten breite datei...
import sys; from PIL import Image, ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; I=[Image.open(f).convert('RGB') for f in F]; h=round(I[0].height*w/I[0].width); r=(len(I)+c-1)//c; S=Image.new('RGB',(c*w,r*h))
for k,i in enumerate(I):
    S.paste(i.resize((w,h),Image.LANCZOS),((k%c)*w,(k//c)*h)); ImageDraw.Draw(S).text(((k%c)*w+4,(k//c)*h+3),F[k].split('/')[-1][:-4],fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
S.save(o,quality=88)
