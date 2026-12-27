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
SET=dict(piano=(-20,.22,45,-.06),fern=(-28,.85,120,.0),box=(-23.5,.34,300,.22),cel=(-28,.36,250,-.3),glock=(-29,.34,400,.32),xyl=(-27,.22,250,.25),pizz=(-22,.22,60,-.18),harfe=(-25,.30,80,.24),flaeche=(-25.5,.26,110,0),ens=(-25,.24,70,.1),trem=(-30,.32,200,.2),chor=(-26.5,.45,160,0),cello=(-27,.24,55,-.22),bass=(-24,.06,32,0),pauke=(-22,.30,35,.05),klar=(-24,.22,160,.14),fag=(-27,.20,80,-.24),floete=(-25,.28,250,-.12),brass=(-23,.22,110,.08),uku=(-21.5,.16,120,-.20),pfeif=(-25.5,.34,320,.10),mute=(-23,.22,170,.12),honk=(-25,.20,110,-.16),tuba=(-22.5,.20,32,-.05),kit=(-23,.10,35,0))
def stem(k):
    x=wf.read(ST+k+'.wav')[1].astype(np.float64)/32768; x=x[:N] if len(x)>=N else np.vstack([x,np.zeros((N-len(x),2))]); lv,wet,hp,pan=SET[k];
    if abs(x).max()<1e-6: return np.zeros((N,2))      # Instrument spielt in diesem Stueck nicht
    x=f(x,'high',hp); r=np.sqrt(np.add.reduceat((x**2).mean(1),np.arange(0,N,9600))/9600)
    a=r>r.max()*db(-26); x*=db(lv)/(np.sqrt((r[a]**2).mean())+1e-9); m=x.mean(1,keepdims=True); x=m+(x-m)*.9; x[:,0]*=np.cos((pan+1)*np.pi/4)*1.414; x[:,1]*=np.sin((pan+1)*np.pi/4)*1.414
    h=WEIT if k=='fern' else HALL; w=np.stack([fftconvolve(x[:,c]*.8+x[:,1-c]*.2,h[:,c])[:N] for c in (0,1)],1); return x+wet*w*1.6
s=lambda i:S[i]
#      von bis Ziel (LUFS, vor dem Absenken)
SEC=[(.02,1.26,-21),(1.27,2.75,-21.5),(2.84,4.55,-22),(4.62,5.34,-22.5),(5.35,6.4,-21.5),(6.51,7.76,-21),(7.81,9.78,-20),(9.86,11.6,-23),(11.68,12.9,-19.5),(12.92,14.1,-20),(14.42,16.6,-23.5),(16.76,18.8,-23.5),(19.3,20.35,-20),(20.38,21.0,-19),(21.24,21.95,-24),(21.96,22.75,-20),(23.12,24.15,-22.5),(24.17,24.64,-19.5),(24.65,25.84,-22.5),(25.87,26.9,-24),(26.96,29.0,-25),(29.24,31.70,-22),(31.72,33.98,-20.5),(34.11,35.42,-21.5),(35.45,36.17,-21),(36.19,37.9,-22.5),(38.6,41.18,-23.5),(41.22,42.3,-24.5),(42.35,43.6,-22.5),(43.8,48.25,-22.5),(48.34,49.2,-20),(49.22,50.3,-23.5),(50.38,51.37,-23),(51.4,52.4,-23),(52.52,53.6,-21.5),(54.92,57.1,-26),(57.42,59.4,-25),(59.46,61.6,-23.5),(61.66,64.4,-22),(64.46,67.55,-19.5),(67.66,68.96,-24.5),(69.55,70.75,-27),(71.2,73.0,-29),(73.4,74.95,-25),(74.98,76.80,-21.5),(76.83,77.36,-19.5),(77.38,78.5,-16.2),(78.6,80.12,-19.5),(80.14,81.3,-21),(81.35,82.85,-20.5),(82.95,85.3,-18.5),(85.6,86.6,-23.5),(86.67,87.01,-23),(87.03,87.93,-17.5),(87.96,88.6,-22),(88.62,89.48,-21.5),(89.5,89.86,-21),(89.88,90.74,-18.5),(90.757,92.78,-19.8),(92.80,95.98,-16.4),(95.99,96.34,-15.5)]
def music():
    with ThreadPoolExecutor(2) as ex: M=sum(ex.map(stem,SET))
    t=np.arange(N)/SR; pts=[]; rep=[]
    for a,b,z in SEC: L=lufs(M[int(a*SR):max(int(b*SR),int(a*SR)+int(.6*SR))]); d=float(np.clip(z-L,-20,12)); rep.append((round(a,1),round(L,1),round(d,1))); m=min(.1,(b-a)*.25); pts+=[(a+m,d),(b-m,d)]
    M=M*db(np.interp(t,[p[0] for p in pts],[p[1] for p in pts]))[:,None]
    def weg(a,b,r1=.05,r2=.05,lo=0.):          # Musik von a bis b wegnehmen
        e=np.interp(t,[a,a+r1,b-r2,b],[1,lo,lo,1]); return e[:,None]
    for a,b,r1,r2 in ((54.2,54.9,.25,.02),(68.955,69.45,.012,.05)): M=M*weg(a,b,r1,r2)      # die Kerze geht aus: die Spieldose bricht ab
    e=np.ones(N); i=int((END-.09)*SR); e[i:]=np.linspace(1,0,N-i)**1.2; return M*e[:,None],rep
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
