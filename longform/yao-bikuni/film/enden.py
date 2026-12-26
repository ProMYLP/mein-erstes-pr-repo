# Aufnahmen, die am Ende (oder Anfang) hart abgeschnitten klingen koennten
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,sys,glob,os,numpy as np,scipy.io.wavfile as wf
P=ROOT+'/film/'; sys.path.insert(0,P); from script import S
for i,p,t in S:
    sr,x=wf.read(P+f'vo/{i}.wav'); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); m=int(.02*sr); e=np.array([np.sqrt((x[k:k+m]**2).mean()) for k in range(0,len(x)-m+1,m)]); d=20*np.log10(e/e.max()+1e-6); a=json.load(open(P+f'al/{i}.json'))
    end=d[-3:].max(); anf=d[:3].max(); w=a['w'][-1]; rest=a['dur']-w[1]
    if end>-30 or anf>-26 or rest<.03: print(i,'Ende dB',d[-6:].round().astype(int).tolist(),'Anfang',d[:4].round().astype(int).tolist(),'letztes Wort',t.split()[-1],w,'Rest',round(rest,2))
print('geprueft',len(S))
