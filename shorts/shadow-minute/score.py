# Eigene Musik fuer das Schatten-Short: selbst komponiert, Zeiten kommen aus der Stimme und der Uhr.  Klaenge: FluidR3_GM (MIT)
# Ein Motiv (D F A Gis A): der Schatten (Fagott) spielt es immer zuerst, Milo (Klarinette) eine Minute spaeter. Am Ende spielen es alle zusammen, in Dur.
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
U=json.load(open(H+'uhr.json')); NU=U['null']; WEG=U['weg']; G=lambda k:NU-k          # G(k): k Sekunden vor Null
LT='F#5 1.5,E5 .5,D5 1,A4 1,B4 1.5,D5 .5,C#5 1,A4 1'                       # Emmas Melodie
def lauf(st,t,e,ps,v=56,dv=1.5,d=None): [n(st,t+i*e,p,d or e*.9,v+dv*i) for i,p in enumerate(ps.split())]
def trab(t0,e,k,lo,l2,v=70,hat=26):                                        # Galopp-Schlagzeug mit Bass
    for i in range(k): dr(t0+i*e,KICK if i%2==0 else SNARE,v if i%2==0 else v*.66); dr(t0+(i+.5)*e,HAT,hat); n('bass',t0+i*e,lo if i%4<2 else l2,e*.8,v-12) if i%2==0 else None
