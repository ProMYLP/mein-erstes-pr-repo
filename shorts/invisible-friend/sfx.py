# Geraeusche fuer den Freund-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(47); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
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
# ---------- Neue Klaenge fuer dieses Short ----------
def muh(d=.5,f=138): t=T(d); u=t/d; g=f*(.86+.3*np.sin(np.pi*np.minimum(1,u*1.15))**.7); saw=2*((np.cumsum(g)/SR)%1)-1; o=np.clip(np.sin(np.pi*u)*1.3,0,1); return fade((filt(saw,'band',[180,420])*1.1+filt(saw,'band',[480,900])*o*.9+filt(saw,'band',[1700,2500])*o*.18)*np.minimum(1,u*9)*(1-u**4),.03,.1)
def haha(f=180,k=5,rate=5.4):              # Lachen: kurze Silben, fallend
    o=np.zeros(int((k/rate+.2)*SR))
    for i in range(k):
        d=.13; t=T(d); u=t/d; g=f*(1.18-.05*i)*(1.12-.3*u); saw=2*((np.cumsum(g)/SR)%1)-1; y=(filt(saw,'band',[600,1000])*1.1+filt(saw,'band',[1150,1600])*.6+filt(saw,'band',[2500,3300])*.22)*np.sin(np.pi*u)**.6+filt(noise(d),'band',[900,4200])*np.exp(-t/.03)*.28; a=int(i/rate*SR); o[a:a+len(y)]+=y*(1-.09*i)
    return fade(o,.003,.03)
def grollen(d,a=.15,r=.2): t=T(d); return fade(np.tanh(2.2*filt(noise(d),'low',95,3)*(.8+.2*np.sin(2*np.pi*3.1*t)))*.9+filt(noise(d),'band',[120,520])*.35*(.6+.4*np.sin(2*np.pi*1.3*t+1))+filt(noise(d),'band',[900,3800])*.06*(.5+.5*np.sin(2*np.pi*7*t)),a,r)
def mahlen(d=.3): t=T(d); return fade(filt(noise(d),'band',[180,1500])*(.45+.55*np.abs(np.sin(2*np.pi*31*t+rs.random()*6)))*np.sin(np.pi*t/d)**.4,.01,.04)   # Stein reibt auf Stein
def vorbei(d=1.4,m=.5,f=150):              # Felsen rauscht vorbei, Ton faellt
    t=T(d); u=t/d; e=np.exp(-((u-m)/.16)**2)+.35*np.exp(-((u-m)/.34)**2); k=1/(1+np.exp((u-m)*16)); y=np.tanh(1.8*(2*((np.cumsum(f*(.62+.5*k))/SR)%1)-1)); return fade((filt(y,'low',700)*.35+filt(noise(d),'band',[90,700])*.9+filt(noise(d),'band',[700,5200])*.45*k+filt(noise(d),'low',80)*1.2)*e,.05,.1)
def hupe(d=.34): t=T(d); return fade(filt(sum(np.tanh(1.5*(2*((f*t)%1)-1)) for f in (233,277,349)),'low',1900)*.22,.015,.05)
def zisch(d=.5): t=T(d); return fade(filt(noise(d),'band',[2200,8000])*np.exp(-t/(d*.4))*.4,.01,.1)
# ---------- Neue Klaenge fuer dieses Short ----------
def grunz(d=.24,f=96): t=T(d); u=t/d; g=f*(1+.95*np.sin(np.pi*u)); saw=2*((np.cumsum(g)/SR)%1)-1; y=filt(np.tanh(3*saw*(.6+.4*np.sin(2*np.pi*41*t))),'band',[380,1250])+filt(noise(d),'band',[700,2600])*.35; return fade(y*np.sin(np.pi*u)**.6*.8,.006,.03)      # Sparschwein
def mega(d=.9,f=640): return fade(filt(np.tanh(4.5*aaah(d,f)),'band',[620,3400])*.5,.02,.06)                       # Schrei durch das Megafon
def dumpf(x): return filt(x,'low',380,3)*2.2                                                                        # wie durch dicke Kopfhoerer
def kasse():                               # Registrierkasse: Taste, Schublade, Glocke
    o=np.zeros(int(1.5*SR)); 
    for a,x,g in ((0,tick(1500),.7),(.05,tick(1100),.6),(.09,mahlen(.16),.5),(.24,thud(.12,150),.5),(.10,bell(100,1.1),.8),(.10,ting(107,.8),.5)): k=int(a*SR); o[k:k+len(x)]+=x*g
    return o
