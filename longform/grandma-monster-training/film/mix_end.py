# ================= Stimme, Ducken, Summe =================
import mixlib; mixlib._c.clear(); mixlib._m.clear(); mixlib._ir.clear(); mixlib._st.clear()
r_,v=wf.read(P+'voice.wav'); v=v.astype(np.float64)/32768; v=v[:N]; v=np.pad(v,(0,N-len(v)))
def deess(v,lim=-10):
    v=v.copy(); hp=butter(4,5000,btype='high',fs=SR,output='sos'); bp=butter(3,[900,4000],btype='band',fs=SR,output='sos'); rms=lambda x,n: np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))+1e-7
    for l in T_['lines']:
        q=slice(max(0,int((l['t0']-.05)*SR)),min(len(v),int((l['t1']+.1)*SR))); x=v[q]; h=sosfiltfilt(hp,x); g=np.minimum(1,rms(sosfiltfilt(bp,x),480).max()*db(lim)/rms(h,240)); g=np.convolve(np.pad(g,240,mode='edge'),np.ones(481)/481,'valid')[:len(x)]; v[q]=x-h*(1-g)
    return v
v=filt(deess(v),'high',75); wf.write(P+'audio/v0.wav',SR,v.astype(F))
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',P+'audio/v0.wav','-af','acompressor=threshold=0.09:ratio=2.2:attack=10:release=160:makeup=1',P+'audio/v1.wav'],check=True); r_,v=wf.read(P+'audio/v1.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1)
def lufs(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; g=lambda k: float([x for x in o.splitlines() if k in x][0].split(k)[1].split()[0]); return g('I:'),g('LRA:'),g('Peak:')
VL=lufs(P+'audio/v1.wav')[0]; v*=db(-17-VL); print('Stimme',round(VL,1),'-> -17 LUFS')
h=480; m=len(v)//h; en=np.sqrt((v[:m*h].reshape(m,h)**2).mean(1)); act=(en>db(-42)).astype(float)
# Sprechpausen unter 0,45 s bleiben "Stimme an", sonst pumpt die Musik
k=0
while k<m:
    if not act[k]:
        j=k
        while j<m and not act[j]: j+=1
        if j-k<45 and k>0 and j<m: act[k:j]=1
        k=j
    else: k+=1
def env(up,dn,vor=8):      # weiche Regelung (alle 10 ms ein Wert): up/dn in Sekunden
    y=np.zeros(m); c=0; a=1-np.exp(-.01/up); b=1-np.exp(-.01/dn)
    for i in range(m): z=act[min(m-1,i+vor)]; c+=(z-c)*(a if z>c else b); y[i]=c
    return y
E=env(.08,.42,20); E2=env(.03,.16); v=v.astype(F); out=np.zeros((N,2),F); C=SR*8; st='-stems' in sys.argv     # in kleinen Stuecken: spart Speicher
for i in range(0,N,C):
    j=min(N,i+C); t=np.arange(i,j)/h; f=lambda y,d: (10**(-d*np.interp(t,np.arange(m)+.5,y)/20)).astype(F)[:,None]; x_=X.b[i:j]*f(E2,3.); a_=A.b[i:j]*f(E,4.5); m_=M.b[i:j]*f(E,6.5); out[i:j]=v[i:j,None]+x_+a_+m_
    if st: X.b[i:j]=x_; A.b[i:j]=a_; M.b[i:j]=m_
if st:
    for n_,b_ in (('sfx',X),('amb',A),('mus',M)): wf.write(P+f'audio/{n_}.wav',SR,b_.b[:N])
    wf.write(P+'audio/v2.wav',SR,v)
del X,A,M
k=int(1.0*SR); out[-k:]*=np.linspace(1,0,k,dtype=F)[:,None]; wf.write(P+'audio/premix.wav',SR,out); print('Geraeusche',len(LOG),'Spitze vor Regler',round(float(abs(out).max()),2))
G_=-14-lufs(P+'audio/premix.wav')[0]
for _ in range(2):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',P+'audio/premix.wav','-af',f'volume={G_}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=disabled,aresample=48000','-c:a','pcm_s16le','-ar','48000',P+'audio/mix_final.wav'],check=True); q=lufs(P+'audio/mix_final.wav'); G_+=-14-q[0]
print('Mix: %.1f LUFS, LRA %.1f, Spitze %.1f dBFS'%q)
