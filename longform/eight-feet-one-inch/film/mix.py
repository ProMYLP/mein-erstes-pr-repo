# Tonmischung Oma-Monster-Film.  python3 mix.py [-stems] -> audio/mix_final.wav
# Die Szenen melden ihre Geraeusche selbst (web/snds.json: Name, Zeit, Staerke); hier steht, wie jeder Name klingt.
import sys,subprocess; from mixlib import *
import re; from mixlib import _n; SN=json.load(open(P+'web/snds.json'))
def at(k):      # Zeitangabe wie in den Szenen: 'a1', 'a1:3', 'a1>.2', 'a1:3+.4'
    if not isinstance(k,str): return k
    m=re.match(r'^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',k); l=L[m[1]]; return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+float(m[4] or 0)
# Glocken und Glitzern liegen immer in der Tonart der Musik, die gerade laeuft (tonart.py)
exec(open(P+'tonart.py').read())      # SC: Stueck -> erlaubte Toene
SEG=[]; mw=lambda *a,**k: None; _m=music; music=lambda n,t0,t1,off,lu,fi=.05,fo=.6: SEG.append((t0,t1,n)); exec(open(P+'mix_m.py').read()); music=_m
def passend(m,t):
    for a,b,n in SEG:
        if a<t<b-.1 and n in SC and m%12 not in SC[n]: return min((x for x in range(m-4,m+5) if x%12 in SC[n]),key=lambda x:(abs(x-m),x))
    return m
# ---------- Helfer
V=lambda i,lv,t,a,b,pan=0,wet=0,**k: play(t,R(i,a,b,**k),lv,pan,wet)      # echte Aufnahme
pp=lambda t,st=0,lv=-27,pan=0: play(t,pop(st),lv,pan)
tt=lambda t,m=93,lv=-28,d=.9,pan=0,wet=.15: play(t,ting(passend(m,t),d),lv,pan,wet)
bb=lambda t,m=81,lv=-26,d=2.4,wet=.35: play(t,bell(passend(m,t),d),lv,0,wet)
glanz=lambda t,lv=-28,d=1.,m=86: [tt(t+i*d/7+rs.random()*.03,m+(0,2,5,7,9,12,14)[(i*3)%7],lv-(i%3)*2-i*.5,.7,(-1)**i*.4,.3) for i in range(7)]
def steps(rec,cuts,t0,t1,dt,lv,pan=0,wet=0,**k):      # Schritte aus einer Aufnahme reihum
    t,i=t0,0
    while t<t1-.05: a,b=cuts[i%len(cuts)]; V(rec,lv-rs.random()*2.5,t+rs.random()*.02,a,b,pan+(rs.random()-.5)*.2,wet,**k); t+=dt; i+=1
def mw(name,lv,t,wet=0,a=0,b=None,lp=None,rate=1.,fi=.002,fo=.08):      # kurzer Musik-Einwurf (Stereo) in den Geraeusche-Bus; lv = lauteste 60 ms
    x=wf.read(P+f'mus/{name}.wav')[1].astype(np.float64)/32768; x=x[int(a*SR):int(b*SR) if b else None]; m=x.mean(1); q=int(.06*SR); pk=np.sqrt(np.convolve(m**2,np.ones(q)/q,'same').max())+1e-9
    e_=np.nonzero(np.abs(m)>pk*.004)[0]; x=x[:e_[-1]+1] if len(e_) else x
    for c in (0,1):
        y=x[:,c]; y=filt(y,'low',lp) if lp else y; y=np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y) if rate!=1 else y; y=fade(y,fi,fo); i=int(round(t*SR)); n=min(len(y),len(X.b)-i); X.b[i:i+n,c]+=(y[:n]*db(lv)/pk).astype(F)
    LOG.append((round(t,2),lv))
@_n
def rustle(d=.6,k=1.): t=T(d); a=np.clip(filt(np.abs(noise(d)),'low',11)*2.6-.9,0,2)*np.sin(np.pi*(t/d)**.8)**.5; return fade(filt(noise(d),'band',[600*k,5200*k])*a,.02,.08)      # Stoff
@_n
def klonk(f=520): t=T(.32); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t/.02)+.35*np.sin(2*np.pi*f*.5*t))*np.exp(-t/.055)+.3*filt(noise(.32),'low',1200)*np.exp(-t/.01),.0008,.05)
@_n
def holzklopf(f=330): t=T(.30); return fade((np.sin(2*np.pi*f*t)*np.exp(-t/.040)+.55*np.sin(2*np.pi*f*2.32*t)*np.exp(-t/.020)+.28*np.sin(2*np.pi*f*4.1*t)*np.exp(-t/.010))+.45*filt(noise(.30),'band',[250,2600])*np.exp(-t/.006),.0006,.05)      # Holz auf Holz, hohl
@_n
def nassklopf(f=118): t=T(.5); return fade((np.sin(2*np.pi*f*t*(1+.12*np.exp(-t/.03)))*np.exp(-t/.10)+.6*np.sin(2*np.pi*f*2.32*t)*np.exp(-t/.045)+.25*np.sin(2*np.pi*f*4.1*t)*np.exp(-t/.02))+.5*filt(noise(.5),'band',[120,1100])*np.exp(-t/.018)+.18*filt(noise(.5),'band',[900,4200])*np.exp(-t/.05)*np.minimum(1,t/.02),.0008,.12)      # Flosse gegen eine schwere Tuer
@_n
def wirbel(d=1.2,f=190):      # Trommelwirbel
    o=np.zeros(int((d+.2)*SR)); q=0.
    while q<d: k=int(q*SR); x=(filt(noise(.10),'band',[1400,7000])*np.exp(-T(.10)/.022)*.8+swp(f+60*np.exp(-T(.10)/.01))*np.exp(-T(.10)/.03))*(.35+.65*(q/d)**1.4)*(.75+.25*rs.random()); o[k:k+len(x)]+=x[:len(o)-k]; q+=.047+rs.random()*.004
    return fade(o,.01,.1)
@_n
def troet(d=.75):      # Partytroete
    t=T(d); f=330*(1+.35*np.clip(t/.10,0,1)-.10*np.clip((t-d+.18)/.18,0,1))*(1+.012*np.sin(2*np.pi*27*t)); p=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(filt(np.tanh(3*p),'high',420),'low',4200)*(.8+.2*np.sin(2*np.pi*27*t)),.012,.05)
