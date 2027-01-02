# Werkzeug fuer den Ton: echte CC0-Aufnahmen laden, einfache Klaenge erzeugen, Busse
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,glob,numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
P=ROOT+'/film/'; RAW=ROOT+'/snd/raw/'; SR=48000
T_=json.load(open(P+'web/timing.json')); L={l['id']:l for l in T_['lines']}; SL=json.load(open(P+'web/shots.json')); SH={s['at']:s['t0'] for s in SL}; END=T_['end']; N=int(END*SR)
w=lambda i,k=0: L[i]['w'][k][1]
e=lambda i,k=-1: L[i]['w'][k][2]
s=lambda k: SH[k]
rs=np.random.default_rng(20000); F=np.float32
T=lambda d: np.arange(int(d*SR))/SR
filt=lambda x,k,f,o=2: sosfilt(butter(o,f,btype=k,fs=SR,output='sos'),x)
noise=lambda d: rs.standard_normal(int(d*SR)); nt=lambda m: 440*2**((m-69)/12); swp=lambda f: np.sin(2*np.pi*np.cumsum(f)/SR)
def fade(x,a=.003,r=.01):
    x=np.array(x,dtype=np.float64); A=min(len(x),max(1,int(a*SR))); R=min(len(x),max(1,int(r*SR))); x[:A]*=np.linspace(0,1,A); x[-R:]*=np.linspace(1,0,R); return x
def norm(x,win=.06):        # lauteste 60 ms = 0 dB, einzelne Spitzen hoechstens 11 dB darueber
    n=int(win*SR); p=np.convolve(np.asarray(x)**2,np.ones(n)/n,'same') if len(x)>n else np.array([np.mean(np.asarray(x)**2)]); y=x/(np.sqrt(p.max())+1e-9); c=3.55; return np.where(abs(y)>c*.7,np.sign(y)*(c*.7+c*.3*np.tanh((abs(y)-c*.7)/(c*.3))),y)
_c={}; ALL={os.path.basename(f)[:-4].rsplit('_',1)[1]:f for f in glob.glob(RAW+'*.wav')}
def raw(i):
    i=str(i)
    if i not in _c:
        sr,x=wf.read(ALL[i]); x=x.astype(np.float64)/(32768 if x.dtype==np.int16 else 2**31 if x.dtype==np.int32 else 1); x=x.mean(1) if x.ndim>1 else x
        g=np.gcd(sr,SR); _c[i]=resample_poly(x,SR//g,sr//g) if sr!=SR else x
    return _c[i]
def R(i,a=0,b=None,rate=1.,fi=.006,fo=.05,lp=None,hp=60,nrm=True):
    x=raw(i); x=x[int(a*SR):int(b*SR) if b else None]
    if len(x)<400: print('LEER: Aufnahme',i,'Ausschnitt',a,b,'von',round(len(raw(i))/SR,2),'s',flush=True); return np.zeros(480)
    if hp: x=filt(x,'high',hp)
    if lp: x=filt(x,'low',lp)
    if rate!=1: x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    x=fade(x,fi,fo); return norm(x) if nrm else x
class Bus:
    def __init__(b): b.b=np.zeros((N+4*SR,2),F)
    def add(b,t,x,g=1.,pan=0.):
        i=int(round(t*SR))
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(b.b)-i)
        if n>0: b.b[i:i+n,0]+=(x[:n]*(g*np.cos((pan+1)*np.pi/4)*1.414)).astype(F); b.b[i:i+n,1]+=(x[:n]*(g*np.sin((pan+1)*np.pi/4)*1.414)).astype(F)
db=lambda v: 10**(v/20)
X,A,M=Bus(),Bus(),Bus(); LOG=[]; AMB=0.
_ir={}
def room(x,d=1.4,hp=250):
    if d not in _ir:
        n=int(d*SR); t=np.arange(n)/SR; o=[]
        for c in (0,1): ir=filt(rs.standard_normal(n),'high',hp)*np.exp(-t/(d*.22)); o.append(ir/np.sqrt((ir**2).sum()))
        _ir[d]=o
    return [fftconvolve(x,ir) for ir in _ir[d]]
def play(t,x,lv,pan=0.,wet=0.,d=1.4):          # lv = lauteste 60 ms in dBFS
    LOG.append((round(t,2),lv)); g=db(lv); X.add(t,x,g,pan)
    if wet:
        l,r=room(np.asarray(x),d); i=int(round(t*SR)); n=min(len(l),len(X.b)-i)
        if i>=0 and n>0: X.b[i:i+n,0]+=(l[:n]*g*wet).astype(F); X.b[i:i+n,1]+=(r[:n]*g*wet).astype(F)
