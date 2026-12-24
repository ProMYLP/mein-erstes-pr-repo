# Eigene Musik fuer den Freund-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Eine Melodie erzaehlt die ganze Freundschaft: gepfiffen mit Ukulele, dann abgebrochen, dann als ablaufende Spieluhr im Schrank, am Ende mit allen Instrumenten. Der Handschlag hat ein eigenes Erkennungszeichen (drei Schlaege).
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,uku=24,pfeif=78,kit=0); ST={k:[] for k in PR}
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

# Freundschafts-Melodie: vier Takte zu acht Achteln (C | Am | F | G C); FM ist dieselbe in Moll
F1='G4 1,C5 1,E5 1.5,D5 .5,C5 1,E5 1,G5 2'; F2='A5 1.5,G5 .5,E5 1,C5 1,E5 4'; F3='F5 1.5,E5 .5,D5 1,C5 1,A4 2,C5 2'; F4='D5 1,E5 1,D5 1,B4 1,C5 4'
M1='G4 1,C5 1,Eb5 1.5,D5 .5,C5 1,Eb5 1,G5 2'; M2='Ab5 1.5,G5 .5,Eb5 1,C5 1,Eb5 4'; M3='F5 1.5,Eb5 .5,D5 1,C5 1,Ab4 2,C5 2'
UC,UA,UF,UG='G4 C4 E4 C5','A4 C4 E4 A4','A4 C4 F4 A4','G4 D4 G4 B4'
def uk(t0,e,bars,v=52):                    # Ukulele: ab - ab auf - auf ab auf
    k=0
    for nb,lo,c in bars:
        for b in range(nb):
            if b%8 in (0,2,3,5,6,7):
                ps=c.split(); up=b%8 in (3,5,7); ps=ps[::-1] if up else ps
                for i,p in enumerate(ps): n('uku',t0+(k+b)*e+i*.010,p,e*(1.7 if b%8 in (0,3) else .9),(v*.80 if up else v)+(7 if b%8==0 else 0),.002)
        n('bass',t0+k*e,lo,min(nb,4)*e*.55,v+6)
        if nb>4: n('bass',t0+(k+4)*e,P(lo)+(7 if P(lo)<41 else -5),e*2.0,v)
        k+=nb
def pf(t0,e,mel,v=62,tr=12,gl_=0): line('pfeif',t0,e,mel,v,.93,tr); (line('glock',t0,e,mel,gl_,.8,tr) if gl_ else None)
def beat(t0,e,k,v=60,snap=1):              # Bass-Trommel auf 1 und 5, Schnipsen auf 3 und 7, Schuettler dazwischen
    for i in range(k):
        if i%4==0: dr(t0+i*e,KICK,v+8)
        if i%4==2: dr(t0+i*e,CLAP if snap else STICK,v*.62)
        dr(t0+i*e,SHAK,20 if i%2==0 else 30)
def gruss(q,v=74,d=.92,weich=0):           # KLATSCH - STOSS - WACKEL: das Erkennungszeichen
    a,b='G3 B3 D4 G4','C3 G3 C4 E4'; S1=('harfe','box') if weich else ('pizz','uku')
    for st in S1: ch(st,q,a,.2,v); ch(st,q+.52,b,.24,v+2)
    n('glock',q,'G5',.5,v-22); n('glock',q+.52,'C6',.6,v-20); n('pauke',q+.52,'C2',.5,v-8); n('bass',q+.52,'C2',.3,v-6)
    k=int(d/.0749); hi=('E5','G5'); [n('xyl' if not weich else 'cel',q+1.04+i*.0749,hi[i%2],.07,v-24+i*1.6) for i in range(k)]; ch('pizz',q+1.04,'G2 F4 B4',.2,v-10); n('uku',q+1.04+.3,'B4',.2,v-14); n('uku',q+1.04+.6,'D5',.2,v-12)