def klirr(m=101): 
    o=np.zeros(int(.6*SR)); 
    for a,x,g in ((0,ting(m,.5),.7),(.004,ting(m+6.4,.4),.4),(0,tick(2400),.6),(0,thud(.08,240),.4),(.05,ting(m+.3,.3),.25)): k=int(a*SR); o[k:k+len(x)]+=x*g
    return o
def regenr(d):                             # echter Regen
    o=filt(noise(d),'band',[900,8500])*.10
    for i in range(int(d*120)): y=filt(noise(.03),'band',[1200+rs.random()*2200,8000])*np.exp(-T(.03)/(.0015+.004*rs.random()))*rs.random()**2; a=int(rs.random()*(d-.04)*SR); o[a:a+len(y)]+=y*.7
    return fade(o,.05,.12)
def rolle(d=.9): t=T(d); u=t/d; return fade(filt(noise(d),'band',[1600,8500])*(.45+.55*np.abs(np.sin(2*np.pi*(9*t+16*t*t/d))))*np.sin(np.pi*u**.7)**.6*.55,.01,.05)
def abzieh(d=.36): t=T(d); u=t/d; return fade(filt(noise(d),'band',[900,3200])*(1-u)*(.4+.6*(np.sin(2*np.pi*74*t)>0))*.8+filt(noise(d),'band',[2500,9000])*u*(.4+.6*(np.sin(2*np.pi*96*t)>0))*.7,.01,.02)
def gicker(f=500,k=4,rate=8.2): return haha(f,k,rate)
def stempel(): return fade(np.pad(thud(.3,74)*1.1,(0,int(.3*SR)))+.6*impact(.6,58,.8),.0005,.05)
def bremse(d=.42): t=T(d); u=t/d; return fade((swp(1250-420*u+60*np.sin(2*np.pi*31*t))*.24+filt(noise(d),'band',[1500,6000])*.34)*(1-u)**.6,.01,.05)
def karton(d=.3): t=T(d); return fade(filt(noise(d),'band',[220,1700])*(.5+.5*np.abs(np.sin(2*np.pi*19*t+rs.random()*6)))*np.sin(np.pi*t/d)**.6*.9,.01,.04)
def tueren(): 
    o=np.zeros(int(1.4*SR)); 
    for a,m,g in ((0,88,.8),(.13,92,.7),(.30,88,.35),(.42,92,.25)): x=ting(m,.9); k=int(a*SR); o[k:k+len(x)]+=x*g
    return o
# --- neue Klaenge fuer den Riesen ---
def ein(d=1.75,f=43):                      # Riese atmet rasselnd ein
    t=T(d); u=t/d; g=.5+.5*np.sin(2*np.pi*(19+7*u)*t); saw=2*((np.cumsum(f*(1+.25*u))/SR)%1)-1
    return fade((filt(noise(d),'band',[90,620])*(.25+.75*g)*1.1+filt(np.tanh(2*saw)*g,'band',[60,520])*.75)*np.sin(np.pi*u**.8)**1.1,.05,.1)
def aus(d=1.7,f=780):                      # und pfeifend wieder aus
    t=T(d); u=t/d; return fade((filt(noise(d),'band',[180,1300])*.5+swp(f*(1.12-.34*u+.02*np.sin(2*np.pi*5.5*t)))*.16*np.sin(np.pi*u)**.7)*np.sin(np.pi*u**.75)**1.2,.05,.2)
