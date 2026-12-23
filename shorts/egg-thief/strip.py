# strip.py ziel.jpg von bis [spalten] [breite]  -> Bewegungsstreifen aus prev/ (8 Bilder je Sekunde)
import sys; from PIL import Image, ImageDraw; import os
o,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=int(sys.argv[4]) if len(sys.argv)>4 else 16; w=int(sys.argv[5]) if len(sys.argv)>5 else 122
I=[i for i in range(round(a*8),round(b*8)) if os.path.exists(f'prev/{i:05d}.jpg')]; h=round(w*16/9); r=(len(I)+c-1)//c; S=Image.new('RGB',(c*w,r*h))
for k,i in enumerate(I): S.paste(Image.open(f'prev/{i:05d}.jpg').convert('RGB').resize((w,h),Image.LANCZOS),((k%c)*w,(k//c)*h)); ImageDraw.Draw(S).text(((k%c)*w+3,(k//c)*h+2),f'{i/8:.2f}',fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
S.save(o,quality=86); print(len(I),S.size)
