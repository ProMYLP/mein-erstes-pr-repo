# Geraeusche fuer das Schatten-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(23); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
w=lambda i,k=0: L[i]['words'][k][1]
T=lambda d: np.arange(int(d*SR))/SR
filt=lambda x,k,f,o=2: sosfilt(butter(o,f,btype=k,fs=SR,output='sos'),x)
noise=lambda d: rs.standard_normal(int(d*SR))
nt=lambda m: 440*2**((m-69)/12)
def fade(x,a=.003,r=.01): x=x.copy(); A=min(len(x)//2,max(1,int(a*SR))); R=min(len(x)//2,max(1,int(r*SR))); x[:A]*=np.linspace(0,1,A); x[-R:]*=np.linspace(1,0,R); return x
class Bus:
    def __init__(s): s.b=np.zeros((N+3*SR,2))
    def add(s,t,x,g=1,pan=0):
        i=int(round(t*SR)); 
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(s.b)-i)
        if n>0: s.b[i:i+n,0]+=x[:n]*g*np.cos((pan+1)*np.pi/4)*1.414; s.b[i:i+n,1]+=x[:n]*g*np.sin((pan+1)*np.pi/4)*1.414
def rev(x,d=1.4,wet=.3,hp=250):
    n=int(d*SR); t=np.arange(n)/SR; o=x.copy()
    for c in (0,1): ir=filt(rs.standard_normal(n),'high',hp)*np.exp(-t/(d*.22)); ir/=np.sqrt((ir**2).sum()); o[:,c]+=wet*fftconvolve(x[:,c],ir)[:len(x)]
    return o
swp=lambda f: np.sin(2*np.pi*np.cumsum(f)/SR)
def pop(f0=420,f1=980,d=.09): t=T(d); return fade(swp(f0+(f1-f0)*(t/d)**.6)*np.exp(-t/(d*.45)),.002,.01)*.8
def ting(m=93,d=.7): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in ((1,.5,.16),(1.51,.3,.09),(2.63,.25,.05),(4.1,.12,.03))),.001)
def bell(m,d=1.8): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in ((1,1,.6),(2,.35,.35),(2.76,.28,.2),(5.4,.12,.08))),.002,.1)*.5
def whoosh(d=.32,up=True,lo=500,hi=7000): t=T(d); u=t/d; x=noise(d); e=np.sin(np.pi*u**(1.7 if up else .6))**2; return fade((filt(x,'band',[lo,lo*4])*(1-u)+filt(x,'band',[hi/4,hi])*u)*e*.8)
def impact(d=2.0,lo=36,n=.5): t=T(d); return fade(np.tanh(2.4*swp(lo+80*np.exp(-t/.08))*np.exp(-t/(d*.28)))+n*filt(noise(d),'low',2200)*np.exp(-t/.12)+.2*filt(noise(d),'high',3000)*np.exp(-t/.22),r=.25)
def thud(d=.25,f=70): t=T(d); return fade(swp(f+90*np.exp(-t/.02))*np.exp(-t/.06)+.3*filt(noise(d),'low',900)*np.exp(-t/.02))
def tick(f=2600): t=T(.05); return fade(np.sin(2*np.pi*f*t)*np.exp(-t/.006)+.5*filt(noise(.05),'high',4000)*np.exp(-t/.003),.0005)
def clock(): t=T(.16); return fade((np.sin(2*np.pi*1250*t)+.6*np.sin(2*np.pi*2050*t))*np.exp(-t/.018)+.5*filt(noise(.16),'band',[1500,5000])*np.exp(-t/.006),.0005)
def step(f=110): t=T(.11); return fade(swp(f+60*np.exp(-t/.01))*np.exp(-t/.025)*.8+filt(noise(.11),'band',[700,3200])*np.exp(-t/.014)*.35,.001)
def heart(): t=T(.42); b=lambda o,a: np.where(t>=o,np.sin(2*np.pi*52*(t-o))*np.exp(-np.maximum(t-o,0)/.055)*a,0); return fade(np.tanh(2.2*(b(0,1)+b(.17,.75))),.004,.03)
def page(d=.3):
    t=T(d); u=t/d; x=filt(noise(d),'band',[1400,9000])*(np.sin(np.pi*u**.7)**2)*(.6+.4*np.sin(2*np.pi*(18+30*u)*t)**2)*.7; k=int(d*.8*SR); y=filt(noise(.03),'band',[900,5000])*np.exp(-T(.03)/.008); m=min(len(y),len(x)-k); x[k:k+m]+=.6*y[:m]; return fade(x)
def scrib(d=.2): t=T(d); return fade(filt(noise(d),'band',[2600,8200])*(np.abs(np.sin(2*np.pi*9*t+rs.random()*6))**.7)*np.sin(np.pi*t/d)**.5*.5,.01,.03)
def rever(d=.7): return whoosh(d,True,700,9000)*np.linspace(0,1,int(d*SR))**1.6
def shimmer(d=1.4,base=84): 
    o=np.zeros(int((d+1)*SR)); 
    for i in range(int(d*13)): x=ting(base+[0,2,4,7,9,12,14,16,19][rs.integers(0,9)],.6); k=int((i/13+rs.random()*.04)*SR); o[k:k+len(x)]+=x[:len(o)-k]*(1-i/(d*13)*.7)
    return o*.4
