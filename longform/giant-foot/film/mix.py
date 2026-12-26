# Tonmischung Riesenfuss-Film.  python3 mix.py [-stems] -> audio/mix_final.wav
# Die Szenen melden ihre Geraeusche selbst (web/snds.json: Name, Zeit, Staerke); hier steht, wie jeder Name klingt.
import sys,subprocess; from mixlib import *
import re; from mixlib import _n; SN=json.load(open(P+'web/snds.json'))
def at(k):      # Zeitangabe wie in den Szenen: 'a1', 'a1:3', 'a1>.2', 'a1:3+.4'
    if not isinstance(k,str): return k
    m=re.match(r'^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',k); l=L[m[1]]; return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+float(m[4] or 0)
# Glocken und Glitzern liegen immer in der Tonart der Musik, die gerade laeuft (tonart.py)
exec(open(P+'tonart.py').read())      # SC: Stueck -> erlaubte Toene
SEG=[]; _m=music; music=lambda n,t0,t1,off,lu,fi=.05,fo=.6: SEG.append((t0,t1,n)); exec(open(P+'mix_m.py').read()); music=_m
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
# ---------- neu fuer den Riesenfuss
@_n
def pfiff(d=.55): t=T(d); return fade(np.sin(2*np.pi*(2750*t)+(260/34)*np.sin(2*np.pi*34*t))*(.75+.25*np.sin(2*np.pi*34*t))+.12*filt(noise(d),'band',[2000,6000]),.012,.06)      # Trillerpfeife
@_n
def fallpfeif(d=1.9,f0=2300,f1=520): t=T(d); u=t/d; f=f0*(f1/f0)**(u**1.3)*(1+.008*np.sin(2*np.pi*6*t)); return fade((swp(f)+.10*swp(2*f))*(.5+.5*u),.05,.03)      # es faellt etwas Grosses
@_n
def erde(d=2.6): t=T(d); u=t/d; h=np.sin(np.pi*u**.5)**.8; return fade(filt(noise(d),'low',85,3)*(.55+.45*np.abs(np.sin(2*np.pi*4.2*t)))*h+.25*filt(noise(d),'band',[90,420])*(.5+.5*np.abs(np.sin(2*np.pi*7.3*t)))*h,.06,.5)      # der Boden bebt
@_n
def boe(d=1.8): t=T(d); u=t/d; return fade(filt(noise(d),'band',[110,1100])*np.sin(np.pi*u**.55)**1.5+.3*filt(noise(d),'band',[500,2600])*np.sin(np.pi*u**.7)**2,.15,.5)      # Windstoss von oben: sie spricht
@_n
def riesenpop(d=.6): t=T(d); f=118+560*np.clip(t/.08,0,1)**.7; x=swp(f)*np.exp(-np.maximum(t-.055,0)/.055)*np.minimum(1,t/.006); return fade(x+.9*filt(noise(d),'low',700)*np.exp(-t/.03)+.35*filt(noise(d),'band',[700,5200])*np.exp(-np.maximum(t-.03,0)/.10)*np.minimum(1,t/.02),.001,.1)      # der groesste Korken der Welt
@_n
def perlen(d=3.):      # es sprudelt nach
    t=T(d); x=filt(noise(d),'band',[3200,11000])*np.exp(-t/(d*.42)); k=np.zeros(len(t))
    for _ in range(int(d*90)): i=int(rs.random()**1.6*(len(t)-500)); q=T(.008); k[i:i+len(q)]+=np.sin(2*np.pi*(900+2600*rs.random())*q)*np.exp(-q/.0018)*rs.random()
    return fade(x+.9*k,.08,.6)
