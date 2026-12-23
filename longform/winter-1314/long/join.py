# Zeilen mit Pausen zusammensetzen -> voice.wav (48 kHz mono) + web/timing.json
import json,os,numpy as np,scipy.io.wavfile as wf; from scipy.signal import resample_poly,butter,sosfiltfilt
P=os.path.dirname(os.path.abspath(__file__))+'/'; from script import S
GAP={'f3':{2:1.0},'f7':{9:.75,11:.75,16:.45,18:.2},'g6':{2:.45,6:.45,9:.4},'e4':{2:.3,5:.35},'c10':{12:.35},'j3':{4:.35,8:.4},'a6':{5:.35},'d3':{19:.35},'e10':{11:.25},'b3':{9:.2},'h4':{4:.15,9:.2},'m2':{21:.3}}   # Extra-Pausen nach Wort n
CUT={'f7':{11:5.52},'g6':{6:2.262}}   # von Hand gesetzte leise Stellen
FIX={'l7':{12:(4.30,4.66),13:(4.82,5.02),14:(5.02,5.24),15:(5.24,5.30),16:(5.30,5.64),17:(6.27,6.38),18:(6.38,6.52)}}   # Zahl "450" hatte die Spracherkennung zusammengezogen
PAD=dict(h5=1.3,b1=1.2,d8=1.7,m10=.8,e8=1.15,j4=1.5,c7=1.7,d11=1.9,e7=1.9,k5=3.6,l1=3.0,g6=.7,h4=.75,m5=.9,m6=2.6,l5=2.9,m9=1.2,m8=.9,k4=1.1,k6=.9,m1=1.5)   # laengere Bildpausen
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

med=np.median(list(lev.values())); SOFT=dict(h6=.86,k2=.9,k3=.86,k4=.86,k5=.84,k6=.84,m3=.9,l1=.94); print('Pegel Streuung dB',round(20*np.log10(max(lev.values())/min(lev.values())),1))
for k,(i,p,txt) in enumerate(S):
    a=A[i]; p=PAD.get(i,p); t+=p if k else 0; g=np.clip(med/lev[i],.45,2.2); x=resample_poly(a['x']*g*SOFT.get(i,1),2,1); assert a['sr']==24000; s=int(round(t*SR)); out.append((s,x)); d=len(x)/SR
    L.append(dict(id=i,p=p if k else .35,t0=round(t,3),t1=round(t+d,3),w=[[w,round(t+u,3),round(t+v,3)] for w,(u,v) in zip(txt.split(),a['w'])])); t+=d
END=t+7.0; v=np.zeros(int(END*SR),np.float32)
for s,x in out: v[s:s+len(x)]+=x
wf.write(P+'voice.wav',SR,(np.clip(v,-1,1)*32767).astype(np.int16)); json.dump(dict(end=round(END,3),lines=L),open(P+'web/timing.json','w')); print('Laenge',round(END,1),'s =',f'{int(END//60)}:{END%60:04.1f}','Zeilen',len(L))