# --- A  0-2.93  Der Schatten zuerst, Milo hinterher ---
e=s('2')/8; line('fag',0,e,'D3 .5,F3 .5,A3 .5,G#3 .5,A3 .5,F3 .5,D3 1',74,.7); line('klar',4*e,e,'D4 .5,F4 .5,A4 .5,G#4 .5,A4 .5,G4 .5,E4 1',70,.7); line('xyl',4*e,e,'D5 .5,F5 .5,A5 .5,G#5 .5,A5 .5,G5 .5,E5 1',52,.5)
polka(0,e,((4,'D3','A2','F3 A3 D4'),(2,'D3','A2','F3 A3 D4'),(2,'A2','E3','G3 C#4 E4')),1.,28,0,34); n('glock',0,'D6',1.,52); n('pauke',0,'D2',.8,78); ch('ens',0,'D4 F4 A4',.3,56)
# --- B  2.93-6.32  Ausrutscher, schleichen, Banane! ---
line('fag',s('2'),.345,'D3 .5,F3 .5,A3 .5,G#3 .5',66,.7); lauf('xyl',3.64,.065,'A5 G#5 G5 F#5 F5 E5 D#5 D5',58,0); lauf('pizz',3.64,.065,'A4 G#4 G4 F#4 F4 E4 D#4 D4',50,0); n('pizz',4.18,'D2',.3,70); n('pauke',4.18,'D2',.5,64)
for i,p in enumerate('D3 F3 D3 G#3 D3 F3 D3 A3'.split()): n('pizz',4.22+i*.148,p,.14,58); (n('cel',4.22+i*.148,('A5','G#5','A5','B5')[i//2],.12,40),dr(4.22+i*.148,WBH,24)) if i%2 else dr(4.22+i*.148,WBL,30)
t=s('2.11')+.02; gl('harfe',t,.035,'D4 F#4 A4 D5 F#5 A5 D6 F#6 A6',46,3,.8); ch('chor',t+.02,'D4 F#4 A4 D5',.86,64); ch('flaeche',t+.02,'D3 A3 D4 F#4',.86,52); ch('ens',t+.02,'F#4 A4 D5',.8,46); n('glock',t+.3,'A6',.7,46); n('bass',t,'D2',.8,44)
lauf('xyl',6.53,.066,'D6 C#6 C6 B5 Bb5 A5 G#5 G5',66,0); lauf('klar',6.53,.066,'D5 C#5 C5 B4 Bb4 A4 G#4 G4',62,0); n('pauke',7.07,'D2',.5,92); n('pizz',7.07,'D2',.25,78); ch('brass',7.08,'D3 Ab3',.18,60)
# --- C  7.32-9.55  Der Hund kommt ---
e=(8.29-s('3'))/4; polka(s('3'),e/2,((8,'G2','D3','G3 Bb3 D4'),),1.,0,0,30); line('klar',s('3'),e,'D5 .5,C5 .5,Bb4 .5,A4 .5,Bb4 .5,C5 .5,D5 .5,F5 .5',58,.7); lauf('ens',7.78,.064,'D4 E4 F4 F#4 G4 G#4 A4 A#4',44,3)
treffer(8.29,'G2','Bb3 C#4 E4',86,.24); ch('trem',8.6,'Bb3 C#4 E4',.92,38); [(n('fag',8.66+i*.37,'G2',.16,64),n('pizz',8.66+i*.37,'G3',.12,54),n('xyl',8.66+i*.37+.185,('E5','C#5','Bb4')[i],.1,48)) for i in range(3)]
# --- D  9.55-11.31  Der Ritter ---
e=.25; line('brass',s('3b'),e,'F4 .5,F4 .5,A4 .5,C5 .5,F5 .95',78,.8); line('brass',s('3b'),e,'C4 .5,C4 .5,F4 .5,A4 .5,C5 .95',62,.8); [dr(s('3b')+i*.125,SNARE,34+5*i) for i in range(6)]; n('pauke',s('3b'),'F2',.4,74); n('bass',s('3b'),'F2',.5,58); n('bass',s('3b')+.5,'F2',.24,60)
lauf('xyl',10.46,.085,'F5 E5 F5 E5 D5 C#5 D5 C#5 B4',50,-2); n('fag',11.02,'F2',.2,58); n('pizz',11.02,'F2',.2,54)
# --- E  11.31-13.31  Der Buergermeister ---
e=(12.44-s('4'))/4; line('brass',s('4'),e,'Bb3 .75,C4 .25,D4 1,F4 .75,Eb4 .25,D4 1',68,.8); line('fag',s('4'),e,'Bb2 1,F2 1,Bb2 1,F2 1',68,.6); polka(s('4'),e,((4,'Bb2','F2','D4 F4'),),.9,0,0,0); [n('pauke',s('4')+i*2*e,'Bb2',.3,54) for i in range(2)]
lauf('klar',12.45,.036,'Bb5 A5 Ab5 G5 F#5 F5 E5 Eb5',62,0); n('pizz',12.68,'Bb2',.2,66); line('brass',12.86,.15,'D4 .9,C#4 .9,C4 1.4',56,.8); line('fag',12.86,.15,'Bb2 .9,A2 .9,Ab2 1.4',58,.8)
# --- F  13.31-14.90  Der Guertel ---
t=13.34; gl('harfe',t,.034,'F4 A4 C5 F5 A5 C6 F6',46,3,.6); ch('brass',t,'F4 A4 C5',.46,66); ch('ens',t,'F4 A4 C5 F5',.8,52); n('pauke',t,'F2',.6,70); n('bass',t,'F2',.8,50); n('glock',13.82,'F6',.5,50); lauf('klar',14.23,.03,'C6 B5 Bb5 A5 Ab5 G5 F#5 F5',62,0); n('pizz',14.45,'F2',.2,72); line('brass',14.54,.12,'E4 .8,Eb4 1.6',58,.8); line('fag',14.54,.12,'C3 .8,B2 1.6',60,.8)
# --- G  14.90-18.85  Oma tanzt, Oma gewinnt ---
a=15.24; e=.476; [n('brass',14.92+i*.107,p,.1,58+4*i) for i,p in enumerate('D4 E4 F#4'.split())]
for i in range(3): t=a+i*e; dr(t,KICK,76); dr(t+e/2,SNARE,56); dr(t+e/2,CLAP,40); [dr(t+j*e/4,HAT,30 if j%2==0 else 18) for j in range(4)]; n('bass',t,('G2','E3','C3')[i],e*.4,66); n('bass',t+e/2,('D3','B2','D3')[i],e*.4,58); ch('pizz',t+e/2,('G3 B3 D4','G3 B3 E4','A3 C4 F#4')[i],.12,46)
line('klar',a,e/2,'B4 1,D5 .5,E5 .5,G5 1,E5 .5,D5 .5,E5 .5,D5 .5,B4 1',72,.75); line('brass',a,e/2,'- 1,D4 .5,E4 .5,- 1,E4 .5,D4 .5',52,.6)
lauf('pizz',16.66,.15,'D4 E4 F#4 G4 A4 B4 C5 C#5',46,3,.12); ch('trem',16.96,'A3 C#4 G4',.9,40); [n('glock',q,'E6',.3,44) for q in (16.96,17.12,17.28)]; wirbel(17.42,'A1',7,.07,34,6)
t=17.92; gross(t,.9,'D2','F#4 A4 D5',88); [n('glock',t+i*.077,p,.3,58) for i,p in enumerate('D6 F#6 A6 D7 A6 F#6 D6 F#6 A6 D7 A6 D7'.split())]; lauf('ens',t,.115,'D5 F#5 A5 D6 A5 F#5 A5 D6',64,1); gl('harfe',t+.02,.04,'D4 F#4 A4 D5 F#5 A5 D6 F#6 A6',46,2,.6); [dr(t+i*.23,KICK if i%2==0 else SNARE,80 if i%2==0 else 58) for i in range(4)]; dr(t,49,64)
# --- H  18.85-20.48  Ein tolles System: das Motiv in Dur ---
a=s('6'); e=(s('7')-a)/4; m='D5 .5,F#5 .5,A5 .5,G#5 .5,A5 1,D6 .95'; line('ens',a,e,m,72,.95); line('klar',a,e,m,60,.85,-12); line('glock',a,e,m,46); polka(a,e/2,((4,'D3','A2','F#4 A4 D5'),(2,'A2','E3','E4 G4 C#5'),(2,'D3','A2','F#4 A4 D5')),1.05,42,30,0)
# --- I  20.48-23.02  Aber heute ... ---
ch('flaeche',20.5,'D3 A3 D4 F4',.76,34); line('cel',20.54,.3,'D5 .5,F5 .5,A5 1',46,1.1); lauf('fag',21.24,.104,'A3 G#3 G3 F#3 F3 E3 Eb3',58,-1); n('fag',22.0,'D3',.4,56); n('pizz',22.02,'D3',.25,56); n('glock',22.18,'A6',.7,36); n('cello',22.05,'D2',1.0,32); ch('trem',22.3,'D4 G#4',.74,24)
# --- J  23.02-26.72  Verschwunden ---
ch('trem',s('7b'),'D4 F4 G#4',.72,34); n('cello',s('7b'),'D2',.72,36); t=24.36; ch('piano',t,'D1 D2',.8,56); n('fern',t+.1,'G#4',.7,40); n('cello',t,'D2',.74,34)
for t,c,d,v in ((25.1,'D4 F4',.5,32),(25.6,'D4 G#4',.45,38),(26.04,'E4 Bb4',.4,44),(26.42,'F4 B4',.3,50)): ch('trem',t,c,d,v); n('cello',t,'D2',d,v+4)
wirbel(26.2,'D2',7,.072,30,7)
# --- K  26.72-28.65  Eine Minute ---
t=26.75; treffer(t,'D2','D3 A3 D4 F4',92,.4); ch('piano',t,'D1 D2',1.6,84); q=WEG+3.25; k=0
while q<28.6: n('pizz',q,('D3','D3','F3','D3')[k%4],.12,50+k); n('cello',q,'D2',.2,48); q+=.25; k+=1
n('trem',27.0,'A5',1.6,24); ch('trem',27.6,'D4 G#4',1.0,34)
# --- L  28.65-30.87  Schreien ---
for a,b,ps in ((28.65,29.02,'D5 D#5 E5 F5 F#5 G5'),(29.02,29.65,'G#5 G5 F#5 F5 E5 D#5 D5 C#5 C5 B4'),(29.65,30.12,'B4 C5 C#5 D5 D#5 E5 F5 F#5'),(30.12,30.6,'G5 F#5 F5 E5 D#5 D5 C#5 C5')): e=(b-a)/len(ps.split()); lauf('ens',a,e,ps,66,.6); lauf('xyl',a,e,ps,52,.3); lauf('klar',a,e,ps,52,.3)
for i,t in enumerate((28.65,29.02,29.34,29.65,29.96,30.28)): n('bass',t,('D2','G#2')[i%2],.2,66); n('pauke',t,('D2','G#2')[i%2],.3,64); ch('brass',t,('D4 F4 G#4','D4 F4 B4')[i%2],.12,54); dr(t,SNARE,44); dr(t,KICK,58)
# --- M  30.75-33.50  Die Wahrheit: Lauf im Takt der Uhr (Achtel = eine Viertelsekunde) ---
a=G(35); ost(a,a+1,8,'D3 A3 D4 A3 F4 A3 D4 A3',58,1.2,'D2'); ost(a+1,a+2,8,'Bb2 F3 Bb3 F3 D4 F3 Bb3 F3',60,1.2,'Bb1'); ost(a+2,a+2.75,6,'A2 E3 A3 E3 C#4 E3',64,2,'A1')
line('brass',a,.25,'D4 1,F4 1,A4 1.5,G#4 .5,Bb4 1.5,A4 .5,F4 1,D4 1,E4 1,A4 1,C#5 .9',74,.9); line('klar',a,.25,'D5 1,F5 1,A5 1.5,G#5 .5,Bb5 1.5,A5 .5,F5 1,D5 1,E5 1,A5 1,C#6 .9',50,.9); [(dr(a+i*.25,KICK if i%2==0 else SNARE,78 if i%2==0 else 52),dr(a+(i+.5)*.25,HAT,30)) for i in range(11)]
# --- N  33.50-36.75  Leo ---
a=G(32.25); polka(a,.25,((5,'D3','A2','F3 A3 D4'),),1.,24); line('klar',a,.25,'D4 1,F4 1,A4 1,G#4 1,A4 .9',62,.6); t=34.88; treffer(t,'Bb1','Bb3 E4 G4',86,.2); lauf('xyl',34.94,.05,'G6 E6 C#6 Bb5 G5 E5 C#5 Bb4',62,-1)
line('klar',35.3,.3,'A4 1,G4 .6,F4 1.2',58,.95); ch('flaeche',35.3,'D3 F3 A3',.95,34); n('cello',35.3,'D3',.9,40); lauf('xyl',36.0,.09,'C6 B5 C6 B5 Bb5 A5',42,2); n('pizz',36.62,'D3',.2,62); n('fag',36.62,'D2',.2,58)
# --- O  36.75-40.96  Lily und der Hund ---
a=G(29); polka(a,.25,((4,'G2','D3','G3 Bb3 D4'),(4,'C3','G2','G3 C4 Eb4')),.95,28); m='G4 1,Bb4 1,D5 1,C#5 1,Eb5 1,D5 1,C5 1,G4 .8'; line('floete',a,.25,m,62,.7); line('box',a,.25,m,56); n('pizz',38.93,'G2',.25,58); n('fag',38.93,'G2',.25,54); line('fag',39.3,1.,'D3 .2,C#3 .2,C3 .36',50,.95)
a=40.16; line('klar',a,.13,'D5 1,G5 1,B5 1,A5 1,G5 1.8',72,.7); line('xyl',a,.13,'D5 1,G5 1,B5 1,A5 1,G5 1.8',62,.5); polka(a,.13,((6,'G2','D3','G3 B3 D4'),),1.1)
# --- P  40.96-45.02  Der Schnurrbart ---
a=G(24.75); line('brass',a,.25,'G4 1.5,G4 .5,C5 2,E5 1.5,D5 .5,C5 .9',70,.9); line('brass',a,.25,'E4 1.5,E4 .5,G4 2,C5 1.5,B4 .5,G4 .9',56,.9); polka(a,.25,((7,'C3','G2','E4 G4 C5'),),.95,36); [n('pauke',a+q*.25,'C2',.4,62) for q in (0,4)]; n('glock',a+.02,'C6',.6,44); ch('trem',42.9,'G3 B3 F4',.56,34)
t=43.74; gl('harfe',t,.03,'C5 E5 G5 C6 E6 G6 C7',50,2,.4); n('cel',t,'G6',.6,48); a=43.86; line('fag',a,.23,'C3 .5,Eb3 .5,G3 .5,F#3 .5,G3 1,C3 .9',72,.7); line('klar',a,.23,'C4 .5,Eb4 .5,G4 .5,F#4 .5,G4 1,C4 .9',56,.7); [(ch('pizz',a+(.5+i)*.23,'Eb4 G4',.12,46),dr(a+i*.23,WBL,34),dr(a+(i+.5)*.23,STICK,30)) for i in range(4)]; [n('pizz',a+i*.23,('C3','G2')[i%2],.2,60) for i in range(4)]
# --- Q  45.02-48.18  Die Donuts ---
a=G(20.75); m='C5 .5,F5 .5,A5 .5,G5 .5,F5 .5,A5 .5,C6 1,C5 .5,F5 .5,A5 .5,G5 .5'; line('xyl',a,.25,m,64,.5); line('klar',a,.25,m,56,.7); line('floete',a,.25,m,50,.7); polka(a,.25,((6,'F2','C3','A3 C4 F4'),),1.,26,26)
lauf('pizz',47.1,.056,'F5 E5 Eb5 D5 C#5 C5 B4 Bb4',50,0); lauf('cel',47.1,.056,'F6 E6 Eb6 D6 C#6 C6 B5 Bb5',36,0); n('pizz',47.56,'F2',.25,66); n('fag',47.56,'F2',.25,60)
# --- R  48.18-51.50  Die Suppe ---
a=G(17.5); line('fag',a,.25,'C3 1,Eb3 1,G3 1,F#3 1,G3 1,Eb3 .8',68,.65); polka(a,.25,((6,'C3','G2','Eb4 G4 C5'),),.9,24); line('klar',a+.125,.25,'- 3,C5 .5,B4 .5,C5 1,G4 .6',48,.6)
lauf('ens',50.0,.062,'G4 G#4 A4 Bb4 B4 C5 C#5 D5',50,3); lauf('trem',50.0,.062,'G3 G#3 A3 Bb3 B3 C4 C#4 D4',44,3); treffer(50.51,'C2','C3 F#3 A3 Eb4',84,.24); [n('xyl',q,p,.1,54) for q,p in ((50.86,'C6'),(51.06,'A5'),(51.28,'Eb6'))]; line('fag',50.94,.2,'F#2 1,F2 1.6',56,.9)
# --- S  51.50-56.02  Papa, das Auto, der See ---
a=G(14.25); m='G4 .5,C5 .5,E5 1,D5 .5,E5 .5,C5 1,B4 .5,D5 .5,G5 .9'; line('floete',a,.25,m,68,.85); line('box',a,.25,m,44); polka(a,.25,((4,'C3','G2','E4 G4 C5'),(2,'G2','D3','F4 G4 B4')),.95,28)
t=53.31; ch('brass',t,'Ab2 D3 F3 B3',.42,80); ch('ens',t,'F4 Ab4 B4',.4,64); n('pauke',t,'Ab2',.7,82); ch('piano',t,'Ab1 Ab2',.7,78); n('bass',t,'Ab1',.4,70); a=53.84; arp('harfe',a,.108,'F3 C4 F4 A4 C5 F5 C5 A4',44,3.); ch('flaeche',a,'F3 A3 C4 F4',.84,38); line('floete',a,.216,'A5 1,G5 1,F5 1.8',44,1.); n('cello',a,'F2',.84,36); line('fag',55.3,.16,'C3 1,B2 1,Bb2 1.8',60,.85); n('pizz',55.62,'Bb2',.2,52)
# --- T  56.02-60.21  Emma ---
a=56.1; e=.35; line('piano',a,e,LT,64,1.05); line('ens',a,e,LT,58,1.0); line('box',a,e,LT,40); [arp('harfe',a+i*e,e/2,x,38,q) for i,x,q in ((0,'D3 A3 D4 F#4 A4 F#4 D4 A3',2.4),(4,'G2 D3 G3 B3',1.7),(6,'A2 E3 A3 C#4',1.4))]; ch('flaeche',a,'D3 A3 F#4',4*e*.99,40); ch('flaeche',a+4*e,'D3 G3 B3',2*e*.98,42); ch('flaeche',a+6*e,'E3 A3 C#4',2*e*.98,42); n('cello',a,'D3',4*e*.98,46); n('cello',a+4*e,'G2',2*e*.96,46); n('cello',a+6*e,'A2',2*e*.96,46)
t=58.93; ch('trem',t,'C#4 E4 G4 Bb4',.68,50); [n('pizz',t+i*.0875,'A3',.07,48+3*i) for i in range(8)]; [n('xyl',t+i*.14,'A5',.08,48) for i in range(3)]; line('cel',59.68,.1,'F#5 1.5,E5 .5,D5 2',48,1.1); n('pizz',59.68,'A2',.3,46); ch('flaeche',59.68,'A3 D4 F#4',.46,34)
# --- U  60.21-65.75  Hinlegen, drei, zwei, eins ---
a=G(5.5); m='D3 1,F3 .75,A3 .25,G#3 1,D3 .8'; line('fag',a,.5,m,62,.8); line('cello',a,.5,m,50,.9,-12); ch('chor',a,'D3 A3 D4 F4',.94,48); ch('chor',a+1.0,'D3 F3 G#3 B3',1.44,46); n('pauke',a,'D2',.6,50); n('pauke',a+1,'D2',.6,46); n('pauke',a+1.5,'D2',.6,50); ch('piano',a,'D2 A2',.9,46)
for k,(lo,c,x,v) in enumerate((('D2','D3 F3 A3','D4 F4 A4',70),('E2','E3 G3 Bb3','E4 G4 Bb4',80),('F2','F3 G#3 B3','F4 G#4 B4 D5',92))): t=G(3-k); treffer(t,lo,c,v,.22); ch('trem',t+.02,x,.94,42+9*k); n('cello',t,lo,.94,48+8*k); ch('piano',t,lo,.9,v-6)
lauf('ens',G(.8),.0655,'D4 Eb4 E4 F4 F#4 G4 G#4 A4 Bb4 B4 C5 C#5',56,4); wirbel(G(.8),'D2',11,.07,48,6)
# --- V  67.05-69.23  Ein Auge auf ... eine Wolke ---
n('pizz',67.06,'D5',.2,58); n('xyl',67.06,'D6',.12,46); a=67.68; e=.19; m='A5 1,F#5 1,D5 1,E5 1,F#5 2,D5 1.8'; line('box',a,e,m,72); line('glock',a,e,m,40); line('pizz',a,e,m,44,.5,-12); ch('flaeche',a,'D4 F#4 A4',.74,38); ch('flaeche',a+4*e,'D4 F#4 A4',.74,38); [n('pizz',a+i*2*e,('D3','A2','D3','A2')[i],.22,52) for i in range(4)]; arp('harfe',a,e,'D4 A4 F#4 A4 D5 A4 F#4 D4',34,2.)
# --- W  69.23-72.28  Niemand hatte einen Schatten. Schritte. ---
[(ch('pizz',t,c,.2,62),n('bass',t,lo,.3,50),line('klar',t+.02,.1,m2,60,.8)) for t,c,lo,m2 in ((69.25,'G3 Bb3 D4','G2','D5 1,Bb4 1,G4 1.6'),(69.69,'A3 C#4 E4','A2','E5 1,C#5 1,Bb4 1,A4 2.4'))]; line('cel',70.42,.25,'D5 .5,F5 .5,A5 .5,G#5 1.8',44,1.1); lauf('pizz',70.74,.1,'D2 Eb2 E2 F2 F#2 G2 G#2',50,3,.1); lauf('cello',70.74,.1,'D2 Eb2 E2 F2 F#2 G2 G#2',44,3,.1)
t=71.47; ch('trem',t,'A3 C#4 E4 G4',.76,48); ch('brass',t+.1,'A2 E3 G3 C#4',.64,58); n('cello',t,'A2',.76,56); wirbel(71.62,'A1',9,.072,40,6); lauf('ens',71.58,.07,'E4 F4 F#4 G4 G#4 A4 Bb4 B4 C5',44,3)
# --- X  72.28-78.76  Alle beschweren sich, jedes Mal einen Halbton hoeher ---
for t,t1,lo,c,p in ((72.28,72.99,'D2','D4 F4 A4','D3 F3'),(72.99,73.88,'Eb2','Eb4 Gb4 Bb4','Eb3 Gb3'),(73.88,75.1,'E2','E4 G4 B4','E3 G3'),(75.1,76.3,'F2','F4 Ab4 C5','F3 Ab3'),(76.3,77.04,'F#2','F#4 A4 C#5','F#3 A3'),(77.04,78.06,'G2','G4 Bb4 D5','G3 Bb3')):
    treffer(t,lo,c,84,.2); k=int((t1-t-.26)/.13); q=p.split(); [(n('pizz',t+.26+i*.13,q[i%2],.1,50+i),n('cello',t+.26+i*.13,P(q[i%2])-12,.1,48+i)) for i in range(k)]; dr(t,KICK,80)
[n('xyl',q,p,.1,48) for q,p in ((78.36,'G5'),(78.5,'E5'),(78.63,'C#5'))]
# --- Y  78.76-83.61  Die Sonne kommt zurueck, und der Schatten rennt ---
t=78.78; ch('flaeche',t,'A3 C#4 E4 G4',.74,50); ch('trem',t,'A3 C#4 E4 G4',.74,40); gl('harfe',78.9,.046,'A3 C#4 E4 G4 A4 C#5 E5 G5 A5 C#6 E6 G6 A6',42,3,.7); n('cello',t,'A2',.74,48); t=79.54; ch('flaeche',t,'D3 A3 D4 F#4',.92,54); ch('chor',t,'D4 F#4 A4',.92,46); n('cello',t,'D3',.92,50); line('ens',t,.31,'A4 .5,D5 .5,F#5 2',64,1.); n('glock',t,'A5',.7,44)
line('fag',80.5,.3,'D3 .5,F3 .5,A3 .5,G#3 .5,A3 1.8',68,.75); ch('trem',80.5,'D4 F4',1.14,32); n('cello',80.5,'D2',1.14,42); a=81.68; e=.126; ost(a,a+10*e,10,'D3 A3 D4 A3 F4 A3 D4 A3 G#3 D4',68,2,'D2'); trab(a,2*e,5,'D2','A1',84,34); line('brass',a,e,'D4 1,F4 1,A4 1,G#4 1,A4 2,D5 1,C5 1,Bb4 1.8',80,.8)
t=82.96; ch('trem',t,'D4 F4 G#4 B4',.6,46); lauf('xyl',t,.062,'D6 C#6 D6 C#6 D6 C#6 D6 C#6 D6',42,0); n('cello',t,'D2',.6,46)
# --- Z  83.61-87.21  Hand in Hand ---
a=83.62; e=.2215; line('ens',a,e,LT,72,1.); line('fern',a,e,LT,50,1.,-12); line('glock',a,e,LT,38); [(n('pizz',a+i*e,('D3','A2','D3','A2','G2','D3','A2','E3')[i],.16,54),ch('pizz',a+(i+.5)*e,('F#3 A3 D4','F#3 A3 D4','F#3 A3 D4','F#3 A3 D4','G3 B3 D4','G3 B3 D4','A3 C#4 E4','A3 C#4 E4')[i],.1,40),dr(a+i*e,SHAK,28),dr(a+(i+.5)*e,SHAK,20)) for i in range(8)]; ch('flaeche',a,'D3 A3 F#4',4*e,40); ch('flaeche',a+4*e,'D3 G3 B3',2*e,42); ch('flaeche',a+6*e,'E3 A3 C#4',2*e,42)
t=85.41; ch('flaeche',t,'D3 A3 D4 F#4',1.0,44); line('box',t+.04,.24,'F#5 1,A5 1,D6 2.2',60,1.1); line('piano',t+.04,.24,'F#4 1,A4 1,D5 2.2',50,1.1); arp('harfe',t,.12,'D3 A3 D4 F#4 A4 D5 F#5 A5',36,2.4); n('cello',t,'D3',1.0,44)
lauf('pizz',86.5,.088,'A3 B3 C#4 D4 E4 F#4 G4 G#4',50,3); lauf('klar',86.5,.088,'A4 B4 C#5 D5 E5 F#5 G5 G#5',46,3); ch('trem',86.5,'A3 C#4 E4 G4',.7,40); wirbel(86.72,'A1',6,.078,40,8)
# --- ZZ  87.21-92.70  Lauf! Das Motiv in Dur, alle zusammen ---
a=87.22; e=(s('27x')-a)/20; m='D5 1,F#5 1,A5 1,G#5 1,B5 2,D6 2,C#6 1,B5 1,A5 1,E5 1,F#5 1,D5 1,F#5 1,B5 1,A5 2,C#6 2'; line('ens',a,e,m,84,.9); line('brass',a,e,m,74,.8,-12); line('klar',a,e,m,58,.7); line('glock',a,e,m,44); line('fag',a,e,m,62,.7,-24)
for b,(lo,l2,c) in enumerate((('D3','A2','F#4 A4 D5'),('G2','D3','G4 B4 D5'),('A2','E3','E4 A4 C#5'),('B2','F#3','F#4 B4 D5'),('A2','E3','E4 G4 C#5'))): polka(a+4*b*e,e,((4,lo,l2,c),),1.1,40,26); n('pauke',a+4*b*e,lo,.4,72)
trab(a,e,20,'D2','D2',76,30) if 0 else [(dr(a+i*e,KICK if i%2==0 else SNARE,78 if i%2==0 else 52),dr(a+(i+.5)*e,HAT,28)) for i in range(20)]; dr(a,49,66)
a=s('27x'); ch('ens',a,'F#4 A4 D5',.5,72); line('ens',a,.14,'D6 1,A5 1,F#5 1,A5 1',70,.8); line('klar',a,.14,'D5 1,A4 1,F#4 1,A4 1',60,.8); polka(a,.14,((4,'D3','A2','F#4 A4 D5'),),1.1,36,26); t=90.96; treffer(t,'D2','D4 F#4 A4',84,.16); line('box',91.14,.13,'F#5 1,G#5 1,A5 1.6',62,1.); line('pizz',91.14,.13,'F#4 1,G#4 1,A4 1.6',46,.6)
t=91.66; voll(t,.96,'D2 A2 F#3 D4 A4','D4 F#4 A4 D5',82,'F#5 A5 D6'); n('bass',t,'D2',.9,72); n('pauke',t,'D2',.9,88); ch('brass',t,'F#4 A4 D5',.7,62); n('cello',t,'D3',.95,56); [n('glock',t+.02+i*.11,p,.9,58) for i,p in enumerate('D6 F#6 A6 D7'.split())]; gl('harfe',t,.036,'D4 F#4 A4 D5 F#5 A5 D6 F#6 A6 D7',44,2,.8); n('fag',t,'D3',.9,56); dr(t,49,44); dr(t,JING,46)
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