@_n
def korn(d=1.1): t=T(d); return fade(filt(noise(d),'band',[2600,9500])*np.sin(np.pi*(t/d)**.6)**1.2*(.7+.3*np.abs(np.sin(2*np.pi*3.1*t))),.05,.25)      # Sand rieselt
@_n
def reib(d=.5): t=T(d); return fade(filt(noise(d),'band',[350,2300])*np.abs(np.sin(2*np.pi*2.1*t+.3))**.8*np.sin(np.pi*t/d)**.4,.03,.06)      # Finger auf Haut
schnee=lambda a,b,dt=.55,lv=-26,**k: steps(262699,[(1.0,1.3),(1.66,2.1)],a,b,dt,lv,**k)
NAGEL=[(.28,.46),(.76,.94),(1.32,1.5),(1.80,1.98),(2.20,2.38),(2.74,2.92),(3.24,3.42)]; KL=[(380273,0,.5),(119917,1.76,2.35),(406251,1.44,2.3)]; BABY=[(346663,1.46,2.14),(393769,.66,1.26),(346663,.50,1.14),(393769,5.92,6.82)]; TK=[(2.28,2.42),(4.04,4.2),(.64,.78),(5.66,5.76)]
tramp_=lambda t,lv=-13,k=1.: (play(t,tramp(1.4),lv,0,.12*k,1.8),play(t,thud(.4,58),lv-3),V(406274,lv-12,t,0,.3,fo=.1))      # der Fuss kommt auf
zehe=lambda t,m,lv=-24: (play(t,holzklopf(210+(m-79)*9),lv,0,.12),tt(t+.01,m,lv-3,1.1,0,.25))      # ein Zeh = ein Ton
def scherbe(t,lv,n=5): [V((430702,389804)[i%2],lv-i*1.5-rs.random()*2,t+i*.12+rs.random()*.05,(.38,.30)[i%2],(.82,.56)[i%2],(-.5,.3,.6,-.2,.1)[i%5],.12,rate=(.8,.95,.72,1.05,.88)[i%5],hp=160) for i in range(n)]      # Dachziegel
def fenster_(t,lv): V(380273,lv,t,0,.5,-.3,.25); V(119917,lv-3,t+.08,1.76,2.35,.4,.3); V(406251,lv-4,t+.17,1.44,2.3,-.4,.3); V(430702,lv-6,t+.05,.38,.82,0,.2); [V(131879,lv-14-i,t+.5+i*.13,1.32,1.42,(-1)**i*.6,.3) for i in range(6)]
def oben(t,lv=-24): play(t,boe(1.9),lv,0,.2,2.); play(t+.05,wal(((31,.45),(29,1.0)),2.3),lv-3,0,.5,2.4)      # ihre Stimme kommt von sehr weit oben
# ---------- Namen aus den Szenen: f(t, v = Lautstaerke-Versatz in dB, n = wievieltes Mal)
SF=dict(
 plopp=lambda t,v,n: pp(t,(0,3,5,7,10,2)[n%6],-25+v,(-.2,.2)[n%2]), kamera=lambda t,v,n: V(KM[n%3][0],-24+v,t,*KM[n%3][1:],(-.3,.3,0)[n%3]),
 herz=lambda t,v,n: (pp(t,7,-27+v),tt(t+.04,86,-27+v),tt(t+.16,90,-27+v)), stempel=lambda t,v,n: stamp(t,-17+v),
 glanz=lambda t,v,n: glanz(t,-28+v,1.2,81), harfe_glanz=lambda t,v,n: glanz(t,-27+v,1.4,79), ping=lambda t,v,n: bb(t,(86,81,88)[n%3],-26+v,1.6,.2), ping_tief=lambda t,v,n: bb(t,55,-22+v,3.6,.6),
 blatt=lambda t,v,n: play(t,page(.36),-25+v), papier=lambda t,v,n: (play(t,rustle(.45,1.5),-27+v),play(t+.05,page(.3),-27+v)), buch_zu=lambda t,v,n: (play(t,thud(.5,56),-15+v),play(t,page(.25),-24+v),play(t+.02,impact(1.2,40,.1),-24+v)),
 wusch=lambda t,v,n: play(t,whoosh(.36),-23+v), spannung=lambda t,v,n: play(t,swell(2.0,38),-24+v,0,.3), unheimlich=lambda t,v,n: play(t,geist(2.6,(57,56,52)[n%3]),-27+v,(-.2,.2)[n%2],.5,2.4), chor=lambda t,v,n: mw('x_chor',-20+v,t,b=4.5,fo=1.6),
 uhr=lambda t,v,n: play(t,clock((1250,1050)[n%2]),-24+v,0,.25), stift=lambda t,v,n: (play(t,tick(2400),-28+v),V(387927,-26+v,t+.08,.52,1.6,.1,fo=.2)), kreide=lambda t,v,n: [play(t+i*.16,scrib(.12),-27+v) for i in range(5)], kratzen=lambda t,v,n: kratz_(t,-25+v,4),
 kasse=lambda t,v,n: V((209578,351304)[n%2],-23+v,t,(.06,.50)[n%2],(.95,1.6)[n%2],0,.05,fo=.2), knacks=lambda t,v,n: V(354103,-19+v,t,1.04,1.5,0,.05), metall=lambda t,v,n: (play(t,klonk(300),-20+v,0,.12),V(426355,-22+v,t,0,.6,fo=.2)),
 schuessel=lambda t,v,n: (V(365519,-22+v,t,.40,.62,0,.15),play(t,thud(.2,120),-23+v)), schluerf=lambda t,v,n: (V(320139,-23+v,t+.1,1.58,2.1),play(t,slide(700,1100,.22),-37+v)), telefon=lambda t,v,n: (klingel(t-.05,-28+v,.9),play(t+.9,tick(1700),-28+v)),
 platsch=lambda t,v,n: V((361030,360942,402402)[n%3],-20+v,t,0,.7,0,.2), tropfen=lambda t,v,n: V(418009,-23+v,t,.27,.45,0,.4,hp=200), schritte=lambda t,v,n: kies(t,t+1.7,.46,-26+v), schleichen=lambda t,v,n: slip(t,t+2.4,.34,-28+v,wet=.12),
 herzschlag=lambda t,v,n: [play(t+i*.86,heart(),-16+v-i*1.2) for i in range(2)], grille=lambda t,v,n: V(429181,-31+v,t,2.,4.6,.2,.1,hp=900,fi=.2,fo=.6), zittern=lambda t,v,n: play(t,chatter(.7),-30+v), rascheln=lambda t,v,n: play(t,rustle(.7,(1.,1.15,.85)[n%3]),-25+v),
 klopfen=lambda t,v,n: klopfen(t-.02,-18+v), krach=lambda t,v,n: (V(420356,-20+v,t,0,.58,0,.15),scherbe(t+.08,-24+v,6)), hupe=lambda t,v,n: (V(433578,-18+v,t,0,.40,rate=.92),V(433578,-18+v,t+.3,0,.44,rate=.92)), eis_klirr=lambda t,v,n: V(KL[n%3][0],-19+v,t,KL[n%3][1],KL[n%3][2],0,.1,hp=300),
 pfeife=lambda t,v,n: (play(t,pfiff(.35),-28+v,0,.1),play(t+.42,pfiff(.6),-27+v,0,.1)), quietsch=lambda t,v,n: V(148949,-27+v,t,.66,1.5,0,.12,hp=250,rate=1.25,fo=.1), wind_leise=lambda t,v,n: V(407010,-34+v,t,1,5.5,fi=1.,fo=1.6,lp=1800),
 moewe=lambda t,v,n: V((166710,174892)[n%2],-28+v,t,(.64,1.)[n%2],(3.2,3.4)[n%2],.3,.2,fi=.05,fo=.8,hp=500), jubel=lambda t,v,n: (V(403057,-24+v,t,.2,2.9,0,.1,fi=.03,fo=.8),V(102106,-29+v,t+.3,.4,3.0,.2,.15,fo=.8)),
 tusch=lambda t,v,n: (play(t,thud(.25,110),-19+v),play(t,holzklopf(330+60*(n%3)),-20+v,0,.12)),
 # --- der Fuss
 stampf=lambda t,v,n: tramp_(t,-13+v), stampf_leise=lambda t,v,n: (play(t,thud(.35,70),-22+v),play(t,tramp(1.),-24+v)), stampf_weich=lambda t,v,n: (play(t,tramp(1.9),-11+v,0,.2,2.2),play(t,impact(2.6,32,.06),-15+v),play(t+.05,erde(2.6),-23+v)), stampf_fern=lambda t,v,n: play(t,tramp(1.5),-22+v,0,.6,2.4),
 beben=lambda t,v,n: (play(t,erde(2.6),-16+v,0,.1),[V(131879,-33+v,t+.15+i*.21+rs.random()*.05,1.32,1.42,(-1)**i*.4,.1) for i in range(8)]),
 ziegel=lambda t,v,n: scherbe(t,-21+v,(6,5,4,3)[n%4]), fuss_weg=lambda t,v,n: (play(t,whoosh(.7,True,160,2600),-17+v,0,.15),play(t+.1,thud(.4,52),-19+v),V(400653,-27+v,t+.15,5.70,6.3,.2,.1)),
 haus_platt=lambda t,v,n: (tramp_(t,-9+v),V(420356,-15+v,t,0,.58,0,.2),V(400653,-17+v,t+.06,5.70,6.84,.2,.15),play(t,impact(2.4,34,.4),-12+v),[play(t+.45+i*.16+rs.random()*.05,holzklopf(520-45*i),-22+v-i*1.5,(-1)**i*.5,.15) for i in range(5)],play(t+.3,poof(.9),-25+v)),
 mama_wind=lambda t,v,n: oben(t,-23+v), knarz_zeh=lambda t,v,n: {3:lambda: zehe(t,84,-23+v),4:lambda: (zehe(t,84,-23+v),zehe(t+.42,89,-23+v)),5:lambda: zehe(t,84,-23+v),6:lambda: zehe(t,84,-23+v)}.get(n,lambda: (knarr(t,-29+v,.2,.95,1.25),play(t+.04,thud(.25,95),-25+v)))(),
 kichern=lambda t,v,n: (V(351170,-28+v,t,.08,.46,.1,.05,hp=200),V(343991,-28+v,t+.42,.18,.74,.1,.05,hp=200)), mama_lachen=lambda t,v,n: ([play(t+i*.30,tramp(.7),-20+v-i*.7,0,.3,2.) for i in range(6)],play(t,erde(2.4),-23+v)), glas_bruch=lambda t,v,n: fenster_(t+n*.09,-15+v-2*n),
 orch=lambda t,v,n: play(t,impact(2.4,36,.08),(-17,-15,-24)[n%3]+v,0,.3,2.2), orch_tief=lambda t,v,n: (play(t,impact(2.6,31,.04),-18+v,0,.35,2.4),V(411370,-25+v,t,0,3.1,0,.4,rate=.5,fo=1.6) if n==1 else None,mw('x_stich',-19+v,t,b=3.2,fo=.8) if n==2 else None), orch_warm_kurz=lambda t,v,n: mw('x_warm',-19+v,t,b=4.8,fo=1.4),
 knarz_holz=lambda t,v,n: V(125956,-24+v,t,.2,1.7,0,.4,rate=.7,fi=.06,fo=.3), schmerz=lambda t,v,n: (V(354103,-17+v,t,1.04,1.5,0,.1,rate=.7),play(t,impact(1.8,44,.2),-17+v),play(t+.05,geist(1.8,44),-28+v,0,.5)), huepf=lambda t,v,n: (play(t,boing(.9),-29+v),play(t+.28,thud(.2,130),-25+v)),
 tropf_gross=lambda t,v,n: (V(212143,-11+v,t,0,1.35,0,.3,rate=.72,fo=.4),V(378317,-19+v,t+.1,.1,2.6,0,.2,rate=.8,fi=.02,fo=.9),play(t,thud(.6,48),-13+v)), schock=lambda t,v,n: mw('x_stich',-15+v,t,b=3.4,fo=1.),
 # --- Kueche, Haus, Leute
 topfdeckel=lambda t,v,n: (play(t,klonk(430),-19+v,0,.12),V(131879,-29+v,t+.01,1.32,1.42),play(t+.09,klonk(452),-27+v,0,.12)), deckel=lambda t,v,n: (play(t,klonk(430),-21+v,0,.12),V(131879,-30+v,t+.01,1.32,1.42),play(t+.09,klonk(452),-29+v,0,.12)), eimer=lambda t,v,n: (V(388014,-26+v,t,.8,1.88,0,.08,hp=150),play(t,klonk(520),-29+v)),
 tasse_klirr=lambda t,v,n: (V(365519,-24+v,t,.40,.52,.1,.05),V(325254,-31+v,t+.14,2.28,2.42,.1,.05)), stuhl=lambda t,v,n: V(188204,-28+v,t,.36,1.25,0,.05,fo=.1), zaehlen=lambda t,v,n: [play(t+i*.065,clock(1350+i*22),-33+v+i*.25) for i in range(18)], glas_klirr=lambda t,v,n: V(325254,-26+v,t,*TK[n%4],(-.2,.1,.2,0)[n%4],.15),
 motte=lambda t,v,n: [play(t+i*.055,flap(.05),-36+v) for i in range(14)], muenze=lambda t,v,n: V(391951,-23+v,t,*MZ[0],.1,.05), denkblase=lambda t,v,n: (pp(t,7,-30+v),pp(t+.09,12,-29+v)), frage=lambda t,v,n: (pp(t,0,-27+v),pp(t+.13,5,-26+v),tt(t+.13,88,-32+v)), klick=lambda t,v,n: (play(t,tick(2200),-26+v),play(t+.03,tick(1500),-29+v)),
 baby=lambda t,v,n: V(BABY[n%4][0],-24+v,t,*BABY[n%4][1:],0,.12,hp=200,fo=.08), planschen=lambda t,v,n: V(396311,-26+v,t,3.74,4.3,0,.1), husten=lambda t,v,n: V(407839,-28+v,t,.28,.8,.1,.1), mann_keuch=lambda t,v,n: V(232472,-28+v,t,3.58,3.92,.1,.05,hp=150),
 kuh=lambda t,v,n: V((233127,233146)[n%2],(-20,-24)[n%2]+v,t,(.82,.46)[n%2],(2.16,1.68)[n%2],.1,.1,fo=.15), muh=lambda t,v,n: V(233133,-21+v,t,.84,1.94,.1,.1,fo=.15), muh_kurz=lambda t,v,n: V(233134,-22+v,t,.92,1.75,.1,.08,fo=.15),
 schrei_sam=lambda t,v,n: V(166157,-23+v,t,.68,2.3,0,.2,fo=.5), schrei_viele=lambda t,v,n: (V(169628,-24+v,t,.06,1.5,-.3,.15,fo=.4),V(384213,-25+v,t+.06,1.94,3.3,.3,.2,fo=.3,hp=250)), schluchz=lambda t,v,n: V(343411,-25+v,t,2.28,4.58,0,.12,fi=.05,fo=.3), schluchz_leise=lambda t,v,n: V(368388,-32+v,t,3.06,4.95,0,.25,hp=200,fi=.05,fo=.4),
 lachen_bub=lambda t,v,n: V(395197,-24+v,t,4.70,5.50,.2,.1,fo=.1), jubel_klein=lambda t,v,n: V(190894,-28+v,t,9.86,12.2,0,.12,fi=.05,fo=.7,hp=250), schnupper=lambda t,v,n: (V(331449,-27+v,t,2.0,2.5,0,.08,hp=180),V(331449,-28+v,t+.55,2.0,2.4,0,.08,hp=180,rate=1.08)), schnell_schritte=lambda t,v,n: renn(t,t+1.1,.19,-26+v),
 vogel=lambda t,v,n: V(389742,-28+v,t,1.12,2.42,.3,.2,fo=.2), traurig_kurz=lambda t,v,n: (play(t,slide(430,250,.42),-31+v,0,.1) if n==0 else mw('x_seufz',-23+v,t) if n==1 else None), zirkus_orgel=lambda t,v,n: None, gong8=lambda t,v,n: bb(t,72,-25+v,2.6,.4),
 # --- unterwegs
 fahrrad=lambda t,v,n: (V(364806,-24+v,t,1.70,2.2,.2,.15),V(364806,-26+v,t+.5,4.38,4.9,.3,.15)), blech=lambda t,v,n: (V(420356,-16+v,t,0,.58,0,.15),play(t,klonk(170),-17+v,0,.2),play(t,tramp(1.3),-14+v),V(119917,-25+v,t+.14,1.76,2.35,.3,.2),play(t+.5,klonk(260),-28+v,.3,.2)), sand=lambda t,v,n: play(t,korn(1.2),-28+v), schnee_knirsch=lambda t,v,n: schnee(t,t+.9,.42,-26+v),
 flugzeug=lambda t,v,n: V(403316,-31+v,t,.4,4.4,.3,.2,hp=90,lp=2600,fi=1.1,fo=1.7), plane_weg=lambda t,v,n: (play(t,rustle(.55,1.6),-23+v),play(t,whoosh(.3),-25+v)), stoff=lambda t,v,n: play(t,rustle(.6,.9),-26+v), seil=lambda t,v,n: (play(t,rustle(.4,.7),-28+v),V(125956,-31+v,t+.1,.2,.8,0,.1,rate=1.5,fi=.05,fo=.15)),
 meer=lambda t,v,n: V(425074,-27+v,max(0,t-.3),.2,3.6,0,.1,hp=90,lp=5200,fi=.5,fo=1.3), laub=lambda t,v,n: (V(405140,-29+v,t,1.,2.8,0,.1,hp=300,fi=.2,fo=.7),play(t+.1,rustle(.8,.8),-30+v)), ueberraschung=lambda t,v,n: (glanz(t,-27+v,1.6,79),play(t,impact(2.2,38,.03),-20+v)), tipp=lambda t,v,n: (play(t,holzklopf(560),-31+v,0,.3) if n<4 else V(262699,-29+v,t,1.0,1.22,(-.4,-.2,0,.2,.4,.5)[(n-4)%6],.2)),
 hupe_boot=lambda t,v,n: (play(t,horn(1.1),-22+v,-.3,.3),play(t+.55,horn(1.2),-25+v,.4,.3)), trommel_einzeln=lambda t,v,n: (play(t,thud(.6,56),-12+v,0,.25,2.),play(t,tramp(1.1),-16+v)), gruppe_hau=lambda t,v,n: (V(403057,-20+v,t,.22,1.25,-.2,.2,rate=.80,fo=.3),V(169628,-26+v,t,.06,.9,.3,.2,rate=.85,fo=.3)),
 kork=lambda t,v,n: (play(t,riesenpop(),-7.5+v,0,.35,2.4),V(379407,-13+v,t,0,.14,0,.4,rate=.42),play(t+.02,impact(2.6,36,.35),-11+v,0,.2,2.2),play(t+.03,whoosh(.6,True,300,5200),-16+v)), blech_fern=lambda t,v,n: play(t,klonk(240),-31+v,0,.6,2.4),
 pfeif_flug=lambda t,v,n: play(t,fallpfeif(max(.8,at('l5:6+.6')-at('l5+.1')) if n==0 else 2.4,(2300,1700)[n%2],(520,620)[n%2]),(-29,-36)[n%2]+v,(.3,0)[n%2],.25,2.), einschlag=lambda t,v,n: (play(t,tramp(1.8),-9+v,0,.2,2.),play(t,impact(2.4,34,.4),-11+v),V(420356,-18+v,t,0,.58,0,.2),bb(t+.15,43,-22+v,3.,.5),V(415019,-30+v,t+.25,.4,3.0,.2,.1,hp=300,fi=.05,fo=1.)))
