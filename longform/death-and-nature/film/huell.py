# Huellkurve von Aufnahmen: python3 huell.py id ...
import sys,numpy as np; from mixlib import raw,SR
for i in sys.argv[1:]:
    try: x=raw(i)
    except Exception as e: print(i,'fehlt',e); continue
    n=int(.1*SR); m=len(x)//n; r=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)); r=20*np.log10(r/r.max()+1e-6); print(i,'%.1f s'%(len(x)/SR),''.join(' .:-=+*#%@'[int(np.clip((v+45)/45*9,0,9))] for v in r[:160]))