@_n
def psch(d=.7): t=T(d); return fade(filt(noise(d),'band',[2300,9000])*np.sin(np.pi*np.clip(t/d,0,1)**.45)**.7,.02,.14)      # Psst
@_n
def wal(noten,vib=3.2):      # die Meerjungfrau: tiefer, runder Ruf wie ein Wal
    f=[];
    for i,(m,d) in enumerate(noten): a=nt(noten[max(0,i-1)][0]); b=nt(m); u=np.clip(T(d)/min(.5,d*.7),0,1); f.append(a*(b/a)**(u*u*(3-2*u)))
    f=np.concatenate(f); t=np.arange(len(f))/SR; f=f*(1+.010*np.sin(2*np.pi*vib*t)); ph_=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph_)/k**1.9 for k in range(1,8)); x=x+.10*filt(noise(len(f)/SR+.001)[:len(f)],'band',[120,900])
    return fade(filt(x,'low',1500)*np.minimum(1,t/.25),.12,.6)
@_n
def sog(d=2.4): t=T(d); u=t/d; return fade(filt(noise(d),'band',[90,1500])*u**1.6*np.where(u<.93,1,(1-u)/.07)+.45*filt(noise(d),'band',[1200,6500])*u**2.6*np.where(u<.93,1,(1-u)/.07),.05,.03)      # das Meer zieht ab
@_n
def welle(d=2.6): t=T(d); u=t/d; return fade(filt(noise(d),'band',[70,1200])*np.sin(np.pi*u**.45)**1.2+.5*filt(noise(d),'band',[900,7000])*np.sin(np.pi*u**.6)**2,.02,.5)
@_n
def geist(d=2.6,m=57): t=T(d); return fade((sum(np.sin(2*np.pi*nt(m+k)*(1+.004*np.sin(2*np.pi*(.7+.2*i)*t))*t+i)*a for i,(k,a) in enumerate(((0,1),(1,.55),(13,.35),(18,.25))))+.5*filt(noise(d),'band',[300,1400])*(.5+.5*np.sin(2*np.pi*.8*t)))*np.sin(np.pi*(t/d)**.6),.25,.9)      # unheimlich, leise
HOLZ=[(.10,.32),(1.10,1.26),(2.14,2.30),(3.12,3.32),(4.34,4.54),(6.46,6.60),(7.28,7.48)]; SLIP=[(.08,.18),(.50,.62),(.88,1.0),(1.36,1.48),(1.86,1.96)]; SNOW=[(1.0,1.3),(1.66,2.1)]; LAUF=[(1.28,1.48),(1.60,1.95),(2.42,2.70),(2.84,3.12),(3.28,3.54),(3.70,3.84)]; KIES=[(.2,.62),(.9,1.3),(1.6,2.0),(2.3,2.72),(3.0,3.42)]
holz=lambda a,b,dt=.48,lv=-27,**k: steps(405112,HOLZ,a,b,dt,lv,**k); renn=lambda a,b,dt=.27,lv=-24,**k: steps(389658,LAUF,a,b,dt,lv,**k); kies=lambda a,b,dt=.42,lv=-27,**k: steps(419931,KIES,a,b,dt,lv,**k); slip=lambda a,b,dt=.36,lv=-30,**k: steps(388518,SLIP,a,b,dt,lv,**k)
klopfen=lambda t,lv=-15: V(412858,lv,t,1.36,1.95,0,.28,hp=70)
knarr=lambda t,lv=-26,a=.2,b=1.7,rate=1.: V(125956,lv,t,a,b,0,.3,rate=rate,fi=.06,fo=.25)
hit=lambda t,lv=-17: play(t,impact(1.5,42,.12),lv)
stamp=lambda t,lv=-17: (play(t,thud(.3,78),lv),V(406274,lv-5,t,0,.3,fo=.1))
gross=lambda t,lv=-15,r=1.: (V(212143,lv,t,0,1.35,0,.25,rate=r,fo=.3),play(t,thud(.5,58),lv-3))
poch=lambda t,lv=-13,f=118: (play(t,nassklopf(f),lv,0,.5,2.),play(t,thud(.45,52),lv-3,0,.25,2.),V(361030,lv-15,t+.015,0,.35,0,.2,hp=150))      # unten an der Tuer
KM=[(410559,0,.4),(176542,.06,.5),(428904,.86,1.5)]; MZ=((.22,.82),(1.48,2.18),(2.8,3.4),(3.98,4.32)); KAU=[(.28,.66),(.96,1.26),(1.64,1.92),(3.62,3.76),(6.02,6.34)]
kau=lambda t,lv=-25,n=4,dt=.32: [V(389655,lv-i,t+i*dt,*KAU[i%5],0,.03,hp=150) for i in range(n)]
kratz_=lambda t,lv=-25,n=3,dt=.13: [(play(t+i*dt+rs.random()*.02,scrib(.10+.05*rs.random()),lv-i*.4,(rs.random()-.5)*.3,.08),V(104008,lv-4,t+i*dt,.2+.12*(i%5),.34+.12*(i%5),0,.05,hp=900)) for i in range(n)]
def klingel(t,lv,d=1.2): V(389604,lv,t,.84,.84+d,0,.12,hp=300,fo=.12)      # altes Telefon
def sirene(t,lv,d=4.2,pan=0): V(315758,lv,t,.12,.12+d,pan,.1,hp=250,lp=5200,fi=.25,fo=1.4)
@_n
def erde_(d=2.6): t=T(d); u=t/d; h=np.sin(np.pi*u**.5)**.8; return fade(filt(noise(d),'low',85,3)*(.55+.45*np.abs(np.sin(2*np.pi*4.2*t)))*h+.25*filt(noise(d),'band',[90,420])*(.5+.5*np.abs(np.sin(2*np.pi*7.3*t)))*h,.06,.5)      # der Boden bebt
tramp_=lambda t,lv=-13,k=1.: (play(t,tramp(1.4),lv,0,.12*k,1.8),play(t,thud(.4,58),lv-3),V(406274,lv-12,t,0,.3,fo=.1))
# ---------- neu fuer den Oma-Film
@_n
def triang(d=3.4,k=1.): t=T(d); return fade(sum(np.sin(2*np.pi*f*k*t+p)*a*np.exp(-t/q) for f,a,q,p in ((1730,.35,1.5,0),(3240,.8,1.3,1),(4830,1.,1.1,2),(6690,.7,.8,.5),(8420,.5,.55,1.5),(10350,.35,.35,.2),(12700,.2,.2,1)))+.4*filt(noise(d),'high',6000)*np.exp(-t/.004),.0006,.4)      # Triangel
@_n
def stahl(d=2.2): t=T(d); return fade(sum(np.sin(2*np.pi*f*(1+.0015*np.sin(2*np.pi*5*t))*t)*a*np.exp(-t/q) for f,a,q in ((1180,.5,.9),(1890,.9,.8),(2760,1.,.7),(4110,.6,.5),(5930,.35,.3)))*np.minimum(1,t/.05)+1.1*filt(noise(d),'band',[2500,9500])*np.exp(-((t-.06)/.05)**2),.002,.5)      # eine lange Klinge singt
@_n
def totenton():      # sein Handy klingelt: "Dies irae" (13. Jahrhundert) als Piepton
    o=[]
    for m,d in ((77,1),(76,1),(77,1),(74,1),(76,1),(72,1),(74,1),(74,2)): q=T(.115*d); f=nt(m+12); o.append(fade((np.sign(np.sin(2*np.pi*f*q))*.7+np.sign(np.sin(2*np.pi*f*1.002*q))*.3)*np.where(q<.115*d-.018,1,0),.002,.006))
    return filt(filt(np.concatenate(o),'low',5200),'high',500)