def rumms(d=1.6,f=34):                     # etwas Riesiges schlaegt auf
    t=T(d); return fade(np.tanh(3*swp(f+95*np.exp(-t/.05))*np.exp(-t/(d*.22)))+.7*filt(noise(d),'low',500)*np.exp(-t/.10)+.25*filt(noise(d),'band',[500,2600])*np.exp(-t/.07),.001,.3)
def kratzr(d=.17): t=T(d); return fade(filt(noise(d),'band',[260,2100])*np.sin(np.pi*t/d)**.7*(.6+.4*np.sin(2*np.pi*64*t)),.008,.03)
def gurgel(d=.8,f=120):                    # Bauch grummelt
    t=T(d); g=f*(1+.35*np.sin(2*np.pi*3.4*t)+.2*np.sin(2*np.pi*7.9*t+1)); return fade(np.tanh(2.5*swp(g))*(.45+.55*np.abs(np.sin(2*np.pi*9.5*t+2*np.sin(2*np.pi*1.7*t))))*np.sin(np.pi*t/d)**.6*.6,.02,.08)
def bett(d=.7): t=T(d); u=t/d; f=92+46*np.sin(np.pi*u)+9*np.sin(2*np.pi*14*t); x=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(np.tanh(2*x)*(.4+.6*np.abs(np.sin(2*np.pi*17*t))),'band',[140,1500])*np.sin(np.pi*u)*.7,.03,.08)
def matz(): t=T(.3); return fade(swp(82+120*np.exp(-t/.018))*np.exp(-t/.05)*.9+filt(noise(.3),'band',[160,900])*np.exp(-t/.05)*.6,.001,.05)
def schreiter(q,g,pan=0): X.add(q,tuch(.12),g*.5,pan); X.add(q+.05,step(120),g,pan)
VX=wf.read('voice.wav')[1].astype(np.float64); VX=VX.mean(1) if VX.ndim>1 else VX

# --- neue Klaenge fuer diese Geschichte ---
def klatsch():                             # Haende klatschen zusammen
    t=T(.24); e=sum(np.where(t>=o,np.exp(-np.maximum(t-o,0)/.0035),0) for o in (0,.009,.019))+.55*np.where(t>=.019,np.exp(-np.maximum(t-.019,0)/.042),0); return fade(filt(noise(.24),'band',[820,3900])*e*.75+swp(260*np.exp(-t/.02)+150)*np.exp(-t/.02)*.35,.0005,.03)
def bump(): t=T(.3); return fade(swp(105+150*np.exp(-t/.018))*np.exp(-t/.06)*1.0+filt(noise(.3),'band',[260,1500])*np.exp(-t/.02)*.35,.001,.05)
def wackel(d=.92): t=T(d); u=t/d; return fade(swp(640*(1.55**np.sin(2*np.pi*3.34*t+.6)))*(.75+.25*np.sin(2*np.pi*6.7*t))*np.minimum(1,(1-u)*6)*.34,.02,.04)
def gruss_(q,k=1.,d=.92,pan=0):            # CLAP, BUMP, WIGGLE: ueberall derselbe Klang, daran erkennt Milo ihn
    X.add(q-.12,whoosh(.13,True),.16*k,pan); X.add(q,klatsch(),1.0*k,pan); D.add(q,klatsch(),.35*k,pan)
    X.add(q+.52,bump(),.95*k,pan); X.add(q+.52,pop(260,620,.10),.30*k,pan); D.add(q+.52,bump(),.25*k,pan)
    X.add(q+1.04,wackel(d),.42*k,pan); m=int(d/.15); [X.add(q+1.05+j*.15,flapp(.12),.30*k,(-1)**j*.45) for j in range(m)]
def motor(d): t=T(d); x=2*((np.cumsum(41*(1+.02*np.sin(2*np.pi*2.1*t)))/SR)%1)-1; return fade((filt(x,'low',210)*.9+filt(noise(d),'band',[60,420])*.5)*(.78+.22*np.sin(2*np.pi*13.6*t)),.12,.2)
def spruehen(d,ph=0.): t=T(d); return fade(filt(noise(d),'band',[1300,7200])*(.25+.75*np.abs(np.sin(np.pi*(1.6*t+ph)))**2)*.35,.05,.1)
def tapp(a,b,g=.06,pan=(0,0)):             # Tippen am Handy
    q=a
    while q<b: X.add(q,tick(2100+900*rs.random()),g*(.5+.5*rs.random()),pan[0]+(pan[1]-pan[0])*(q-a)/(b-a)); q+=.07+.13*rs.random()