# ---------- lange Geraeusche: f(a, b, v); alles, was nur Umgebung ist, steht in mix_amb.py; Musik in mix_m.py
still_=lambda a,b,v: None
takt=lambda a,b,dt,f: [f(t_,i) for i,t_ in enumerate(np.arange(a,b-.05,dt))]
BD={**{k:still_ for k in 'nacht_innen garten morgen_vogel stadt_leise stille stille_hell klavier_leer klavier_traurig klavier_warm ukulele_leer orch_warm koto kueche_leise wind_berg'.split()},**dict(
 uhrlauf=lambda a,b,v: takt(a,b,.16,lambda t,i: play(t,clock((1500,1300)[i%2]),-30+v)), uhrticken=lambda a,b,v: takt(a,b,1.,lambda t,i: play(t,clock((1250,1050)[i%2]),-25+v,0,.3)), schrubben=lambda a,b,v: V(144468,-28+v,a,.10,.10+min(b-a,8.4),0,.05,hp=250,fi=.08,fo=.2),
 buersten=lambda a,b,v: V(382644,-31+v,a,.16,.16+min(b-a,2.9),0,.05,hp=300,fi=.05,fo=.2), fingerquietsch=lambda a,b,v: takt(a,b,.62,lambda t,i: play(t,reib(.52),-31+v,(-.1,.1)[i%2])), malstift=lambda a,b,v: V(387927,-29+v,a,1.9,1.9+min(b-a,14),.1,0,fi=.05,fo=.3), klasse=lambda a,b,v: bed(341509,a,b,-49+v,lp=2600,fi=.3,fo=.8),
 kinder_hof=lambda a,b,v: bed(340962,a,b,-46+v,hp=250,lp=5200,fi=.4,fo=.8), jubel=lambda a,b,v: (V(403057,-24+v,a,.2,3.6,0,.1,fi=.03,fo=.9),V(397434,-29+v,a,.2,.2+b-a,.2,.1,fi=.1,fo=.8)), lachen=lambda a,b,v: (V(416703,-24+v,a,.02,.02+min(b-a,3.2),-.2,.1,fo=.6),V(399089,-27+v,a+.5,.02,.02+min(b-a-.4,2.4),.3,.1,fo=.5)),
 haemmern=lambda a,b,v: takt(a,b,.42,lambda t,i: V(420105,-24+v-(i%3),t,*NAGEL[i%7],.15,.12)), stricken=lambda a,b,v: takt(a,b,.17,lambda t,i: play(t,ting((105,103)[i%2],.12),-37+v)), kauen=lambda a,b,v: kau(a,-25+v,int((b-a)/.32)), fliegen=lambda a,b,v: play(a,fly(b-a),-33+v,.3), nachrichten=lambda a,b,v: [bb(a+.05+i*.14,m,-28+v,1.2,.15) for i,m in enumerate((79,84,88))],
 regen=lambda a,b,v: bed(387225,a,b,-37+v,hp=150,fi=.35,fo=.6), trommel=lambda a,b,v: takt(a,b,.42,lambda t,i: play(t,thud(.35,72),-27+v+i*.9)), stampf_lauf=lambda a,b,v: takt(a,b,.62,lambda t,i: play(t,tramp(1.1),-21+v,(-.35,.35)[i%2],.3,2.)), stampf_fern=lambda a,b,v: takt(a,b,1.25,lambda t,i: play(t,tramp(1.3),-25+v,(-.3,.3)[i%2],.6,2.4)),
 stampf_menge=lambda a,b,v: (V(361172,-27+v,a,6.6,6.6+b-a,0,.1,fi=.5,fo=.5),V(350425,-31+v,a,.2,.2+min(b-a,7.8),0,.1,fi=.8,fo=.5)), beben=lambda a,b,v: (takt(a,b,2.0,lambda t,i: play(t,erde(2.8),-18+v+i)),None)[1], beben_leise=lambda a,b,v: takt(a,b,2.0,lambda t,i: play(t,erde(2.6),-27+v)), herz_schnell=lambda a,b,v: takt(a,b,.72,lambda t,i: play(t,heart(),-19+v)),
 riesenatem=lambda a,b,v: takt(a,b-1.5,5.4,lambda t,i: V(409743,-27+v,t,0,1.7,0,.2,rate=.36,lp=1100,hp=40,fi=.3,fo=1.2)), seil_zieh=lambda a,b,v: takt(a,b,.8,lambda t,i: (V(125956,-28+v+i,t,(.2,.9,.5)[i%3],(1.0,1.7,1.4)[i%3],(-.3,.3)[i%2],.12,rate=1.1,fi=.05,fo=.15),play(t,rustle(.5,.7),-31+v))), knarz_holz=lambda a,b,v: takt(a,b,.55,lambda t,i: V(125956,-23+v+i,t,.2,1.0,(-.2,.2)[i%2],.3,rate=.62+.05*i,fi=.05,fo=.15)),
 lkw=lambda a,b,v: bed(433866,a,b,-41+v,lp=1600,off=2.2,end=10.4,fi=.3,fo=.5), motorboot=lambda a,b,v: bed(55025,a,b,-37+v,lp=2400,fi=.15,fo=.6), see_ruhig=lambda a,b,v: bed(425072,a,b,-46+v,lp=3000,end=13.6,fi=.5,fo=.6), baden=lambda a,b,v: (V(396311,-29+v,a+.1,2.34,2.7,-.3,.15),V(396311,-28+v,a+.6,3.74,4.3,.3,.15),bed(340962,a,b,-48+v,hp=300,lp=4500,fi=.3,fo=.5)),
 wasser_giess=lambda a,b,v: V(419738,-26+v,a,1.,1.+min(b-a+.3,3.),0,.1,hp=200,fi=.15,fo=.4), sprudel=lambda a,b,v: play(a,perlen(max(1.,b-a)),-30+v,0,.1), wald=lambda a,b,v: V(427085,-32+v,a,.8,.8+b-a,.2,.1,hp=900,fi=.3,fo=.5), voegel=lambda a,b,v: (V(415019,-28+v,a,.4,.4+b-a+.4,.2,.1,hp=180,fi=.05,fo=.6),V(398736,-32+v,a,1.,1.+b-a,-.3,.1,hp=900,fi=.1,fo=.5)),
 wind_hoch=lambda a,b,v: bed(407010,a,b,-41+v,hp=250,fi=.5,fo=1.), wind_leise=lambda a,b,v: bed(407010,a,b,-46+v,lp=1800,fi=.6,fo=.8), schritte_schnee=lambda a,b,v: schnee(a,b,.68,-26+v))}
dbv=lambda g: 13*(g-.7)
cnt={}; miss=set()
if __name__=='__main__':
    for q in sorted(SN['sounds'],key=lambda q:q['at']):
        n=cnt[q['name']]=cnt.get(q['name'],-1)+1
        if q['name'] in SF: SF[q['name']](max(0,q['at']),dbv(q['g']),n)
        else: miss.add(q['name'])
    for q in SN['beds']:
        if q['b']-q['a']<.3: continue
        if q['name'] in BD: BD[q['name']](q['a'],q['b'],dbv(q['g']))
        else: miss.add(q['name'])
    if miss: print('OHNE KLANG:',sorted(miss))
    mw('x_titel',-18,at('a7>.92'))      # Titelkarte
    [zehe(at('d8:28')+.05+i*.11,m,-24) for i,m in enumerate((79,81,84,86,89))]; mw('x_ja',-19,at('l7')+.02,b=4.2,fo=1.2)      # alle fuenf Zehen;  "Two toes."
    # ---------- Umgebung je Ort
    exec(open(P+'mix_amb.py').read())
    exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
