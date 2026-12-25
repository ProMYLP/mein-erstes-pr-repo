# Zeilen mit Pausen zusammensetzen -> voice.wav (48 kHz mono) + web/timing.json
import json,os,numpy as np,scipy.io.wavfile as wf; from scipy.signal import resample_poly,butter,sosfiltfilt
P=os.path.dirname(os.path.abspath(__file__))+'/'; from script import S
GAP={'c12':{13:.55}}   # Extra-Pausen nach Wort n
CUT={}   # von Hand gesetzte leise Stellen
LAUT={'k4':(.62,9.,8),'f4':(1.98,2.75,5),'e6':(4.42,5.3,4)}   # leise Stellen anheben: von, bis (Zeit in der Zeile), dB
FIX={'b4':{0:(.03,.2),1:(.2,.48)},'c14':{3:(.7,.81),4:(.83,1.12)},'j8':{7:(2.52,2.9),8:(2.92,3.36)},'c12':{10:(3.86,4.02),11:(4.02,4.12),12:(4.12,4.22),13:(4.22,5.12),14:(5.46,5.6)}}
PAD={'c6':1.5,'a6':4.7,'g6':1.75,'i10':2.4,'j10':2.6}
SR=48000; t=.35; out=[]; L=[]; rms=[]
A={i:json.load(open(P+f'al/{i}.json')) for i,_,_ in S}
lev={}
for i,_,_ in S:
    a=A[i]; sr,x=wf.read(P+f'vo/{i}.wav'); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); x=x[a['a']:a['b']]; n=int(.02*sr); x[:int(.012*sr)]*=np.linspace(0,1,int(.012*sr)); x[-int(.05*sr):]*=np.linspace(1,0,int(.05*sr))
    y=sosfiltfilt(butter(2,[180,6500],btype='band',fs=sr,output='sos'),x); m=int(.1*sr); b2=np.array([(y[k:k+int(.4*sr)]**2).mean() for k in range(0,max(1,len(y)-int(.4*sr)),m)]); g=np.sqrt(b2[b2>b2.max()*.1].mean()); lev[i]=g; A[i]['x']=x
    # Wortgrenzen auf die echten Sprechpausen einrasten
    TX=[t for j,_,t in S if j==i][0].split(); w=a['w']; e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/(.02*sr),'same')); qz=20*np.log10(e/e.max()+1e-9)<-31; sil=[]; st=None
    for k in range(0,len(qz),96):
        if qz[k] and st is None: st=k
        if not qz[k] and st is not None: ((k-st)/sr>.11 and st>.1*sr) and sil.append((st/sr,k/sr)); st=None
    used=set()
    for s0,s1 in sorted(sil,key=lambda q:q[0]-q[1]):
        c=[(abs((w[k][1]+w[k+1][0])/2-(s0+s1)/2)-(.30 if TX[k][-1] in '.,?!' else 0)-(.1 if w[k+1][0]-w[k][1]>.05 else 0),k) for k in range(len(w)-1) if k not in used]
        if not c: continue
        d,k=min(c)
        if d<.42:
            used.add(k); w[k][1]=max(w[k][0]+.04,s0); w[k+1][0]=s1
            for y in range(k,0,-1):
                if w[y][0]>=w[k][1]-.03*(k-y+1): w[y][0]=w[k][1]-.04*(k-y+1); w[y-1][1]=min(w[y-1][1],w[y][0])
            for y in range(k+1,len(w)):
                w[y][0]=max(w[y][0],w[y-1][1] if y>k+1 else s1); w[y][1]=max(w[y][1],w[y][0]+.06)
    a['w']=[[float(u),float(v)] for u,v in w]
    for n,q in FIX.get(i,{}).items(): a['w'][n]=list(q)
    for n,z in sorted(GAP.get(i,{}).items(),reverse=True):   # an der leisesten Stelle zwischen zwei Woertern aufschneiden
        w=a['w']; X0=CUT.get(i,{}).get(n)
        if X0: w[n][1]=X0-.01; w[n+1][0]=X0+.01
        u,v=w[n][1]-.03,max(w[n][1]+.03,w[n+1][0]+.0); e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/(.02*sr),'same')); q0,q1=int(u*sr),int(v*sr); c=q0+int(np.argmin(e[q0:q1])); db=20*np.log10(e[c]/e.max()+1e-9); f=int(.012*sr); A_,B_=x[:c].copy(),x[c:].copy(); A_[-f:]*=np.linspace(1,0,f); B_[:f]*=np.linspace(0,1,f); x=np.concatenate([A_,np.zeros(int(z*sr),np.float32),B_]); a['w']=[[p,q] if k<=n else [p+z,q+z] for k,(p,q) in enumerate(w)]; (db>-27) and print('Schnitt laut',i,n,round(db)); A[i]['x']=x

def lauter(i,n):
    if i not in LAUT: return 1.
    a_,b_,q=LAUT[i]; z=np.arange(n)/SR; k=np.clip((z-a_)/.05+.5,0,1)*np.clip((b_-z)/.05+.5,0,1); return 10**(q*k/20)
med=np.median(list(lev.values())); SOFT={}; print('Pegel Streuung dB',round(20*np.log10(max(lev.values())/min(lev.values())),1))
for k,(i,p,txt) in enumerate(S):
    a=A[i]; p=PAD.get(i,p); t+=p if k else 0; g=np.clip(med/lev[i],.45,2.2); x=resample_poly(a['x']*g*SOFT.get(i,1),2,1); assert a['sr']==24000; x=x*lauter(i,len(x)); s=int(round(t*SR)); out.append((s,x)); d=len(x)/SR
    L.append(dict(id=i,p=p if k else .35,t0=round(t,3),t1=round(t+d,3),w=[[w,round(t+u,3),round(t+v,3)] for w,(u,v) in zip(txt.split(),a['w'])])); t+=d
END=t+11.0; v=np.zeros(int(END*SR),np.float32)
for s,x in out: v[s:s+len(x)]+=x
wf.write(P+'voice.wav',SR,(np.clip(v,-1,1)*32767).astype(np.int16)); json.dump(dict(end=round(END,3),lines=L),open(P+'web/timing.json','w')); print('Laenge',round(END,1),'s =',f'{int(END//60)}:{END%60:04.1f}','Zeilen',len(L))