def poof(d=.5): t=T(d); return fade(filt(noise(d),'band',[300,3600])*np.exp(-t/.11)*.9+swp(700*np.exp(-t/.12)+90)*np.exp(-t/.1)*.5,.003,.05)
def boing(): t=T(.38); return fade(swp(260+170*np.exp(-t/.09)*np.cos(2*np.pi*15*t)+120*t/.38)*np.exp(-t/.14)*.7,.002,.03)
def creak(d=.55): t=T(d); f=210+130*np.sin(np.pi*t/d)+18*np.sin(2*np.pi*23*t); x=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(x*(.5+.5*np.abs(np.sin(2*np.pi*31*t))),'band',[500,2600])*np.sin(np.pi*t/d)*.5,.02,.05)
def crack(k=6,d=.16):          # Schale knackt
    t=T(d+.12); o=np.zeros(len(t))
    for i in range(k):
        a=int((i/k)**1.3*d*SR); y=filt(noise(.05),'band',[1100+rs.random()*900,6500])*np.exp(-T(.05)/(.004+.006*rs.random()))*(.6+.6*rs.random()); m=min(len(y),len(o)-a); o[a:a+m]+=y[:m]
    return fade(o*1.5+.35*swp(300*np.exp(-t/.03)+90)*np.exp(-t/.03),.0005,.02)
def suck(d=.42): t=T(d); u=t/d; return fade((swp(240*(6.5**u))*.35+filt(noise(d),'band',[500,5200])*.5)*u**1.8,.02,.006)
def rain(d,n,lo=88): 
    o=np.zeros(int((d+1)*SR))
    for i in range(n): x=ting(lo+[0,3,5,7,10,12,15,17][rs.integers(0,8)],.35); a=int(rs.random()*d*SR); o[a:a+len(x)]+=x*(.25+.6*rs.random())
    return o*.32
def slide(f0=260,f1=980,d=.3): t=T(d); u=t/d; return fade(swp(f0*(f1/f0)**u)*np.sin(np.pi*np.minimum(1,u*1.02))**.5*.4,.01,.02)
def stroh(d=.35): t=T(d); return fade(filt(noise(d),'band',[1800,8000])*np.abs(np.sin(2*np.pi*17*t+rs.random()*6))**2*np.sin(np.pi*t/d)*.5,.01,.04)
def glow(d,m=74): t=T(d); return fade(sum(np.sin(2*np.pi*nt(m+k)*t*(1+.0012*j))*a for k,a in ((0,.5),(7,.35),(12,.3),(16,.2),(19,.14)) for j in (-1,1))*.25*(.75+.25*np.sin(2*np.pi*3.1*t)),min(.3,d*.3),min(.5,d*.4))
def deess(v,lim=-10):        # zu scharfe S-Laute je Zeile auf lim dB unter die Stimme druecken
    v=v.copy(); hp=butter(4,5000,btype='high',fs=SR,output='sos'); bp=butter(3,[900,4000],btype='band',fs=SR,output='sos'); rms=lambda x,n: np.sqrt(np.convolve((x**2).mean(1),np.ones(n)/n,'same'))+1e-7
    for l in T_['lines']:
        q=slice(max(0,int((l['t0']-.05)*SR)),min(len(v),int((l['t1']+.1)*SR))); x=v[q]; h=sosfiltfilt(hp,x,axis=0); g=np.minimum(1,rms(sosfiltfilt(bp,x,axis=0),480).max()*10**(lim/20)/rms(h,240)); g=np.convolve(np.pad(g,240,mode='edge'),np.ones(481)/481,'valid'); v[q]=x-h*(1-g)[:,None]
    return v
# ---------- Neue Klaenge fuer Weihnachten ----------
def schelle(d=.22):             # ein Schlag Schlittenglocken
    t=T(d); o=np.zeros(len(t))
    for _ in range(11): f=3600+rs.random()*6400; o+=np.sin(2*np.pi*f*t+rs.random()*6)*np.exp(-t/(.02+.05*rs.random()))*(.4+.6*rs.random())
    return fade(o*.15+.22*filt(noise(d),'high',6500)*np.exp(-t/.02),.001,.03)
def jingle(d,rate=6.2,acc=.5):
    o=np.zeros(int((d+.3)*SR))
    for i in range(int(d*rate)): x=schelle()*(1 if i%2==0 else acc)*(.8+.3*rs.random()); a=int((i/rate+rs.random()*.008)*SR); o[a:a+len(x)]+=x[:len(o)-a]
    return o
def turm(m=62,d=4.0,k=.5): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t/(q*d/4)) for r,a,q,p in ((.5,.5,2.2,0),(1,.8,1.5,1),(1.25,.4,1.1,2),(1.5,.35,.8,.5),(2,.9,.9,1.5),(2.52,.3,.5,.3),(3.01,.35,.4,2.2),(4.03,.25,.25,1.1),(5.3,.15,.14,.7)))*.4+k*filt(noise(d),'band',[1500,6000])*np.exp(-t/.008),.0008,.3)
def feuer(d):
    t=T(d); o=filt(noise(d),'low',240)*.22*(.7+.3*np.sin(2*np.pi*1.7*t))
    for _ in range(int(d*10)): a=int(rs.random()*(d-.06)*SR); y=filt(noise(.05),'band',[900+rs.random()*1500,8000])*np.exp(-T(.05)/(.002+.005*rs.random()))*rs.random()**2; o[a:a+len(y)]+=y
    return fade(o,.2,.3)
def snore(d=1.0,f=72,pf=0.):    # rasselnd ein, leise pfeifend aus
    t=T(d); u=t/d; saw=2*((np.cumsum(f*(1+.12*np.sin(2*np.pi*3*t)+.25*u))/SR)%1)-1; p=np.maximum(0,saw)**3; ein=filt((p*1.3+.5*noise(d)*p),'band',[190,1900])*np.where(u<.52,np.sin(np.pi*np.minimum(1,u/.52))**.8,0)
    q=np.clip((u-.6)/.4,0,1); return fade(ein*1.5+filt(noise(d),'band',[900,3600])*np.sin(np.pi*q)*.14+pf*swp(1650-650*q)*np.sin(np.pi*q)*.22,.01,.04)