# --- 1-2  mein bester Freund ---
uk(.08,.2365,((8,'C2',UC),),56); pf(.08,.2365,F1,66,12,30); beat(.08,.2365,8,56)
e=.193; uk(2.07,e,((8,'A1',UA),),54); pf(2.07,e,F2,62,12,28); beat(2.07,e,8,54); ch('pizz',2.456,'C3 G3 E4 C5',.22,70); n('glock',2.456,'C6',.8,58); n('glock',2.56,'E6',.8,50); n('pauke',2.456,'C2',.5,58)
# --- 3  Schule ---
e=.219; polka(3.74,e,((4,'F2','C3','A3 C4'),(4,'D3','A2','F3 A3')),.8,0,0,20); line('klar',3.74,e,'A4 .5,C5 .5,F5 1,C5 1,A4 1,F4 .5,A4 .5,D5 1,A4 1,F4 1',56,.55); line('xyl',3.74,e,'- 2,C6 .5,A5 .5,- 3,A5 .5,F5 .5',36,.4)
ch('pizz',5.62,'F2 B3 F4',.2,70); n('fag',5.62,'F2',.30,58); [dr(5.96+i*.3,WBH if i%2 else WBL,24) for i in range(3)]
ch('pizz',6.80,'G2 F4 B4',.14,68); ch('pizz',7.00,'C3 E4 G4 C5',.2,72); n('glock',7.00,'C6',.5,52); n('fag',7.00,'C3',.16,54)
# --- 4  Bus ---
e=.2; uk(7.40,e,((4,'C2',UC),(4,'F1',UF),(3,'G1',UG)),48); line('klar',7.40,e,'C5 .5,D5 .5,E5 1,G5 1,E5 1,A4 .5,B4 .5,C5 1,F5 1,C5 1,B4 1,D5 1,G4 .8',58,.6); [dr(7.40+i*e,WBL if i%2==0 else WBH,24) for i in range(11)]; n('glock',8.32,'E6',.5,44); n('glock',8.40,'G6',.6,44)
# --- 5  Verstecken ---
lauf('xyl',9.66,.0745,'G4 A4 B4 C5 D5 E5 F5 G5 A5 B5 C6',46,1.6); lauf('pizz',9.66,.149,'G2 B2 D3 F3 A3 B3',56,2,.12)
lauf('pizz',10.56,.066,'C5 B4 A4 G4 F4 E4',60,1,.06); lauf('fag',10.56,.066,'C4 B3 A3 G3 F3 E3',54,1,.06); n('fag',10.98,'F3',.10,56); n('fag',11.12,'F#3',.20,56); [dr(11.10+i*.17,WBL if i%2==0 else WBH,34) for i in range(3)]
lauf('xyl',11.66,.061,'G5 F5 E5 D5 C5 B4 A4 G4',48,-1.5); schleich(11.68,.17,'G2 D3 G2',46); ch('pizz',12.38,'C3 G3 E4 C5',.18,70); n('glock',12.38,'E6',.3,50); n('glock',12.50,'G6',.6,54); n('klar',12.38,'C5',.10,52); n('klar',12.50,'E5',.20,56)
# --- 6  Mama ---
walzer(13.08,.171,[('C3','E4 G4'),('G2','F4 B4')],.75); line('cel',13.08,.171,'E5 1,F5 1,G5 1,F5 1,D5 1,B4 .9',52,.9); line('klar',13.08,.171,'C5 3,B4 2.8',44)
ch('flaeche',14.26,'C4 F4 Ab4',.66,34); ch('flaeche',14.93,'C4 E4 G4',.58,32); line('fag',14.26,.33,'F3 2,C3 1.7',46,.95)
line('fag',15.60,.12,'E3 1,Eb3 1,D3 1',58,.8); ch('pizz',15.99,'C3 G3 E4 C5',.2,70); n('glock',15.99,'C6',.5,52)
# --- 7  ist mir egal ---
e=.145; [n(st,16.42+i*2*e,p,.22,v) for i,p in enumerate(('C2','E2','F2','F#2')) for st,v in (('bass',84),('pizz',62))]; [(dr(16.42+i*e,HAT,26 if i%2 else 34)) for i in range(8)]; [dr(16.42+i*4*e+2*e,CLAP,56) for i in range(2)]; [dr(16.42+i*4*e,KICK,72) for i in range(2)]; ch('brass',16.655,'E4 Bb4 D5',.15,72); ch('brass',17.29,'F4 A4 Eb5',.12,66); ch('brass',17.44,'F#4 A4 C5',.12,72); line('klar',16.86,.145,'G4 .5,Bb4 .5,C5 1,Bb4 .5,G4 .5',54,.7)
schleich(17.66,.146,'G2 D3 F3 B3 D4 B3 F3 D3',58,'B5 F5'); line('fag',17.66,.146,'G2 1,- 1,B2 1,- 1,D3 1,- 1,F3 1',50,.5)
gruss(19.00,84,.92)
# --- 8  Geburtstage: jedes Mal eine Stufe hoeher ---
for q,d,lo,c,m in ((21.02,.60,'C2','C4 E4 G4 C5','C5 E5 G5 C6'),(21.66,.34,'D2','D4 F#4 A4 D5','D5 F#5 A5'),(22.02,.26,'E2','E4 G#4 B4 E5','E5 G#5 B5'),(22.30,.52,'F2','F4 A4 C5 F5','F5 A5 C6 F6')):
    ch('uku',q,c,d,66,.010); ch('ens',q,c,d*.9,54); n('bass',q,lo,min(d,.5),72); dr(q,KICK,74); lauf('glock',q,.062,m,48,2,.4); lauf('xyl',q,.062,m,50,2,.08); n('pauke',q,lo,.4,58)