def bed(i,t0,t1,lv,fi=.5,fo=.5,lp=None,hp=60,off=0.,end=None,st=.35):      # Umgebung in Schleife mit Ueberblendung; lv = mittlere Lautstaerke
    x=raw(i)[int(off*SR):int(end*SR) if end else None]; x=filt(x,'high',hp) if hp else x; x=filt(x,'low',lp) if lp else x; n=int((t1-t0)*SR); f=min(int(1.2*SR),len(x)//3); y=np.zeros(n+len(x)); k=0; up=np.sqrt(np.linspace(0,1,f)); z=x.copy(); z[:f]*=up; z[-f:]*=up[::-1]
    while k<n: y[k:k+len(z)]+=z; k+=len(z)-f
    y=y[:n]; y/=np.sqrt((y**2).mean())+1e-9; c=4.; y=np.clip(y,-c,c); y=fade(y,min(fi,(t1-t0)/2),min(fo,(t1-t0)/2)); i0=int(t0*SR); m=min(n,len(A.b)-i0); q=int(.011*SR); y2=np.concatenate([np.zeros(q),y])[:n]; g=db(lv+AMB)
    A.b[i0:i0+m,0]+=(y[:m]*g).astype(F); A.b[i0:i0+m,1]+=((y[:m]*(1-st)+y2[:m]*st)*g).astype(F)
LU=json.load(open(P+'mus/lu.json')); _m={}
def music(n,t0,t1,off,lu,fi=.05,fo=.6):       # lu = Lautheit (LUFS) in Sprechpausen
    if n not in _m: _m[n]=wf.read(P+f'mus/{n}.wav')[1].astype(F)/32768
    if len(_m[n])/SR<off+t1-t0-.05: print('MUSIK ZU KURZ:',n,'bei',round(t0,1),'s fehlt',round(off+t1-t0-len(_m[n])/SR,1),'s')
    x=_m[n][int(off*SR):int((off+t1-t0)*SR)].copy(); a=max(1,int(fi*SR)); r=max(1,int(fo*SR)); x[:a]*=np.linspace(0,1,a,dtype=F)[:,None]; r=min(r,len(x)); x[-r:]*=(np.linspace(1,0,r,dtype=F)**1.4)[:,None]; i=int(t0*SR); m=min(len(x),len(M.b)-i); M.b[i:i+m]+=x[:m]*db(lu-LU[n])
# ---------- erzeugte Klaenge (alle auf 0 dB genormt)
def _n(f):
    def g(*a,**k): return norm(f(*a,**k))
    return g
@_n
def pop(st=0,d=.09): t=T(d); f0,f1=420*2**(st/12),980*2**(st/12); return fade(swp(f0+(f1-f0)*(t/d)**.6)*np.exp(-t/(d*.45)),.002,.01)
@_n
def ting(m=93,d=.9): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in ((1,.5,.2),(1.51,.3,.1),(2.63,.22,.05),(4.1,.1,.03))),.001)
@_n
def bell(m,d=2.4): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in ((1,1,.75),(2,.35,.4),(2.76,.26,.22),(5.4,.1,.08))),.002,.2)
@_n
def whoosh(d=.32,up=True,lo=500,hi=7000): t=T(d); u=t/d; x=noise(d); q=np.sin(np.pi*u**(1.7 if up else .6))**2; return fade((filt(x,'band',[lo,lo*4])*(1-u)+filt(x,'band',[hi/4,hi])*u)*q)
@_n
def impact(d=2.0,lo=36,n=.35): t=T(d); return fade(np.tanh(2.2*swp(lo+80*np.exp(-t/.08))*np.exp(-t/(d*.28)))+n*filt(noise(d),'low',2200)*np.exp(-t/.12),r=.25)
@_n
def thud(d=.25,f=70): t=T(d); return fade(swp(f+90*np.exp(-t/.02))*np.exp(-t/.06)+.3*filt(noise(d),'low',900)*np.exp(-t/.02))
@_n
def tick(f=2600): t=T(.07); return fade(np.sin(2*np.pi*f*t)*np.exp(-t/.007)+.5*filt(noise(.07),'high',4000)*np.exp(-t/.003),.0005)
@_n
def clock(f=1250): t=T(.16); return fade((np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.64*t))*np.exp(-t/.018)+.5*filt(noise(.16),'band',[1500,5000])*np.exp(-t/.006),.0005)
@_n
def page(d=.34):
    t=T(d); u=t/d; x=filt(noise(d),'band',[1400,9000])*(np.sin(np.pi*u**.7)**2)*(.6+.4*np.sin(2*np.pi*(18+30*u)*t)**2)*.7; k=int(d*.8*SR); y=filt(noise(.03),'band',[900,5000])*np.exp(-T(.03)/.008); m=min(len(y),len(x)-k); x[k:k+m]+=.6*y[:m]; return fade(x)
