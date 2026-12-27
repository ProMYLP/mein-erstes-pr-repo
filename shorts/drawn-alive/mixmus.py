# Musik mischen: Hall, Lautheit je Abschnitt, unter der Stimme absenken, mit Stimme+Geraeuschen auf -14 LUFS bringen
import json,os,subprocess,numpy as np,scipy.io.wavfile as wf
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,lfilter
D=os.path.dirname(os.path.abspath(__file__))+'/'; ST=D+'st/'; SR=48000; T_=json.load(open(D+'timing.json')); END=T_['end']; N=int(END*SR); rs=np.random.default_rng(5); db=lambda v:10**(v/20); S={s['id']:s['t'] for s in json.load(open(D+'shots.json'))}; W={l['id']:l for l in T_['lines']}
f=lambda x,k,c,o=2: sosfilt(butter(o,c,btype=k,fs=SR,output='sos'),x,axis=0)
def kw(x): a=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,0.73248077421585],x,axis=0); return lfilter([1.,-2.,1.],[1,-1.99004745483398,0.99007225036621],a,axis=0)
def lufs(x):
    y=kw(x); n=int(.4*SR); h=int(.1*SR); e=np.add.reduceat((y**2).sum(1),np.arange(0,len(y),h)); m=np.convolve(e,np.ones(4),'valid')/n; L=-.691+10*np.log10(m+1e-12); g=L>-70
    if not g.any(): return -99
    r=-.691+10*np.log10(m[g].mean())-10; g=L>max(-70,r); return -.691+10*np.log10(m[g].mean())
def ir(rt,bands=((20,350,1.),(350,3000,.9),(3000,9000,.45))):
    n=int(rt*1.1*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for c in (0,1):
        for lo,hi,k in bands: o[:,c]+=sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),rs.standard_normal(n))*np.exp(-6.9*t/(rt*k))*(1 if lo<3000 else .7)
    p=int(.022*SR); o=np.vstack([np.zeros((p,2)),o]); o[:p+int(.01*SR)]*=np.linspace(0,1,p+int(.01*SR))[:,None]; return o/np.sqrt((o**2).sum(0))
HALL,WEIT=ir(1.8),ir(4.0)
#        Pegel  Hall  Hochpass  Stereo-Position
SET=dict(piano=(-20,.22,45,-.06),fern=(-28,.85,120,.0),box=(-23.5,.34,300,.22),cel=(-28,.36,250,-.3),glock=(-29,.34,400,.32),xyl=(-27,.22,250,.25),pizz=(-22,.22,60,-.18),harfe=(-25,.30,80,.24),flaeche=(-25.5,.26,110,0),ens=(-25,.24,70,.1),trem=(-30,.32,200,.2),chor=(-26.5,.45,160,0),cello=(-27,.24,55,-.22),bass=(-24,.06,32,0),pauke=(-22,.30,35,.05),klar=(-24,.22,160,.14),fag=(-27,.20,80,-.24),floete=(-25,.28,250,-.12),brass=(-23,.22,110,.08),uku=(-21.5,.16,120,-.20),pfeif=(-25.5,.34,320,.10),mute=(-23,.22,170,.12),honk=(-25,.20,110,-.16),kit=(-23,.10,35,0))
def stem(k):
    x=wf.read(ST+k+'.wav')[1].astype(np.float64)/32768; x=x[:N] if len(x)>=N else np.vstack([x,np.zeros((N-len(x),2))]); lv,wet,hp,pan=SET[k];
    if abs(x).max()<1e-6: return np.zeros((N,2))      # Instrument spielt in diesem Stueck nicht
    x=f(x,'high',hp); r=np.sqrt(np.add.reduceat((x**2).mean(1),np.arange(0,N,9600))/9600)
    a=r>r.max()*db(-26); x*=db(lv)/(np.sqrt((r[a]**2).mean())+1e-9); m=x.mean(1,keepdims=True); x=m+(x-m)*.9; x[:,0]*=np.cos((pan+1)*np.pi/4)*1.414; x[:,1]*=np.sin((pan+1)*np.pi/4)*1.414
    h=WEIT if k=='fern' else HALL; w=np.stack([fftconvolve(x[:,c]*.8+x[:,1-c]*.2,h[:,c])[:N] for c in (0,1)],1); return x+wet*w*1.6
