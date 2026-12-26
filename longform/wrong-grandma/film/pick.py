import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,glob,numpy as np,scipy.io.wavfile as wf
P=ROOT+'/'; os.chdir(P+'tts'); sys.path[:0]=[P+'tts']; import asr
for f in sorted(glob.glob(P+'film/vo2/*.wav')):
    sr,x=wf.read(f); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')); th=max(.004,e.max()*.018); q=np.where(e>th)[0]; a,b=max(0,q[0]-700),min(len(x),q[-1]+2400); s=asr.hear(x[a:b],sr); w=[(v.word.strip(),round(v.start-.2,2)) for t in s for v in t.words]; run=0; sil=[]
    for i,v in enumerate(e[a:b:240]):
        if v<th: run+=1
        else:
            if run>18: sil.append((round((i-run)*.01,2),round(run*.01,2)))
            run=0
    print(os.path.basename(f),round((b-a)/sr,2),'s Pausen',sil,'|',' '.join(t.text.strip() for t in s),flush=True)
