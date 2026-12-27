# Sucht Spruenge zwischen Bildern, die nicht auf einem Schnitt liegen
import subprocess, json, numpy as np, sys, os, glob
D=os.path.dirname(os.path.abspath(__file__)); n=int(sys.argv[1]) if len(sys.argv)>1 else len(glob.glob(D+'/frames/*.jpg'))
a=int(sys.argv[2]) if len(sys.argv)>2 else 0
raw=subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-start_number',str(a),'-framerate','30','-i',D+'/frames/%05d.jpg','-frames:v',str(n-a),'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.uint8).reshape(-1,96,54).astype(np.float32); d=np.abs(np.diff(x,axis=0)).mean((1,2)); S=json.load(open(D+'/shots.json')); cuts=[s['t']*30 for s in S]
bad=[(i+1+a,round((i+1+a)/30,2),round(float(v),1)) for i,v in enumerate(d) if v>9 and not any(-1.6<i+1+a-c<7 for c in cuts)]
print('Bilder',len(x),'| Schnitt-Sprung im Mittel',round(float(np.mean([d[int(np.ceil(c))-a-1] for c in cuts[1:] if a+1<=np.ceil(c)<len(d)+a])),1),'| normale Bewegung',round(float(np.median(d)),2)); print('Spruenge ausserhalb von Schnitten:',bad[:400]); fr=np.where(d<.02)[0]; print('stehende Bilder:',len(fr))