def baa(f=430,d=.42): t=T(d); u=t/d; saw=2*((np.cumsum(f*(1+.06*np.sin(2*np.pi*11*t))*(1.08-.12*u))/SR)%1)-1; return fade((filt(saw,'band',[650,1500])*1.1+filt(saw,'band',[2100,3200])*.5)*(.65+.35*np.sin(2*np.pi*11*t+1.2))*np.minimum(1,u*14)*(1-u)**.5,.005,.04)
def sniff(d=.2): t=T(d); u=t/d; return fade(filt(noise(d),'band',[900,5200])*u**1.4*(1-.2*np.sin(2*np.pi*28*t))*.5,.01,.015)
def schnee(d=.14): t=T(d); return fade(filt(noise(d),'band',[1400,7500])*np.sin(np.pi*t/d)**.6*(.35+.65*np.abs(np.sin(2*np.pi*(38+20*rs.random())*t+rs.random()*6)))*.55+.4*swp(150*np.exp(-t/.02)+60)*np.exp(-t/.03),.002,.02)
def gulp(): t=T(.2); return fade(swp(260+420*np.clip((t-.05)/.1,0,1)**2)*np.sin(np.pi*np.minimum(1,t/.19))**.7*.6,.004,.02)
def piep(): t=T(.09); return fade(np.sign(np.sin(2*np.pi*2050*t))*.25+np.sin(2*np.pi*2050*t)*.4,.002,.01)
def tuch(d=.4): t=T(d); return fade(filt(noise(d),'band',[350,3400])*np.sin(np.pi*t/d)**1.5*(.7+.3*np.sin(2*np.pi*13*t))*.6,.02,.05)
def gleit(d): t=T(d); return fade(filt(noise(d),'band',[700,3800])*(.7+.3*np.sin(2*np.pi*2.3*t))*.5,.15,.25)
CR=np.load('../last-awake/crowd.npz'); CK=[resample_poly(CR[k].astype(float),2,1) for k in CR.files]
X,D,A=Bus(),Bus(),Bus()   # X: trocken, D: mit Raum, A: Umgebung
def jubel(q,n=24,spread=.45,g=.1,hi=1.):   # die Stadt jubelt
    for _ in range(n): x=CK[rs.integers(len(CK))]; k=(.9+.24*rs.random())*hi; x=np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x); D.add(q+rs.random()**1.4*spread,fade(x,.005,.05),g*(.35+.65*rs.random()),rs.random()*1.7-.85)
s=lambda i: SH[i]
def riser_(d=1.0,f0=180,f1=900): t=T(d); u=t/d; return fade((swp(f0*(f1/f0)**u)*.25+filt(noise(d),'band',[900,6500])*.5)*u**2.2,.02,.012)
def munch_(k=3):
    o=np.zeros(int((k*.17+.1)*SR))
    for i in range(k): a=int(i*.17*SR); y=(filt(noise(.09),'band',[450,2400])*np.exp(-T(.09)/.022)+.4*swp(190*np.exp(-T(.09)/.03)+70)*np.exp(-T(.09)/.02)); o[a:a+len(y)]+=y*(.8+.3*rs.random())
    return fade(o,.002,.02)
def drain_(d=.9): t=T(d); u=t/d; return fade((swp(1500*(.13**u)+20*np.sin(2*np.pi*9*t))*.4+filt(noise(d),'band',[400,2600])*.18)*(1-u)**.7*np.minimum(1,u*12),.01,.08)
# ---------- Neue Klaenge fuer dieses Short ----------
def pfiff(d=.5,f=2700,rate=36):            # Trillerpfeife mit Kugel
    t=T(d); k=np.sin(2*np.pi*rate*t+3*np.sin(2*np.pi*2.1*t)); y=swp(f*(1+.018*k)*(1+.03*np.minimum(1,t/.05)))+.55*swp(f*1.07*(1+.02*k))+.12*swp(f*2.02*(1+.018*k)); return fade((y*(.5+.5*np.clip(.5+.8*k,0,1))+filt(noise(d),'band',[2200,7000])*.16)*np.minimum(1,t/.02)*.34,.004,.05)
def honk(f=430,d=.3):                      # Gans
    t=T(d); u=t/d; g=f*np.where(u<.3,1+.5*u/.3,1.62-.3*(u-.3)/.7)*(1+.02*np.sin(2*np.pi*47*t)); saw=2*((np.cumsum(g)/SR)%1)-1; sub=np.sign(np.sin(np.pi*np.cumsum(g)/SR*1.0)); y=saw*(1+.35*sub)+.12*noise(d); return fade((filt(y,'band',[750,1500])*1.3+filt(y,'band',[2300,3500])*.75+filt(y,'band',[300,650])*.35)*np.minimum(1,u*16)*(1-u**3)*.8,.003,.04)
def eis(d=.6,k=9,tief=1.):                 # Eis reisst: scharfer Knall, singender Ton nach unten, Knistern
    t=T(d); o=swp(170+5200*np.exp(-t/.028))*np.exp(-t/.085)*.7+filt(noise(d),'high',2500)*np.exp(-t/.007)*.9+swp(70+160*np.exp(-t/.03))*np.exp(-t/.09)*.6*tief
    for i in range(k): a=int((.02+(d-.08)*rs.random()**1.6)*SR); y=filt(noise(.04),'band',[1300+rs.random()*1800,8500])*np.exp(-T(.04)/(.002+.006*rs.random()))*(.15+.6*rs.random()); m=min(len(y),len(o)-a); o[a:a+m]+=y[:m]
    return fade(o,.0005,.05)
