import numpy as np, json, scipy.io.wavfile as wf; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
from tts import *; from asr import hear
SR=48000; B=60/136; N=int(SR*56*B)+1; S='./'
T=["In this town, everybody's celebrating Christmas.","Except me.","Everybody's drinking hot cocoa.","I drink milk.","Everybody's decorating the tree.","I lift the tree.","Everybody's wrapping presents.","I squat them.","Because on Christmas Eve...","I work the night shift."]
SB=[.1,6.1,12.1,16.05,20.1,24.02,30.1,34.02,40.25,44.65]; EB=[6,8,16,17.95,24,25.85,34,35.85,43.9,48]; SP=[1.08,1.0,1.06,.98,1.04,1.0,1.0,.98,.86,.88]
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x): x=sosfilt(sos('high',85),x); x=x+.45*sosfilt(sos('band',[2600,5200],1),x)+.18*sosfilt(sos('band',[110,220],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; g=np.minimum(1,(.12/e)**.45); x=x*g; return x/np.abs(x).max()
vo=np.zeros(N+SR); cap=[]
for i,(t,s,e) in enumerate(zip(T,SB,EB)):
    room=(e-s)*B; sp=SP[i]
    for _ in range(6):
        w=trim(say(t,'am_fenrir',sp),th=.006,pad=.03)
        if len(w)/24000<=room: break
        sp*=1.05
    ws=[x for q in hear(w) for x in q.words]; tok=t.split(); on=[max(0,float(x.start)-.2) for x in ws]; k=len(tok)-len(on)
    if k>0: on=[j*.09 for j in range(k)]+on
    on=on[-len(tok):]; on[0]=0
    for j in range(1,len(on)): on[j]=max(on[j],on[j-1]+.06)
    print(f'{i} v={sp:.2f} {len(w)/24000:.2f}/{room:.2f}s |',' '.join(x.word.strip() for x in ws)); cap.append([round(s+o/B,3) for o in on])
    x=tone(resample_poly(w,2,1).astype(float)); a=int(s*B*SR); vo[a:a+len(x)]+=x*(.95 if i in(1,3,5,7,8,9) else .88)
# HUSS / HO aus der Stimme schneiden und auf den Takt legen
def split3(x):
    e=np.convolve(np.abs(x),np.ones(720)/720,'same'); L=len(x); c=[int(L*f0)+int(np.argmin(e[int(L*f0):int(L*f1)])) for f0,f1 in ((.24,.42),(.56,.76))]; return [x[:c[0]],x[c[0]:c[1]],x[c[1]:]]
h=np.zeros(N+SR); hs=[tone(resample_poly(trim(p,.01),2,1).astype(float)) for p in split3(trim(say('Huss! Huss! Huss!','am_fenrir',.95)))]; hos=[tone(resample_poly(trim(p,.01),2,1).astype(float)) for p in split3(trim(say('Ho! Ho! Ho!','am_santa',.95)))]
print('HUSS',[round(len(x)/SR,2) for x in hs],'HO',[round(len(x)/SR,2) for x in hos])
def put(b,x,g):
    a=int(b*B*SR); pk=np.argmax(np.convolve(np.abs(x),np.ones(960)/960,'same')); a=max(0,a-int(pk*.55)); x=x*np.minimum(1,np.arange(len(x))/200)*np.minimum(1,(len(x)-np.arange(len(x)))/600); h[a:a+len(x)]+=np.tanh(1.5*x)*g
for j,q in enumerate((8,9,10,26,27,28,36,37,38,52,53,54)): put(q,hs[j%3],[.85,.9,1][j%3])
for j,q in enumerate((48,49,50)): put(q,hos[j],1)
def room(x,wet,d=.6): n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(1); o=np.zeros((len(x),2))
def room(x,wet,d=.6):
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(1); o=np.stack([x,x],1)
    for c in (0,1): ir=sosfilt(sos('high',350),r.standard_normal(n))*np.exp(-t/(d*.2)); ir/=np.sqrt((ir**2).sum()); o[:,c]+=wet*fftconvolve(x,ir)[:len(x)]
    return o
wf.write(S+'voice.wav',SR,(room(vo,.05)[:N]*.8).astype(np.float32)); wf.write(S+'hussvoice.wav',SR,(room(h,.14)[:N]*.8).astype(np.float32))
R,G,Y,O,BL='#ff5a4d','#66e08a','#ffe34d','#ffb057','#66c8ff'
C=[(0,985,[[(0,),(1,),(2,)]]),(0,985,[[(3,)],[(4,)]]),(0,985,[[(5,R)]]),(1,1400,[[(0,),(1,Y)]]),(2,1400,[[(0,)],[(1,)]]),(2,1400,[[(2,),(3,O)]]),(3,1400,[[(0,),(1,),(2,Y)]]),(4,1400,[[(0,)],[(1,)]]),(4,1400,[[(2,),(3,G)]]),(5,960,[[(0,),(1,)],[(2,),(3,Y)]]),(6,1400,[[(0,)],[(1,)]]),(6,1400,[[(2,BL)]]),(7,860,[[(0,),(1,)],[(2,Y)]]),(8,1400,[[(0,),(1,)],[(2,)],[(3,)]]),(9,1420,[[(0,),(1,),(2,)],[(3,Y),(4,Y)]])]
SE=[6,8,16,18,24,26,34,36,44,48]; out=[]
for n,(i,y,rows) in enumerate(C):
    nx=C[n+1] if n+1<len(C) and C[n+1][0]==i else None; end=cap[i][nx[2][0][0][0]]-.03 if nx else SE[i]
    w=lambda q:[T[i].split()[q[0]].upper().replace("'",'’').rstrip(',').rstrip('.')+('.' if i in(1,3,5,7,9) and q[0]==len(T[i].split())-1 else '…' if i==8 and q[0]==3 else ''),cap[i][q[0]],*q[1:]]
    out.append([end,y,*[[w(q) for q in r] for r in rows]])
json.dump(out,open(S+'lines.json','w'),ensure_ascii=False); print(json.dumps(out[:2],ensure_ascii=False))
