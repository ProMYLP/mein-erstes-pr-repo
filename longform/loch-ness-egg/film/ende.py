# Pruefen: steckt nach dem letzten Wort noch Sprache in der Aufnahme?
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,sys,numpy as np,scipy.io.wavfile as wf
P=ROOT+'/film/'; sys.path.insert(0,P); from script import S
T={i:t for i,p,t in S}
for i in sys.argv[1:]:
    a=json.load(open(P+f'al/{i}.json')); sr,x=wf.read(P+f'vo/{i}.wav'); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); x=x[a['a']:a['b']]; n=int(.1*sr); e=np.array([np.sqrt((x[k:k+n]**2).mean()) for k in range(0,len(x)-n,n)]); d=np.round(20*np.log10(e/e.max()+1e-6)).astype(int)
    print(i,'Dauer',round(a['dur'],2),'letztes Wort',a['w'][-1],'| letzte 2 s (dB je 0,1 s):',d[-20:].tolist()); print('   Text:',T[i][-90:]); print('   gehoert:',a['heard'][-120:])