def knister(d,rate=26):                    # leises Knistern im Eis
    o=np.zeros(int(d*SR))
    for i in range(int(d*rate)): a=int(rs.random()*(d-.05)*SR); y=filt(noise(.03),'band',[1500+rs.random()*2500,9000])*np.exp(-T(.03)/(.0015+.004*rs.random()))*rs.random()**1.7; o[a:a+len(y)]+=y
    return fade(o,.02,.05)
def bruch(d=1.5):                          # Eis bricht: Wumms, Splitter, Wasser
    t=T(d); o=impact(d,38,.5)*.8; n=len(o)
    for q in (0,.05,.12,.2,.33): x=eis(.5,12); a=int(q*SR); m=min(len(x),n-a); o[a:a+m]+=x[:m]*(.9-q)
    for i in range(22): x=ting(90+[0,3,5,7,10,12,15][rs.integers(0,7)],.4); a=int((.06+rs.random()**1.5*.7)*SR); m=min(len(x),n-a); o[a:a+m]+=x[:m]*.12*rs.random()
    return fade(o+filt(noise(d),'band',[250,2600])*np.interp(t,[0,.12,.3,d],[0,.1,.45,0])*.5,.0005,.2)
def platsch(k=1.):                         # Suppe klatscht auf
    t=T(.2); return fade(filt(noise(.2),'band',[350*k,3200])*np.exp(-t/.03)*.8+swp((300*np.exp(-t/.025)+140+420*np.clip((t-.05)/.08,0,1)**2*(rs.random()+.3))*k)*np.exp(-t/.045)*.6,.001,.03)
def suppe(d,rate=24):                      # Suppenregen
    o=np.zeros(int((d+.3)*SR))
    for i in range(int(d*rate)): x=platsch(.7+rs.random()*1.3); a=int(rs.random()*d*SR); o[a:a+len(x)]+=x*(.12+.5*rs.random()**2)
    return o
def schirm():                              # Regenschirm springt auf
    t=T(.42); o=tuch(.42)*.5+np.where(t>.05,filt(noise(.42),'band',[160,2600])*np.exp(-np.maximum(t-.05,0)/.035)*1.3+np.sin(2*np.pi*95*t)*np.exp(-np.maximum(t-.05,0)/.05)*.8,0); x=tick(3200); o[:len(x)]+=x*.6; return fade(o,.001,.05)
def metall(f=900,d=.5): t=T(d); return fade(sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t/q) for r,a,q in ((1,.6,.16),(1.58,.5,.12),(2.41,.45,.1),(3.33,.35,.07),(4.7,.25,.05),(6.1,.18,.03)))*.5+filt(noise(d),'high',3500)*np.exp(-t/.004)*.6,.0005,.05)
def funken(d=.3): 
    o=np.zeros(int((d+.05)*SR))
    for i in range(int(d*110)): a=int(rs.random()**1.7*d*SR); y=filt(noise(.012),'high',4500)*np.exp(-T(.012)/.0018)*rs.random(); o[a:a+len(y)]+=y
    return fade(o,.001,.03)
def wirbel(d,f0=.35):                      # Portal: rauschender Strudel mit singendem Kern
    t=T(d); p=.5+.5*np.sin(2*np.pi*1.7*t); x=noise(d); a=filt(x,'band',[260,900]); b=filt(x,'band',[1100,3400]); return fade((a*(1-p)*.7+b*p*.34)*.8+sum(np.sin(2*np.pi*nt(m)*(1+.004*np.sin(2*np.pi*(.7+.2*j)*t))*t)*g for j,(m,g) in enumerate(((57,.16),(64,.12),(71,.09),(76,.05)))),min(.15,d*.3),min(.3,d*.4))
def saug(d=.55): t=T(d); u=t/d; return fade((swp(300*(5.5**(u**1.3)))*.3*(.7+.3*np.sin(2*np.pi*(9+22*u)*t))+filt(noise(d),'band',[600,6000])*.42*u)*np.sin(np.pi*np.minimum(1,u*1.0))**.7,.02,.03)   # Paket fliegt ins Portal
def zapp(): t=T(.5); return fade((swp(1900*np.exp(-t/.07)+240)*np.exp(-t/.09)*.5+filt(noise(.5),'band',[900,7000])*np.exp(-t/.06)*.35+np.sin(2*np.pi*nt(76)*t)*np.exp(-t/.16)*.2+np.sin(2*np.pi*nt(83)*t)*np.exp(-t/.13)*.14),.002,.08)
def kreide(d=.16): t=T(d); return fade(filt(noise(d),'band',[1800,5600])*(.55+.45*np.sin(2*np.pi*62*t+rs.random()*6))*np.sin(np.pi*t/d)**.4*.45+tick(2000)[:1].sum()*0,.004,.02)+np.pad(tick(1500)*.35,(0,max(0,int(d*SR)-int(.05*SR))))[:int(d*SR)]
def patsch(): t=T(.09); return fade(filt(noise(.09),'band',[500,3800])*np.exp(-t/.014)*.8+swp(330*np.exp(-t/.02)+120)*np.exp(-t/.02)*.5,.001,.015)   # Gaensefuss
def flapp(d=.13): t=T(d); return fade(filt(noise(d),'band',[250,1900])*np.sin(np.pi*t/d)**1.5*.8,.01,.03)
def sprung(f=95): t=T(.3); return fade(swp(f*(1+1.6*np.exp(-t/.05)))*np.exp(-t/.07)*.8,.002,.05)

def bird():
    o=np.zeros(int(.9*SR)); p=0; b=2600+rs.random()*1600
    for _ in range(rs.integers(2,6)):
        d=.05+rs.random()*.07; t=T(d); f=b*(1+.22*np.sin(2*np.pi*(6+rs.random()*8)*t+rs.random()*6)+(rs.random()-.4)*.5*t/d); y=swp(f)*np.sin(np.pi*t/d)**1.3; i=int(p*SR)
        if i+len(y)>len(o): break
        o[i:i+len(y)]+=y; p+=d+.03+rs.random()*.06
    return o*.5
