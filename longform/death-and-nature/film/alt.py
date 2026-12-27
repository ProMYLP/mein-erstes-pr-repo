import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; from PIL import Image,ImageDraw
P=ROOT+'/'; L=sys.argv[2:]; n=7; W,H=300,169; R=(len(L)+n-1)//n; im=Image.new('RGB',(n*(W+4),R*(H+20)),(17,17,17)); d=ImageDraw.Draw(im)
for i,k in enumerate(L):
    a,b=k.split('/'); p=Image.open(P+f'{a}/bg/{b}.png').convert('RGB').resize((W,H)); x,y=(i%n)*(W+4),(i//n)*(H+20); im.paste(p,(x,y)); d.text((x+4,y+H+4),k,fill=(255,255,255))
im.save(sys.argv[1],quality=86); print(im.size)
