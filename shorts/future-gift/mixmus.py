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
SET=dict(piano=(-20,.22,45,-.06),fern=(-28,.85,120,.0),box=(-23.5,.34,300,.22),cel=(-28,.36,250,-.3),glock=(-29,.34,400,.32),xyl=(-27,.22,250,.25),pizz=(-22,.22,60,-.18),harfe=(-25,.30,80,.24),flaeche=(-25.5,.26,110,0),ens=(-25,.24,70,.1),trem=(-30,.32,200,.2),chor=(-26.5,.45,160,0),cello=(-27,.24,55,-.22),bass=(-24,.06,32,0),pauke=(-22,.30,35,.05),klar=(-24,.22,160,.14),fag=(-27,.20,80,-.24),floete=(-25,.28,250,-.12),brass=(-23,.22,110,.08),kit=(-22,.10,35,0))
def stem(k):
    x=wf.read(ST+k+'.wav')[1].astype(np.float64)/32768; x=x[:N] if len(x)>=N else np.vstack([x,np.zeros((N-len(x),2))]); lv,wet,hp,pan=SET[k]; x=f(x,'high',hp); r=np.sqrt(np.add.reduceat((x**2).mean(1),np.arange(0,N,9600))/9600)
    a=r>r.max()*db(-26); x*=db(lv)/(np.sqrt((r[a]**2).mean())+1e-9); m=x.mean(1,keepdims=True); x=m+(x-m)*.9; x[:,0]*=np.cos((pan+1)*np.pi/4)*1.414; x[:,1]*=np.sin((pan+1)*np.pi/4)*1.414
    h=WEIT if k=='fern' else HALL; w=np.stack([fftconvolve(x[:,c]*.8+x[:,1-c]*.2,h[:,c])[:N] for c in (0,1)],1); return x+wet*w*1.6
s=lambda i:S[i]
#      von bis Ziel (LUFS, vor dem Absenken)
SEC=[(0,s('2'),-23.5),(s('2'),s('3'),-25),(s('3'),5.7,-24.5),(5.7,s('3b'),-22.5),(s('3b'),7.68,-24.5),(7.7,8.3,-18.5),(8.3,s('3c'),-25),(s('3c'),s('3c.3'),-23.5),(s('3c.3'),s('4'),-26),(s('4'),12.26,-24.5),(12.26,13.0,-23),(13.0,s('4b'),-26),(s('4b'),s('4c'),-23),(s('4c'),16.9,-21.5),(s('5'),18.02,-24.5),(18.02,s('5b'),-23.5),(s('5b'),20.85,-27),(20.85,21.9,-24),(21.9,s('6'),-21.5),(s('6'),s('7'),-23.5),(s('7'),27.45,-23.5),(27.47,s('7b'),-27),(s('7b'),29.9,-29),(29.92,31.09,-23.5),(31.11,s('9'),-20.5),(s('9'),34.13,-26),(34.15,35.47,-23),(35.49,s('10.9'),-21),(s('10.9'),38.42,-25.5),(38.42,s('11'),-17.5),(s('11'),s('11b'),-23.5),(s('11b'),s('12'),-24.5),(s('12'),45.8,-30),(45.83,46.9,-24),(46.92,48.4,-20),(s('13'),s('14'),-20.5),(s('14'),s('15'),-20),(s('15'),53.58,-22),(53.6,54.2,-19.5),(54.2,54.76,-28),(54.77,55.57,-21.5),(55.57,57.38,-18.5),(57.38,57.86,-22),(57.88,s('16'),-17.5),(s('16'),s('16b'),-24.5),(s('16b'),s('17'),-20.5),(s('17'),67.9,-26),(67.9,68.56,-29),(68.56,73.0,-27),(s('19'),75.0,-21.5),(75.03,s('19.9'),-17.5),(s('19.9'),s('20'),-24.5),(s('20'),s('21'),-20),(s('21'),s('22'),-22.5),(s('22'),86.66,-27),(86.66,s('23'),-24),(s('23'),90.38,-21.5),(90.38,90.88,-21.5),(90.9,END,-18)]
def music():
    with ThreadPoolExecutor(2) as ex: M=sum(ex.map(stem,SET))
    t=np.arange(N)/SR; pts=[]; rep=[]
    for a,b,z in SEC: L=lufs(M[int(a*SR):max(int(b*SR),int(a*SR)+int(.6*SR))]); d=float(np.clip(z-L,-20,12)); rep.append((round(a,1),round(L,1),round(d,1))); m=min(.1,(b-a)*.25); pts+=[(a+m,d),(b-m,d)]
    M=M*db(np.interp(t,[p[0] for p in pts],[p[1] for p in pts]))[:,None]
    def weg(a,b,r1=.05,r2=.05,lo=0.):          # Musik von a bis b wegnehmen
        e=np.interp(t,[a,a+r1,b-r2,b],[1,lo,lo,1]); return e[:,None]
    M=M*weg(7.60,7.695,.02,.008)*weg(27.40,27.47,.02,.01)*weg(48.30,48.45,.06,.02)*weg(54.12,54.30,.1,.05,.35)*weg(72.75,73.33,.3,.02)*weg(86.5,86.68,.05,.02,.3); e=np.ones(N); i=int((END-.55)*SR); e[i:]=np.linspace(1,0,N-i)**1.3; return M*e[:,None],rep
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
