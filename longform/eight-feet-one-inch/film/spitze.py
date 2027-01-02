# spitze.py <datei>  groesste Abtastwerte im fertigen Ton (Zeit, dBFS)
import sys,subprocess,numpy as np
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vn','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,dtype=np.float32).reshape(-1,2); a=np.abs(x).max(1); n=4800; m=len(a)//n; b=a[:m*n].reshape(m,n).max(1); o=np.argsort(b)[::-1][:12]
print(sys.argv[1][-22:],'groesste:',' '.join(f'{i*.1:.1f}s:{20*np.log10(b[i]):+.1f}' for i in o),'| ueber 0 dB:',int((a>1).sum()),'Werte')