s=lambda i:S[i]
#      von bis Ziel (LUFS, vor dem Absenken)
SEC=[(.07,1.88,-20.5),(1.90,2.78,-18.5),(2.88,4.3,-22.5),(4.38,5.40,-22),(6.96,7.6,-23),(7.63,9.14,-18.5),(9.20,10.75,-20.5),(10.82,11.66,-24.5),(11.70,13.0,-24),(13.60,15.48,-22),(15.53,16.98,-19),(17.06,18.14,-21),(18.17,19.2,-19.5),(19.28,20.7,-21.5),(20.76,22.15,-21),(22.24,24.2,-23.5),(24.28,25.34,-20.5),(25.36,26.68,-21),(26.78,28.56,-20.5),(28.60,29.64,-15.5),(29.70,31.1,-19),(31.16,31.7,-20),(31.74,33.68,-17.5),(33.76,35.28,-20.5),(35.46,36.78,-17.5),(36.86,38.5,-20),(39.40,41.22,-24.5),(41.28,42.48,-24),(42.50,44.48,-23),(44.72,45.6,-22.5),(46.0,48.42,-20),(48.52,49.66,-19),(49.76,51.4,-23.5),(51.46,52.9,-24),(52.95,54.0,-20.5),(54.02,54.84,-19.5),(57.04,58.05,-15.5),(58.06,60.12,-19.5),(60.14,61.52,-20.5),(62.28,63.8,-26.5),(63.96,65.38,-22),(65.44,68.05,-23),(68.08,69.05,-21.5),(69.10,71.4,-23),(71.42,72.22,-22),(72.3,73.4,-24),(73.4,74.6,-20.5),(74.6,75.48,-18.5),(75.52,76.9,-20),(76.9,77.8,-17.5),(77.87,80.45,-20),(80.49,81.4,-19.5),(81.4,83.18,-16),(83.21,83.75,-17),(83.77,85.12,-21.5),(85.18,86.16,-17),(86.18,87.0,-16.5)]
def music():
    with ThreadPoolExecutor(2) as ex: M=sum(ex.map(stem,SET))
    t=np.arange(N)/SR; pts=[]; rep=[]
    for a,b,z in SEC: L=lufs(M[int(a*SR):max(int(b*SR),int(a*SR)+int(.6*SR))]); d=float(np.clip(z-L,-20,12)); rep.append((round(a,1),round(L,1),round(d,1))); m=min(.1,(b-a)*.25); pts+=[(a+m,d),(b-m,d)]
    M=M*db(np.interp(t,[p[0] for p in pts],[p[1] for p in pts]))[:,None]
    def weg(a,b,r1=.05,r2=.05,lo=0.):          # Musik von a bis b wegnehmen
        e=np.interp(t,[a,a+r1,b-r2,b],[1,lo,lo,1]); return e[:,None]
    for a,b,r1,r2 in ((5.42,6.95,.10,.02),(13.10,13.58,.10,.02),(15.72+.55,15.94,.02,.01) if 0 else (17.60,17.632,.01,.004),(24.255,24.28,.01,.004),(35.29,35.47,.05,.02),(38.47,39.42,.06,.02),(45.75,45.99,.10,.01),(48.42,48.515,.02,.01),(54.84,57.03,.03,.004),(61.50,62.26,.06,.03),(83.17,83.205,.02,.004),(86.92,87.963,.12,.02)): M=M*weg(a,b,r1,r2)
    e=np.ones(N); i=int((END-.24)*SR); e[i:]=np.linspace(1,0,N-i)**1.2; return M*e[:,None],rep
def duck(M,v):      # v = Stimme: Mitten staerker absenken als Tiefen und Hoehen
    n=int(.02*SR); r=np.sqrt(np.convolve((v**2).mean(1),np.ones(n)/n,'same')); on=(r>r.max()*db(-32)).astype(float); a=np.exp(-1/(.05*SR)); q=np.exp(-1/(.30*SR)); s=np.zeros(N//48+1); o=on[::48]; y=0.; aa,qq=a**48,q**48
    for i,x in enumerate(o[:len(s)]): y=x+(y-x)*(aa if x>y else qq); s[i]=y
    s=np.interp(np.arange(N),np.arange(len(s))*48,s)[:,None]; mid=sosfiltfilt(butter(2,[350,4200],btype='band',fs=SR,output='sos'),M,axis=0); return (M-mid)*db(-1.5*s)+mid*db(-4.5*s)
if __name__=='__main__':
    M,rep=music(); print('Abschnitt, gemessen, Korrektur:',rep); rd=lambda p:(lambda x:x.astype(np.float64)/(32768 if x.dtype==np.int16 else 1))(wf.read(p)[1])[:N]
    V,X0=rd(D+'voice_cut.wav'),rd(D+'mix_final.wav'); K=duck(M,V); pre=rd(D+'premix.wav'); G=lufs(X0)-lufs(pre); X=pre*db(G)+K; g=-14-lufs(X)
    for _ in range(3):
        wf.write(D+'roh.wav',SR,(X*db(g)).astype(np.float32)); subprocess.run(['ffmpeg','-v','error','-y','-i',D+'roh.wav','-af','aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000','-c:a','pcm_s16le',D+'fertig.wav'],check=True); y=rd(D+'fertig.wav'); g+=-14-lufs(y)
    wf.write(D+'musik_mix.wav',SR,K.astype(np.float32)); vs=V*1.5*db(G)
    print('Ergebnis',round(lufs(y),2),'LUFS, Spitze',round(20*np.log10(abs(y).max()),2),'dB'); print('Musik unter Stimme:',[(round(a,1),round(lufs(K[int(a*SR):int(b*SR)])-lufs(vs[int(a*SR):int(b*SR)]),1)) for a,b,_ in SEC if b-a>1.2])
