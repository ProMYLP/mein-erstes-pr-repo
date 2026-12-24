# Aus fertig gerenderten Szenen je ein Bild:  python3 fertigbilder.py <ziel.jpg> <spalten> <breite> <anteil> [von] [bis]
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,glob,subprocess,json; from PIL import Image,ImageDraw,ImageFont; from concurrent.futures import ThreadPoolExecutor
P=ROOT+'/film/'; z,c,w,an=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); a=int(sys.argv[5]) if len(sys.argv)>5 else 0; b=int(sys.argv[6]) if len(sys.argv)>6 else 999
S=[s for s in json.load(open(P+'web/shots.json'))]; S=S['shots'] if isinstance(S,dict) else S
def nm(s): return s['at'].replace(':','_').replace('>','_').replace('-','_').replace('.','_')
F=[(s['at'],p) for s in S for p in glob.glob(P+'web/seg/*.mp4') if 'neu' not in p and os.path.basename(p)[:-4] in (nm(s),s['at'].replace(':','_'))]; print(len(F),'fertige Szenen'); F=F[a:b]
def one(x):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',x[1]],capture_output=True,text=True).stdout); r=subprocess.run(['ffmpeg','-v','error','-ss',f'{d*an:.3f}','-i',x[1],'-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-c:v','mjpeg','-q:v','3','-'],capture_output=True).stdout
    import io; return Image.open(io.BytesIO(r)).convert('RGB')
with ThreadPoolExecutor(2) as ex: I=list(ex.map(one,F))
h=I[0].height+20; o=Image.new('RGB',(c*w,-(-len(I)//c)*h),'white'); d=ImageDraw.Draw(o)
for i,(x,im) in enumerate(zip(F,I)): o.paste(im,(i%c*w,i//c*h)); d.text((i%c*w+6,i//c*h+im.height+4),x[0],fill='black')
o.save(P+z,quality=88); print(z,o.size)