@_n
def summ(noten):      # Oma summt ihr Lied ("Sit down")
    f=[]
    for i,(m,d) in enumerate(noten): a=nt(noten[max(0,i-1)][0]); b=nt(m); u=np.clip(T(d)/min(.07,d*.5),0,1); f.append(a*(b/a)**(u*u*(3-2*u)))
    f=np.concatenate(f); t=np.arange(len(f))/SR; f=f*(1+.011*np.sin(2*np.pi*5.1*t)*np.clip(t/.3,0,1)); q=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*q)/k**1.7 for k in range(1,14)); x=filt(x,'band',[140,900],1)+.25*filt(x,'band',[2100,2900],1); h=np.concatenate([np.minimum(1,T(d)/.03)*(.80+.20*np.exp(-T(d)/.2)) for _,d in noten]); return fade(x*h,.05,.15)
@_n
def rohrlauf(d=1.9):      # etwas kommt durch die Rohre
    t=T(d); u=t/d; x=filt(noise(d),'band',[90,700]); y=sum(filt(x,'band',[f*.97,f*1.03],1)*a for f,a in ((140,1.),(233,.9),(410,.7),(655,.5))); return fade((y*(.6+.4*np.sin(2*np.pi*(3+5*u)*t))+.3*filt(noise(d),'band',[700,2600])*np.abs(np.sin(2*np.pi*(4+6*u)*t))**3)*(.3+.7*u**1.3),.08,.08)
@_n
def heulton(d=3.,f0=620,f1=1480):      # die Banshee: kein Mensch kann das so lange
    t=T(d); u=t/d; f=f0*(f1/f0)**np.clip(u*3.2,0,1)*(1+.028*np.sin(2*np.pi*6.3*t))*(1+.05*np.sin(2*np.pi*1.1*t)); q=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*q)/k**.9 for k in (1,2,3,4,5)); return fade(np.tanh(.8*x)*(.7+.3*np.sin(2*np.pi*11*t))+.2*filt(noise(d),'band',[1500,6000]),.06,.05)
@_n
def knirsch(f=880): t=T(.16); return fade((np.sin(2*np.pi*f*t)*np.exp(-t/.022)+.6*np.sin(2*np.pi*f*2.75*t)*np.exp(-t/.012)+.3*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.006))+.35*filt(noise(.16),'band',[1500,7000])*np.exp(-t/.004),.0005,.03)      # Knochen auf Knochen (trocken, hohl)
@_n
def neonton(d=.9): t=T(d); an=((t<.05)|((t>.13)&(t<.17))|((t>.26)&(t<.36))|(t>.44)).astype(float); an=np.convolve(an,np.ones(96)/96,'same'); return fade((filt(np.sign(np.sin(2*np.pi*120*t))+.6*np.sign(np.sin(2*np.pi*240.7*t)),'low',2600)*.7+.5*filt(noise(d),'band',[3000,9000])*np.exp(-((t%.13)/.03)))*an,.002,.25)      # Neonroehre springt an
@_n
def stromweg(d=.75): t=T(d); return fade(swp(360*(42/360)**(t/d)**.6)*np.exp(-t/.5)+.5*filt(noise(d),'low',500)*np.exp(-t/.02),.001,.12)      # Sicherung raus
HA=[(5.80,6.02),(6.34,6.56),(6.94,7.10),(7.10,7.30),(2.26,2.46),(2.90,3.10),(.16,.36),(1.18,1.38)]      # einzelne Schnitte
schnipp=lambda t,lv=-22,i=0,pan=0: V(389269,lv,t,*HA[i%8],pan,.08,hp=900,fo=.08)
schere_=lambda t,lv=-20: (V(412865,lv,t,1.14,1.30,0,.12,hp=700,fo=.05),V(412865,lv-1,t+.20,2.78,3.0,0,.15,hp=700,fo=.08),play(t+.21,ting(103,.5),lv-15,0,.2))      # auf - zu
def pochen(t,lv,d,wet=.35):      # drei Schlaege an die Haustuer
    for i in range(3): V(133851,lv-1.2+i*.6,t+i*d,(1.46,1.86,2.26)[i]-.01,(1.80,2.20,2.60)[i],0,wet,hp=55,fo=.12); play(t+i*d,holzklopf(148-6*i),lv-5+i*.6,0,wet*.7); play(t+i*d,thud(.42,60),lv-4+i*.6)
