# Eigene Musik fuer das Schwester-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Lilys kleine Melodie (C E G A G E) klingt am Anfang ganz; wenn alle Lily vergessen, fehlen der Spieluhr Toene; bei ihrem Namen kommt sie ganz zurueck.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,kit=0); ST={k:[] for k in PR}
def n(st,t,p,d,v=60,h=.005): ST[st].append((max(0,t+R.uniform(-h,h)),P(p) if isinstance(p,str) else p,d,max(8,min(122,v+R.uniform(-4,4)))))
def ch(st,t,ps,d,v=50,roll=0.,h=.004): [n(st,t+i*roll,p,d-i*roll,v,h) for i,p in enumerate(ps.split())]
def line(st,t0,e,mel,v=60,leg=.96,tr=0):
    t=t0
    for x in mel.split(','):
        p,k=x.split(); k=float(k)
        if p!='-': n(st,t,P(p)+tr,k*e*leg,v+(5 if abs((t-t0)/e%4)<.01 else 0))
        t+=k*e
def arp(st,t0,e,ps,v=50,d=2.2): [n(st,t0+i*e,p,e*d,v+(6 if i==0 else 0)) for i,p in enumerate(ps.split())]
KICK,STICK,SNARE,CLAP,HAT,OHAT,WBH,WBL,TRI,SHAK,TOM,JING=36,37,38,39,42,46,76,77,81,82,45,83
def dr(t,k,v): n('kit',t,k,.12,v,.003)
def gl(st,t,e,ps,v=46,dv=2.,d=1.0): [n(st,t+i*e,p,max(.12,d-i*e),v+dv*i) for i,p in enumerate(ps.split())]
def sl(t0,e,k,v=40): [dr(t0+i*e,JING,v+(12 if i%2==0 else 0)) for i in range(k)]                           # Schellen
def walzer(t0,e,bars,v=1.,pad=0,bell=0,tick=0):       # "hm-ta-ta": je Takt (Bass, Akkord)
    for b,(lo,c) in enumerate(bars):
        t=t0+3*b*e; n('pizz',t,lo,.4,66*v); n('bass',t,lo,.45,46*v); ch('pizz',t+e,c,.2,44*v); ch('pizz',t+2*e,c,.2,40*v)
        if pad: ch('flaeche',t,c,3*e*.98,pad)
        if bell: sl(t,e,3,bell)
        if tick: dr(t,WBL,tick); dr(t+e,WBH,tick*.7); dr(t+2*e,WBH,tick*.7)
def voll(t,d,lo,pad,v,top): ch('piano',t,lo,d+.15,v,.012); ch('flaeche',t,pad,d*1.03,v-2); ch('ens',t,top,d*1.02,v-6); ch('chor',t,pad,d*1.02,v-14)
def wirbel(t,p,k,e,v0,dv): [n('pauke',t+i*e,p,.1,v0+dv*i) for i in range(k)]
def gross(t,d,lo,c,v): ch('brass',t,c,d*.96,v-8); ch('ens',t,c,d,v-8); ch('chor',t,c,d,v-12); ch('flaeche',t,c,d,v-10); n('bass',t,lo,d*.96,v+2); n('cello',t,P(lo)+12,d*.96,v-8); n('pauke',t,lo,min(.8,d*.85),v+12); dr(t,KICK,92)
def polka(t0,e,bars,v=1.,pad=0,bell=0,tick=0):         # hm-ta hm-ta: (Schlaege, Bass, Wechselbass, Akkord)
    k=0
    for nb,lo,l2,c in bars:
        if pad: ch('flaeche',t0+k*e,c,nb*e*.98,pad)
        for b in range(nb):
            t=t0+(k+b)*e
            if b%2==0: p=lo if b%4==0 else l2; n('pizz',t,p,.22,68*v); n('bass',t,p,.24,52*v)
            else: ch('pizz',t,c,.16,50*v)
            if bell: dr(t,JING,bell); dr(t+e/2,JING,bell*.65)
            if tick: dr(t,WBL if b%2==0 else WBH,tick); dr(t+e/2,SHAK,tick*.6)
        k+=nb