ch('flaeche',22.36,'F4 A4 C5',.46,40); ch('trem',22.86,'F4 Ab4 C5',.52,40)
# --- 9  ich nicht ---
line('piano',23.66,.172,'G4 1,C5 1,Eb5 3,D5 1,C5 2.4',56,.98); ch('flaeche',23.70,'C3 G3 Eb4',1.36,32); n('cello',23.70,'C2',1.36,42)
# --- 10  kein Hallo: die Melodie bricht ab ---
e=.152; uk(25.24,e,((7,'C2',UC),),40); pf(25.24,e,'G4 1,C5 1,E5 1.5,D5 .5,C5 1,E5 1.2',50,12)
n('piano',26.56,'Eb5',.5,50); n('piano',26.94,'D5',.62,46); ch('flaeche',26.56,'Ab3 C4 Eb4',.44,30); ch('flaeche',27.02,'G3 C4 D4',.50,30); n('cello',26.56,'Ab2',.44,38); n('cello',27.02,'G2',.50,38)
# --- 11  die ausgestreckte Hand ---
for q,c,lo in ((27.64,'Ab3 C4 Eb4 Ab4 C5 Eb5','Ab2'),(28.26,'Bb3 D4 F4 Bb4 D5 F5','Bb2'),(28.88,'G3 B3 D4 G4 B4 D5','G2')): [n('piano',q+i*.103,p,.60-i*.103,44+2*i) for i,p in enumerate(c.split())]; ch('flaeche',q,' '.join(c.split()[:3]),.60,36); n('cello',q,lo,.60,44)
[n('harfe',28.88+i*.095,p,.56-i*.095,42+3*i) for i,p in enumerate('G4 B4 D5 G5 B5 D6'.split())]
# --- 12  mitten durch mich hindurch ---
ch('chor',29.62,'C3 Gb3 C4 Eb4',1.24,54); ch('trem',29.64,'Gb4 A4 C5',.86,38); n('cello',29.62,'C2',1.3,52); lauf('cel',29.72,.095,'Eb6 D6 C6 B5 A5 Ab5 Gb5 F5 Eb5 D5 C5',44,-1.4,.5)
n('piano',31.26,'C3',1.1,46); n('piano',31.26,'Gb3',1.1,38); ch('trem',31.30,'Eb5 Gb5',.62,30); ch('trem',31.95,'D5 F5 Ab5',.54,42)
# --- 13  der Spiegel ---
line('cel',32.60,.16,'C5 1,Eb5 1,Gb5 1,A5 1',48,1.4); line('harfe',32.60,.16,'C3 1,Gb3 1,C4 1,Eb4 1',44,1.6)
ch('ens',33.26,'C4 Db4 Gb4',.40,50); n('pauke',33.26,'C2',.9,56); n('cello',33.26,'C2',1.42,56); ch('trem',33.66,'C4 Eb4 Gb4 A4',1.02,46); lauf('cello',34.10,.1,'C2 D2 Eb2 F2 F#2 G2',46,5,.1)
# --- 14  das war ich ---
n('piano',35.06,'Ab2',.46,48); n('piano',35.06,'Eb3',.46,40); n('piano',35.12,'C5',.4,40)
# --- Rueckblick: IV V iii vi V ---
DM=(w('15')-.05-(L['14']['t1']+.02))/5; T0=L['14']['t1']+.02
for k,(lo,c,m) in enumerate((('F2','A3 C4 F4','C5 1,F5 1,A5 1.9'),('G2','B3 D4 G4','B4 1,D5 1,G5 1.9'),('E2','G3 B3 E4','G4 1,B4 1,E5 1.9'),('A2','A3 C4 E4','A4 1,C5 1,E5 1.9'),('G2','F3 B3 D4','D5 1,F5 1,A5 1,B5 .9'))):
    q=T0+k*DM; line('box',q+.01,DM/4,m,54+3*k,.98,12); line('piano',q+.01,DM/4,m,44+3*k,.98); ch('flaeche',q,c,DM*1.02,38+4*k); ch('ens',q,c,DM*1.02,30+5*k); n('cello',q,lo,DM*.98,48+3*k); n('bass',q,lo,DM*.9,40+2*k); lauf('harfe',q,DM/6,' '.join([lo]+c.split()+c.split()[1:]),34+2*k,1.5,.4)