knochen_=lambda t,lv=-26,n=5,dt=.075: [play(t+i*dt+rs.random()*.012,knirsch((880,1040,760,1180,930,690)[i%6]),lv-(i%3)*1.5,(-1)**i*.25,.10) for i in range(n)]
pant=lambda t,lv=-22: (V(388518,lv,t,.50,.64,-.15,.05,hp=110,fo=.06),play(t,thud(.14,120),lv-4),V(388518,lv+1,t+.19,1.86,2.0,.15,.05,hp=110,fo=.06),play(t+.19,thud(.14,112),lv-3))      # links, rechts: in die Hausschuhe
piep_=lambda t,lv=-26: (play(t,slide(880,1500,.10),lv),play(t+.13,slide(1500,980,.17),lv-1))      # ein sehr grosses Monster, eine sehr kleine Stimme
karte_=lambda t,lv=-24: (play(t,page(.14),lv),play(t+.05,holzklopf(420),lv-5))
klatscher=lambda t,lv=-17,r=.82: (V(411059,lv,t,.07,.20,0,.12,rate=r,hp=90,fo=.06),play(t,thud(.2,96),lv-3))
KN=[(354103,1.04,1.5)]; TRP_=[(361172,6.6),(350425,.2)]
NR=(67,69,71,72,74,76,78,79)      # Schild Nummer 1 bis 8: eine Tonleiter
KD=(.36,.34,.50,.36,.30,.36)      # Abstand der Klopfer je Szene (wie gezeichnet)
# ---------- Namen aus den Szenen: f(t, v = Lautstaerke-Versatz in dB, n = wievieltes Mal)
SF=dict(
 plopp=lambda t,v,n: pp(t,(0,3,5,7,10,2)[n%6],-25+v,(-.2,.2)[n%2]), blatt=lambda t,v,n: play(t,page(.36),-25+v), stille_plopp=lambda t,v,n: pp(t,-12,-25+v), stempel=lambda t,v,n: stamp(t,-17+v), klick=lambda t,v,n: (play(t,tick(2200),-25+v),play(t+.03,tick(1500),-28+v)),
 glanz=lambda t,v,n: glanz(t,-28+v,1.2,81), glanz_tief=lambda t,v,n: (bb(t,55,-23+v,3.4,.55),glanz(t+.12,-31+v,1.4,74)), ping=lambda t,v,n: bb(t,(86,81,88)[n%3],-26+v,1.6,.2), ping_traurig=lambda t,v,n: (tt(t,81,-28+v,1.1,0,.25),tt(t+.28,78,-29+v,1.4,0,.3)),
 ding=lambda t,v,n: (tt(t,86,-26+v,1.1,0,.2),tt(t+.09,91,-27+v,1.4,0,.2)), ding_falsch=lambda t,v,n: (play(t,bell(76 if n else 82,1.6),-25+v,0,.25),play(t,bell(75 if n else 81,1.6),-26+v,0,.25),play(t+.30,bell(70 if n else 76,2.),-26+v,0,.25)), buzzer=lambda t,v,n: play(t,buzz(.34),-23+v,(-.2,.2)[n%2],.05),
 tadaa=lambda t,v,n: glanz(t,-27+v,1.3,79) if n==0 else mw('x_tada',-19+v,t), tusch=lambda t,v,n: mw('x_tusch',(-15,-13)[n%2]+v,t,b=2.2,fo=.6), tusch_klein=lambda t,v,n: (tt(t,79,-25+v,.7),tt(t+.10,83,-25+v,.7),tt(t+.20,86,-24+v,1.3)),
 schreck=lambda t,v,n: mw(('x_schock','x_schock','x_stich','x_grusel3','x_schock')[n%5],(-16,-14,-16,-18,-15)[n%5]+v,t,b=3.0,fo=.9), zoom=lambda t,v,n: (play(t,whoosh(.26,True,220,3200),-23+v),play(t+.12,impact(1.3,46+6*(n%3),.08),-19+v)), denkblase=lambda t,v,n: (pp(t,7,-30+v),pp(t+.09,12,-29+v)),
 unheimlich=lambda t,v,n: play(t,geist(2.6,(57,56,52,54)[n%4]),-27+v,(-.2,.2)[n%2],.5,2.4), geist=lambda t,v,n: play(t,geist(2.0,(64,63)[n%2]),-27+v,.2,.5,2.4), zisch=lambda t,v,n: (play(t,psch(.42),-27+v),play(t+.04,slide(720,240,.34),-34+v)),
 streich_gruselig=lambda t,v,n: mw(('x_grusel1','x_grusel2','x_grusel3','x_grusel1','x_grusel3')[n%5],(-17,-15,-18,-16,-19)[n%5]+v,t,b=3.0,fo=1.), streich_lang=lambda t,v,n: mw('x_lang',-19+v,t), streich_leise=lambda t,v,n: mw('x_leise',-25+v,t,fi=.3,fo=1.4), streich_tief=lambda t,v,n: mw('x_tief',-15+v,t,b=4.4,fo=1.4),
 klavier_ton=lambda t,v,n: mw('x_klav',-22+v,t,b=4.2,fo=1.4), chor_alt=lambda t,v,n: mw('x_altchor',-21+v,t,b=4.4,fi=.05,fo=1.2), kinderlied=lambda t,v,n: mw('x_hana',-24+v,t,wet=0), spieluhr_bday=lambda t,v,n: [pp(t+i*.16,(4,7,9,12,16)[i],-32+v,(-1)**i*.3) for i in range(5)],
 # --- Uhren, Glocken, Klopfen, Herz
 uhr=lambda t,v,n: [play(t+i*.5,clock((1250,1050)[i%2]),-25+v-i*.8,.2,.25) for i in range(4)], uhrlauf_kurz=lambda t,v,n: [play(t+.62*(1-(1-i/13)**1.7)*1.6,clock((1500,1300)[i%2]),-28+v-abs(i-6)*.4) for i in range(13)], glocke=lambda t,v,n: (V(144494,-17+v,t,0,4.6,.15,.4,rate=.75,fo=2.),V(144494,-21+v,t+2.35,0,3.6,.15,.4,rate=.75,fo=2.)),
 glocke_klein=lambda t,v,n: [tt(t+i*.15,m,-26+v,1.1,0,.2) for i,m in enumerate(((91,91),(86,91,86,91))[n%2])], glocke_tief=lambda t,v,n: (play(t,bell(passend(43,t),4.),-20+v,0,.6,2.4),play(t,impact(2.,37,.04),-22+v)), glocke_uhr=lambda t,v,n: [V(388314,-20+v-(1-i)*2,t+(i-1)*.95,3.12,5.6,.15,.3,fo=.9) for i in range(2)],
 schulglocke=lambda t,v,n: [play(t+i*.40,bell(m,1.9),-25+v,.1,.45) for i,m in enumerate((76,72,74,67))] if n==0 else V(14262,-25+v,t,.10,1.45,.1,.3,hp=500,fo=.12), tuerglocke=lambda t,v,n: V(192761,-22+v,t,.06,.9,.1,.15), ladenglocke=lambda t,v,n: V(192761,-22+v,t,.06,.9,.1,.15),
 klopf_tief=lambda t,v,n: pochen(t+(0,.05,0,.06,0,.06)[n%6],(-12,-14,-9,-13,-15,-12)[n%6]+v*.6,KD[n%6],(.3,.45,.55,.35,.3,.35)[n%6]), klopf_holz=lambda t,v,n: [(V(402443,-18+v+i*.7,t+.05+i*.36,14.36,14.62,0,.4,hp=120,fo=.08),play(t+.05+i*.36,holzklopf(390+12*i),-23+v,0,.4)) for i in range(3)],
 herzschlag=lambda t,v,n: play(t,heart(),-16+v), triangel=lambda t,v,n: (play(t,triang(3.6),(-21,-17)[n%2]+v,.05,(.25,.45)[n%2],2.2),play(t,tick(5200),-30+v)),
 # --- Haus: Kueche, Tuer, Schuhe, Papier, Karten
 schale=lambda t,v,n: (V(365519,-22+v,t,.40,.62,0,.12),play(t,thud(.2,120),-23+v)), schluerf=lambda t,v,n: (V(320139,(-22,-19)[n%2]+v,t+.08,1.58,2.1,rate=(1.,.84)[n%2]),play(t,slide(700,1100,.20),-37+v)), schluck=lambda t,v,n: V(320139,-23+v,t,0,.5), salz=lambda t,v,n: play(t,salt(.5),-25+v), husten=lambda t,v,n: V(407839,-28+v,t,.28,.8,.1,.1),
 ruelps_klein=lambda t,v,n: V(399761,-27+v,t,.08,.62,.1,.05,rate=1.25), loeffel_fall=lambda t,v,n: [(play(t+q,klonk(f),-20+v-i*3.5,.1,.15),V(406428,-22+v-i*3,t+q,.01,.2,.1,.1)) for i,(q,f) in enumerate(((.42,1900),(.66,2050),(.80,2120),(.88,2160)))], stuhl=lambda t,v,n: V(188204,-28+v,t,.36,1.25,0,.05,fo=.1),
 tuer_auf=lambda t,v,n: (play(t-.05,klonk(620),-27+v),V(398746,-26+v,t+.02,.10,1.25,0,.2,rate=1.15,fi=.05,fo=.2)), tuer_auf_hart=lambda t,v,n: (V(11582,-13+v,t,.30,.62,0,.25),play(t,thud(.4,66),-14+v),V(398746,-24+v,t+.03,.10,.9,0,.2,rate=1.8,fi=.02,fo=.15)), tuer_knarz=lambda t,v,n: (play(t,klonk(480),-27+v,0,.3),V(398746,-22+v,t+.06,.08,2.1,0,.35,rate=.9,fi=.1,fo=.5)),
 tuer_zu=lambda t,v,n: (V(11582,-16+v-n*.9,t,.30,.62,(-.5,.4,-.2,.5,0,.2)[n%6],.35,rate=(1.,.9,1.08,.95,1.12,.86)[n%6]),play(t,thud(.3,(62,70,58,74,66,54)[n%6]),-19+v-n*.9)), klinke=lambda t,v,n: [(play(t+q,klonk(f),-23+v,0,.08),play(t+q,tick(1700),-26+v)) for q,f in ((0,560),(.17,520),(.34,560))], fenster_auf=lambda t,v,n: (V(406190,-20+v,t,.40,1.25,.1,.1,rate=1.35,fi=.02,fo=.12),play(t+.42,thud(.2,130),-20+v),play(t+.42,klonk(700),-26+v)),
 hausschuh=lambda t,v,n: pant(t,-21+v), schuh=lambda t,v,n: (play(t,rustle(.35,.8),-27+v),play(t+.22,thud(.16,105),-22+v)), diele=lambda t,v,n: V(125956,-23+v,t,(.2,.9)[n%2],(.95,1.6)[n%2],0,.3,rate=(1.05,.9)[n%2],fi=.05,fo=.2), fuss_boden=lambda t,v,n: (play(t,thud(.2,92),-21+v,0,.1),V(125956,-29+v,t+.05,.3,.8,0,.2,fi=.05,fo=.15)),
 papier=lambda t,v,n: V(404497,-22+v,t,*((.50,.90),(2.68,3.04))[n],(-.4,.4)[n],.1) if n<2 else (V(404497,-23+v,t,*((13.46,14.06),(10.72,11.5))[n%2],(-.3,.3)[n%2],.1) if n>=5 else (play(t,rustle(.45,1.5),-26+v),play(t+.05,page(.3),-26+v))), papier_kurz=lambda t,v,n: play(t,page(.14),-26+v-n*.3,(n-3)*.15), rolle_leer=lambda t,v,n: [(play(t+.9*(1-(1-i/11)**.55),knirsch(620+25*(i%2)),-24+v-i*.6,.1,.15),play(t+.9*(1-(1-i/11)**.55),tick(1800),-30+v-i*.6)) for i in range(11)],
 naehen=lambda t,v,n: V(72674,-27+v,t-.02,(1.,4.,7.,2.5,5.5,8.5,3.2)[n%7],(1.62,4.62,7.9,3.3,6.3,9.1,3.8)[n%7],0,.03,hp=180,fi=.02,fo=.05), stoff=lambda t,v,n: play(t,rustle((.7,.7,.4,.8,.6)[n%5],(.8,.75,1.,.7,.9)[n%5]),-25+v), stoff_riss=lambda t,v,n: (V(10423,-16+v,t,1.40,2.35,0,.15,fi=.005,fo=.12),play(t,impact(1.4,44,.05),-21+v)), stift=lambda t,v,n: (play(t,tick(2400),-28+v),V(387927,-26+v,t+.08,.52,1.6,.1,fo=.2)),
 karte=lambda t,v,n: karte_(t,-23+v), karte_leise=lambda t,v,n: (play(t,page(.22),-24+v,0,.3),play(t+.12,holzklopf(260),-25+v,0,.45,2.)), karte_schlag=lambda t,v,n: (klatscher(t,-16+v),play(t,page(.12),-23+v)), karte_gross=lambda t,v,n: (play(t-.10,whoosh(.16),-27+v),klatscher(t,-19+v,.95),tt(t+.03,NR[n%8],-24+v,1.3,0,.2),tt(t+.03,NR[n%8]+12,-29+v,1.1,0,.2)), karten_misch=lambda t,v,n: V(217501,-23+v,t,.30,2.74,0,.08,fo=.1), karten_stapel=lambda t,v,n: (play(t,thud(.2,130),-17+v,0,.12),play(t,holzklopf(300),-20+v,0,.12),play(t,page(.12),-25+v)),
 telefon=lambda t,v,n: (klingel(t-.05,(-27,-22,-22,-24)[n%4]+v,1.1),play(t+(1.05 if n%4 else 1.0),tick(1700),-30+v)), telefon_kurz=lambda t,v,n: klingel(t-.03,-26+v,.55), tuten=lambda t,v,n: (play(t,horn(.8),-31+v,-.3,.6,2.2),play(t+.62,horn(1.),-32+v,-.2,.6,2.2)), handy_tod=lambda t,v,n: play(t,totenton(),-23+v,.05,.10),
 strom_aus=lambda t,v,n: (play(t,stromweg(),-16+v,0,.2),play(t,tick(900),-22+v),mw('x_strom',-24+v,t+.12,b=4.4,fi=.2,fo=1.6)), licht_flackern=lambda t,v,n: [(V(396240,-28+v,t+q,.14,.14+d,.1,.1,hp=600,fi=.002,fo=.02),play(t+q,tick(1400),-31+v)) for q,d in ((0,.07),(.16,.05),(.30,.12),(.52,.05))], neon=lambda t,v,n: (play(t,neonton(1.1),-24+v),tt(t+.44,79,-28+v,.8)),
 sprueh=lambda t,v,n: (V(344664,-24+v,t,(.38,1.46,.38)[n%3],(.74,1.86,.74)[n%3],.1,.05,hp=250,fo=.06),play(t+.02,psch(.22),-28+v)), glas_leise=lambda t,v,n: (tt(t,(98,95,96,98)[n%4],-29+v,1.6,.2,.45),tt(t+.07,(105,103,103,105)[n%4],-33+v,1.4,.2,.45)), glas_riss=lambda t,v,n: (V(354103,-17+v,t,1.04,1.5,0,.12),V(406251,-22+v,t+.05,1.44,2.3,.2,.2)), poltern=lambda t,v,n: ([V(131879,-24+v-(i%3)*2,t+i*.09+rs.random()*.03,1.32,1.42,(-1)**i*.5,.12) for i in range(12)],play(t,erde_(1.4),-19+v)),
 schluessel=lambda t,v,n: V(433669,-25+v,t,.42,1.3,.1,.05,hp=900,fo=.15), schieben=lambda t,v,n: V(406190,-24+v,t,3.98,5.3,0,.08,rate=.85,fi=.05,fo=.15), greifen=lambda t,v,n: (klatscher(t,-17+v,1.05),play(t+.02,rustle(.3,.8),-25+v)), schritt_klein=lambda t,v,n: (play(t,knirsch(1500+60*(n%5)),-29+v,(-1)**n*.15,.2),play(t+.12,knirsch(1420+60*(n%5)),-31+v,(-1)**n*.15,.2)), schritt_schnell=lambda t,v,n: slip(t,t+1.0,.15,-26+v,wet=.15),
 # --- Tiere, Menschen, Monster
 hund=lambda t,v,n: V(420449,-24+v,t,.03,.26,.2,.1), schwan=lambda t,v,n: V(223697,-24+v,t,7.70,7.96,.1,.2,hp=250,fo=.1), eule=lambda t,v,n: V(398734,-28+v,t,.38,3.7,(.4,-.4)[n%2],.35,hp=180,fi=.1,fo=.5), ente=lambda t,v,n: [V(240015,-23+v,t+q,*c_,.3,.08,rate=.95) for q,c_ in ((0,(.18,.52)),(.3,(.60,.96)))], frosch=lambda t,v,n: V(251938,-25+v,t,.03,.48,-.2,.15), baby_leise=lambda t,v,n: V(346663,-29+v,t,1.46,2.14,0,.25,hp=200,fo=.1), hm=lambda t,v,n: V(275808,-26+v,t,.03,1.0,.1,.15,rate=.86,fo=.1),
 ruf=lambda t,v,n: pp(t,(5,8,12)[n%3],-27+v), fluester=lambda t,v,n: V(120666,(-31,-30,-32,-30,-31,-33)[n%6]+v,t,(0,.6,1.2,.3,.9,1.5)[n%6],(1.1,1.7,2.3,1.4,2.0,2.5)[n%6],(-.4,.4)[n%2],.45,rate=.9,fi=.05,fo=.2), einatmen=lambda t,v,n: V(394732,(-21,-18)[n%2]+v,t,.34,(1.35,1.78)[n%2],0,.15,fi=.05,fo=.05), schniefen=lambda t,v,n: V(157163,-28+v,t,2.78,3.2,.1,.1), niesen=lambda t,v,n: V(54505,-25+v,t,1.40,2.05,.1,.1),
 schrei_kurz=lambda t,v,n: V(384213,-22+v,t,.70,1.14,.1,.4,hp=350,fo=.1), schrei_fern=lambda t,v,n: V(384213,(-31,-28)[n%2]+v,t,3.96,5.7,(.5,-.4)[n%2],.8,hp=400,lp=3200,fi=.05,fo=.6), schrei_kind=lambda t,v,n: V(219657,-25+v,t,.05,.56,.1,.15,fo=.1), schrei_banshee=lambda t,v,n: (V(384213,-15+v,t,6.62,6.62+min(3.44,3.4),0,.25,hp=300,lp=7000,fi=.02,fo=.04),play(t,heulton(max(1.,3.4)),-19+v,0,.15),play(t,erde_(max(1.,3.4)),-20+v)),
 jubel_klein=lambda t,v,n: (V(190894,-28+v,t,9.86,12.2,0,.12,fi=.05,fo=.7,hp=250) if n%2==0 else V(403057,-27+v,t,.2,2.4,0,.1,fi=.03,fo=.9)), knurr_leise=lambda t,v,n: V(410343,-27+v,t,1.5,3.2,0,.3,rate=.8,fi=.2,fo=.6), uff=lambda t,v,n: [(play(t+i*.05,thud(.2,(100,120,140)[i]),-21+v,(-.4,0,.4)[i]),play(t+i*.05,rustle(.3,.8),-28+v)) for i in range(3)], boing=lambda t,v,n: play(t,boing(.9),-25+v),
 monster_keuch=lambda t,v,n: V(397317,-22+v,t,.44,1.98,0,.25,rate=.72,fo=.3), monster_schrei=lambda t,v,n: (V(169628,-19+v,t,.06,1.5,-.3,.3,rate=.78,fo=.4),V(384213,-23+v,t+.05,1.94,3.3,.4,.3,rate=.85,hp=250,fo=.3),V(410343,-22+v,t,1.6,3.6,0,.2,rate=1.3,fo=.4)) if n==0 else (V(410343,-13+v,t,1.46,4.5,0,.35,rate=.72,fi=.05,fo=.8),play(t,erde_(2.4),-20+v)), monster_brumm=lambda t,v,n: (V(410343,-19+v,t,2.,4.4,0,.3,rate=.62,fi=.2,fo=.9),play(t,erde_(2.6),-22+v)),
 monster_piep=lambda t,v,n: piep_(t,-24+v), monster_schlurf=lambda t,v,n: (V(320139,-17+v,t,1.58,2.1,0,.2,rate=.5),V(411761,-23+v,t+.5,8.44,9.6,0,.15,rate=.6,fo=.4)), zaehne=lambda t,v,n: (play(t,chatter(1.),-25+v),[play(t+i*.075,knirsch(520+40*(i%2)),-27+v,(-1)**i*.3,.1) for i in range(13)]), stampf=lambda t,v,n: tramp_(t,-12+v),
 knochen=lambda t,v,n: knochen_(t,-25+v,(5,4,7,8,6)[n%5]), knochen_ab=lambda t,v,n: (V(354103,-18+v,t,1.04,1.5,0,.1,rate=.8),pp(t,-3,-19+v),knochen_(t+.42,-20+v,6,.07),play(t+.42,thud(.2,120),-20+v),knochen_(t+.95,-26+v,4,.09)), schach_fall=lambda t,v,n: [play(t+q,holzklopf(f),-19+v-i*3,.1,.25) for i,(q,f) in enumerate(((0,560),(.17,610),(.27,640),(.34,655)))],
 schere=lambda t,v,n: schere_(t,(-20,-19,-18,-22)[n%4]+v), klinge=lambda t,v,n: play(t,stahl(2.4),-21+v,.1,.35,2.), hand_schlag=lambda t,v,n: klatscher(t,-16+v), tropfen=lambda t,v,n: V(418009,-23+v,t,.27,.45,0,.45,hp=200),
 # --- unterwegs
 auto_vorbei=lambda t,v,n: V(411841,-20+v,t-.5,3.6,7.4,.1,.1,hp=60,fi=.3,fo=.9), auto_sprung=lambda t,v,n: (play(t,whoosh(.6,True,200,3000),-21+v),play(t+1.05,thud(.5,56),-13+v),play(t+1.05,klonk(170),-18+v,0,.1),V(406274,-20+v,t+1.05,0,.3,fo=.1),play(t+1.12,boing(.7),-26+v),V(178889,-24+v,t+1.15,.5,1.2,.1,.05,hp=700,fo=.2)), reifen=lambda t,v,n: V(178889,-22+v,t,.55,1.5,.2,.1,hp=600,fi=.02,fo=.25), bremse=lambda t,v,n: V(426021,-15+v,t,.10,1.16,0,.1,hp=250,fo=.06),
 motor_hoch=lambda t,v,n: (V(410131,-20+v,t,2.05,2.72,0,.05,rate=1.1),V(410131,-18+v,t+.55,3.5,5.0,0,.05,rate=1.35,fo=.4)), motor_aus=lambda t,v,n: (V(425158,-20+v,t,8.8,10.4,0,.1,rate=.8,fo=.2),[V(433866,-22+v-i*2,t+.2+i*.32,3.+i*.2,3.16+i*.2,0,.1,lp=1800) for i in range(4)],play(t+1.6,poof(.5),-24+v),play(t+1.75,klonk(210),-22+v,0,.2)), autotuer=lambda t,v,n: (V(411526,-20+v,t,1.62,1.84,.2,.1,fo=.08),play(t,thud(.22,74),-21+v)), fenster_kurbel=lambda t,v,n: [V(414260,-29+v,t+i*.36,*((.32,.62),(1.24,1.54),(2.08,2.38))[i%3],0,.05,rate=.9,hp=300) for i in range(4)],
 donner=lambda t,v,n: V(240791,(-19,-17)[n%2]+v,t,.78,4.0,0,hp=28,fi=.02,fo=1.6), donner_leise=lambda t,v,n: V(240791,-26+v,t,.78,4.0,0,hp=28,lp=500,fi=.1,fo=1.8), rohr=lambda t,v,n: (play(t,rohrlauf(max(1.,min(2.6,2.2))),-20+v,0,.2),V(411761,-26+v,t+.3,8.44,9.7,.2,.2,rate=.8,fo=.3)), gluckern=lambda t,v,n: V(411761,-24+v,t,*((2.26,3.7),(8.44,9.7))[n%2],0,.25,rate=.9,fo=.3),
 grille1=lambda t,v,n: V(429181,-31+v,t,2.,4.6,.2,.1,hp=900,fi=.2,fo=.6), wind_leise1=lambda t,v,n: V(407010,-34+v,t,1,5.5,fi=1.,fo=1.6,lp=1800), schwung=lambda t,v,n: play(t,whoosh((.40,.26)[n%2],True,320,5200),(-24,-19)[n%2]+v))