def ost(t0,t1,k,ps,v=60,dv=1.5,bass=None,ins=('ens','pizz')):  # treibende Achtel
    e=(t1-t0)/k; o=ps.split()
    for i in range(k): [n(q,t0+i*e,o[i%len(o)],e*.8,v+dv*i-(6 if q=='pizz' else 0)) for q in ins]; (n('bass',t0+i*e,bass,e*.85,v+dv*i-4),n('cello',t0+i*e,P(bass)+12,e*.8,v+dv*i-8)) if bass and i%2==0 else None
def treffer(t,lo,c,v=84,d=.4): ch('brass',t,c,d*.9,v-6); ch('ens',t,c,d,v-8); n('pauke',t,lo,.7,v+8); n('bass',t,lo,d,v-4)
def gag(t0,hit,mel,lo,l2,c,top,gls,v=1.):               # Alter 6 / 7 / 8: jedes Mal ein Ganzton hoeher
    e=(hit-t0)/3; line('klar',t0,e,mel,68,.62); line('xyl',t0,e,mel,50,.4); [(n('pizz',t0+i*e,(lo,l2,lo)[i],.2,68),n('bass',t0+i*e,(lo,l2,lo)[i],.2,52),ch('pizz',t0+(i+.5)*e,c,.14,46),dr(t0+i*e,WBL,40),dr(t0+(i+.5)*e,WBH,30)) for i in range(3)]
    ch('pizz',hit,lo+' '+c,.3,74); ch('ens',hit,c,.34,62); n('glock',hit,top,.8,58); n('cel',hit,top,.8,48); n('pauke',hit,lo,.5,66); gl('harfe',hit+.02,.032,gls,40,2,.5)
s=lambda i:S[i]

LI='C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5,F5 .5,D5 .5,B4 1,C5 1.8'                 # Lilys Melodie, 8 Schlaege
LB='C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5,F5 .5,A5 .5,G5 .5,B5 .5,C6 1.8'          # dieselbe, strahlender Schluss
LUECKE='C5 .5,E5 .5,G5 1,- 1,G5 .5,- .5,F5 .5,- .5,- 1,- 1'                    # vergessen: es fehlen Toene
HI=((2,'C3','G2','E4 G4 C5'),(2,'F2','C3','E4 G4 C5'),(2,'G2','D3','F4 G4 B4'),(2,'C3','G2','E4 G4 C5'))      # Begleitung zu LI: Bass auf der Eins, Akkord auf der Zwei
HB=((2,'C3','G2','E4 G4 C5'),(2,'F2','C3','E4 G4 C5'),(2,'F2','C3','F4 G4 B4'),(2,'C3','G2','E4 G4 C5'))      # Begleitung zu LB
def lauf(st,t,e,ps,v=56,dv=1.5,d=None): [n(st,t+i*e,p,d or e*.9,v+dv*i) for i,p in enumerate(ps.split())]
def trab(t0,e,k,lo,l2,v=70,hat=26,dv=0):
    for i in range(k): dr(t0+i*e,KICK if i%2==0 else SNARE,(v if i%2==0 else v*.66)+dv*i); dr(t0+(i+.5)*e,HAT,max(8,hat+dv*i*.4)); n('bass',t0+i*e,lo if i%4<2 else l2,e*.8,v-12+dv*i) if i%2==0 else None
def tada(t,tr=0,v=62,a='F5',b='Bb5',c='Bb3'): n('box',t,P(a)+tr,.1,v); n('box',t+.13,P(b)+tr,.42,v+4); n('cel',t,P(a)+tr,.1,v-14); n('cel',t+.13,P(b)+tr,.4,v-12); n('pizz',t+.13,P(c)+tr,.2,v-8)
def schleich(a,e,ps,v=58,top=None):                                             # auf Zehenspitzen
    for i,p in enumerate(ps.split()): n('pizz',a+i*e,p,.14,v+(4 if i%4==0 else 0)); dr(a+i*e,WBL if i%2==0 else WBH,28); (n('cel',a+(i+.5)*e,top.split()[i%len(top.split())],.1,34) if top else None)