def lauf_(a,b,dt,g,pan=(0,0),f=120):       # Schritte
    q=a
    while q<b: X.add(q,step(f+12*rs.random()),g*(.85+.3*rs.random()),pan[0]+(pan[1]-pan[0])*(q-a)/(b-a)); q+=dt
# --- Umgebung ---
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                               # Huellkurve: Staerke g in den Abschnitten (a,b,g)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((0,3.66,.45),(7.35,13.02,.45),(16.37,20.95,.42),(36.14,37.29,.25),(37.90,38.46,.25),(72.86,END,.5))
raum_=an((3.69,7.33,.5),(13.04,16.35,.45),(20.97,25.13,.4),(25.15,29.5,.42),(38.5,43.3,.4),(43.31,46.0,.35),(52.75,61.8,.42),(62.3,72.82,.42))
A.b+=st(170,800)*(wn*(.6+.4*np.sin(2*np.pi*.33*t+1)*np.sin(2*np.pi*.47*t))*.026)[:,None]
A.b+=st(120,520)*(raum_*.016)[:,None]
A.b+=st(55,190)*(an((46.1,52.6,1.))*.035)[:,None]                                                    # im Schrank: dumpf
for a,b,g in ((.4,3.5,.03),(7.6,9.4,.022),(9.8,12.9,.03),(16.6,18.7,.028),(53.2,56.8,.018),(63.0,69.0,.012),(73.0,76.8,.035)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.9+1.4*rs.random()
# --- Uebergaenge ---
no=('1','3b','6b','9','10','12','12b','13b','14','M1','M2','M3','M4','M5','15','17b','18','18b','18c','19','22','23b','28','28b','30')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
def leser_(a,b):                            # Mann mit Zeitung geht durch zwei huepfende Kinder
    lauf_(a,b,.29,.30,(0,0),95); X.add(a+.04,page(.3),.26); X.add(a+.42,page(.22),.18)
    for k in range(4): X.add(a+.30+k*.42,thud(.10,170),.16,-.45) if a+.30+k*.42<b else None; X.add(a+.12+k*.42,thud(.10,190),.14,.45) if a+.12+k*.42<b else None
# 1-2
leser_(.03,.72); X.add(.05,boing(),.16,.4); X.add(.36,quietsch(.12,760),.14,.45); X.add(.62,whoosh(.18,True),.16); X.add(.84,ting(91,.6),.10,-.3)
X.add(2.42,hoch(.16,420,900),.13,.2); pp(2.45,3,.50,.1); D.add(2.47,ting(91,.8),.14,.1); D.add(2.52,ting(95,.8),.10,.1); X.add(2.84,thud(.13,150),.34,.1)
# 3: Schule
for q,f,p in ((3.86,560,-.3),(4.35,610,.3),(4.95,570,-.2)): X.add(q,gicker(f,4),.055,p)
X.add(4.1,scrib(.2),.10,-.5); X.add(4.6,scrib(.2),.10,.5); X.add(5.05,kreide(.16),.22); X.add(5.27,kreide(.2),.24); X.add(5.50,kreide(.09),.30)
X.add(5.60,whoosh(.2,True),.26); X.add(5.70,step(190),.30,.1); X.add(5.80,step(210),.24,.1); D.add(5.64,impact(1.0,44,.08),.20); [X.add(5.95+k*.3,clock(),.05) for k in range(3)]
X.add(6.70,whoosh(.14,True),.26,-.3); X.add(6.72,whoosh(.14,True),.26,.3); pp(6.80,-2,.42,-.35); pp(6.88,3,.42,.35); X.add(7.12,gicker(520,3),.05,.5)
# 4: Bus
A.add(7.33,motor(2.28),.30,0); X.add(7.36,hupe(.24),.20,.3); X.add(7.52,zisch(.4),.16,.2); X.add(8.30,coin(),.34,.1); X.add(8.56,shut(),.22,.1); D.add(8.62,ting(93,.6),.08,.1)
for k in range(4): X.add(8.24+k*.24,tuch(.12),.10,-.5+.28*k); X.add(8.29+k*.24,step(150),.13,-.5+.28*k)
X.add(9.18,quietsch(.10,820),.10,.4)
# 5: Verstecken
lauf_(9.62,10.12,.10,.17,(-.4,0),170); X.add(10.14,quietsch(.14,640),.24); X.add(10.15,bremse(.16),.14)
for p,dt,o in ((-.7,.088,0),(.7,.092,.03),(-.4,.10,.05)): lauf_(10.52+o,10.96,dt,.16,(p,p*.3),160)
X.add(10.95,bremse(.26),.24,-.4); pp(11.0,5,.36,-.35); X.add(11.22,quietsch(.09,700),.14,-.4); X.add(11.46,quietsch(.09,820),.14,-.4)
X.add(11.62,whoosh(.4,False),.20,-.6); lauf_(11.66,12.20,.09,.13,(-.4,-.95),160); lauf_(11.0,11.7,.10,.07,(.2,.9),160)
X.add(12.34,slide(500,1200,.12),.18,.2); pp(12.44,7,.32,.2); D.add(12.50,ting(95,.7),.12,.2)
# 6: Mama
X.add(13.12,klirr(98),.06,-.4); X.add(13.30,ting(86,.25),.08,-.4); X.add(13.62,gicker(560,3),.05,.1); X.add(13.86,klirr(101),.05,.2); X.add(13.90,thud(.08,240),.14,.2)
X.add(14.16,tuch(.25),.18,.4); D.add(14.18,ting(62,.9),.07)
X.add(15.60,quietsch(.34,420),.20,-.4); X.add(15.99,pop(500,1100,.08),.28,-.3); D.add(16.02,ting(93,.5),.09,-.2)
# 7: cool
lauf_(16.44,17.55,.29,.30,(-.15,.15),105); X.add(16.50,slide(1600,700,.13),.16); X.add(16.64,patsch(),.44); X.add(16.65,metall(1900,.3),.20,-.2); X.add(16.67,metall(2100,.3),.16,.2); D.add(16.74,ting(98,.8),.12)
for k in range(6): X.add(17.66+k*.115,tuch(.10),.17,(-1)**k*.3)
X.add(18.30,whoosh(.18,True),.22); X.add(18.36,step(150),.20,-.3); X.add(18.40,step(160),.20,.3)
gruss_(19.00,1.0,.92)
# 8: jeder Geburtstag
X.add(21.02,hupe(.16),.10,.5); X.add(21.08,poof(.3),.12)
for k,q in enumerate((21.66,22.02,22.30)):
    X.add(q-.10,hoch(.16,380+110*k,900+260*k),.20,-.25); pp(q,2*k,.52,-.25); X.add(q+.01,poof(.35),.24,-.25); X.add(q+.01,boing(),.12+.04*k,-.25); D.add(q+.03,ting(86+3*k,.8),.12,-.2); X.add(q+.02,crack(3,.12),.12,-.2)
X.add(22.62,pfiff(.3),.04,.5)
X.add(23.62,patsch(),.30,.25); X.add(23.66,runter(.42,620,210),.12,.25)
# 10-11: kein Hallo
X.add(25.24,tuch(.2),.10,-.1); X.add(25.38,tuch(.2),.10,-.1); lauf_(25.32,27.5,.31,.26,(.85,-.8),112); tapp(25.45,27.3,.075,(.8,-.6)); D.add(25.62,ting(100,.3),.05,.7)
X.add(26.52,quietsch(.16,480),.13,.1); X.add(26.62,tuch(.22),.12,.1)
X.add(27.70,tuch(.25),.20,-.3); lauf_(27.62,29.42,.31,.25,(.8,.35),112); tapp(27.7,29.3,.07,(.7,.4)); X.add(28.9,heart(),.22); X.add(29.28,heart(),.28)
# 12: mitten durch mich hindurch
X.add(29.20,rever(.42),.22); D.add(29.60,whoosh(1.1,True,140,2400),.62); D.add(29.60,impact(2.4,36,.06),.55); D.add(29.64,shimmer(1.6,86),.20); D.add(29.70,glow(1.4,62),.18); X.add(29.62,tuch(.6),.30)
for k in range(5): D.add(30.02+k*.31,step(112),.17*.72**k,-.3-.14*k)
D.add(31.24,glow(1.2,74),.12); X.add(31.30,heart(),.40); X.add(31.86,heart(),.50); X.add(32.24,heart(),.55); D.add(31.92,shimmer(.9,92),.08)
# 13: der Spiegel
for k in range(3): X.add(32.62+k*.24,scrib(.16),.16,-.5)
D.add(33.24,impact(1.8,34,.05),.42); D.add(33.26,ting(64,1.4),.20); D.add(33.30,ting(65,1.4),.13); X.add(33.98,riser_(.72,120,520),.16)
X.add(34.78,tuch(.28),.20); D.add(35.06,shimmer(.6,88),.10); X.add(35.10,heart(),.42)
# Rueckblick: fuenf Bilder, aus denen er verschwindet
for k,i in enumerate(('M1','M2','M3','M4','M5')): q=SH[i]; X.add(q-.01,shut(),.20,(-1)**k*.3); D.add(q+.09,poof(.45),.16,(-1)**k*.3); D.add(q+.10,ting(93-2*k,.7),.10,(-1)**k*.3)
# 15-16: die Zeichnung
X.add(38.50,page(.32),.32); X.add(39.52,page(.22),.24); X.add(40.30,sniff(.22),.16)
for k,q in enumerate((40.94,41.22)): pp(q,-3+4*k,.40,.3); X.add(q+.01,boing(),.10,.3); X.add(q+.01,poof(.3),.16,.3)
for k in range(4): X.add(41.56+k*.13,flapp(.12),.24,.1*(-1)**k)
X.add(42.10,karton(.28),.55,.1); X.add(42.10,thud(.2,95),.50,.1); X.add(42.12,poof(.4),.14,.1); D.add(42.12,impact(1.4,40,.05),.24)
# 17: der Schrank
X.add(43.34,karton(.2),.16,.4); X.add(43.62,thud(.12,120),.24); X.add(43.66,quietsch(.10,900),.10,.5); X.add(44.42,tuch(.2),.14,-.2); X.add(44.72,piep(),.07,-.5); X.add(44.84,piep(),.055,-.5)
X.add(45.36,creak(.66),.24,-.4); X.add(45.40,creak(.62),.20,.4); D.add(46.06,thud(.3,64),.85); X.add(46.06,karton(.12),.5); X.add(46.08,tick(700),.30); D.add(46.08,impact(1.8,38,.08),.30)
X.add(46.95,tuch(.3),.10)
for q,g,dt,k_,m in ((47.70,.30,.30,4,44),(48.93,.38,.19,7,41),(50.27,.46,.125,13,38)):
    D.add(q,impact(1.8,m,.10),g); X.add(q,tick(1200),.18); [X.add(q+.04+j*dt,clock(),.13*(1-.5*j/k_),(-1)**j*.35) for j in range(k_)]
X.add(48.04,patsch(),.10,.4); X.add(48.30,quietsch(.09,880),.07,.5); X.add(48.60,patsch(),.08,.4)
D.add(51.36,snore(.62,84,.6),.10); [X.add(51.05+k*.09,tick(3000),.035,.5) for k in range(9)]; X.add(51.9,quietsch(.09,1500),.05,.5)
# 19: die Tuer geht auf
[D.add(52.18+k*.12,step(210),.17+.03*k,.3-.1*k) for k in range(4)]; X.add(52.62,tick(800),.40); X.add(52.63,thud(.12,170),.30); X.add(52.68,creak(.58),.34); D.add(52.72,whoosh(.9,True,300,6000),.30); D.add(52.78,shimmer(1.9,86),.24); D.add(52.78,glow(1.8,72),.22); D.add(53.30,thud(.16,110),.30)
X.add(54.38,hoch(.14,600,1200),.10); pp(54.42,5,.26); X.add(54.78,thud(.11,190),.26); D.add(54.74,ting(91,.6),.10,.3); D.add(54.92,ting(95,.6),.09,.35)
pp(56.02,-2,.26); X.add(56.04,patsch(),.16); X.add(56.10,tuch(.2),.12)
X.add(56.94,whoosh(.18,True),.20,.3); gruss_(57.42,1.0,.60)
# 22-24
X.add(59.12,tuch(.2),.10); [X.add(59.76+k*.16,blub(470+70*(k%2)),.12,(-1)**k*.25) for k in range(5)]; X.add(60.12,sniff(.24),.22)
X.add(60.62,whoosh(.16,True),.20,.2); pp(60.72,6,.24,.3)
lauf_(61.40,61.66,.13,.22,(.1,.1),100); X.add(61.84,runter(.36,900,320),.20); X.add(62.24,karton(.36),.85); X.add(62.24,thud(.28,78),.95); X.add(62.26,klirr(92),.22,.2); X.add(62.34,quietsch(.11,960),.26,.2); X.add(62.40,klirr(97),.14,-.3); D.add(62.24,impact(1.2,42,.3),.34)
X.add(62.70,tuch(.25),.26,.3); X.add(62.80,thud(.2,82),.44,.3)
# 25-27: ich weine nicht
A.add(64.14,spruehen(1.6,.1),.16,-.35); [X.add(64.26+k*.17,blub(430+90*(k%3)),.10,-.35) for k in range(9)]; X.add(64.54,whoosh(.14,True),.18,.2); X.add(65.40,sniff(.24),.28,-.3)
A.add(65.74,spruehen(1.34,.0),.42,0); [X.add(65.80+k*.105,blub(400+110*(k%4)),.12,(-1)**k*.5) for k in range(12)]; X.add(65.84,tuch(.2),.20); X.add(66.78,sniff(.26),.36)
A.add(67.06,spruehen(2.3,.3),.12,-.6); [X.add(67.2+k*.26,blub(450+80*(k%3)),.06,-.6) for k in range(8)]
X.add(68.56,haha(170,3,5.0),.10,.5); X.add(69.12,sniff(.22),.18,.5)
# 28: nie vergessen
X.add(69.64,page(.34),.40); D.add(69.70,shimmer(1.3,84),.10); X.add(71.36,tuch(.3),.16,.3); X.add(71.44,riser_(.50,220,980),.16)
X.add(71.96,klatsch(),.62); D.add(71.96,klatsch(),.40); D.add(71.96,impact(2.4,45,.20),.50); D.add(71.98,shimmer(2.0,91),.26); D.add(71.98,glow(2.0,72),.22)
for k,m in enumerate((88,91,95,100)): D.add(72.14+k*.16,ting(m,.9),.12,-.4+.27*k)
# 29-30: wie am Anfang
leser_(72.86,74.40); X.add(72.90,boing(),.14,.4); X.add(73.40,quietsch(.12,780),.12,.45)
X.add(74.36,whoosh(.22,True),.16); X.add(75.95,tick(1700),.12); D.add(75.97,ting(86,.6),.07)
X.add(76.86,page(.34),.50,.1); X.add(76.98,quietsch(.14,520),.12,.1); pp(77.42,4,.26,.15); D.add(77.44,ting(93,.8),.13,.15); X.add(77.67,pop(300,900,.12),.46,-.25); X.add(77.69,quietsch(.2,640),.20,-.25)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
# echte Stille: vor dem Durchlaufen, vor "It was me", in der Sekunde vor der Tuer
m=np.ones(N); tt=np.arange(N)/SR
for a,b,lo in ((29.50,29.585,.0),(34.70,34.77,.0),(35.46,35.53,.1),(61.74,61.82,.25)): m*=np.interp(tt,[a-.03,a,b,b+.006],[1,lo,lo,1])
out*=m[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