# ---------- lange Geraeusche: f(a, b, v); alles, was nur Umgebung ist, steht in mix_amb.py; Musik in mix_m.py
still_=lambda a,b,v: None
takt=lambda a,b,dt,f: [f(t_,i) for i,t_ in enumerate(np.arange(a,b-.05,dt))]
def karten_unten(a,b,v):      # durch den Fussboden gehoert: Karten, ein Stuhl, sonst nichts
    for i,t_ in enumerate(np.arange(a+.1,b-.5,.82)): q=t_+rs.random()*.25; V(217501,-29+v-(i%3)*1.5,q,*((.32,.70),(1.12,1.52),(1.60,1.84),(3.14,3.38))[i%4],(-.1,.1)[i%2],.12,lp=900,hp=90); play(q+.03,thud(.18,95),-31+v)
def weinen_(a,b,v): i=0 if a<at('i2') else 1 if a<at('i4')-.2 else 2; q=((4.50,6.74),(7.00,9.14))[i%2]; V(172738,(-26,-31,-28)[i]+v,a+.05,q[0],min(q[1],q[0]+b-a),(.35,.45,.2)[i],.45,hp=220,lp=4200,fi=.06,fo=.5); (b-a>3.6) and V(172738,(-28,-33)[i%2]+v,a+2.35,*((7.00,8.9),(4.5,6.2))[i%2],(.35,.45)[i%2],.45,hp=220,lp=4200,fi=.06,fo=.5)
BD={**{k:still_ for k in 'nacht nacht_innen kueche_leise spieluhr schulhof'.split()},**dict(
 uhrlauf=lambda a,b,v: takt(a,b,.16,lambda t,i: play(t,clock((1500,1300)[i%2]),-31+v)), blaettern=lambda a,b,v: takt(a,b,.062,lambda t,i: play(t,page(.10),-26+v-(i%3)*1.5,(-1)**i*.3)), essen=lambda a,b,v: kau(a,-26+v,int((b-a)/.32)), suppe=lambda a,b,v: V(411761,-33+v,a,2.26,2.26+min(b-a,2.1),.1,.05,rate=.8,fi=.3,fo=.5),
 schritte_stein=lambda a,b,v: steps(422756,[(.02,.16),(.50,.60)],a,b,.56,-23+v,0,.4), schritte_flur=lambda a,b,v: steps(422756,[(.02,.16),(.50,.60)],a,b,.44,-24+v,0,.45), schritte_gras=lambda a,b,v: steps(405140,[(1.0,1.25),(2.2,2.45),(3.4,3.65)],a,b,.36,-27+v), schritte_klein=lambda a,b,v: takt(a,b,.17,lambda t,i: play(t,knirsch(1450+70*(i%2)),-29+v,(-1)**i*.1,.12)),
 fuss_tapp=lambda a,b,v: takt(a,b,.17,lambda t,i: V(388518,-25+v-(i%3),t,*SLIP[i%5],((i*3)%5-2)*.2,.06,hp=110)) if b-a<2 else takt(a,b,.62,lambda t,i: V(388518,-26+v,t,*SLIP[i%5],0,.3,hp=110)), laufen=lambda a,b,v: (V(361172,-25+v,a,6.6,6.6+b-a,0,.1,fi=.06,fo=.4),V(350425,-28+v,a,.2,.2+min(b-a,7.8),0,.1,fi=.06,fo=.4)), laufen_klein=lambda a,b,v: renn(a,b,.17,-25+v),
 rolle_ab=lambda a,b,v: [V(365541,-25+v,a+i*1.75,3.08,4.96,(-.2,.2)[i%2],.05,hp=250,fi=.05,fo=.15) for i in range(int((b-a)/1.75+.3))], schere_schnipp=lambda a,b,v: [schnipp(a+i*.19+(i//5)*.35,-23+v-(i%2),i) for i in range(int((b-a)/.26)) if a+i*.19+(i//5)*.35<b-.1], schnippeln=lambda a,b,v: takt(a,b,.105,lambda t,i: (schnipp(t,-21+v-(i%2)*2,i,(-1)**i*.35),play(t,rustle(.12,1.7),-30+v))),
 waschen=lambda a,b,v: (bed(398960,a,b,-37+v,off=2.4,end=20.5,lp=6500,fi=.15,fo=.4),takt(a+.4,b-.3,.5,lambda t,i: pp(t+rs.random()*.2,(12,16,14,19)[i%4],-34+v,(-1)**i*.3))), quietschen=lambda a,b,v: [V(344712,-27+v-i,a+.1+i*.62,*((2.66,3.2),(3.3,3.98),(4.56,5.2))[i%3],0,.08,hp=300,fi=.04,fo=.1) for i in range(int((b-a)/.62))], klatschen_eine=lambda a,b,v: V(411059,-16+v,a+.05,.06,.06+min(b-a,2.5),.45,.3,hp=150,fo=.1),
 weinen_f=weinen_, summen_oma=lambda a,b,v: play(a,summ([(m,d*(b-a)/4.6) for m,d in ((59,.9),(55,1.2),(57,.45),(59,.85),(60,.6),(59,.6))]),-29+v,.1,.45,2.), karten_dumpf=karten_unten, tropfen_bett=lambda a,b,v: takt(a+.6,b,2.15,lambda t,i: V(418009,-27+v-(i%2)*2,t+rs.random()*.5,.27,.45,(-.4,.3)[i%2],.55,hp=200)), neon_summ=lambda a,b,v: play(a,hum(max(.5,b-a)),-38+v),
 regen=lambda a,b,v: bed(387225,a,b,-38+v,hp=150,fi=.35,fo=.6), regen_innen=lambda a,b,v: bed(387225,a,b,-42+v,hp=110,lp=1300,fi=.5,fo=.8), fluss=lambda a,b,v: bed(276279,a,b,-43+v,hp=180,lp=4500,fi=.5,fo=.8), lagerfeuer=lambda a,b,v: (bed(394754,a,b,-44+v,hp=70,lp=5200,fi=.4,fo=.8),takt(a+.5,b-.4,1.37,lambda t,i: V(418274,-30+v-(i%3)*2,t+rs.random()*.7,*((.53,.62),(2.28,2.36),(10.64,10.74),(9.9,9.98))[i%4],(-1)**i*.3,.1,hp=300))),
 auto=lambda a,b,v: (bed(178889,a,b,-41+v,off=.6,end=6.4,lp=4200,hp=70,fi=.2,fo=.25),bed(369053,a,b,-40+v,lp=900,fi=.2,fo=.25)), auto_leise=lambda a,b,v: bed(369053,a,b,-41+v,lp=1400,fi=.4,fo=.6), bus=lambda a,b,v: V(138247,-25+v,a,1.2,1.2+min(b-a,6.),.1,.05,fi=.2,fo=1.2), bahnhof=lambda a,b,v: (V(188240,-29+v,a,.1,.1+min(b-a,3.4),-.3,.35,lp=1100,fi=.3,fo=.8),bed(421168,a,b,-47+v,off=.1,end=8.2,lp=2600,fi=.3,fo=.4)),
 laden=lambda a,b,v: (bed(413566,a,b,-45+v,fi=.2,fo=.3),takt(a+.75,b-.2,.95,lambda t,i: play(t,ting(96,.16),-33+v,.4,.1))), publikum=lambda a,b,v: bed(421168,a,b,-47+v,off=.1,end=8.2,lp=3400,fi=.4,fo=.5), chor_leise=lambda a,b,v: None, voegel=lambda a,b,v: V(427085,-33+v,a,.8,.8+b-a,.2,.1,hp=900,fi=.3,fo=.5), wind_leise=lambda a,b,v: bed(407010,a,b,-46+v,lp=1800,fi=.6,fo=.8), grille=lambda a,b,v: bed(395207,a,b,-53+v,hp=3000,lp=12000,fi=.5,fo=.7))}
exec(open(P+'klang_g.py').read())      # Geraeusche aus Film 6
exec(open(P+'klang_w.py').read())      # Geraeusche aus Film 7
exec(open(P+'klang_m.py').read())      # Geraeusche aus Film 8
exec(open(P+'klang_t.py').read())      # die neuen Geraeusche dieses Films
dbv=lambda g: 13*(g-.7)
cnt={}; miss=set()
if __name__=='__main__':
    for q in sorted(SN['sounds'],key=lambda q:q['at']):
        n=cnt[q['name']]=cnt.get(q['name'],-1)+1
        if q['name'] in SF:
            try: SF[q['name']](max(0,q['at']),dbv(q['g']),n)
            except Exception as x: print('FEHLER Klang',q['name'],round(q['at'],2),n,repr(x)[:120])
        else: miss.add(q['name'])
    for q in SN['beds']:
        if q['b']-q['a']<.3: continue
        if q['name'] in BD:
            try: BD[q['name']](q['a'],q['b'],dbv(q['g']))
            except Exception as x: print('FEHLER Bett',q['name'],round(q['a'],2),repr(x)[:120])
        else: miss.add(q['name'])
    if miss: print('OHNE KLANG:',sorted(miss))
    mw('x_titel9',-14,at('a5>.35')-.02)      # Titelbild: riesig, winzig, beide zusammen
    bb(at('l4:0')+.02,77,-31,2.6,.5); bb(at('l4:1')+.02,72,-31,3.,.5)      # "One - dance": die zwei ersten Toene des Lieds
    mw('x_foto9',-20,at('m7>.45')+.02,fo=.3)
    # ---------- Umgebung je Ort
    exec(open(P+'mix_amb.py').read())
    exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