def bossa(a,e,bars,v=1.,hat=22):                                                # Kaufhausmusik: Bass, Akkord auf der Und, Shaker
    k=0
    for nb,lo,l2,c in bars:
        for b in range(nb):
            q=a+(k+b)*e; n('bass',q,lo if b%2==0 else l2,e*.8,54*v); n('pizz',q,lo if b%2==0 else l2,.16,46*v); ch('fern',q+.5*e,c,e*.4,40*v); ch('pizz',q+.5*e,c,.12,34*v)
            [dr(q+j*e/4,SHAK,(hat if j%2==0 else hat*.6)) for j in range(4)]; dr(q+(0 if b%2==0 else .75)*e,37,hat+8)
        k+=nb
# --- A  0-2.4  Die Kiste kommt auf den Tresen ---
e=.29; polka(.04,e,HI[:3],1.1,26,0,30); line('klar',.04,e,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5,F5 .5,D5 .5',68,.72); line('glock',.04,e,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5,F5 .5,D5 .5',44); line('xyl',.04,e,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5,F5 .5,D5 .5',46,.5)
treffer(1.76,'C2','C4 E4 G4 C5',88,.24); dr(1.76,49,60); n('glock',1.90,'C7',.7,44)
# --- B  2.4-5.0  Haben Sie den Kassenzettel? ---
schleich(2.44,.19,'G2 D3 B2 D3 G2 D3 C3 C#3',56,'D5 Eb5 D5 C#5'); t=4.10; lauf('harfe',t,.032,'G4 B4 D5 G5 B5 D6',46,2,.5); ch('brass',t+.18,'G3 B3 D4 G4',.3,64); ch('ens',t+.18,'G4 B4 D5',.5,56); n('bass',t+.18,'G2',.4,56); n('glock',t+.2,'G6',.7,46)
# --- C  5.07-8.0  Der Laden, der alles zuruecknimmt ---
a=5.08; e=.33; bossa(a,e,((2,'C3','G2','E4 G4 C5'),(2,'F2','C3','E4 A4 C5'),(2,'G2','D3','F4 G4 B4'),(2,'C3','G2','E4 G4 C5')),1.1,24); line('klar',a,e,LI.replace('C5 1.8','G5 1.4').replace('B4 1','B4 .8,D5 .2'),66,.85); line('cel',a,e,LI.replace('C5 1.8','G5 1.4').replace('B4 1','B4 .8,D5 .2'),42); t=7.70; tada(t,0,62,'G5','C6','C4')
# --- D  8.04-13.1  Frisur, Regentag, Montag ---
a=8.06; e=.18; line('fag',a,e,'C3 1,E3 1,G3 1,Bb2 1,A2 1,Ab2 1,G2 1.6',60,.7); [n('pizz',a+i*2*e,p,.16,52) for i,p in enumerate('C3 G2 A2 G2'.split())]; tada(8.72,-2,58,'G5','C6','C4')
a=9.53; line('fag',a,e,'D3 1,F3 1,A3 1,C3 1,B2 1,Bb2 1,A2 .8',60,.7); lauf('cel',a,.09,'A5 F5 D5 F5 A5 F5 D5 F5 A5 F5 D5 F5',36,0,.3); [n('pizz',a+i*2*e,p,.16,52) for i,p in enumerate('D3 A2 B2'.split())]
a=10.84; line('fag',a,.17,'E3 1,E3 1,E3 1,E3 1',62,.8); line('brass',a,.17,'E3 1,E3 1,E3 1,E3 1',50,.7); treffer(11.69,'E2','E3 G3 Bb3 C#4',84,.34); line('brass',12.04,.2,'G3 1,F#3 1,F3 1,E3 2.4',60,.95); line('fag',12.04,.2,'G2 1,F#2 1,F2 1,E2 2.4',58,.95)
# --- E  13.15-15.5  Lily ist laut ---
a=13.2; e=.22; line('box',a,e,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5',62); line('piano',a,e,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5',46,.8); ch('flaeche',a,'C4 E4 G4',.86,34); t=14.09; ch('brass',t,'C4 Db4 Gb4 G4',.4,82); ch('ens',t,'C5 Db5 Gb5 G5',.4,66); n('pauke',t,'C2',.6,88); dr(t,49,66); ch('trem',t+.44,'C5 Db5 Gb5 G5',1.0,50); lauf('xyl',t+.5,.07,'G5 Gb5 G5 Gb5 G5 Gb5 G5 Gb5 G5 Gb5 G5 Gb5 G5 Gb5',44,.6)
# --- F  15.65-18.9  Keks, Schuhe ---
schleich(15.66,.19,'F2 C3 Ab2 C3 F2 C3 G2 C3',56,'C5 Db5 C5 B4'); line('klar',17.40,.17,'F4 .5,Ab4 .5,C5 .5,B4 .5,C5 1,Db5 1,C5 .8',54,.75); schleich(17.40,.17,'F2 C3 Ab2 C3 G2 C3',54); tada(18.52,-1,58,'F5','C6','C4')
# --- G  18.93-20.85  Ab in die Kiste ---
a=18.95; e=.22; polka(a,e,HB,1.15,0,0,34); line('klar',a,e,LB,72,.75); line('xyl',a,e,LB,54,.5); line('floete',a,e,LB,46,.75,12)
# --- H  20.87-24.3  Grund der Rueckgabe? ---
n('pizz',20.9,'C3',.14,54); line('fag',21.05,.21,'G2 1,Bb2 1,A2 1,Ab2 1,G2 2',56,.75); [n('pizz',21.05+i*.42,p,.14,50) for i,p in enumerate('G2 D3 G2 D3'.split())]; ch('trem',22.88,'C5 Db5 Gb5 G5',1.40,44); ch('brass',22.88,'C4 Db4 Gb4 G4',.18,66); ch('brass',23.60,'C4 Db4 Gb4 G4',.22,72); lauf('xyl',23.6,.06,'G5 Gb5 G5 Gb5 G5 Gb5 G5 Gb5 G5 Gb5 G5',46,.6)
# --- I  24.4-26.45  Vier Dollar ---
schleich(24.42,.13,'C3 G3 E3 G3',56); [n('xyl',24.94+i*.17,p,.1,56+3*i) for i,p in enumerate('C5 E5 G5 B5'.split())]; [n('pizz',24.94+i*.17,p,.14,56) for i,p in enumerate('C3 E3 G3 B3'.split())]; t=25.56; ch('brass',t,'C4 E4 G4 C5',.4,70); ch('ens',t,'C5 E5 G5',.5,56); n('bass',t,'C2',.5,58); n('pauke',t,'C2',.5,66); [n('glock',t+.06+i*.08,p,.5,44) for i,p in enumerate('C6 E6 G6 C7'.split())]
# --- J  26.5-29.7  Tschuess, Milo! ---
a=26.52; e=.36; line('box',a,e,LI,62); line('cel',a,e,LI,40); polka(a,e,HI,.85,28)
# --- K  29.72-32  Die erste Stunde: herrlich ---
a=29.74; e=.36; bossa(a,e,((2,'F2','C3','A4 C5 E5'),(2,'Bb2','F2','Ab4 C5 D5'),(2,'F2','C3','A4 C5 E5')),1.05,20); line('floete',a,e,'C5 1,A5 1.5,G5 .5,F5 1,D5 .5,E5 .5,C5 1.2',60,1.); ch('flaeche',a,'F3 A3 C4 E4',2.1,36); lauf('harfe',a,.09,'F3 C4 A4 C5 E5 C5 A4 C4',36,.3,.5)
# --- L  32-36.2  Zu still ---
n('piano',32.04,'A3',1.2,36); n('piano',33.04,'E4',1.,32); n('box',33.24,'C5',.8,34); line('klar',33.86,.14,'E4 1,F4 1,F#4 1,G4 .8',46,.6); n('pizz',34.40,'C3',.14,46)
# --- M  36.22-40.2  Nur drei Teller ---
a=36.24; ch('flaeche',a,'A3 C4 E4',.98,34); [(n('cel',36.73+i*.20,p,.6,48),n('pizz',36.73+i*.20,q,.16,42)) for i,(p,q) in enumerate((('A5','A2'),('B5','B2'),('C6','C3')))]; ch('flaeche',37.3,'F3 A3 C4',.95,32); n('cello',37.3,'F2',.95,38); t=38.20; ch('trem',t,'G#3 B3 D4',.44,32); line('box',38.72,.30,LUECKE.split(',- 1,G5')[0],46); ch('flaeche',38.72,'A3 E4',1.3,30)
# --- N  40.23-42.0  Wer ist Lily?  (die Spieluhr vergisst Toene) ---
ch('flaeche',40.26,'F3 Ab3 B3',.84,34); n('cello',40.26,'F2',.84,38); a=41.12; line('box',a,.22,'C5 .5,E5 .5,G5 1,- 1,G5 1.2',56); ch('flaeche',a,'Ab3 C4 Eb4',.9,38); ch('chor',a+.2,'Ab3 C4 Eb4',.7,36); n('cello',a,'Ab2',.9,42)
# --- O  42.1-49.2  Der Kassenzettel ---
lauf('pizz',42.28,.075,'A4 G#4 G4 F#4 F4 E4 D#4 D4 C#4 C4 B3 Bb3',50,-.6,.1); ch('flaeche',42.1,'A3 C4 E4',1.4,30); n('cello',42.1,'A2',1.4,40)
a=43.66; e=.29; [(n('cello',a+i*e,p,.2,48),n('pizz',a+i*e,p,.14,44)) for i,p in enumerate('A2 E3 A2 F3 A2 E3 A2 D#3'.split())]; ch('trem',a,'A3 C4 E4',1.2,34); ch('trem',a+1.26,'A3 C4 F4',1.1,38); n('fern',44.98,'A4',.9,40)
a=46.48; [(n('cello',a+i*.24,p,.18,50+2*i),n('pizz',a+i*.24,p,.12,44+2*i)) for i,p in enumerate('A2 A2 Bb2 Bb2 B2'.split())]; ch('trem',a,'A3 D4 F4',1.18,40); t=47.68; ch('chor',t,'F3 Ab3 B3 D4',1.5,52); ch('flaeche',t,'F3 Ab3 B3 D4',1.5,46); n('bass',t,'F1',1.4,60); n('cello',t,'F2',1.5,52); n('pauke',t,'F2',.9,66); line('box',47.9,.28,'C5 .5,E5 .5,G5 1.4',48)
# --- P  49.24-51.0  Fuenf Uhr sechsundfuenfzig ---
[(n('cello',49.28+i*.205,'D2',.14,48+3*i),n('pizz',49.28+i*.205,'D3',.1,44+3*i)) for i in range(4)]; t=50.07; ch('brass',t,'D3 A3 D4 F4',.4,76); ch('ens',t,'D4 F4 A4',.42,66); n('pauke',t,'D2',.7,86); n('bass',t,'D2',.42,66); ch('trem',50.5,'D4 F4 G#4 B4',.5,54); wirbel(50.52,'D2',7,.07,46,6)
# --- Q  51.0-53.6  Lauf! ---
a=51.02; e=.128; trab(a,e,20,'D2','A2',84,36,.4); m='D5 1,D5 .5,E5 .5,F5 1,E5 .5,D5 .5,A5 2,G5 1,F5 1,G5 1,G5 .5,F5 .5,E5 1,C#5 1,D5 2,F5 1,A5 1,D6 3.4'; line('ens',a,e,m,82,.9); line('brass',a,e,m,70,.85,-12); line('xyl',a,e,m,44,.5); ost(a,a+20*e,40,'D4 A3 F4 A3 '*4+'Bb3 G3 D4 G3 A3 E3 C#4 E3 '+'D4 A3 F4 A3 '*4,58,.5,None,('ens','cello')); [ch('chor',a+q*e,c,d*e*.95,54) for q,d,c in ((0,8,'D4 F4 A4'),(8,2,'D4 G4 Bb4'),(10,2,'C#4 E4 A4'),(12,8,'D4 F4 A4'))]
# --- R  53.62-56.5  Ich will meine Schwester zurueck! ---
t=53.62; treffer(t,'D2','D4 F4 A4 D5',94,.3); dr(t,49,70); ch('trem',54.0,'D4 F4 A4',1.2,44); [(n('cello',54.0+i*.21,'D2',.14,46),n('pizz',54.0+i*.21,'D3',.1,42)) for i in range(6)]; schleich(55.32,.16,'G#2 D3 B2 D3 G#2 D3 B2',54,'F5 E5 F5 G#5')
# --- S  57.44-59.4  Der Name ist weg ---
line('box',57.62,.36,'C5 .5,E5 .5,G5 .8',44,1.2); n('box',58.72,'G5',.9,34); ch('flaeche',57.46,'A3 E4',1.9,28); n('cello',57.46,'A2',1.9,32)
# --- T  59.5-61.4  Der Schuh ---
ch('flaeche',59.5,'F3 A3 C4',.56,32); t=60.06; ch('flaeche',t,'G3 B3 D4 F4',1.32,42); ch('trem',t+.3,'G4 B4 D5 F5',1.04,40); ch('chor',t+.5,'G3 B3 D4',.84,40); n('cello',t,'G2',1.32,44); lauf('harfe',60.62,.07,'G3 B3 D4 F4 G4 B4 D5 F5 G5 B5 D6',44,2.4,.5); line('box',60.66,.2,'C5 .5,E5 .5,G5 .5,A5 .5,B5 1.4',58)
# --- U  61.43-63.0  LILY! ---
a=61.46; e=.19; gross(a,.36,'C2','C4 E4 G4 C5',90); gross(a+.38,.18,'F2','C4 F4 A4',80); gross(a+.57,.18,'C2','C4 E4 G4',80); gross(a+.76,.18,'F2','C4 F4 A4',84); gross(a+.95,.18,'G2','D4 G4 B4',86); gross(a+1.14,.42,'C2','C4 E4 G4 C5',94); line('brass',a,e,LB.replace('C6 1.8','C6 1.2'),88,.9); line('ens',a,e,LB.replace('C6 1.8','C6 1.2'),74,.95,12); line('glock',a,e,LB.replace('C6 1.8','C6 1.2'),50); dr(a,49,76); [dr(a+i*e,(KICK,SNARE)[i%2],(78,58)[i%2]) for i in range(8)]
# --- V  63.03-65.1  Tausend Dollar ---
ch('pizz',63.08,'G3 B3',.14,52); schleich(63.10,.16,'G2 D3 B2',54); t=63.76; ch('brass',t,'C3 Gb3 C4 Eb4',.5,78); n('pauke',t,'C2',.7,82); n('bass',t,'C2',.5,62); lauf('xyl',t+.1,.06,'C6 B5 Bb5 A5 Ab5 G5 Gb5 F5 E5 Eb5 D5 Db5',50,-1); line('fag',64.5,.15,'C3 1,B2 1,Bb2 1.6',56,.85)
# --- W  65.24-68.5  So sind Laeden ---
a=65.28; e=.15; polka(a,e,((4,'A2','E3','C4 E4 A4'),(3,'E3','B2','G#3 B3 D4')),1.1,0,0,30); line('klar',a,e,'A5 .5,A5 .5,G#5 .5,A5 .5,C6 1,B5 .5,A5 .5,G#5 .5,F5 .5,E5 1.6',64,.7); line('ens',a,e,'A5 .5,A5 .5,G#5 .5,A5 .5,C6 1,B5 .5,A5 .5,G#5 .5,F5 .5,E5 1.6',44,.7)
bossa(66.46,.36,((2,'C3','G2','E4 G4 B4'),(2,'A2','E3','E4 G4 C5')),.95,20); line('floete',66.46,.36,'G5 1,E5 .5,C5 .5,A4 1,B4 .5,C5 .9',52,.9); tada(67.98,0,60,'G5','C6','C4')
# --- X  68.53-71.9  Zehn Sekunden ---
ch('flaeche',68.6,'A3 C4 E4',1.1,34); n('cello',68.6,'A2',1.1,40); line('klar',68.66,.24,'E5 1,C5 1,A4 2.4',48,.95)
T10=w('26',5)-.04; [(n('pizz',T10+i*.3086,('A2','E3')[i%2],.12,62+3*i),n('cello',T10+i*.1543*2,'A2',.1,56+3*i),n('cello',T10+(i+.5)*.3086,'A2',.1,48+3*i)) for i in range(7)]; ch('trem',T10,'A3 C4 E4',.70,46); ch('trem',T10+.72,'A3 C4 F4',.62,52); ch('trem',T10+1.36,'G#3 B3 D4 F4',.80,62); line('ens',T10,.3086,'A4 1,A4 1,B4 1,B4 1,C5 1,D5 1,E5 .9',62,.9); wirbel(T10+1.3,'E2',11,.072,46,5)
# --- Y  72.0-74.3  Schon bezahlt ---
n('pizz',72.10,'G3',.14,50); t=72.76; ch('pizz',t,'C3 E3 G3',.2,66); n('pauke',t,'C2',.4,64); [n('glock',72.84+i*.085,p,.4,44) for i,p in enumerate('C6 E6 G6 E6 C7 G6 E6 G6 C7 E7 C7 G6 E6 G6'.split())]; ch('flaeche',72.8,'E4 G4 C5',1.4,34)
# --- Z  74.37-77.5  Sie wusste es ---
a=74.42; e=.30; line('box',a,e,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5',62); line('harfe',a,e/2,'C3 1,G3 1,E4 1,G4 1,F3 1,A3 1,C4 1,F4 1',44,1.6); ch('flaeche',a,'E3 G3 C4',.6,38); ch('flaeche',a+.6,'F3 A3 C4',.56,38); a=75.58; line('fag',a,.15,'G2 1,B2 1,D3 1,F3 1,E3 1,Eb3 1,D3 1',56,.7); line('klar',a,.15,'G4 1,B4 1,D5 1,F5 1,E5 1,Eb5 1,D5 1',48,.7); t=76.58; ch('brass',t,'C4 E4 G4',.2,60); ch('pizz',t,'C3 E3 G3',.2,60); n('glock',t,'C7',.6,44); schleich(76.82,.16,'C3 G3 E3 G3',52,'C6 G5')
# --- AA  77.54-79.4  Du hast ja ewig gebraucht! ---
lauf('harfe',77.56,.04,'G3 B3 D4 F4 G4 B4 D5 F5 G5 B5 D6',46,3,.12); ch('trem',77.56,'G4 B4 D5 F5',.44,48); t=78.02; voll(t,.66,'C2 G2 E3 C4 G4','C4 E4 G4 C5',84,'E5 G5 C6'); voll(t+.68,.16,'F2 C3 A3 F4','C4 F4 A4',76,'F5 A5 C6'); voll(t+.85,.16,'G2 D3 B3 F4','D4 F4 G4 B4',78,'F5 G5 B5'); voll(t+1.02,.36,'C2 G2 E3 C4 G4','C4 E4 G4 C5',84,'E5 G5 C6'); line('ens',t,.17,'C6 .5,E6 .5,G6 1,A6 1,G6 .5,E6 .5,F6 .5,A6 .5,G6 .5,B6 .5,C7 1.6',70,1.); line('floete',t,.17,'C6 .5,E6 .5,G6 1,A6 1,G6 .5,E6 .5,F6 .5,A6 .5,G6 .5,B6 .5,C7 1.6',56,1.); line('brass',t,.17,'C5 .5,E5 .5,G5 1,A5 1,G5 .5,E5 .5,F5 .5,A5 .5,G5 .5,B5 .5,C6 1.6',72,.95); n('pauke',t,'C2',.8,84); dr(t,49,70)
# --- BB  79.42-81.5  Nach Hause ---
a=79.44; e=.24; polka(a,e,HB,1.05,30,0,28); line('klar',a,e,LB,66,.8); line('glock',a,e,LB,42); line('ens',a,e,LB,44,.95)
# --- CC  81.54-84.4  In dieser Nacht ---
a=81.58; e=.3; walzer(a,e,[('A2','C4 E4'),('F2','C4 F4')],.8,28); line('box',a,e,'E5 1,A5 1,C6 1,B5 1,A5 1,F5 1',58); ch('trem',83.36,'E4 G#4 B4 D5',.98,38); lauf('pizz',83.42,.12,'E3 F3 F#3 G3 G#3 A3 Bb3 B3',42,2,.12)
# --- DD  84.42-87.4  Zurueckgegeben. Drei Mal. ---
t=84.45; ch('brass',t,'A2 E3 A3 C4',.24,72); n('pauke',t,'A2',.5,80); ch('ens',t,'A3 C4 E4',.24,60); t=84.72; ch('brass',t,'F2 C3 F3 Ab3 B3',1.05,80); n('pauke',t,'F2',.9,90); ch('ens',t,'F3 Ab3 B3 D4',1.05,66); ch('chor',t,'F3 Ab3 B3 D4',1.05,58); n('bass',t,'F1',1.,64); ch('trem',86.42,'F4 Ab4 B4 D5',.92,54); lauf('pizz',86.46,.075,'F3 G3 Ab3 B3 D4 F4 Ab4 B4 D5 F5',46,2,.1)
# --- EE  87.5-91  Du schnarchst ---
n('fag',87.56,'C3',.2,52); n('pizz',87.56,'C3',.16,54); n('fag',87.86,'G2',.3,50); n('pizz',87.86,'G2',.16,52); t=89.02; ch('pizz',t,'C3 G3 E4',.2,66); ch('brass',t,'C4 E4 G4 C5',.16,64); a=89.24; e=.135; polka(a,e,HB,1.1,0,0,30); line('klar',a,e,LB.replace('C6 1.8','C6 .8'),70,.75); line('box',a,e,LB.replace('C6 1.8','C6 .8'),58); line('xyl',a,e,LB.replace('C6 1.8','C6 .8'),44,.5)
t=90.32; ch('pizz',t,'C3 E3 G3 C4',.2,70); ch('ens',t,'C4 E4 G4 C5',.16,60); ch('brass',t,'C4 E4 G4',.14,58); n('pauke',t,'C2',.5,66); n('glock',t,'C7',.6,50); n('cel',t+.14,'C6',.4,44)
def vlq(x):
    b=[x&127]; x>>=7
    while x: b.insert(0,(x&127)|128); x>>=7
    return bytes(b)
def render(st):
    c=9 if st=='kit' else 0; ev=[(0,0,bytes([0xC0|c,PR[st]])),(0,0,bytes([0xB0|c,7,110])),(0,0,bytes([0xB0|c,91,0])),(0,0,bytes([0xB0|c,93,0]))]
    for t,p,d,v in ST[st]: a=int(t*TPB); b=max(a+40,int((t+d)*TPB)); ev+=[(a,2,bytes([0x90|c,p,int(v)])),(b,1,bytes([0x80|c,p,0]))]
    ev.sort(key=lambda x:(x[0],x[1])); o=b'\x00\xff\x51\x03'+struct.pack('>I',1000000)[1:]; last=0
    for a,_,m in ev: o+=vlq(a-last)+m; last=a
    o+=b'\x00\xff\x2f\x00'; open(D+st+'.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPB)+b'MTrk'+struct.pack('>I',len(o))+o)
    subprocess.run(['fluidsynth','-ni','-g','0.7','-r','48000','-R','0','-C','0','-F',D+st+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',D+st+'.mid'],check=True,capture_output=True); return st
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(render,ST))
    json.dump(ST,open(D+'noten.json','w')); print(sum(len(x) for x in ST.values()),'Noten in',len(ST),'Stimmen'); print({k:len(v) for k,v in ST.items()})
