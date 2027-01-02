# Aufnahmen vergleichen: Text verstanden? Tempo, Tonhoehe, Pausen -> al/<id>.json der besten Fassung (oder per Wahl: waehl.py A1=2 ...)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,glob,json,re,numpy as np,scipy.io.wavfile as wf
P=ROOT+'/'; os.chdir(P+'longform/winter-1314/tts'); sys.path[:0]=[P+'longform/winter-1314/tts',P+'portrait']; from zeilen import N; import asr
src=open(P+'longform/winter-1314/long/align.py').read(); a=src.index("NUM={"); b=src.index("t0=time.time(); bad=[]"); exec(src[a:b]); O=P+'portrait/al/'; os.makedirs(O,exist_ok=True)
def f0(x,sr):
    r=[]; n=int(.04*sr)
    for i in range(0,len(x)-2*n,n):
        y=x[i:i+2*n]; 
        if np.sqrt((y**2).mean())<.02: continue
        y=y-y.mean(); c=np.correlate(y,y,'full')[len(y)-1:]; lo,hi=int(sr/260),int(sr/65); k=lo+int(np.argmax(c[lo:hi])); 
        if c[k]>.45*c[0]: r.append(sr/k)
    return np.median(r) if r else 0
def one(i,f):
    t=N[i]; sr,x=wf.read(f); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')); th=max(.004,e.max()*.018); q=np.where(e>th)[0]; a,b=max(0,q[0]-int(.03*sr)),min(len(x),q[-1]+int(.10*sr))
    seg=asr.hear(x[a:b].astype(np.float32),sr); hw=expand([(w.word.strip(),max(0,w.start-.2),max(0,w.end-.2)) for s in seg for w in s.words]); tok=[norm(w) for w in t.split()]; r=align(tok,hw); D=(b-a)/sr; W=[[hw[z[0]][1],hw[z[0]][2]] if z and z[1]>.34 else None for z in r]; k=0
    while k<len(W):
        if W[k] is None:
            j=k
            while j<len(W) and W[j] is None: j+=1
            u=W[k-1][1] if k else 0; v=W[j][0] if j<len(W) else D-.1; v=max(v,u+.02)
            for y in range(k,j): W[y]=[u+(v-u)*(y-k)/(j-k),u+(v-u)*(y-k+1)/(j-k)]
            k=j
        else: k+=1
    for y in range(1,len(W)): W[y][0]=max(W[y][0],W[y-1][0]+.01); W[y][1]=max(W[y][1],W[y][0]+.02)
    miss=[tok[y] for y,z in enumerate(r) if not z or z[1]<.6]; used={z[0] for z in r if z}; extra=[h[0] for y,h in enumerate(hw) if y not in used]
    return dict(id=i,f=f,a=int(a),b=int(b),sr=int(sr),dur=float(D),w=[[round(float(u),3),round(float(v),3)] for u,v in W],miss=miss,extra=extra,heard=' '.join(s.text.strip() for s in seg),f0=float(f0(x[a:b],sr)),wps=float(len(tok)/D))
if __name__=='__main__':
    pick=dict(x.split('=') for x in sys.argv[1:] if '=' in x); want=[x for x in sys.argv[1:] if '=' not in x]
    for i in N:
        if (want or pick) and i not in want and i not in pick: continue
        L=[one(i,f) for f in sorted(glob.glob(P+f'portrait/vo/{i}_*.wav'))]
        if not L: continue
        m=np.median([r['wps'] for r in L]); best=min(L,key=lambda r:(len(r['miss'])+len(r['extra']))*10+abs(r['f0']-118)*.06+abs(r['wps']-2.75)*1.2) if i not in pick else [r for r in L if r['f'].endswith(f'_{pick[i]}.wav')][0]
        for r in L: print('*' if r is best else ' ',os.path.basename(r['f']),f"{r['dur']:.2f}s {r['wps']:.2f}W/s {r['f0']:.0f}Hz",r['miss'] or '',r['extra'] or '','|',r['heard'],flush=True)
        json.dump(best,open(O+i+'.json','w'))
