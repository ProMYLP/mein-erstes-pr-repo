# Einzelne Aufnahmen noch einmal hoeren, mit Stille davor und dahinter:  nochmal.py <datei.wav> ...
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,numpy as np,scipy.io.wavfile as wf
P=ROOT+'/'; F=[os.path.abspath(f) for f in sys.argv[1:]]; os.chdir(P+'tts'); sys.path[:0]=[P+'tts']; import asr
for f in F:
    sr,x=wf.read(f); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); x=np.concatenate([np.zeros(int(.5*sr),np.float32),x,np.zeros(int(1.2*sr),np.float32)])
    s=asr.hear(x,sr); print(os.path.basename(f),round(len(x)/sr-1.7,2),'|',' '.join(t.text.strip() for t in s),'|',[(v.word.strip(),round(v.start-.7,2),round(v.end-.7,2),round(v.probability,2)) for t in s for v in t.words][-6:],flush=True)