def coin(): t=T(.8); return fade(sum(np.where(t>=o,(np.sin(2*np.pi*f*(t-o))+.5*np.sin(2*np.pi*f*2.41*(t-o)))*np.exp(-np.maximum(t-o,0)/.12),0) for o,f in ((0,2093),(.07,2637),(.12,3136)))*.28+.35*filt(noise(.8),'high',5000)*np.exp(-t/.03),.001,.05)
def peep(f=2500,d=.13): t=T(d); u=t/d; y=swp(f*(1+.42*np.sin(np.pi*u*.8)))*np.sin(np.pi*u)**.8; return fade((y+.25*y**3)*.5,.004,.02)
def shut(): t=T(.16); c=lambda o,g: np.where(t>=o,np.exp(-np.maximum(t-o,0)/.006)*g,0); return fade(filt(noise(.16),'band',[1300,8000])*(c(0,1)+c(.07,.8))*.9,.0005)
# ---------- Neue Klaenge fuer dieses Short ----------
def wuff(f=430,d=.15): t=T(d); u=t/d; g=f*(1.25-.7*u); saw=2*((np.cumsum(g)/SR)%1)-1; y=np.tanh(2*(saw+.35*noise(d))); return fade((filt(y,'band',[420,1100])*1.2+filt(y,'band',[1500,2600])*.45)*np.minimum(1,u*14)*np.exp(-t/.055)*1.1,.002,.03)
def winsel(f=1150,d=.34): t=T(d); u=t/d; y=swp(f*(1-.34*u+.05*np.sin(2*np.pi*7*t))); return fade((y+.22*swp(f*2.02*(1-.34*u)))*np.sin(np.pi*u)**.8*.42,.02,.05)
def knurr(d=.6,f=74): t=T(d); saw=2*((np.cumsum(f*(1+.05*np.sin(2*np.pi*3*t)))/SR)%1)-1; return fade(filt(np.tanh(3*saw*(.55+.45*np.sin(2*np.pi*27*t))),'band',[160,1300])*np.sin(np.pi*np.minimum(1,t/d))**.5*.5,.04,.08)
def kratz(d=.42): t=T(d); u=t/d; v=np.sin(2*np.pi*(2.1*u+.55*u*u))*(1-.5*u); return fade((filt(noise(d),'band',[900,5200])*np.abs(v)**.7*.8+swp(500+900*np.abs(v))*np.abs(v)*.35)*(1-u)**.4,.002,.03)   # Plattenspieler-Kratzer
def aaah(d=.9,f=590): t=T(d); g=f*(1+.045*np.sin(2*np.pi*7.5*t)+.12*np.minimum(1,t/.12)); saw=2*((np.cumsum(g)/SR)%1)-1; return fade((filt(saw,'band',[720,1150])*1.1+filt(saw,'band',[1250,1750])*.7+filt(saw,'band',[2700,3500])*.25+swp(g)*.2)*(.85+.15*np.sin(2*np.pi*11*t))*.6,.03,.08)   # Schrei
def quietsch(d=.1,f=980): t=T(d); return fade(swp(f*(1+.4*np.sin(np.pi*t/d)))*np.sin(np.pi*t/d)**.7*.35,.005,.015)
def grille(d=.6): t=T(d); return fade(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*33*t)>.1)*(np.sin(2*np.pi*3.4*t+.2)>-.1)*.3,.02,.05)
def blub(f=240): t=T(.14); return fade(swp(f+260*(t/.14)**2)*np.sin(np.pi*t/.14)**.7*.6,.004,.02)
def runter(d=.26,f0=1150,f1=240): t=T(d); return fade((swp(f0*(f1/f0)**(t/d))+.25*swp(2*f0*(f1/f0)**(t/d)))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.45*.4,.008,.03)   # Lotusfloete nach unten
def hoch(d=.3,f0=420,f1=1500): t=T(d); return fade((swp(f0*(f1/f0)**((t/d)**.8))+.25*swp(2*f0*(f1/f0)**((t/d)**.8)))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.45*.4,.008,.03)
U=json.load(open('uhr.json')); NU,WEG=U['null'],U['weg']
# ---------- Umgebung: Voegel und Wind am Tag, Wasser am See, Stille bei Null ----------
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                    # Huellkurve: 1 in den Abschnitten (a,b,staerke)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((0,WEG,.55),(WEG,s('8b'),.3),(s('10'),s('16.9'),.35),(s('16.9'),s('17'),.5),(NU,s('20')-.02,1.0),(s('20'),s('22a'),.4),(s('23x'),END,.5))
A.b+=st(170,800)*(wn*(.6+.4*np.sin(2*np.pi*.23*t+1)*np.sin(2*np.pi*.41*t))*.032)[:,None]
A.b+=st(260,1500)*(an((s('16.9'),s('17'),1.))*(.55+.45*np.sin(2*np.pi*.75*t+2))*.05)[:,None]+st(1800,6000)*(an((s('16.9'),s('17'),1.))*(.4+.6*np.sin(2*np.pi*.75*t+2.6)**2)*.012)[:,None]
for a,b,g in ((.2,WEG-.4,.05),(s('10.4'),s('16.9'),.022),(s('16.9'),s('17')-.3,.06),(s('17')+.3,s('17x')-.2,.05),(s('23x')+.2,s('24')-.2,.05),(s('25x'),s('26'),.045),(91.2,END-.3,.06)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.75+1.3*rs.random()
# ---------- Uebergaenge ----------
no=('1','1.7','2','2.5','2.11','2x','3b','4b','5b','7b','8','8b','9','9.2','9.4','11.6','12.8','12x','13.7','14.4','15x','16.9','17.4','17x','18','18.5','19','19b','19c','20a','20b','20','21','21.2','21.4','21x','22a','22b','22c','22d','22e','22f','23','23x','24','24x','25','25x','26','26.3','27','27x')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.13,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
steps=lambda ts,g,f=140,pan=0,dp=0: [X.add(q,step(f*(1+.06*(k%2))),g,pan+dp*k) for k,q in enumerate(ts)]
# die Uhr: jede Sekunde ein Schlag, im Zeitraffer 20 schnelle, die letzten zehn lauter
q=WEG; k=0
while q<U['fa']: X.add(q,clock(),.2 if k else .34); k+=1; q=WEG+k
[X.add(U['fa']+i*(U['fb']-U['fa'])/20,tick(2300+300*(i%2)),.16) for i in range(20)]
[X.add(NU-k,clock() if k%2 else resample_poly(clock(),7,6),(.34 if k<=5 else .27 if k<=10 else .17)) for k in range(35,0,-1)]
[X.add(NU-k-.18,heart(),.24+.05*(5-k)) for k in (5,4,3,2,1)]
# 1: der Schatten rutscht aus
X.add(0,whoosh(.2,False),.2); D.add(.02,ting(88),.14); steps((.1,.27),.14); X.add(.40,quietsch(.12,700),.3,.3); X.add(.42,hoch(.36),.34,.3); X.add(.96,thud(.3,74),.62,.3); X.add(.97,patsch(),.3,.3); X.add(1.08,platsch(.8),.34,.3); X.add(1.66,whoosh(.2,True),.1); X.add(2.62,gulp(),.24)
# 2: noch mal der Schatten, dann die Suche, dann die falsche Banane
steps((3.0,3.18,3.36,3.54),.1); X.add(3.61,quietsch(.12,700),.26); X.add(3.63,hoch(.36),.3); X.add(4.17,thud(.26,76),.5); X.add(4.18,patsch(),.22)
steps((4.36,4.58,4.8,5.02,5.24),.09,190); [X.add(q,quietsch(.07,1250),.07,.1) for q in (4.34,4.78,5.2)]
X.add(5.34,whoosh(.16,True),.2); D.add(5.42,shimmer(.9,86),.16); D.add(5.44,bell(86,1.6),.12); steps((6.34,6.45),.14)
X.add(6.51,quietsch(.14,700),.4); X.add(6.53,hoch(.4,420,1700),.42); X.add(7.07,thud(.4,66),.8); X.add(7.07,impact(.5,46,.35),.24); X.add(7.09,patsch(),.4); X.add(7.2,platsch(1.),.5); X.add(7.24,suppe(.3,10),.1)
# 3: der Hund und die Ruestung
[X.add(7.52+i*.088,step(190+20*(i%2)),.05+.013*i,.9-.07*i) for i in range(9)]; X.add(7.7,knurr(.5),.16,.6); X.add(8.29,munch_(1),.5,.25); X.add(8.3,thud(.2,96),.34,.25); X.add(8.31,hoch(.24,600,1700),.2,.25); [X.add(8.34+i*.37,knurr(.3,86),.18,.3) for i in range(3)]; [X.add(8.66+i*.37,sprung(170),.12,.2) for i in range(3)]; D.add(9.34,runter(.18,1500,900),.12,.25)
[(X.add(q,metall(640+40*(k%2),.16),.1,.2-.1*k),X.add(q,step(100),.2,.2-.1*k)) for k,q in enumerate((9.58,9.76,9.94,10.12))]; [X.add(9.72+i*.08,step(200),.05+.014*i,.8-.08*i) for i in range(7)]; X.add(10.14,wuff(),.2,.5)
D.add(10.30,metall(430,1.3),.6,.15); X.add(10.30,metall(760,.6),.34,.15); X.add(10.30,thud(.3,84),.44,.15); [D.add(10.52+i*.13,ting(91+(i*5)%9,.5),.09,.3) for i in range(5)]; X.add(10.92,winsel(1050,.32),.3,.4)
# 4: Hose weg
X.add(12.43,runter(.24),.36,.3); X.add(12.66,flapp(.2),.5,.3); X.add(12.68,thud(.12,140),.24,.3); X.add(12.76,boing(),.16,.3); X.add(12.8,gulp(),.2,-.4)
X.add(13.28,whoosh(.2,True),.18); D.add(13.36,shimmer(.7,86),.12); X.add(13.5,patsch(),.16); X.add(14.22,runter(.22,1000,220),.4); X.add(14.43,flapp(.22),.6); X.add(14.44,thud(.18,120),.36); X.add(14.52,boing(),.2); D.add(14.6,ting(79,.6),.08)
# 5: Oma tanzt und gewinnt
[X.add(q,step(170),.13,.3) for q in (15.24,15.48,15.71,15.95,16.19,16.43)]; X.add(16.62,page(.22),.3); D.add(16.68,ting(93),.12); [(D.add(q,ting(m,.4),.12),X.add(q,tick(1500),.12)) for q,m in ((16.96,84),(17.12,84),(17.28,84))]
D.add(17.92,coin(),.4); X.add(17.92,poof(),.3); D.add(17.94,bell(86,1.4),.2); jubel(18.0,26,.5,.085); [X.add(18.0+i*.11,page(.16),.13,(-1)**i*.5) for i in range(7)]; D.add(18.3,coin(),.2,.4); D.add(18.56,coin(),.16,-.4)
# 6-7: tolles System ... bis heute
[D.add(q,ting(m,.6),.09,p) for q,m,p in ((19.2,91,-.4),(19.28,95,0),(19.36,98,.4))]; X.add(21.24,runter(.62,620,170),.22,.3); X.add(21.66,tuch(.3),.16,.3); X.add(22.02,thud(.3,62),.36,.3); pp(22.0,-5,.22,-.4); X.add(22.14,pop(300,900,.12),.3,.4); D.add(22.18,ting(86,.9),.12,.4)
X.add(23.05,tuch(.24),.14); D.add(WEG,poof(.6),.34,.2); D.add(WEG+.02,runter(.4,900,150),.12,.2); D.add(WEG+.05,rever(.3),.06); pp(WEG+.25,3,.16,.2); D.add(24.36,bell(50,2.6),.16)
# 8: eine Minute zu leben
pp(25.82,-7,.22); X.add(26.5,riser_(.24,140,420),.14); D.add(26.74,impact(1.8,34,.35),.62); [X.add(q,heart(),.32) for q in (27.36,28.4)]; X.add(28.36,sniff(.24),.3)
# 9: zwanzig Sekunden schreien, mit der Gans
X.add(28.64,aaah(.4,620),.16); X.add(29.02,aaah(.62,560),.10,-.2); steps(np.arange(29.06,29.62,.07),.12,170,-.6,.15); X.add(29.65,aaah(1.16,600),.12,-.35); [(X.add(q,honk(440+20*i,.26),.2 if i<3 else .36,.35),D.add(q,honk(440+20*i,.26),.12,.35)) for i,q in enumerate((29.7,30.0,30.3,30.52))]
# 10: rennen
steps(np.arange(30.92,33.5,.143),.2); [X.add(q,whoosh(.26,True),.12,p) for q,p in ((31.95,.5),(32.85,.5))]
# 11: Leos Fahrrad
steps((33.58,33.70),.16,140,.5); X.add(33.74,gleit(.28),.34,.4); X.add(34.0,page(.2),.14,-.4)
for q,f,g,p in ((34.9,520,.4,0),(34.99,880,.26,.3),(35.12,640,.24,-.3),(35.3,1180,.16,.2)): D.add(q,metall(f,.7),g*.6,p); X.add(q,metall(f*1.3,.2),g*.5,p)
X.add(34.9,thud(.3,80),.5); X.add(34.92,creak(.36),.14); D.add(35.2,ting(76,.8),.1); X.add(35.9,metall(1700,.4),.26,.2); D.add(35.9,ting(96,.7),.18,.2); [X.add(36.0+i*.09,tick(900+30*i),.1,.25+.05*i) for i in range(5)]; D.add(36.62,metall(560,.8),.26,.5); X.add(36.62,thud(.16,120),.34,.5); X.add(36.7,sniff(.18),.2,-.4)
# 12: der Hund war's nicht
steps((36.92,37.03),.12,140,.5); X.add(38.60,winsel(980,.24),.26,-.4); D.add(38.96,thud(.5,44),.26); X.add(39.3,creak(.62),.13,-.3); X.add(39.52,grille(.56),.3,.5); pp(40.13,2,.34,-.3); X.add(40.15,thud(.1,170),.24,-.3); X.add(40.3,wuff(),.34,.2); X.add(40.52,wuff(470),.32,.2); [X.add(40.2+i*.12,flapp(.08),.1,.3) for i in range(6)]
# 13: der Schnurrbart
steps((40.99,41.1),.12,140,.5); D.add(41.0,ting(93,.8),.1); D.add(41.05,shimmer(.6,88),.06); X.add(43.44,whoosh(.36,True),.2,-.2); X.add(43.5,creak(.24),.1,-.2); D.add(43.74,ting(98,1.),.3,-.1); D.add(43.76,shimmer(.8,88),.16); X.add(44.2,boing(),.3,-.2); X.add(44.5,quietsch(.14,900),.2,-.2); X.add(44.66,quietsch(.14,1050),.2,-.2)
# 14: die Donuts
X.add(45.06,munch_(4),.13,-.3); X.add(45.1,munch_(4),.13,.1); X.add(46.0,munch_(2),.12,-.3); X.add(46.46,kratz(),.44); X.add(47.1,runter(.4,800,260),.12,-.4); X.add(47.55,thud(.14,130),.44,-.4); X.add(47.56,patsch(),.3,-.4); X.add(47.8,gulp(),.36,.2)
# 15: die Suppe
[X.add(48.24+i*.21,blub(170+40*((i*7)%5)),.13,-.1+.1*(i%3)) for i in range(9)]; X.add(50.05,hoch(.44,260,900),.2); X.add(50.1,platsch(.6),.3); X.add(50.5,quietsch(.16,620),.24); X.add(50.54,suppe(.5,16),.16); D.add(50.52,impact(1.0,46,.2),.3); [X.add(q,blub(f),.26) for q,f in ((50.86,420),(51.06,360),(51.28,460))]
# 16: das Auto im See
[X.add(51.58+i*.175,quietsch(.09,860+90*(i%2)),.1,-.4) for i in range(6)]; steps((51.55,51.66),.12,140,.5); X.add(53.3,platsch(1.2),.36); [X.add(q,blub(f),g,p) for q,f,g,p in ((53.95,180,.36,.4),(54.1,230,.3,.5),(54.3,200,.24,.4),(55.55,190,.26,.4),(55.7,240,.22,.5))]; X.add(54.72,honk(430,.42),.46); D.add(54.72,honk(430,.42),.5); X.add(55.24,flapp(.16),.2)
# 17: Emma
X.add(56.04,tuch(.2),.12,-.3); [(X.add(q,pop(500+90*i,1200+160*i,.08),.14,-.3+.1*i),D.add(q+.02,ting((86,90,93,98)[i],.6),.08,-.3+.1*i)) for i,q in enumerate((58.22,58.36,58.5,58.64))]; [X.add(q,piep(),.16) for q in (58.93,59.07,59.21)]; X.add(59.0,gulp(),.24,.3); X.add(59.66,whoosh(.2,True),.08,.4)
# 18-19: hinlegen, drei, zwei, eins
X.add(60.3,tuch(.4),.16); X.add(60.92,thud(.26,64),.34); [D.add(NU-k,impact(1.0,46-4*(3-k),.22),.34+.12*(3-k)) for k in (3,2,1)]; [X.add(63.78+i*.09+rs.random()*.03,step(80+20*rs.random()),.2,rs.random()*1.6-.8) for i in range(10)]; X.add(64.95,riser_(.78,120,760),.26)
# 20: Dunkel, Stille ... eine Wolke
D.add(NU,thud(.8,40),.4); D.add(NU+.02,runter(.7,420,90),.1); pp(67.05,5,.34); D.add(67.07,ting(88,.5),.1); X.add(67.34,peep(2700,.12),.2,.6); X.add(67.47,peep(3000,.1),.18,.6); D.add(67.68,shimmer(1.0,86),.1); X.add(68.72,peep(1500,.16),.2); X.add(68.9,peep(1900,.14),.16)
# 21: kein Schatten
for q,z in ((69.23,(69.31,69.39)),(69.67,(69.73,69.79))): X.add(q,shut(),.24); [X.add(a,scrib(.14),.26,p) for a,p in zip(z,(-.4,.4))]; X.add(z[1]+.12,thud(.12,130),.34)
X.add(70.36,whoosh(.2,False),.1); [X.add(70.72+i*.1+rs.random()*.02,step(90+15*(i%3)),.12+.02*i,(-1)**i*.6) for i in range(7)]; [(X.add(71.47+i*.07,whoosh(.14,True),.12,(-1)**i*.5),X.add(71.58+i*.07,pop(300-24*i,560-40*i,.09),.2,(-1)**i*.5)) for i in range(6)]
# 22: alle zusammen
for q in (72.28,72.99,73.88,75.1,76.3,77.04): X.add(q,thud(.26,70),.4); D.add(q,impact(.6,52,.3),.16)
X.add(72.3,metall(1300,.4),.18,-.4); D.add(73.0,ting(84,.9),.16); X.add(73.9,boing(),.16); X.add(74.86,quietsch(.12,800),.14); [X.add(q,thud(.09,200),.34,-.3) for q in (76.02,76.16)]; X.add(76.32,platsch(.5),.2,-.4); X.add(77.06,platsch(.6),.22); [X.add(q,blub(f),.16,p) for q,f,p in ((77.86,430,.4),(77.98,380,-.4))]; X.add(78.07,fade(filt(noise(.3),'band',[700,5200])*np.exp(-T(.3)/.09),.004,.05),.4); X.add(78.09,platsch(.8),.36); X.add(78.3,suppe(.45,18),.2)
# 23-25: die Sonne, der Schatten rennt, Hand in Hand
D.add(78.8,shimmer(1.2,84),.12); D.add(79.1,glow(1.2,74),.12); X.add(79.1,whoosh(.4,True),.08); X.add(79.55,knurr(.5,80),.12,-.4); D.add(80.44,shimmer(.8,82),.14,.5); D.add(80.5,rever(.3),.08,.5)
gal=lambda a,b,g,p=0,k=1.: [(X.add(q+rs.random()*.016,step(80+36*(i%3)),g*(.7+.6*rs.random())*(1 if k==1. else np.interp(q,[a,b],[1,k])),np.clip(p+rs.random()*.8-.4,-1,1))) for i,q in enumerate(np.arange(a,b,.052))]
steps(np.arange(81.7,82.94,.143),.24,150,.2); gal(82.0,82.92,.17,-.3); X.add(82.3,wuff(400),.24,-.2); X.add(82.62,wuff(440),.24,-.2); X.add(82.95,boing(),.14); X.add(82.96,sniff(.26),.3); D.add(82.98,ting(79,.5),.08)
steps(np.arange(83.66,85.36,.143),.12,150); steps(np.arange(83.72,85.36,.143),.09,190,.3); D.add(84.9,bell(86,1.8),.12); D.add(85.42,shimmer(.8,86),.08); pp(86.03,4,.16,.3)
# 26-27: lauf!
X.add(86.49,tuch(.14),.24); X.add(86.52,patsch(),.14); X.add(87.22,whoosh(.4,True,300,5200),.34); X.add(87.3,poof(),.26,.2); [X.add(q,step(150+20*(i%2)),.26*np.interp(q,[87.3,88.3],[1,.35]),min(.9,.2+i*.1)) for i,q in enumerate(np.arange(87.3,88.3,.075))]; gal(87.6,88.44,.09,.3); X.add(88.08,wuff(380),.16,-.3)
steps(np.arange(88.5,90.36,.143),.2,150,-.15); steps(np.arange(88.57,90.36,.143),.15,190,.15); gal(88.5,90.3,.06,.4); [X.add(q,clock(),.14,-.5) for q in (90.02,90.27)]
# Schluss: angekommen, Eis zu zweit
steps(np.arange(90.42,90.9,.075),.2,160,-.4,.08); X.add(90.92,gleit(.2),.26,-.2); D.add(91.1,ting(91,.7),.1,.3); X.add(91.64,pop(420,1100,.1),.3,.3); D.add(91.66,ting(98,1.),.18,.3); D.add(91.68,shimmer(.9,88),.12,.3)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
m=np.ones(N); a,b=int((NU+.9)*SR),int(67.0*SR); m[a:b]=.55; out*=m[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