@_n
def coin(): t=T(.8); return fade(sum(np.where(t>=o,(np.sin(2*np.pi*f*(t-o))+.5*np.sin(2*np.pi*f*2.41*(t-o)))*np.exp(-np.maximum(t-o,0)/.12),0) for o,f in ((0,2093),(.07,2637),(.12,3136))),.001,.05)
@_n
def riser(d=1.0,f0=180,f1=900): t=T(d); u=t/d; return fade((swp(f0*(f1/f0)**u)*.25+filt(noise(d),'band',[900,6500])*.5)*u**2.2,.02,.012)
@_n
def shimmer(d=1.4,base=84):
    o=np.zeros(int((d+1)*SR))
    for i in range(int(d*13)): x=ting(base+[0,2,4,7,9,12,14,16,19][rs.integers(0,9)],.6); k=int((i/13+rs.random()*.04)*SR); o[k:k+len(x)]+=x[:len(o)-k]*(1-i/(d*13)*.7)
    return o
@_n
def poof(d=.5): t=T(d); return fade(filt(noise(d),'band',[300,3600])*np.exp(-t/.11)*.9+swp(700*np.exp(-t/.12)+90)*np.exp(-t/.1)*.5,.003,.05)
@_n
def boing(k=1.): t=T(.38); return fade(swp(k*(260+170*np.exp(-t/.09)*np.cos(2*np.pi*15*t)+120*t/.38))*np.exp(-t/.14),.002,.03)
@_n
def slide(f0,f1,d): t=T(d); u=t/d; f=f0*(f1/f0)**u*(1+.012*np.sin(2*np.pi*6.5*t)); return fade(swp(f)+.22*swp(2*f)+.06*swp(3*f)+.05*filt(noise(d),'band',[1500,5000]),.02,.05)
@_n
def buzz(d=.28): t=T(d); return fade(filt(np.sign(np.sin(2*np.pi*155*t))+.7*np.sign(np.sin(2*np.pi*147*t)),'low',1800),.004,.03)      # falsch!
@_n
def scrib(d=.2): t=T(d); return fade(filt(noise(d),'band',[2600,8200])*(np.abs(np.sin(2*np.pi*9*t+rs.random()*6))**.7)*np.sin(np.pi*t/d)**.5,.01,.03)
@_n
def fly(d): t=T(d); f=205*(1+.05*np.sin(2*np.pi*.9*t+1)+.03*np.sin(2*np.pi*2.7*t)); x=2*((np.cumsum(f)/SR)%1)-1; a=(.35+.65*np.abs(np.sin(2*np.pi*.55*t+.6))**1.5); return fade(filt(x,'band',[300,3800])*a,.15,.2)
@_n
def growl(d=1.1): t=T(d); f=62+22*np.sin(2*np.pi*1.7*t)+30*np.sin(np.pi*t/d); x=swp(f)+.5*swp(f*2.02); a=np.clip(filt(np.abs(noise(d)),'low',9)*2.2,0,1.6)*np.sin(np.pi*(t/d)**.8)**.6; return fade(filt(np.tanh(2.6*x*a),'low',900),.05,.15)
@_n
def chatter(d=.8):
    o=np.zeros(int((d+.1)*SR)); q=0.
    while q<d: x=tick(2100+rs.random()*500)*(.5+.5*rs.random()); k=int(q*SR); o[k:k+len(x)]+=x[:len(o)-k]; q+=.066+rs.random()*.014
    return o
@_n
def salt(d):
    o=np.zeros(int(d*SR))
    for _ in range(int(d*170)):
        k=int(rs.random()*(d-.01)*SR); a=(.3+.7*abs(np.sin(np.pi*(k/SR)*1.45)))*rs.random(); x=filt(noise(.006),'high',5200)*np.exp(-T(.006)/.0016)*a; o[k:k+len(x)]+=x[:len(o)-k]
    return o
