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
SEC=[(0.07,2.52,-20.5),(2.55,4.2,-25.5),(4.28,7.0,-21.5),(7.4,9.27,-24.5),(9.3,10.72,-25.5),(10.8,12.02,-19.5),(12.1,13.25,-22),(13.28,15.5,-22),(15.58,16.6,-25),(16.84,17.7,-14.5),(17.72,18.5,-20),(18.55,19.5,-23),(19.55,21.82,-18.5),(21.86,23.22,-22.5),(23.27,25.12,-20.5),(25.2,26.62,-25),(26.64,28.56,-23),(28.64,31.0,-23.5),(31.04,31.98,-20),(32.0,33.38,-19.5),(33.44,34.78,-23),(34.82,36.0,-14.5),(36.06,38.8,-21.5),(38.84,39.6,-22),(39.98,40.36,-14.5),(40.38,41.74,-18.5),(41.8,43.22,-24),(43.26,43.95,-24),(44.0,44.7,-17),(44.76,45.16,-20),(45.2,46.38,-22.5),(46.4,48.44,-22),(48.46,50.66,-27),(50.74,53.6,-23.5),(54.0,55.42,-24),(55.45,57.0,-22),(57.1,57.52,-26),(57.56,58.42,-16),(58.46,60.3,-21),(60.34,62.12,-20.5),(62.17,63.4,-20),(63.45,64.3,-20),(64.9,65.6,-22),(65.7,66.92,-27),(66.95,68.66,-24.5),(70.08,70.7,-21),(71.4,72.62,-24.5),(72.85,73.5,-16.5),(73.55,74.38,-20.5),(74.46,76.8,-19),(76.84,77.8,-19.5),(77.88,79.04,-24.5),(79.06,80.62,-24.5),(80.7,83.0,-21.5),(83.1,84.05,-26),(84.08,84.86,-21),(84.92,85.98,-23.5),(86.05,87.3,-19),(87.32,88.1,-17),(88.12,END,-14.5)]
def music():
    with ThreadPoolExecutor(2) as ex: M=sum(ex.map(stem,SET))
    t=np.arange(N)/SR; pts=[]; rep=[]
    for a,b,z in SEC: L=lufs(M[int(a*SR):max(int(b*SR),int(a*SR)+int(.6*SR))]); d=float(np.clip(z-L,-20,12)); rep.append((round(a,1),round(L,1),round(d,1))); m=min(.1,(b-a)*.25); pts+=[(a+m,d),(b-m,d)]
    M=M*db(np.interp(t,[p[0] for p in pts],[p[1] for p in pts]))[:,None]
    def weg(a,b,r1=.05,r2=.05,lo=0.):          # Musik von a bis b wegnehmen
        e=np.interp(t,[a,a+r1,b-r2,b],[1,lo,lo,1]); return e[:,None]
    for a,b,r1,r2 in ((4.02,4.29,.05,.01),(7.10,7.40,.08,.02),(10.70,10.81,.02,.004),(16.60,16.83,.03,.004),(39.55,39.97,.05,.004),(44.70,44.76,.02,.01),(53.72,54.0,.08,.02),(57.50,57.55,.015,.004),(64.32,64.92,.03,.02),(68.66,70.08,.02,.01),(70.80,71.40,.08,.03),(72.62,72.90,.02,.004),(85.98,86.05,.02,.005)): M=M*weg(a,b,r1,r2)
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
