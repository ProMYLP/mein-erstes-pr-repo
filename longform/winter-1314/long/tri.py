# tri.py <ziel.jpg> [max]   drei Bilder (Anfang, Mitte, Ende) aus jedem fertigen Stueck in Filmreihenfolge, merkt sich Gezeigtes
import sys,os,json,subprocess,io; from PIL import Image,ImageDraw; from concurrent.futures import ThreadPoolExecutor as TP
P=os.path.dirname(os.path.abspath(__file__))+'/web/'; mx=int(sys.argv[2]) if len(sys.argv)>2 else 24; M=P+'seg/_tri.json'; seen=json.load(open(M)) if os.path.exists(M) else {}
I=json.load(open(P+'shots.json')); nm=lambda a:a.replace(':','_').replace('>','n').replace('+','p'); W,H=312,176; T=[]
for s in I:
    f=P+f"seg/{nm(s['at'])}.mp4"; j=f[:-3]+'json'
    if not(os.path.exists(f) and os.path.exists(j)) or json.load(open(j)).get('len')!=s['f1']-s['f0']: continue
    k=str(int(os.path.getmtime(f)))
    if seen.get(s['at'])!=k and len(T)<mx: T.append((s,f)); seen[s['at']]=k
def g(a):
    s,f,u=a; b=subprocess.run(['nice','-n','15','ffmpeg','-loglevel','error','-ss',f"{(s['f1']-s['f0'])*u/30:.2f}",'-i',f,'-frames:v','1','-vf',f'scale={W}:{H}','-f','image2pipe','-c:v','mjpeg','-q:v','3','-threads','1','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB',(W,H),'red')
with TP(2) as x: B=list(x.map(g,[(s,f,u) for s,f in T for u in (.16,.52,.93)]))
o=Image.new('RGB',(6*(W+1)+6,((len(T)+1)//2)*(H+13)),'white'); d=ImageDraw.Draw(o)
for i,(s,_) in enumerate(T):
    x0,y0=(i%2)*(3*(W+1)+6),(i//2)*(H+13)
    for q in range(3): o.paste(B[i*3+q],(x0+q*(W+1),y0))
    d.text((x0+2,y0+H+1),s['at'],fill='black')
o.save(sys.argv[1],quality=87); json.dump(seen,open(M,'w')); print(len(T),' '.join(s['at'] for s,_ in T))