# --- 15  sein unsichtbarer Freund ---
e=.186; line('piano',38.53,e,F1,56,1.0); ch('flaeche',38.53,'F3 A3 C4 E4',1.46,38); n('cello',38.53,'F2',1.46,46); lauf('harfe',38.53,.12,'F2 C3 F3 A3 C4 E4',34,1,.8); line('piano',40.02,e,'A5 1.5,G5 .5,E5 2.2',50,1.0); ch('flaeche',40.02,'E3 A3 C4',.80,36); n('cello',40.02,'A2',.80,44)
# --- 16  Kinder werden gross ---
n('pizz',40.86,'C3',.1,52); ch('pizz',40.95,'D3 F4 A4',.14,64); n('glock',40.95,'A5',.3,42); ch('pizz',41.23,'E3 G4 B4',.14,68); n('glock',41.23,'B5',.4,44)
line('klar',41.54,.14,'E5 1,D5 1,C5 1,B4 1',52,.9); n('fag',41.54,'A3',.5,42); ch('piano',42.10,'F2 C3 Ab3 C4',1.0,50); n('cello',42.10,'F2',1.0,50); ch('flaeche',42.10,'F3 Ab3 C4',1.05,34); n('cel',42.62,'Ab4',.3,34); n('cel',42.86,'G4',.4,32)
# --- 17  der Schrank ---
e=.168; line('box',43.38,e,'G4 2,C5 1,Eb5 2,D5 1,C5 1.6',52,.98,12); [(n('pizz',43.38+3*b*e,lo,.3,48),ch('uku',43.38+(3*b+1)*e,c,.24,34),ch('uku',43.38+(3*b+2)*e,c,.24,30)) for b,(lo,c) in enumerate((('C3','Eb4 G4'),('Ab2','C4 Eb4')))]
line('glock',44.46,.1,'E6 1,G6 1,E6 1.4',36); ch('uku',44.46,'C4 E4 G4',.34,36); line('klar',44.92,.17,'Eb5 1.5,D5 .5,C5 1,G4 2.2',42,.95); ch('flaeche',44.90,'C3 Eb3 G3',1.12,30); n('cello',44.50,'C2',1.5,38); n('pauke',46.07,'C2',.8,54)
# --- 18  1, 10, 20 Jahre: die Spieluhr laeuft langsam ab ---
line('box',46.34,.198,'G5 1,C6 1,Eb6 1.5,D6 .5,C6 1,Eb6 1.4',50,1.1); n('cello',46.34,'C2',1.25,34)
line('box',47.76,.206,'Ab5 1.5,G5 .5,Eb5 1,C5 1,Eb5 1.4',46,1.1); n('cello',47.72,'Ab2',1.15,34)
line('box',48.99,.226,'F5 1.5,Eb5 .5,D5 1,C5 1,Ab4 1.4',42,1.1); n('cello',48.96,'F2',1.25,34)
for q,p,v in ((50.36,'D5',40),(50.68,'Eb5',38),(51.08,'D5',35),(51.62,'B4',31)): n('box',q,p,.55,v)
n('cello',50.30,'G2',1.5,30)
# --- 19  die Tuer geht auf ---
ch('trem',52.36,'G4 B4 D5 F5',.40,46); lauf('harfe',52.40,.024,'G3 B3 D4 F4 G4 B4 D5 F5 G5 B5 D6 F6 G6 B6',42,2,.12); t=52.76; ch('flaeche',t,'C3 G3 C4 E4',1.50,52); ch('ens',t,'C4 E4 G4 C5',1.50,52); ch('chor',t,'C4 E4 G4',1.50,54); n('bass',t,'C2',1.2,64); n('pauke',t,'C2',1.0,66); ch('piano',t,'C2 G2 C3',1.4,56); e=.187; line('floete',t,e,F1,70,.98,12); line('glock',t,e,F1,46,.98,12); line('harfe',t,e/2,'C4 1,E4 1,G4 1,C5 1,E5 1,G5 1,C5 1,G4 1,C4 1,E4 1,G4 1,C5 1,E5 1,G5 1,C6 1,E6 1',36,1.6)
# --- 20  Hi! ---
e=.172; uk(54.42,e,((8,'C2',UC),),50); pf(54.98,.115,'E5 1,G5 1,C6 1.6,G5 .5,E5 .5,C5 1.4',52,12,34); n('glock',54.42,'C6',.4,50); beat(54.42,e,8,44)
# --- 21  du kannst mich sehen? ---
ch('trem',55.94,'G4 B4 D5 F5',.92,38); n('pizz',55.94,'G2',.16,56); n('piano',56.44,'D5',.4,44); n('piano',56.64,'F5',.5,46); n('cello',55.94,'G2',.92,40)
gruss(57.42,78,.60,1); ch('flaeche',57.44,'G3 B3 D4',.46,34); ch('flaeche',57.94,'C4 E4 G4',.5,38); ch('flaeche',58.46,'F4 G4 B4 D5',.62,46)
# --- 22  wer hat dir das beigebracht? ---
ch('ens',59.14,'A3 C4 F4',.92,48); ch('flaeche',59.14,'F3 A3 C4 F4',.92,44); n('cello',59.14,'F2',.92,52); [n('piano',59.18+i*.115,p,.88-i*.115,46+1.5*i) for i,p in enumerate('F3 A3 C4 F4 A4 C5 F5'.split())]; ch('ens',60.08,'B3 D4 G4',.42,52); ch('flaeche',60.08,'G3 B3 D4 G4',.42,46); n('cello',60.08,'G2',.42,54); lauf('piano',60.10,.075,'G4 B4 D5 G5',48,2,.4)
# --- 23  mein Papa: er pfeift noch dieselbe Melodie ---
ch('uku',60.62,UC,.7,46,.014); n('klar',60.62,'E4',.36,44); n('klar',61.0,'G4',.36,44); ch('flaeche',60.60,'C4 E4 G4',.80,34); n('bass',60.62,'C2',.6,50)
line('pfeif',61.42,.118,'G4 1,C5 1,E5 1.3',62,.92,12)
# --- 24  ist er hier? ---
ch('flaeche',62.74,'G3 C4 D4',.50,38); ch('flaeche',63.26,'G3 B3 D4',.80,40); n('cello',62.74,'G2',1.30,44); line('cel',62.78,.2,'G4 1,C5 1,D5 2,B4 2',42,1.1)
# --- 25-27  ich weine nicht ---
ch('pizz',64.18,'C3 E4 G4',.16,62); n('glock',64.18,'G5',.3,42); line('fag',64.66,.17,'C3 1,B2 1,Bb2 1,A2 1,Ab2 1,G2 1',58,.6); [ch('pizz',64.745+i*.17,c,.1,44) for i,c in enumerate(('E4 G4','D4 G4','D4 G4','C4 F4','C4 F4','B3 F4'))]
e=.168; polka(65.80,e,((4,'C3','G2','Eb4 G4'),(3,'G2','D3','F4 B4')),.95,0,0,24); line('klar',65.80,e,'C5 .5,Eb5 .5,G5 .5,Eb5 .5,F#5 .5,G5 .5,F5 .5,Eb5 .5,D5 .5,B4 .5,C5 1.4',60,.6); line('fag',65.80,e,'C3 1,G2 1,C3 1,G2 1,D3 1,G2 1,C3 1',50,.5)
e=.171; walzer(67.10,e,[('C3','E4 G4'),('F2','A3 C4'),('G2','F4 B4')],.75); line('cel',67.10,e,'G5 1,E5 1,C5 1,A5 1,F5 1,C5 1,D5 1,F5 1,B4 1',46,.8); ch('flaeche',68.62,'E3 A3 C4',.72,34); line('klar',68.62,.12,'E5 1,A5 1,C6 3.6',44,.95); n('cello',68.62,'A2',.70,42)
# --- 28  sag ihm, ich habe ihn nie vergessen ---
e=.2; line('cello',69.46,e,F3,66,1.0,-12); line('piano',69.46,e,F3,56,1.0); ch('flaeche',69.46,'F3 A3 C4',1.58,42); n('bass',69.46,'F2',1.5,46); lauf('harfe',69.46,.13,'F2 C3 F3 A3 C4 F4 A4 C5',34,1,.7)
ch('flaeche',71.08,'G3 C4 D4 F4',.42,46); ch('ens',71.08,'G3 C4 D4 F4',.42,44); ch('flaeche',71.50,'G3 B3 D4 F4',.42,54); ch('ens',71.50,'G3 B3 D4 F4',.42,54); n('cello',71.08,'G2',.84,56); line('piano',71.08,.105,'D5 1,G5 1,F5 1,D5 1',50,1.0); lauf('harfe',71.50,.032,'G3 B3 D4 F4 G4 B4 D5 F5 G5 B5 D6 F6 G6',44,3,.3); wirbel(71.52,'G2',6,.072,40,6)
# --- die Haende beruehren sich: die ganze Melodie, alle Instrumente ---
t=71.96; e=.1706; mel=','.join((F1,F2,F3,F4)); line('floete',t,e,mel,74,.97,12); line('glock',t,e,mel,54,.97,12); line('ens',t,e,F1,78,.99,12); line('ens',t+8*e,e,','.join((F2,F3,F4)),62,.96,12); line('pfeif',t+8*e,e,','.join((F2,F3,F4)),62,.93,12)
for k,(lo,c) in enumerate((('C2','C4 E4 G4 C5'),('A1','A3 C4 E4 A4'),('F1','A3 C4 F4 A4'),('G1','B3 D4 G4 B4'))): ch('flaeche',t+8*k*e,c,(8 if k<3 else 4)*e*.98,50-4*(k>0)); ch('chor',t+8*k*e,c,(8 if k<3 else 4)*e*.98,62-16*(k>0))
ch('brass',t,'C3 G3 C4 E4 G4',7.4*e,72); n('pauke',t,'C2',1.2,88); n('bass',t,'C2',7*e,78); ch('piano',t,'C2 G2 C3',7*e,62); lauf('harfe',t,e/2,'C3 E3 G3 C4 E4 G4 C5 E5 G5 E5 C5 G4 E4 G4 C5 E5',46,1,.6); dr(t,49,64)
uk(t+8*e,e,((8,'A1',UA),(8,'F1',UF),(4,'G1',UG)),56); beat(t+8*e,e,20,58); q=t+28*e; ch('uku',q,UC,.6,64,.010); ch('ens',q,'C4 E4 G4',.5,60); n('bass',q,'C2',.4,70); dr(q,KICK,70); n('pauke',q,'C2',.5,60)
# --- der Mann mit der Zeitung sieht ihn auch ---
n('fag',77.68,'F#3',.12,62); n('pizz',77.68,'F#3',.12,68); n('xyl',77.68,'C6',.1,58); n('fag',77.84,'C4',.18,60); n('xyl',77.84,'F#6',.1,56); q=78.22; ch('pizz',q,'C3 G3 E4 C5',.22,82); ch('uku',q,UC,.36,74,.006); n('glock',q,'C6',.4,62); n('pauke',q,'C2',.4,72); ch('ens',q,'C4 E4 G4 C5',.22,64); n('bass',q,'C2',.25,72)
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
