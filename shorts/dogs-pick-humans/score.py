# Eigene Musik fuer den Hunde-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Idee: Milos Motiv D-G-H-A hoert immer EINE Note zu frueh auf (das G fehlt). Alle anderen Kinder bekommen ihr G mit dem Aufkleber; Milo erst, als er die Rueckseite des Schildes sieht - und Walter ganz am Schluss.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,uku=24,pfeif=78,mute=59,honk=3,kit=0); ST={k:[] for k in PR}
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



def thB(t0,e,mel,cs,v=50,pad=36,ens=0,fl=0):   # warmes Thema: Klavier vorn, Flaeche und Harfe darunter; cs: (Schlaege, Bass, Akkord)
    line('piano',t0,e,mel,v,1.0); k=0; line('floete',t0,e,mel,v-2,.98,12) if fl else None; line('ens',t0,e,mel,v+2,.99) if ens>1 else None
    for nb,lo,c in cs:
        q=t0+k*e; ch('flaeche',q,c,nb*e*1.02,pad); n('cello',q,lo,nb*e*.98,pad+6); [n('harfe',q+i*e*nb/(2*len(c.split())),p,e*2.2,pad-2+i) for i,p in enumerate((c+' '+' '.join(x[:-1]+str(int(x[-1])+1) for x in c.split())).split())]
        if ens: ch('ens',q,c,nb*e*1.02,pad+4)
        k+=nb


A1='G4 1,B4 .5,B4 .5,D5 1,B4 1,C5 .5,D5 .5,E5 1,D5 2'; A3='G4 1,B4 .5,B4 .5,D5 1,G5 1,F#5 .5,E5 .5,F#5 1'       # Pick-Day-Thema; A3 fehlt der Schlusston G
GD,CM,D7,EM,G2,C2,D2_,E2_=(4,'G2','D3','B3 D4'),(4,'C3','G2','C4 E4'),(4,'D3','A2','C4 F#4'),(4,'E3','B2','B3 E4'),(2,'G2','D3','B3 D4'),(2,'C3','G2','C4 E4'),(2,'D3','A2','C4 F#4'),(2,'E3','B2','B3 E4')
def warm(t0,e,mel,cs,v=60,pad=40,gr=1,oc=0):                # volles Thema mit Streichern, Harfe, Horn
    line('ens',t0,e,mel,v+4,.99,oc); line('piano',t0,e,mel,v-4,.99,oc); k=0
    if gr: line('brass',t0,e,mel,v-4,.96,oc-12); line('floete',t0,e,mel,v-8,.97,oc+12)
    for nb,lo,c in cs:
        q=t0+k*e; ch('flaeche',q,c,nb*e*1.02,pad); n('cello',q,lo,nb*e*.97,pad+8); n('bass',q,P(lo)-12 if P(lo)>45 else lo,nb*e*.95,pad+10); g=c.split(); lauf('harfe',q,nb*e/6,' '.join(g+[x[:-1]+str(int(x[-1])+1) for x in g]),pad-4,1,.4)
        if gr: n('pauke',q,lo,.6,pad+8)
        k+=nb
