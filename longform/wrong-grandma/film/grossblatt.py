# grossblatt.py <video.mp4> <ziel-anfang> <anteil> [auslassen,...]  ein grosses Bild je Einstellung aus dem fertigen Video, 24 je Blatt
import sys,os,json,subprocess,io; from PIL import Image,ImageDraw; from concurrent.futures import ThreadPoolExecutor as TP
P=os.path.dirname(os.path.abspath(__file__))+'/'; v,z=sys.argv[1:3]; fr=float(sys.argv[3]); weg=set((sys.argv[4] if len(sys.argv)>4 else '').split(',')); I=[s for s in json.load(open(P+'web/shots.json')) if s['at'] not in weg]; W,H,C=474,267,4
def g(s):
    t=(s['f0']+(s['f1']-s['f0'])*fr)/30; b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf',f'scale={W}:{H}','-f','image2pipe','-c:v','mjpeg','-q:v','3','-threads','1','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB',(W,H),'red')
with TP(4) as x: B=list(x.map(g,I))
n=24
for k in range(0,len(I),n):
    q=range(k,min(k+n,len(I))); o=Image.new('RGB',(C*(W+3),((len(q)+C-1)//C)*(H+15)),'white'); d=ImageDraw.Draw(o)
    for j,i in enumerate(q): x0,y0=(j%C)*(W+3),(j//C)*(H+15); o.paste(B[i],(x0,y0)); t=I[i]['f0']/30; d.text((x0+2,y0+H+2),f"{I[i]['at']}  {int(t//60)}:{t%60:04.1f}",fill='black')
    o.save(f'{z}{k//n}.jpg',quality=88)
print(len(I),'Bilder',-(-len(I)//n),'Blaetter')
