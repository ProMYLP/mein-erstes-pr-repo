# segsheet.py <ziel.jpg> [anteil] [max]   ein Bild aus jedem neuen fertigen Stueck in seg/ (merkt sich, was schon gezeigt wurde)
import sys,os,json,subprocess,io; from PIL import Image,ImageDraw,ImageFont
P=os.path.dirname(os.path.abspath(__file__))+'/web/'; fr=float(sys.argv[2]) if len(sys.argv)>2 else .6; mx=int(sys.argv[3]) if len(sys.argv)>3 else 40; M=P+'seg/_gesehen.json'; seen=json.load(open(M)) if os.path.exists(M) else {}
I=json.load(open(P+'shots.json')); nm=lambda a:a.replace(':','_').replace('>','n').replace('+','p'); T=[]
for s in I:
    f=P+f"seg/{nm(s['at'])}.mp4"; j=f[:-3]+'json'
    if not(os.path.exists(f) and os.path.exists(j)) or json.load(open(j)).get('len')!=s['f1']-s['f0']: continue
    k=str(int(os.path.getmtime(f)))
    if seen.get(s['at'])==k: continue
    t=(s['f1']-s['f0'])/30*fr; b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=372:-2','-f','image2pipe','-c:v','mjpeg','-q:v','3','-threads','1','-'],capture_output=True).stdout
    T.append((s['at'],Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB',(372,209),'red'))); seen[s['at']]=k
    if len(T)>=mx: break
o=Image.new('RGB',(1880,((len(T)+4)//5)*226),'white'); d=ImageDraw.Draw(o)
for i,(a,im) in enumerate(T): o.paste(im,((i%5)*376,(i//5)*226)); d.text(((i%5)*376+3,(i//5)*226+210),a,fill='black')
o.save(sys.argv[1],quality=86); json.dump(seen,open(M,'w')); print(len(T),'Stuecke',' '.join(a for a,_ in T))