@_n
def skate(d=.55): t=T(d); u=t/d; return fade(filt(noise(d),'band',[1700,6200])*np.sin(np.pi*u**.6)**1.4*(.8+.2*np.sin(2*np.pi*31*t))+.25*np.sin(2*np.pi*(2300+500*u)*t)*np.sin(np.pi*u)**2*.3,.02,.05)
@_n
def flap(d=.13): t=T(d); return fade(filt(noise(d),'band',[250,1900])*np.sin(np.pi*(t/d)**.6)**2,.004,.02)
@_n
def drone(d,m=33): t=T(d); return fade(sum(np.sin(2*np.pi*nt(m)*r*t+p)*a for r,a,p in ((1,.6,0),(1.5,.3,1),(2.01,.25,2),(1.06,.35,.5)))*(.8+.2*np.sin(2*np.pi*.4*t)),min(.6,d/3),min(.9,d/3))
@_n
def hum(d): t=T(d); return fade(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t)+.25*np.sin(2*np.pi*300*t),.1,.3)
@_n
def rumble(d=3.): t=T(d); return fade(filt(noise(d),'low',95,3)*(.5+.5*np.abs(np.sin(2*np.pi*.7*t+.5)))*np.sin(np.pi*(t/d)**.55),.1,.8)

# ---------- neu fuer den Eiszeit-Film
@_n
def heart(): t=T(.62); return fade(sum(np.where(t>=o,swp(np.full(len(t),46.))*np.exp(-np.maximum(t-o,0)/.055)*a,0) for o,a in ((0,1.),(.24,.7)))+.12*filt(noise(.62),'low',160)*np.exp(-t/.09),.004,.1)
@_n
def tramp(d=1.5): t=T(d); return fade(np.tanh(1.8*swp(30+58*np.exp(-t/.07)))*np.exp(-t/.26)+.5*filt(noise(d),'low',230,3)*np.exp(-t/.2)+.16*filt(noise(d),'band',[300,1500])*np.exp(-t/.05),.003,.3)     # Mammut-Schritt
@_n
def ding():      # Handy-Ton: zwei helle Glockentoene
    t=T(1.1); return fade(sum(np.where(t>=o,sum(q*np.sin(2*np.pi*f*r*(t-o))*np.exp(-np.maximum(t-o,0)/z) for r,q,z in ((1,1,.3),(2,.3,.14),(3.01,.12,.07))),0) for o,f in ((0,1318.5),(.11,1760.))),.001,.2)
@_n
def low():       # Akku fast leer: drei fallende Toene
    t=T(.75); return fade(sum(np.where((t>=o),np.sin(2*np.pi*f*(t-o))*np.exp(-np.maximum(t-o,0)/.09)*(1+.2*np.sign(np.sin(2*np.pi*f*(t-o)))),0) for o,f in ((0,880.),(.16,698.5),(.32,523.3))),.002,.1)
@_n
def shh(d=.55): t=T(d); return fade(filt(noise(d),'band',[2300,7600])*np.sin(np.pi*(t/d)**.5)**.7,.03,.15)
@_n
def crack(d=.5):
    o=np.zeros(int(d*SR))
    for i in range(26): k=int((rs.random()**2.2)*(d-.03)*SR); x=filt(noise(.022),'high',900+rs.random()*2500)*np.exp(-T(.022)/.004)*(1-.8*k/len(o)); o[k:k+len(x)]+=x[:len(o)-k]
    return o+.5*swp(70+260*np.exp(-T(d)/.03))*np.exp(-T(d)/.08)
@_n
def flame(d=.9): t=T(d); u=t/d; return fade(filt(noise(d),'band',[180,2400])*np.sin(np.pi*u**.45)**1.3*(.75+.25*np.sin(2*np.pi*13*t))+.7*filt(noise(d),'low',160)*np.sin(np.pi*u**.5),.02,.2)
@_n
def hah(d=.5,up=0): t=T(d); return fade(filt(noise(d),'band',[500,2600])*np.sin(np.pi*(t/d)**(1.5 if up else .5))**1.4,.02,.1)     # Atem
@_n
def swell(d=2.,m=45): t=T(d); return fade(sum(np.sin(2*np.pi*nt(m+k)*t*(1+.002*k)+k)*a for k,a in ((0,1),(7,.6),(12,.5),(19,.25)))*(t/d)**2.4,.05,.03)
@_n
def horn(d=1.3): t=T(d); f=116; return fade(filt(np.tanh(2*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.26*t))),'low',900)*np.minimum(1,t/.12),.05,.35)
_st={}
def ST(n,lv,t,pan=0.,wet=0.,rate=1.,d=1.4,hp=120):      # Stimme aus der erfundenen Sprache
    if n not in _st: _st[n]=wf.read(P+f'stim/{n}.wav')[1].astype(np.float64)/32768
    x=filt(_st[n],'high',hp); x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x) if rate!=1 else x; play(t,norm(fade(x,.004,.03)),lv,pan,wet,d); return t+len(x)/SR
