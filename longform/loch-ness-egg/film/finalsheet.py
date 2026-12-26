# finalsheet.py <video.mp4> <ziel-anfang> [anteil]   ein Bild je Einstellung direkt aus dem fertigen Video, 4 Uebersichten
import sys,os,json,subprocess,io; from PIL import Image,ImageDraw; from concurrent.futures import ThreadPoolExecutor as TP
P=os.path.dirname(os.path.abspath(__file__))+'/'; v,z=sys.argv[1:3]; fr=float(sys.argv[3]) if len(sys.argv)>3 else .7; I=json.load(open(P+'web/shots.json')); W,H,C=266,150,7
def g(s):
    t=(s['f0']+(s['f1']-s['f0'])*fr)/30; b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf',f'scale={W}:{H}','-f','image2pipe','-c:v','mjpeg','-q:v','3','-threads','1','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB',(W,H),'red')
with TP(4) as x: B=list(x.map(g,I))
n=56
for k in range(0,len(I),n):
    q=range(k,min(k+n,len(I))); o=Image.new('RGB',(C*(W+2),((len(q)+C-1)//C)*(H+15)),'white'); d=ImageDraw.Draw(o)
    for j,i in enumerate(q): x0,y0=(j%C)*(W+2),(j//C)*(H+15); o.paste(B[i],(x0,y0)); t=I[i]['f0']/30; d.text((x0+2,y0+H+2),f"{i} {I[i]['at']}  {int(t//60)}:{t%60:04.1f}",fill='black')
    o.save(f'{z}{k//n}.jpg',quality=88)
print(len(I),'Bilder')