W=lambda i,k: L[i]['words'][k][1]
def rahm(q,v=60,top='G6'): n('glock',q,top,.8,v-4); n('cel',q,P(top)-12,.8,v-10); n('box',q,P(top)-12,.7,v-14)       # Aufkleber sitzt
# --- 1  der Hund kauft ein: das Thema, der Schlusston kommt mit dem Aufkleber ---
q0=W('1',11)-.02; e=(q0-.07)/14; m=A1+','+A3; polka(.07,e,(GD,C2,G2,GD,D2_),1.,0,0,26); line('klar',.07,e,m,64,.62); line('xyl',.07,e,m,48,.4); line('pfeif',.07,e,m,54,.8,12)
treffer(q0,'G2','G3 B3 D4',80,.30); n('klar',q0,'G5',.30,66); n('pfeif',q0,'G6',.34,56); rahm(q0,64); tada(q0+.34,0,54,'D5','G5','G3')
# --- 2  alle sitzen in einer Reihe; dann kommen die Hunde einkaufen (Kaufhausmusik) ---
e=.156; schleich(3.20,e,'G2 D3 B3 D3 E3 B3 C3 G3 E4 G3 D3 A3',52); line('klar',3.20,e,'- 1,D5 .5,G5 .5,D5 1,- 1,E5 .5,G5 .5,E5 1,- 1,E5 .5,C5 .5,E5 1,F#5 .5,A5 .5,F#5 .8',52,.6)
q=s('2.10')+.04; e=.248; bossa(q,e,((4,'G2','D3','F#3 B3 D4'),(4,'A2','D3','G3 C4 E4')),1.05,24); line('floete',q,e,'- .5,D5 .5,F#5 .5,B5 1,A5 .5,G5 1,- .5,C5 .5,E5 .5,A5 1,G5 .5,E5 .9',62,.8); line('fern',q,e,'- .5,D5 .5,F#5 .5,B5 1,A5 .5,G5 1,- .5,C5 .5,E5 .5,A5 1,G5 .5,E5 .9',40,.7)
# --- 3  Zaehne, Geruch ---
schleich(7.22,.14,'E3 B2 E3 F#3 G3 B2',56,'B5 E6'); line('fag',7.22,.14,'E3 1,- 1,E3 1,F#3 1,G3 1.6',44,.6); n('glock',W('3',3)-.02,'B6',.5,44)
q=s('3.4'); line('fag',q+.04,.13,'B2 1,C3 1,C#3 1,D3 1',58,.7); line('pizz',q+.04,.13,'B2 1,C3 1,C#3 1,D3 1',44,.5); ch('trem',q+.62,'G#4 B4 D5',.28,38); lauf('mute',q+.64,.055,'E5 D#5 D5 C#5 C5',56,-2,.05); n('pauke',q+.92,'E2',.7,84); ch('pizz',q+.92,'E2 B2 E3',.2,82); n('bass',q+.92,'E1',.4,74); lauf('cel',q+1.04,.075,'E6 D#6 E6 D#6 E6 D#6',36,-1)
# --- 4  der kleinste Hund, der groesste Kerl ---
e=.0855; line('xyl',9.68,e,'D6 1,B5 1,D6 1,G6 1,F#6 1,D6 1,E6 1,C6 1,E6 1,G6 1,F#6 1,D6 1',50,.5); line('pizz',9.68,e,'G4 2,B4 2,G4 2,C5 2,G4 2,A4 2',46,.3); line('glock',9.68,e,'D6 2,D6 2,F#6 2,E6 2,E6 2,F#6 2',30,.4)
q=W('4',6)-.05; lauf('fag',10.76,.095,'G2 A2 B2 C3 D3 F#3',52,3,.09); lauf('cello',10.76,.095,'G2 A2 B2 C3 D3 F#3',46,3,.09); treffer(q,'G1','G2 D3 G3',88,.34); n('honk',q,'G2',.34,66); n('fag',q,'G2',.34,72); q+=.38; treffer(q,'D2','F#2 A2 D3',80,.30); n('honk',q,'D2',.30,60); n('xyl',q+.36,'D6',.08,48); n('xyl',q+.44,'G6',.10,50)
q=s('4b')+.42; lauf('cel',s('4b')+.05,.09,'D5 G5 B5 A5',48,2,.12); lauf('box',s('4b')+.05,.09,'D5 G5 B5 A5',46,2,.12); warm(q,.20,'G5 1.5,B5 .5,A5 1,G5 2',((3,'C3','G3 C4 E4'),(2,'G2','G3 B3 D4')),54,38,0); rahm(q,56)
# --- 5  jeder wird mit sechs gewaehlt: G - H - D, und bei "six" alle zusammen ---
e=.1655; t=s('5')+.0; polka(t,e,(GD,E2_,D2_,G2,D2_,G2),1.05,0,0,26); m='D5 .5,D5 .5,D5 1,G5 2,B5 2,D6 2,G5 1,B5 .5,B5 .5,A5 .5,G5 .5,F#5 1,G5 1.7'; line('klar',t,e,m,66,.66); line('xyl',t,e,m,50,.4); line('pfeif',t+8*e,e,'G5 1,B5 .5,B5 .5,A5 .5,G5 .5,F#5 1,G5 1.7',54,.8,12)
for q,p,c in ((W('5',1),'G6','G3 B3 D4'),(W('5',2),'B6','G3 B3 E4'),(W('5',3)+.06,'D7','F#3 A3 D4'),(W('5',5),'G6','G3 B3 D4 G4')): n('glock',q,p,.6,58); ch('ens',q,c,.24,62); ch('brass',q,c,.20,56); n('pauke',q,'G2' if p[0]!='D' else 'D2',.4,60)
[dr(t+i*e,CLAP,44) for i in (9,11)]
# --- 6  elf ---
q=W('6',1)+.02; n('pizz',q,'G2',.2,62); line('fag',q,.175,'G2 1,F#2 1,F2 1,E2 1.8',56,.8); line('klar',q,.175,'B3 1,A#3 1,A3 1,G#3 1.8',42,.8)
# --- 7-9  drei Versuche: Milos Motiv ohne Schlusston, jedes Mal einen Ganzton hoeher ---
def nix(q,tr=0,e=.15): line('fag',q,e,'Eb3 1,D3 1,C#3 1.6',60,.7,tr-1); line('pizz',q,e,'Eb3 1,D3 1,C#3 1',58,.5,tr-1)
e=.27; q=17.62; line('klar',q,e,'D5 1,G5 1,B5 1,A5 2.3',60,.97); line('piano',q,e,'D5 1,G5 1,B5 1,A5 2.3',52,1.0); ch('flaeche',q,'G3 B3 D4',.80,36); ch('flaeche',q+.81,'A3 C4 F#4',.64,40); n('cello',q,'G2',.80,46); n('cello',q+.81,'D3',.64,48); lauf('harfe',q+.05,.12,'G3 B3 D4 G4 B4 D5',36,1,.4); n('glock',q+2*e,'B6',.6,40); nix(W('7',7))
e=.165; q=20.17; line('klar',q,e,'E5 1,A5 1,C#6 1,B5 3',64,.9); line('floete',q,e,'E5 1,A5 1,C#6 1,B5 3',54,.9,12); polka(q,e,((4,'A2','E3','C#4 E4'),(2,'E3','B2','G#3 D4')),.85,0,0,22); [dr(q+3*e+i*.041,SNARE,22+2.2*i) for i in range(12)]
q=s('8.4'); [(n('pizz',q+d_+.02,p,.14,70),n('fag',q+d_+.02,p,.16,64),n('xyl',q+d_+.02,P(p)+24,.08,48)) for d_,p in ((0,'E3'),(.10,'D#3'),(.20,'D3'))]; n('fag',q+.34,'C#3',.34,66); n('honk',q+.34,'C#2',.34,54)
e=.245; q=22.27; line('klar',q,e,'F#5 1,B5 1,D#6 1,C#6 1.7',54,.9); schleich(q,.2,'B2 F#3 D#4 F#3 F#3 C#4',54); T1=W('9',6)+.10; ch('trem',T1,'F#3 A#3 C#4 E4',.64,46); n('cello',T1,'F#2',.64,54); [(n('xyl',T1+k*.12,p,.08,54+2*k),ch('pizz',T1+k*.12,c,.10,56+2*k)) for k,(p,c) in enumerate((('C#6','F#3 A#3'),('E6','A#3 C#4'),('F#6','C#4 E4'),('A#6','E4 F#4')))]
q=s('9s')+.02; e=.128; trab(q,e,8,'E2','B2',80,30,2); m='E5 .5,G5 .5,F#5 .5,E5 .5,D#5 .5,E5 .5,F#5 .5,D#5 .5,E5 .5,G5 .5,B5 .5,G5 .5,F#5 .5,D#5 .5,B4 .5,D#5 .5'; line('xyl',q,e,m,60,.4); line('klar',q,e,m,64,.6); line('ens',q,e,m,54,.6); [ch('brass',q+k*4*e,c,.12,72) for k,c in enumerate(('E3 G3 B3','E3 G3 B3'))]; n('pauke',q,'E2',.3,78)
# --- 9b  sie waehlen die Wuerstchen: grosse Liebe, voller Schlusston ---
q=W('9b',1)+.02; e=.20; warm(q,e,'G5 3,F#5 1,E5 1,D5 1,G5 2.2',((3,'G2','G3 B3 D4'),(3,'E3','G3 B3 E4'),(2.2,'G2','G3 B3 D4')),62,42); rahm(q,62); ch('chor',q,'G3 B3 D4',.6,40); ch('chor',q+3*e,'G3 B3 E4',.6,38); ch('chor',q+6*e,'G3 B3 D4',.44,38)
# --- 9c  Abo-Knopf ---
q=W('9c',5)+.03; t=s('9c')+.03; e=(q-t)/8; polka(t,e,(D7,D7),.95,0,0,24); m='D5 1,E5 .5,F#5 .5,D5 1,E5 .5,F#5 .5,G5 1,A5 1,B5 .5,C6 .5,D6 1'; line('klar',t,e,m,62,.6); line('xyl',t,e,m,46,.4); ch('trem',t+4*e,'A3 C4 F#4',4*e-.03,36)
treffer(q,'G2','G3 B3 D4',88,.24); n('klar',q,'G5',.2,68); rahm(q,66); t=q+.30; e=.146; polka(t,e,(GD,D2_,G2),1.05,0,0,28); m=A3+',G5 1.6'; line('klar',t,e,m,66,.64); line('xyl',t,e,m,50,.4); line('pfeif',t,e,m,56,.8,12); [dr(t+i*e,CLAP,44) for i in (1,3,5)]
# --- 10  Walter: dasselbe Motiv, tief und alt - auch ihm fehlt der Schlusston ---
e=.36; q=29.88; line('klar',q,e,'B3 1,E4 1,G4 1,F#4 3',56,1.0); line('cello',q,e,'B2 1,E3 1,G3 1,F#3 3',48,1.0); ch('flaeche',q,'E3 G3 B3',1.06,36); ch('flaeche',q+1.08,'F#3 B3 D4',1.10,36); lauf('harfe',q+.02,.18,'E3 B3 E4 G4 B4 E5',34,0,.6); lauf('harfe',q+1.10,.18,'B2 F#3 B3 D4 F#4 B4',34,-1,.6)
# --- 11  mit zwoelf zu alt ---
ch('trem',32.20,'E3 G3 B3',.66,34); n('cello',32.20,'E2',.66,46); q=s('11')+.74; ch('trem',q,'D#3 F#3 B3',.40,40); n('cello',q,'B1',.40,52); n('pauke',q,'B1',.5,62); ch('pizz',q,'B2 F#3 B3',.2,62)
schleich(33.34,.2,'E2 B2 E2 B2 F2 C3 F#2 C#3',56); ch('trem',34.14,'E4 G4 A#4',.78,38); q=W('11',11)-.02; treffer(q,'E1','E3 G3 A#3 C#4',90,.32); n('honk',q,'E2',.4,66); lauf('xyl',q+.24,.036,'B5 A#5 A5 G#5 G5 F#5 F5 E5 D#5 D5',58,-2); n('pizz',q+.64,'E2',.2,60)
# --- 12  letzte Chance ---
e=.42; q=35.97; line('piano',q,e,'D4 1,G4 1,B4 1,A4 2.1',56,1.05); line('ens',q,e,'D4 1,G4 1,B4 1,A4 2.1',44,1.0); ch('flaeche',q,'G3 B3 D4',1.24,34); ch('flaeche',q+1.26,'F#3 A3 D4',.84,36); [n('pauke',s('12')+.15+k*.62,'G1' if k<2 else 'D2',.4,46) for k in range(4)]; n('cello',q,'G2',1.24,42); n('cello',q+1.26,'D2',.84,44)
# --- 13  einer nach dem anderen: sieben Toene die Leiter hinunter, der achte (G) kommt nicht ---
q=s('13'); n('pizz',q+.10,'D3',.12,50); n('pizz',q+.30,'D3',.12,54)
for k,(p,c,lo) in enumerate((('G6','B3 D4 G4','G2'),('F#6','A3 D4 F#4','D3'),('E6','G3 B3 E4','E3'),('D6','F#3 B3 D4','B2'),('C6','E3 G3 C4','C3'),('B5','D3 G3 B3','B2'),('A5','F#3 A3 C4','D3'))): q_=q+.50+k*.27; v=64-3*k; n('glock',q_,p,.5,v-4); n('cel',q_,P(p)-12,.4,v); n('klar',q_,P(p)-12,.22,v-4); ch('pizz',q_,c,.16,v-4); n('pizz',q_,lo,.2,v+2); n('bass',q_,lo,.22,v-8)
q_=q+.50+6*.27; ch('flaeche',q_+.02,'F#3 A3 C4',1.05,30); n('piano',q_,'A4',1.1,48); n('cello',q_,'D3',1.05,36)
# --- 14  nur noch ich: jede Lampe nimmt einen Ton aus dem Akkord mit ---
q=41.36; e=.36; line('piano',q,e,'D4 1,G4 1,B4 1,A4 3',54,1.1); A_=[W('14',3)+x for x in (.42,.68,.94,1.20)]; [n('flaeche',q,p,a-q+.02,36) for p,a in zip(('D4','B3','G3','E3'),A_)]; [n('ens',q,p,a-q+.02,34) for p,a in zip(('D4','B3','G3','E3'),A_)]
# --- 15  es tut mir leid ---
e=.38; line('cello',43.58,e,'G3 1.5,F#3 .5,E3 1,D3 3',60,1.0); ch('flaeche',43.58,'G3 C4 E4',1.12,34); ch('flaeche',44.72,'G3 B3 D4',1.16,32); line('piano',43.96,.38,'E4 2,D4 1,B3 1.8',42,1.1)
# --- 16  tapp ... tapp: die Pfoten spielen D, G, H ---
q=L['16']['t1']; ch('trem',46.30,'D5 A5',2.06,20); [(n('cel',q_,p,.5,46),n('pizz',q_,P(p)-12,.2,50),n('piano',q_,p,.5,38)) for q_,p in ((q+.05,'D5'),(q+.56,'G5'),(q+1.02,'B5')) if q_<s('17')-.05]
# --- 17  fuenfzig Stufen ---
q=s('17')+.01; ch('ens',q,'A3 D4 F#4 A4',.62,60); ch('flaeche',q,'A3 D4 F#4 A4',.62,50); n('brass',q,'A4',.6,54); n('cello',q,'D2',.62,60); n('pauke',q,'D2',.8,66); lauf('harfe',q+.02,.045,'D4 F#4 A4 D5 F#5 A5 D6 F#6 A6',52,1,.5); q=W('17',3)-.24; lauf('pizz',q,.095,'A5 F#5 D5 C5 A4 F#4 D4 C4 A3 F#3 D3 C3 A2',62,-1); lauf('xyl',q,.095,'A5 F#5 D5 C5 A4 F#4 D4 C4 A3 F#3 D3 C3 A2',46,-1); lauf('harfe',q,.095,'A5 F#5 D5 C5 A4 F#4 D4 C4 A3 F#3 D3 C3 A2',44,-1,.4); n('pauke',q+1.15,'A1',.8,56)
q=s('17.5'); hp=[q+.10+(j+.62)/1.35 for j in range(2)]; ch('flaeche',q+.08,'D3 G3',2.5,24); [(n('fag',q_,p,.30,62),n('pizz',q_,p,.2,60),n('cello',q_,P(p)-12,.4,46)) for q_,p in zip(hp,('D3','G3'))]; q_=W('17',11)-.02; n('fag',q_,'B3',.44,62); ch('pizz',q_,'G2 D3 B3',.2,60); n('cello',q_,'G2',.6,46); n('fag',q_+.52,'A3',.55,54); n('cello',q_+.62,'D2',.5,44)
# --- 18  alt, drei Beine, ausser Atem: hinkender Walzer ---
q=53.20; e=.25; walzer(q,e,(('E2','G3 B3'),('C3','G3 C4'),('D3','F#3 C4')),.85); line('fag',q,e,'B3 2,E4 1,G4 2,E4 1,F#4 2,C4 .9',58,.8); line('klar',q,e,'B3 2,E4 1,G4 2,E4 1,F#4 2,C4 .9',42,.8); q=W('18',9)+.14; n('pizz',q,'G2',.2,70); n('pauke',q,'G1',.6,66); n('bass',q,'G1',.3,64); lauf('mute',q+.10,.12,'D4 C#4 C4 B3',52,-2,.11); n('fag',q+.62,'G2',.4,52)
# --- 19  Er? Der kommt jedes Jahr. Aber immer zu spaet ---
e=.229; q=56.87; polka(q,e,(GD,EM),.7,24); line('klar',q,e,'- 1,D4 .5,G4 .5,B4 1,A4 1,- .5,E4 .5,G4 .5,B4 .5,A4 1.6',50,.8)
q=58.76; ch('flaeche',q,'G3 C4 Eb4',1.20,38); ch('ens',q,'G3 C4 Eb4',1.20,34); n('cello',q,'C3',1.20,48); line('piano',q+.02,.40,'Eb5 1,D5 1,C5 1',50,1.05); q+=1.22; ch('flaeche',q,'G3 B3 E4',1.05,34); ch('ens',q,'G3 B3 E4',1.05,30); n('cello',q,'E2',1.05,46); n('piano',q,'B4',1.05,48); n('pauke',58.76,'C2',.8,50)
# --- 20  was hat er im Maul? ---
q=W('20',7)-.05; ch('trem',61.10,'E4 A4',q-61.12,28); n('cello',61.10,'A2',q-61.12,38); [n('cel',61.16+k*.29,p,.3,38) for k,p in enumerate(('E5','A5','E5'))]; [(n('cel',q+.02+k*.15,p,.6,50),n('piano',q+.02+k*.15,P(p)-12,.6,42)) for k,p in enumerate(('D5','G5','B5'))]; q+=.36; ch('flaeche',q,'E3 G3 C4',1.10,36); ch('ens',q,'G3 C4 E4',1.10,34); n('cello',q,'C2',1.10,48); n('glock',q,'B6',.9,44); n('pauke',q,'C2',.8,52); ch('trem',q,'E5 G5 B5',1.05,28)
# --- 21  mein Namensschild, aus dem allerersten Jahr ---
ch('flaeche',63.30,'F#3 B3 D4',.76,34); n('cello',63.30,'B2',.76,42); [n('piano',W('21',k)-.0,p,.5,50) for k,p in ((0,'D5'),(2,'F#5'),(3,'A5'))]
q=s('21.4'); sp='B6 G6 A6 F#6 G6 E6 F#6 D6 E6 C6 D6 B5'; lauf('cel',q+.02,.108,sp,50,-1,.3); lauf('harfe',q+.02,.108,sp,46,-1,.4); ch('flaeche',q,'G3 C4 E4',1.24,34); n('cello',q,'C3',1.24,40); q=s('21n')+.26; ch('pizz',q,'A2 E3 C4',.2,64); n('xyl',q,'E6',.1,58); ch('flaeche',q+.36,'F#3 A3 C4',s('22')+.10-q-.36,42); n('cello',q+.36,'D2',s('22')+.08-q-.36,50); n('ens',q+.36,'A4',s('22')+.08-q-.36,52); n('floete',q+.36,'A5',s('22')+.08-q-.36,48); n('glock',q+.42,'A6',.5,42)
# --- 22  PICKED! - endlich der fehlende Ton ---
q=W('22',1)+.04; e=(s('22b')-.05-q)/8; warm(q,e,'G5 3,D5 1,G5 1,B5 1,A5 1,G5 1',((4,'G2','G3 B3 D4'),(2,'E3','G3 B3 E4'),(2,'C3','G3 C4 E4')),66,46); rahm(q,66); ch('chor',q,'G3 B3 D4 G4',4*e,44); ch('chor',q+4*e,'G3 B3 E4',2*e,42); ch('chor',q+6*e,'G3 C4 E4',2*e,40)
# --- 22b  Stufe zehn, zwanzig, dreissig ---
TA=(W('22b',8)+.12,W('22b',10)+.20,W('22b',12)+.22)
q=s('22b')+.05; ost(q,TA[0]-.14,12,'C3 G3 E4 G3',44,1.2,'C2',('pizz','ens')); line('klar',q+.06,(TA[0]-.2-q)/10,'G4 2,C5 2,E5 2,D5 4',58,.95); n('pauke',TA[0],'C2',.6,68); ch('pizz',TA[0],'C2 G2 E3',.2,68)
q=s('22b.9')+.05; ost(q,TA[1]-.12,4,'D3 A3 F#4 A3',58,2.,'D2',('pizz','ens')); n('klar',q,'A4',.24,60); n('klar',q+.26,'D5',.24,62); n('pauke',TA[1],'D2',.6,72); ch('pizz',TA[1],'D2 A2 F#3',.2,72)
q=s('22b.11')+.05; ost(q,TA[2]-.12,4,'E3 B3 G4 B3',62,2.,'E2',('pizz','ens')); n('klar',q,'B4',.24,64); n('klar',q+.22,'E5',.24,66); n('pauke',TA[2],'E2',.6,76); ch('pizz',TA[2],'E2 B2 G3',.2,76); q=TA[2]+.10; ch('trem',q,'F#3 A3 C4 D4',s('22c')-q,44); n('cello',q,'D2',s('22c')-q,54); wirbel(q+.02,'D2',8,.078,44,4)
# --- 22c  er hat nie aufgehoert zu klettern ---
q=s('22c')+.02; e=.262; line('brass',q,e,'D4 1,G4 1,B4 1,A4 3',74,.98); line('ens',q,e,'D5 1,G5 1,B5 1,A5 3',70,.99); line('floete',q,e,'D5 1,G5 1,B5 1,A5 3',54,.98,12); ch('flaeche',q,'G3 C4 E4',.78,44); ch('flaeche',q+.786,'F#3 A3 D4',.80,48); n('cello',q,'C3',.78,58); n('cello',q+.786,'D3',.80,60); n('bass',q,'C2',.76,62); n('bass',q+.786,'D2',.78,64); [dr(q+i*e/2,SNARE,30+3*i) for i in range(12)]; [n('pauke',q+i*e,'C2' if i<3 else 'D2',.3,56+4*i) for i in range(6)]
q=s('22h')+.02; e=.235; warm(q,e,'G5 2.5,B5 .5,D6 1,B5 1,G5 1',((3,'G2','G3 B3 D4 G4'),(3,'G2','G3 B3 D4')),72,50); rahm(q,68); dr(q,49,58); ch('chor',q,'G3 B3 D4 G4',6*e,50)
# --- 23  Abend auf der Treppe; dann kommen die anderen Langsamen ---
q=76.10; e=.30; line('pfeif',q,e,'D4 1,G4 1,B4 1,A4 1.7',54,1.0,12); line('piano',q,e,'D4 1,G4 1,B4 1,A4 1.7',44,1.05); lauf('uku',q,.15,'G3 D4 G4 B4 D4 G4 D3 A3 D4 F#4',48,0,.5); ch('flaeche',q,'G3 B3 D4',.90,28); ch('flaeche',q+.90,'F#3 A3 D4',.52,28)
q=s('23.6')+.04; e=(s('24')-.08-q)/12; polka(q,e,(GD,C2,G2,D7),.85,28,0,20); line('klar',q,e,A1+',E5 .5,D5 .5,E5 .5,F#5 .5,A5 1.9',60,.8); line('fag',q,e,A1+',E5 .5,D5 .5,E5 .5,F#5 .5,A5 1.9',44,.8,-24); ch('trem',q+8*e,'A3 C4 F#4',4*e-.05,34)
# --- 24  die Rampe ---
q=W('24',6)-.02; ost(80.64,q-.05,6,'D3 A3 C4 A3 D3 F#3',50,3.5,'D2'); treffer(q,'G1','G3 B3 D4 G4',92,.28); dr(q,49,60); dr(q,KICK,96); tada(q+.33,0,62,'D5','G5','G3'); q+=.70; e=(s('25')-.05-q)/5; polka(q,e,(GD,(1,'D3','D3','C4 F#4')),.95,0,0,24); line('klar',q,e,'G4 1,B4 .5,B4 .5,D5 1,B4 1,D5 .8',62,.62); line('xyl',q,e,'G4 1,B4 .5,B4 .5,D5 1,B4 1,D5 .8',46,.4)
# --- 25  sie kommen alle, langsam oder nicht ---
q=s('25')+.02; e=.1655; m=A1+',E5 .5,F#5 .5,G5 .5,B5 .5,A5 1.8'; polka(q,e,(GD,C2,G2,D7),1.1,28,0,28); line('klar',q,e,m,68,.66); line('pfeif',q,e,m,58,.82,12); line('xyl',q,e,m,50,.4); line('ens',q,e,m,46,.9); [dr(q+i*e,CLAP,48) for i in (1,3,5,7,9,11)]
# --- 26  Ich?  -  sein Schlusston, nach sechzig Jahren ---
q=L['26']['t1']+.24; ch('trem',s('26')+.03,'A4 D5',q-s('26')-.07,18); warm(q,.27,'G4 2.4,D4 .6,G4 1',((4,'G2','G3 B3 D4'),),66,46,1,0); rahm(q,68); ch('chor',q,'G3 B3 D4 G4',1.06,44); line('klar',q,.27,'G4 2.4,D4 .6,G4 1',56,.98)
# --- 27  Du bist spaet dran. - Wuff. ---
q=L['27']['t1']; ch('flaeche',s('27')+.03,'G3 C4 E4',q+.26-s('27')-.03,28); n('piano',s('27')+.05,'E4',.6,40); n('piano',L['27']['words'][1][1],'C5',.7,42)
q+=.56; e=(90.30-q)/6; warm(q,e,A3,((4,'G2','G3 B3 D4'),(2,'D3','F#3 A3 D4')),60,42,0); line('pfeif',q,e,A3,54,.9,12); line('klar',q,e,A3,56,.9); lauf('uku',q,e/2,'G3 D4 B4 D4 G3 D4 B4 D4 D3 A3 F#4 A3',46,0,.4)
q+=6*e; ch('ens',q,'G3 B3 D4 G4',.86,62); ch('flaeche',q,'G3 B3 D4',.86,48); ch('chor',q,'G3 B3 D4 G4',.86,46); n('brass',q,'G4',.80,56); n('klar',q,'G5',.6,58); n('pfeif',q,'G6',.6,52); n('piano',q,'G5',.9,56); ch('piano',q,'G2 D3 B3',.9,54); n('cello',q,'G2',.86,54); n('bass',q,'G1',.80,60); n('pauke',q,'G1',.8,62); lauf('harfe',q+.02,.045,'G3 B3 D4 G4 B4 D5 G5 B5 D6 G6',48,1,.5); rahm(q,60); tada(q+.52,0,52,'D5','G5','G3'); print('Schlusston',round(q,2),'Ende',END)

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
