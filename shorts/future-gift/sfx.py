# Geraeusche fuer das Zukunfts-Geschenk-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(23); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
w=lambda i,k=0: L[i]['words'][k][1]
T=lambda d: np.arange(int(d*SR))/SR
filt=lambda x,k,f,o=2: sosfilt(butter(o,f,btype=k,fs=SR,output='sos'),x)
noise=lambda d: rs.standard_normal(int(d*SR))
nt=lambda m: 440*2**((m-69)/12)
def fade(x,a=.003,r=.01): x=x.copy(); A=max(1,int(a*SR)); R=max(1,int(r*SR)); x[:A]*=np.linspace(0,1,A); x[-R:]*=np.linspace(1,0,R); return x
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

# ---------- Umgebung ----------
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                    # Huellkurve: 1 in den Abschnitten (a,b,staerke)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((s('3b'),s('4'),.4),(s('4b'),s('5'),.45),(s('5b'),s('6'),1.),(s('10.9'),s('11'),1.1),(s('11'),s('15.9'),.7),(s('15.9'),s('15.13'),.5),(s('15.13'),s('16.5'),.7),(s('16b'),s('17'),.6))
sw=np.interp(t,[s('18')-.35,s('18')+.1,s('18b'),s('19')-.05,s('19')+.05],[0,1,1.05,.8,0]); boe=.55+.45*np.sin(2*np.pi*.33*t+.4)*np.sin(2*np.pi*.21*t+1)
A.b+=st(170,700)*(wn*(.6+.4*np.sin(2*np.pi*.23*t+1)*np.sin(2*np.pi*.41*t))*.045)[:,None]+st(900,2600)*(wn*(.5+.5*np.sin(2*np.pi*.31*t)*np.sin(2*np.pi*.17*t+2))*.005)[:,None]
A.b+=st(220,760)*(sw*boe*.13)[:,None]+st(760,1500)*(sw*boe**2*.035)[:,None]+st(2600,7000)*(sw*(.6+.4*boe)*.012)[:,None]
for a,b,g in ((0,s('3b'),.1),(s('4'),s('4b'),.1),(s('5'),s('5b'),.1),(s('7'),s('8'),.09),(s('17'),s('18')-.3,.14),(s('20.11'),s('21'),.09)): A.add(a,feuer(b-a),g)
hm=np.stack([sum(np.sin(2*np.pi*f*t+p+c)*g for f,p,g in ((58,0,.5),(116.4,1,.3),(174,2,.14)))*.03 for c in (0,.7)],1); A.b+=hm*an((s('19.5')+.5,s('20.11'),1),(s('21'),END,.8))[:,None]      # Maschine brummt
[A.add(a,wirbel(b-a),g,p) for a,b,g,p in ((0,s('2')+.3,.09,.4),(s('19.5')+.5,s('20'),.12,0),(s('20'),s('20.11'),.08,0),(s('20.11'),82.6,.07,.4),(s('21'),s('23')+2.2,.06,.1))]
# ---------- Uebergaenge ----------
no=('1','2','3b.6','3c','4c','5b','5c','7.4','7b','8','9','9b','10.6','10.8','11','12','12b','12b.3','15','15.5','15.9','15.13','15b','16','16.5','16.8','16.11','17','18','18.4','18b','19','19.3','19.5','19.9','20.7','20.11','22','23')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.12,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
# 1-2: Das Paket faellt aus dem Portal
X.add(0,zapp(),.34,.3); X.add(.0,whoosh(.26,False),.24,.3); X.add(.23,thud(.3,78),.56,.25); X.add(.24,poof(),.24,.25); D.add(.26,ting(88),.1,.3); X.add(.46,thud(.16,110),.2,.25); D.add(.5,shimmer(.7,86),.08); X.add(s('1.6')-.1,whoosh(.22,True),.1)
X.add(2.84,creak(.3),.1); [(pp(q,m,.26,p),D.add(q+.02,ting(86+m,.4),.06,p)) for q,m,p in ((3.07,0,-.4),(3.29,4,.4),(3.51,9,0))]
# 3: Regenschirm
X.add(s('3')+.02,ting(90),.1); X.add(5.73,schirm(),.6); X.add(5.76,poof(),.14); D.add(5.8,shimmer(.5,86),.08); X.add(6.18,boing(),.09)
[X.add(6.6+i*.082+rs.random()*.012,metall(620+60*(i%3),.2),.05+.012*i,(i%2-.5)*.5) for i in range(13)]; X.add(7.12,riser_(.56),.2); [X.add(6.62+i*.13,pop(180+22*i,320+30*i,.09),.09+.01*i) for i in range(8)]
D.add(7.67,impact(2.2,33,.75),.62); X.add(7.67,thud(.5,48),.7); X.add(7.72,filt(noise(1.1),'low',900)*np.exp(-T(1.1)/.3),.2); D.add(7.8,metall(330,1.1),.13,.3); X.add(8.1,suppe(.75,20),.2); D.add(8.62,metall(520,.8),.12,-.5); X.add(8.64,thud(.2,90),.26,-.5)
X.add(s('3c')-.02,suppe(2.2,17),.26); [X.add(q,platsch(k),g,p) for q,k,g,p in ((9.06,1,.3,-.4),(9.36,1.3,.24,.5),(9.62,.8,.34,.1))]; [X.add(9.8+i*.115,thud(.07,210),.07) for i in range(11)]; D.add(10.52,ting(79,.7),.08)
# 4: Ein Schuh
X.add(11.2,tuch(.26),.12); X.add(12.28,thud(.16,120),.24); D.add(12.42,ting(91),.08); [(X.add(q,thud(.1,150),.24,p),X.add(q+.03,stroh(.12),.14,p)) for q,p in ((13.0,-.2),(13.14,.2),(13.28,-.2),(13.42,.2))]
X.add(13.9,flapp(.18),.2,.2); [X.add(13.96+i*.145,patsch(),.2,.1+.05*i) for i in range(12)]; [X.add(14.0+i*.2,schnee(.1),.12,-.4) for i in range(8)]; X.add(14.6,stroh(.12),.2); X.add(14.62,pop(700,300,.09),.18); [X.add(14.3+i*.36,flapp(),.1,.2) for i in range(4)]
X.add(s('4c')-.06,thud(.2,90),.24); D.add(s('4c'),ting(96),.08); D.add(16.53,honk(430,.32),.5); X.add(16.53,honk(430,.32),.26)
# 5: Trillerpfeife, dann der Wald
X.add(17.0,snore(.62,62),.16,-.5); X.add(17.56,snore(.5,62),.12,-.5); w5=pfiff(.72); w5*=np.interp(T(.72),[0,.38,.46,.72],[.42,.42,1,1]); X.add(18.02,w5,.3); D.add(18.02,w5,.12); X.add(18.1,sprung(130),.2,-.5); X.add(18.12,poof(),.16,-.5); X.add(18.62,thud(.2,72),.3,-.4)
X.add(18.74,whoosh(.5,False,300,3000),.1); D.add(19.5,fade(swp(460-70*T(.42)/.42)*np.sin(np.pi*T(.42)/.42)**.8*.5,.03,.08),.09,.6); D.add(20.02,fade(swp(450-90*T(.6)/.6)*np.sin(np.pi*T(.6)/.6)**.8*.5,.03,.08),.08,.6); X.add(20.2,tick(900),.12,-.5); X.add(20.24,crack(3,.08),.1,-.5)
w5=pfiff(.62); D.add(20.6,w5,.3); X.add(20.6,w5,.16); [X.add(21.5+i*.105,schnee(.12),.24,.5-.12*i) for i in range(4)]; X.add(21.92,tuch(.3),.26); X.add(21.92,thud(.22,85),.3); D.add(21.98,shimmer(.7,86),.08)
# 6: Zukunfts-Ich hat immer recht
X.add(24.67,tuch(.14),.14); X.add(24.71,thud(.08,220),.26); D.add(25.56,ting(91),.12); D.add(25.66,ting(98),.12)
# 7: Leere Kiste
X.add(26.46,creak(.26),.1); X.add(26.5,whoosh(.3,True),.16); D.add(26.6,shimmer(.5,86),.09); D.add(27.45,thud(.4,44),.3); X.add(27.56,drain_(.5),.1); X.add(28.36,page(.32),.34)
# 8: Der Zettel
[X.add(q,scrib(.2),.16,p) for q,p in ((29.92,-.2),(30.12,.1),(30.49,-.2),(30.72,.1),(30.92,.2))]; X.add(31.1,scrib(.16),.3); X.add(31.24,scrib(.14),.3); D.add(31.12,impact(1.4,40,.3),.5); [X.add(q,heart(),.4) for q in (31.72,32.32)]
# 9: Leeres Bett
X.add(32.28,whoosh(.4,True),.18); D.add(34.15,thud(.6,42),.4); X.add(34.12,tuch(.2),.14); [X.add(q,heart(),.34) for q in (33.5,34.72,35.1)]
# 10: Alles einpacken
X.add(35.47,tuch(.2),.24); X.add(35.86,tick(1200),.16); X.add(36.17,whoosh(.16,True),.24); X.add(36.24,tuch(.16),.24); X.add(36.24,metall(1500,.2),.08); X.add(36.76,whoosh(.18,True),.22); X.add(36.92,thud(.3,64),.56); X.add(36.92,impact(.5,48,.4),.24); X.add(36.95,metall(2100,.24),.1); X.add(37.14,metall(2600,.4),.1); D.add(37.16,ting(98),.1); X.add(37.44,pfiff(.14),.05)
[X.add(q,schnee(),.1 if q<38.4 else .34,(-1)**k*.2) for k,q in enumerate(np.arange(37.76,38.9,.142))]; [X.add(q,metall(2300,.09),.03) for q in np.arange(38.44,38.9,.284)]; X.add(38.72,whoosh(.5,True,300,5200),.24)
# 11: Der See
D.add(39.0,bell(76,2.4),.07); D.add(40.3,eis(.5,3,.2),.05,.5); X.add(42.1,flapp(.2),.18,.4); X.add(42.3,munch_(2),.34,.3); X.add(42.3,pop(700,300,.08),.16,.3); D.add(42.95,honk(470,.2),.16,.4)
# 12: Das Eis spricht
D.add(44.32,eis(.7,8,.5),.26,-.2); X.add(44.36,knister(.8,18),.12); D.add(45.2,eis(.7,8,.8),.34,.2); X.add(45.24,knister(.6,26),.16)
D.add(45.82,eis(.6,10),.3); X.add(45.86,knister(.9,30),.16); D.add(46.42,eis(.5,10),.3,.4); D.add(46.88,impact(1.3,38,.2),.34); D.add(46.9,eis(.7,14),.42,-.3); D.add(47.3,eis(.6,10),.32,.4); D.add(47.62,eis(.7,12),.4,-.1); D.add(48.02,eis(.6,10),.34,.3); X.add(47.0,knister(1.4,40),.2); X.add(47.1,flapp(.2),.14,.5); D.add(47.68,honk(520,.18),.14,.6)
# 13: Der Schuh
X.add(48.5,metall(2600,.5),.12); D.add(48.56,ting(96),.12); X.add(48.7,whoosh(.17,True),.16); X.add(48.86,thud(.3,70),.5); X.add(48.86,eis(.3,5,.4),.34); X.add(48.88,metall(1900,.3),.1); [(X.add(q,eis(.12,2,.5),.17,(-1)**k*.15),X.add(q,step(130),.24,(-1)**k*.15)) for k,q in enumerate(np.arange(49.2,50.6,.17))]
# 14: Der Haken
X.add(50.74,whoosh(.24,True),.26); X.add(50.94,tuch(.12),.2); X.add(50.96,thud(.1,160),.2); D.add(51.24,ting(100),.22); D.add(51.26,shimmer(.4,91),.12); X.add(51.78,whoosh(.24,True),.24); X.add(52.0,thud(.14,130),.34); X.add(52.0,metall(1300,.3),.14); X.add(52.08,creak(.3),.1); X.add(52.42,gleit(.5),.4); X.add(52.44,eis(.4,8,.4),.16); X.add(52.84,thud(.26,80),.36); X.add(52.84,tuch(.2),.24)
# 15: Das Eis bricht, die Pfeife
D.add(53.58,bruch(1.5),.56); X.add(53.58,thud(.4,52),.5); X.add(53.96,knister(1.0,34),.18)
w5=pfiff(.5); X.add(54.26,w5,.13); D.add(54.26,w5,.16); w5=pfiff(.7)*np.linspace(.5,.8,int(.7*SR)); D.add(54.77,w5,.09,-.6); X.add(54.98,filt(noise(.2),'band',[300,2600])*np.exp(-T(.2)/.03),.3); X.add(54.98,thud(.3,62),.56); X.add(55.02,creak(.2),.08); [X.add(55.2+i*.12,schnee(.12),.28,.1) for i in range(4)]
a=pfiff(.5); X.add(55.57,a,.1); D.add(55.57,a,.12); a=pfiff(1.22,2760); a*=np.interp(T(1.22),[0,.1,1.0,1.22],[.8,1,1,.7]); X.add(56.1,a,.3); D.add(56.1,a,.34); [X.add(56.2+i*.13,schnee(.12),.12+.02*i,-.5+.05*i) for i in range(9)]; [D.add(q,eis(.5,10),g,p) for q,g,p in ((55.7,.2,.5),(56.4,.26,-.4),(56.94,.34,.3))]
X.add(57.2,whoosh(.34,True),.3); X.add(57.38,sprung(150),.16); D.add(57.42,bruch(.9),.3); X.add(57.88,thud(.34,66),.56); X.add(57.88,tuch(.34),.36); X.add(57.9,schnee(.34),.36); D.add(57.92,shimmer(1.1,86),.14); D.add(59.76,honk(410,.3),.34,-.5); X.add(59.76,honk(410,.3),.16,-.5)
# 16: Rueckblick
for q,m in ((61.08,84),(61.72,88),(62.44,91)): X.add(q-.14,rever(.16),.12); D.add(q,ting(m,.9),.16); X.add(q,whoosh(.3,False),.12)
X.add(61.1,suppe(.55,14),.12); D.add(61.98,honk(440,.2),.14); D.add(62.5,pfiff(.3),.05,-.3); X.add(63.44,whoosh(.4,True),.12); D.add(63.5,bell(72,2.6),.14); D.add(63.56,shimmer(1.2,84),.1)
# 17: Woher wusste er das?
X.add(65.5,page(.28),.2,-.3); pp(67.12,0,.24); D.add(67.14,ting(86,.6),.08); X.add(67.72,rever(.84),.2)
# 18: Das erste Mal
D.add(68.58,thud(.7,38),.36); [X.add(q,schnee(.2),.14) for q in (68.75,69.24)]; D.add(71.08,thud(.6,40),.26); D.add(71.72,bell(52,3.0),.1)
# 19: Dreissig Jahre
[X.add(q,kreide(d),.34,.1) for q,d in ((73.34,.12),(73.47,.08),(73.58,.14),(73.72,.08))]; [(D.add(q,metall(980+120*(k%2),.5),.26,.3),X.add(q,thud(.1,170),.24,.2),X.add(q+.01,funken(.26),.34,.3)) for k,q in enumerate((73.9,74.18,74.44))]
X.add(74.6,rever(.44),.3); X.add(74.62,riser_(.44),.2); D.add(75.03,impact(2.0,38,.25),.5); X.add(75.03,zapp(),.3); D.add(75.05,shimmer(1.2,84),.18); D.add(75.05,glow(1.3,72),.16)
for i,q in enumerate((76.2,76.66,77.12)): X.add(q,whoosh(.2,True),.12); D.add(q+.05,saug(.5),.24); D.add(q+.53,ting((84,88,91)[i],.8),.2); X.add(q+.52,zapp(),.12)
X.add(77.42,tuch(.2),.12)
# 20: Heute
X.add(80.14,tick(700),.3); X.add(80.17,thud(.14,120),.34); X.add(80.2,metall(700,.24),.09); D.add(80.42,saug(.62),.32); X.add(81.0,zapp(),.24); D.add(81.02,ting(91,.8),.16); X.add(81.4,zapp(),.16,.3); X.add(81.93,thud(.3,78),.44,.2); X.add(81.94,poof(),.2,.2); D.add(82.0,shimmer(.6,86),.1); X.add(82.36,sprung(150),.12,-.4)
# 21-22: Nicht mehr allein
X.add(83.6,page(.3),.16,-.4); [X.add(84.07+i*.15,step(140),.2,.6-.06*i) for i in range(5)]; X.add(86.62,whoosh(.12,True),.14); X.add(86.68,pop(380,1100,.1),.3); D.add(86.7,ting(93,.6),.16); X.add(86.72,boing(),.1)
# 23: Und du?
X.add(90.1,tuch(.26),.14); X.add(90.36,whoosh(.3,True),.26); D.add(90.38,saug(.55),.34); X.add(90.88,zapp(),.34); D.add(90.9,ting(96,1.),.2); D.add(90.92,shimmer(1.1,84),.14); X.add(90.95,whoosh(1.2,True,240,5200),.24)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.5*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))

