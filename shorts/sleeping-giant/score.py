# Eigene Musik fuer den Riesen-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Zwei Motive: die Schleich-Melodie (Moll, auf Zehenspitzen) und das Schlaflied des Riesen (Spieluhr). Beim Jubel wird die Schleich-Melodie laut und in Dur gespielt, beim Aufstehen kommt das Schlaflied in tiefem Blech.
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

TA='C4 .5,Eb4 .5,G4 .5,Eb4 .5,F#4 .5,G4 1.5,F4 .5,Eb4 .5,D4 .5,B3 .5,C4 1.6'      # Schleich-Melodie
TD='C5 .5,E5 .5,G5 .5,E5 .5,F#5 .5,G5 1.5,F5 .5,E5 .5,D5 .5,B4 .5,C5 1.6'          # dieselbe in Dur
HA=((4,'C3','G2','Eb4 G4'),(2,'G2','D3','F4 B4'),(2,'C3','G2','Eb4 G4')); HD=((4,'C3','G2','E4 G4'),(2,'G2','D3','F4 B4'),(2,'C3','G2','E4 G4'))
SL='G4 2,C5 1,E5 2,D5 1,C5 2,A4 1,G4 3'; HS=[('C3','E4 G4'),('C3','E4 G4'),('F2','A3 C4'),('C3','E4 G4')]          # Schlaflied, Dreiertakt
NM='C C# D D# E F F# G G# A A# B'.split(); tp=lambda s,k: ' '.join(NM[(P(x)+k)%12]+str((P(x)+k)//12-1) for x in s.split()); tb=lambda bars,k: tuple((nb,tp(a,k),tp(b,k),tp(c,k)) for nb,a,b,c in bars)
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
SPL=S['h3b']+.30; SH16=w('16',2)+.44
# --- 1-2  auf Zehenspitzen ---
e=.23; polka(.08,e,HA,1.,0,0,22); line('fag',.08,e,TA,62,.55,-12); line('pizz',.08,e,TA,50,.3); n('cello',1.21,'C2',1.0,50); n('bass',1.21,'C2',1.0,46); n('cel',2.0,'G5',.12,36); n('cel',2.2,'C6',.2,38)
schleich(2.50,.15,'C3 Eb3 G3 B3 C4 D4 Eb4',50); ch('trem',3.0,'C4 Eb4 F#4 A4',.74,46)
# --- der Riese zuckt - und schlaeft weiter ---
ch('trem',4.36,'C4 Db4 Gb4',.36,46); n('cello',4.36,'C2',.36,50); line('box',4.74,.15,'G5 1,E5 1',46)
# --- 3  die ganze Stadt auf dem Riesen ---
schleich(5.08,.17,'C3 G3 E3 G3',54,'C6 G5'); lauf('harfe',5.78,.046,'C3 E3 G3 C4 E4 G4 C5 E5 G5 C6 E6 G6',46,2,.6); t=6.34; voll(t,1.12,'C2 G2 C3 E3','E3 G3 C4 E4',64,'G4 C5 E5'); n('pauke',6.50,'C2',1.,58); line('glock',6.36,.18,'G5 1,C6 1,E6 1,D6 1,C6 2',46)
# --- 4  Schilder ---
walzer(7.56,.18,HS,.85); line('box',7.56,.18,SL,58,.96,12)
# --- 5  leises Klatschen ---
polka(9.76,.243,HD,.85,0,0,26); line('klar',9.76,.243,TD,58,.6,-12); line('cel',9.76,.243,TD,34)
# --- 6  leises Bellen ---
line('fag',11.78,.19,'C3 1,E3 1,G3 1,E3 1',58,.5); [n('pizz',11.78+i*.38,p,.14,50) for i,p in enumerate(('C3','G2'))]; ch('pizz',12.74,'G2 F4 B4',.16,60); n('fag',12.76,'G2',.12,66); n('fag',12.96,'G2',.22,66); schleich(13.30,.15,'C3 G3 E3 G3 C3',48,'E6 C6')
# --- 7  leises Weinen ---
line('klar',14.24,.2,'Ab4 1.5,G4 .5,F4 1,Eb4 1,D4 1',50,.9); ch('flaeche',14.24,'C4 F4 Ab4',.75,30); n('pizz',14.24,'F2',.16,48); n('pizz',14.64,'C3',.16,44); line('box',15.38,.22,'Eb5 1,D5 2',54); n('pizz',15.38,'G2',.16,52); schleich(15.95,.17,'C3 G2 Eb3 G2 C3',44)
# --- 7b  der Loeffel ---
line('box',16.98,.18,'C5 1,Eb5 1,G5 1,Ab5 1,G5 1.6',48); ch('flaeche',16.98,'C4 Eb4 G4',1.08,30); lauf('ens',18.13,.078,'C6 B5 Bb5 A5 Ab5 G5 Gb5 F5',40,1,.07)
# --- 7c  Trauermarsch ---
line('fag',19.62,.30,'C3 1,C3 1,G2 1,Ab2 1,G2 1,F2 1,C2 1.4',62,.9); line('brass',19.62,.30,'C3 1,C3 1,G2 1,Ab2 1,G2 1,F2 1,C2 1.4',50,.9); [n('pauke',19.62+i*.6,'C2',.4,52) for i in range(4)]; ch('flaeche',19.62,'C3 Eb3 G3',.88,32); ch('flaeche',20.52,'C3 Eb3 Ab3',.28,32); ch('flaeche',20.82,'C3 Eb3 G3',.28,32); ch('flaeche',21.12,'C3 F3 Ab3',.28,32); ch('flaeche',21.42,'C3 Eb3 G3',.44,32)
# --- 8  Limo ---
polka(22.08,.19,((2,'G2','D3','F4 B4'),(2,'G2','D3','F4 B4'),(2,'G2','D3','F4 B4')),.95,0,0,22); lauf('xyl',22.08,.095,'G4 A4 B4 D5 F5 D5 B4 D5 F5 G5 B5 D6',48,1.5); ch('pizz',23.24,'G2 F4 B4',.2,62); ch('trem',23.62,'D5 F5 Ab5 B5',.52,46)
# --- 9  er schnarcht nicht mehr ---
ch('flaeche',25.66,'C3 Gb3',.90,30); n('cello',25.66,'C2',.90,44); n('piano',25.95,'Gb5',.8,34); t=26.60; ch('ens',t,'C4 Db4 Gb4',.46,58); ch('pizz',t,'C3 Gb3 C4',.2,62); n('pauke',t,'C2',.6,62); n('cello',t,'C2',.55,54)
# --- 10  Luft anhalten ---
schleich(27.88,.16,'C3 G2 C3',54,'Eb5 G5'); lauf('pizz',28.60,.111,'C3 C#3 D3 D#3 E3 F3 F#3 G3 G#3 A3 A#3 B3 C4 C#4',46,3,.1); ch('trem',28.70,'C4 Eb4 Gb4',.74,40); ch('trem',29.46,'D4 F4 Ab4',.72,52)
# --- die Riesenhand kratzt ---
treffer(30.98,'C2','C3 Eb3 Gb3 A3',86,.16); line('brass',31.165,.185,'F#2 1,C3 1,F#2 1,C3 1',76,.7); [n('pauke',31.165+i*.185,('F#2','C2')[i%2],.2,72) for i in range(4)]
# --- 11  die Baeckerei ---
line('fag',32.04,.21,'G3 1,F#3 1,F3 1,E3 1.1',58,.95); [n('pizz',32.04+i*.42,p,.14,46) for i,p in enumerate(('C3','G2'))]; n('pizz',32.93,'C3',.2,62); n('fag',32.95,'C2',.4,58); n('pizz',33.42,'G2',.16,44)
# --- 12  kopfueber ---
schleich(33.72,.16,'D3 A2 D3',54,'F5 A5'); a=34.22; polka(a,.23,tb(HA,2),.95,0,0,26); line('xyl',a,.23,TA,54,.45,2+12); line('klar',a,.23,TA,56,.6,2); lauf('pizz',36.02,.065,'A3 C#4 E4 G4',52,3,.1)
# --- SPLAT ---
t=SPL; ch('brass',t,'D2 Eb2 A2 D3',.45,96); ch('ens',t,'D3 Eb3 A3',.35,84); n('pauke',t,'D2',.9,106); n('bass',t,'D1',.5,92); dr(t,49,80)
# --- 13  die Schule ---
line('brass',38.04,.24,'A2 1,Ab2 1,G2 1,F#2 1.8',54,.95); line('fag',38.04,.24,'A2 1,Ab2 1,G2 1,F#2 1.8',50,.95); a=39.42; e=.198; polka(a,e,HD,1.15,0,0,32); line('klar',a,e,TD,70,.7); line('xyl',a,e,TD,54,.4); line('glock',a,e,TD,38)
# --- 14  Oma ---
a=41.12; e=.225; polka(a,e,tb(HA,4),.95,0,0,24); line('fag',a,e,TA,62,.55,4-12); line('cel',a,e,TA,36,.4,4+12); ch('trem',43.10,'E4 G4 Bb4 Db5',.42,38)
# --- 16  nichts ---
n('pizz',44.36,'E3',.16,50); n('fag',44.60,'B2',.2,50); n('fag',44.90,'Bb2',.12,46); n('pauke',SH16,'E2',.4,58); n('pizz',45.42,'E2',.2,46)
# --- 17  der Grosse kommt ---
[(n('cello',46.0+i*.205,'E2',.13,46+4*i),n('pizz',46.0+i*.205,'E3',.1,42+3*i)) for i in range(9)]; ch('trem',46.0,'E4 G4 B4',.62,38); ch('trem',46.66,'F4 Ab4 C5',.58,48); ch('trem',47.27,'F#4 A4 C5 Eb5',.60,58); wirbel(47.05,'E2',10,.08,42,5)
# --- 18  neun Matratzen ---
lauf('xyl',48.11,.082,'C5 D5 E5 F5 G5 A5 B5 C6 D6',58,3,.1); lauf('pizz',48.11,.082,'C3 D3 E3 F3 G3 A3 B3 C4 D4',62,3,.1); t=48.80; ch('brass',t,'C4 E4 G4 C5',.28,78); ch('ens',t,'C5 E5 G5',.3,62); n('pauke',t,'C2',.5,74); n('glock',t+.06,'C7',.6,46); n('fag',49.32,'C3',.14,50); n('fag',49.52,'G2',.2,50); ch('trem',49.95,'G4 B4 D5 F5',1.14,48); wirbel(50.0,'G2',14,.08,34,4.5)
# --- er schlaeft noch ---
line('box',51.92,.19,'G5 1,C6 1,E6 2',50); ch('flaeche',51.92,'C4 E4 G4',.74,28)
# --- 19  geschafft: leiser Jubel ---
lauf('harfe',52.80,.03,'C4 E4 G4 C5 E5 G5 C6 E6',44,2,.5); polka(53.04,.222,HD,.75,0,0,18); line('glock',53.04,.222,TD,40); line('klar',53.04,.222,TD,50,.6,-12)
# --- 19c  LAUTER Jubel ---
a=54.90; e=.204; gross(a,.36,'C2','C4 E4 G4 C5',98); polka(a,e,HD,1.35,44,60,0); line('brass',a,e,TD,98,.9); line('ens',a,e,TD,86,.95,12); line('glock',a,e,TD,58,.96,12); line('xyl',a,e,TD,60,.5); trab(a,e,8,'C2','G2',96,46); dr(a,49,88); dr(a+4*e,49,74); [ch('chor',a+q*e,c,d*e*.95,66) for q,d,c in ((0,4,'C4 E4 G4'),(4,2,'B3 D4 G4'),(6,2,'C4 E4 G4'))]
# --- Stille.  Dann gehen die Augen auf ---
t=57.18; ch('trem',t,'C3 Db3 Gb3',.66,42); n('bass',t,'C2',.66,52); n('pauke',t,'C2',.8,60)
# --- 20  der Riese setzt sich auf: sein Schlaflied in tiefem Blech ---
a=57.98; e=.235; m='G2 2,C3 1,Eb3 2,D3 1,C3 2,Ab2 1,G2 1.3'; line('brass',a,e,m,92,.97); line('cello',a,e,m,84,.97); line('ens',a,e,m,74,.97,12); [(n('pauke',a+i*3*e,'C2',.7,86+6*i),n('bass',a+i*3*e,('C2','C2','F2')[i],3*e*.95,84)) for i in range(3)]; ch('chor',a,'C3 Eb3 G3 C4',6*e*.97,68); ch('chor',a+6*e,'C3 F3 Ab3 C4',3*e*.95,72); ch('chor',a+9*e,'B2 D3 G3',.28,60); dr(a+6*e,49,84); wirbel(a+7.6*e,'G2',5,.07,70,5)
# --- 21  Schhh ---
line('box',60.66,.2,'G5 2,C6 1,E6 2,D6 1,C6 2',44); line('klar',62.44,.19,'Eb4 1,D4 1,C4 1,B3 1,C4 1.2',48,.6); [n('pizz',62.44+i*.38,p,.14,46) for i,p in enumerate(('C3','G2'))]; ch('pizz',63.26,'F#2 C4 Eb4',.2,60); n('fag',63.28,'F#2',.4,50); schleich(63.80,.21,'C3 F#2 C3 F#2',42)
# --- 22  noch viel groesser ---
n('pizz',64.82,'G3',.14,52); n('pizz',64.94,'C4',.2,54); lauf('harfe',65.62,.05,'C2 G2 C3 Eb3 G3 C4 Eb4 G4 C5 Eb5 G5 C6 Eb6',50,3,.8); t=66.35; ch('trem',65.62,'C4 Eb4 G4',.68,54); wirbel(65.68,'C2',9,.075,50,5); ch('chor',t,'C3 G3 C4 Eb4',1.22,82); ch('brass',t,'C2 G2 C3 Eb3',1.2,92); ch('ens',t,'C4 Eb4 G4 C5',1.2,80); n('bass',t,'C1',1.2,94); n('pauke',t,'C2',1.2,104); dr(t,49,88); line('box',66.78,.16,'G5 2,C6 1,Eb6 2',52)
# --- 24  Hickser weg! ---
schleich(67.74,.17,'C3 Eb3 C3',48); a=68.34; e=.2; polka(a,e,((2,'C3','G2','E4 G4'),(2,'G2','D3','F4 B4'),(2,'C3','G2','E4 G4')),.95,0,0,22); line('klar',a,e,'G4 .5,E4 .5,G4 1,A4 .5,B4 .5,D5 1,C5 1.8',60,.7); line('glock',a,e,'G5 .5,E5 .5,G5 1,A5 .5,B5 .5,D6 1,C6 1.8',40); ch('trem',69.66,'C4 Eb4 Gb4 A4',.54,56); lauf('cello',69.66,.09,'C2 D2 Eb2 F2 F#2 G2',56,6,.1)
# --- 25  HICKS! ---
t=70.34; ch('brass',t,'C2 F#2 C3 F#3',.55,108); ch('ens',t,'C4 F#4 C5 F#5',.4,96); n('pauke',t,'C2',1.1,116); n('bass',t,'C1',.6,104); dr(t,49,106); lauf('xyl',70.92,.05,'C7 B6 A6 G6 F6 E6 D6 C6 B5',54,-1,.1)
# --- 26  Mama hoert auf zu schnarchen ---
n('cello',71.62,'C2',.88,50); n('piano',71.95,'Gb4',.55,36); ch('trem',72.56,'C4 Db4 Gb4',.62,46); n('cello',72.56,'C2',.62,52)
# --- 27  Wer ist wach? ---
t=73.36; ch('brass',t,'C2 Gb2 C3',1.1,86); ch('chor',t,'C3 Gb3 C4 Eb4',1.72,78); n('bass',t,'C1',1.7,96); n('pauke',t,'C2',1.4,106); ch('trem',t+.05,'C4 Eb4 Gb4',1.64,48); dr(t,49,70)
# --- die Gans war's ---
a=75.32; e=.205; polka(a,e,HD,1.15,0,0,32); line('klar',a,e,TD,72,.7); line('xyl',a,e,TD,56,.45); line('fag',a,e,TD,54,.5,-24); line('glock',a,e,TD,38); t=77.32; n('pizz',t-.17,'G2',.12,62); n('fag',t-.17,'G2',.12,58); ch('pizz',t,'C3 E3 G3 C4',.2,74); ch('ens',t,'C4 E4 G4 C5',.18,64); ch('brass',t,'C4 E4 G4',.16,62); n('pauke',t,'C2',.5,68); n('glock',t,'C7',.6,52)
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
