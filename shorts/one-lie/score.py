# Eigene Musik fuer den Luegen-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Drei Ideen: das freche Stadt-Thema (A), ein kleiner Blues fuer jede blaue Frisur ("blue note") und das warme Thema (B) fuer das Grosse, wofuer Milo seine Luege aufhebt. Im Krankenhaus bleibt fast nur das Klavier; auf "It wasn't a lie" kommt B mit allen Instrumenten.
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


A1='C5 1,F5 1,A5 1.5,G5 .5,F5 1,D5 1,C5 2'; A2='Bb4 1,D5 1,G5 1.5,F5 .5,E5 1,C5 1,Bb4 2'; A3='A4 1,C5 1,F5 1.5,E5 .5,F5 1,G5 1,A5 2'; A4='Bb5 1,A5 1,G5 1,E5 1,F5 4'
B1='A4 2,C5 1,F5 3,E5 1,D5 1'; B2='D5 2,C5 1,A4 3,G4 1,A4 1'; B3='Bb4 2,D5 1,A5 3,G5 1,F5 1'
SU='D3 1,F3 .5,E3 .5,D3 1,A3 1,Bb3 1,A3 .5,G3 .5,D3 2'; F_,DM,GM,C7=(4,'F2','C3','A3 C4'),(4,'D3','A2','A3 D4'),(4,'G2','D3','Bb3 D4'),(4,'C3','G2','Bb3 E4')
def blues(q,tr=0,v=1.,voll_=0):            # Haare werden blau: Schlag auf F7(#9), dann der Blues-Lauf
    ch('mute',q,tp('A3 Eb4 Ab4',tr),.30,84*v); ch('honk',q,tp('F2 Eb3 A3 Ab4',tr),.34,80*v); n('bass',q,P('F2')+tr,.5,84*v); n('pauke',q,P('F2')+tr,.7,80*v); dr(q,KICK,84*v); dr(q,CLAP,60*v); lauf('glock',q,.036,tp('F5 Ab5 B5 Eb6',tr),46*v,3,.5)
    m='Eb5 1,C5 .6,B4 .4,Bb4 1,Ab4 1,F4 2.2'; line('mute',q+.13,.094,m,72*v,.9,tr); line('honk',q+.13,.094,m,56*v,.8,tr); n('bass',q+.13+.094*4,P('F2')+tr,.24,66*v); dr(q+.13+.094*4,KICK,56*v); dr(q+.13+.094*2,HAT,40*v); dr(q+.13+.094*3,HAT,30*v)
    if voll_: ch('brass',q,tp('F3 A3 Eb4 Ab4',tr),.34,84*v); ch('ens',q,tp('A3 Eb4 Ab4',tr),.34,70*v); dr(q,49,60)
def thB(t0,e,mel,cs,v=50,pad=36,ens=0,fl=0):   # warmes Thema: Klavier vorn, Flaeche und Harfe darunter; cs: (Schlaege, Bass, Akkord)
    line('piano',t0,e,mel,v,1.0); k=0; line('floete',t0,e,mel,v-2,.98,12) if fl else None; line('ens',t0,e,mel,v+2,.99) if ens>1 else None
    for nb,lo,c in cs:
        q=t0+k*e; ch('flaeche',q,c,nb*e*1.02,pad); n('cello',q,lo,nb*e*.98,pad+6); [n('harfe',q+i*e*nb/(2*len(c.split())),p,e*2.2,pad-2+i) for i,p in enumerate((c+' '+' '.join(x[:-1]+str(int(x[-1])+1) for x in c.split())).split())]
        if ens: ch('ens',q,c,nb*e*1.02,pad+4)
        k+=nb
# --- 1-2  in meiner Stadt ---
e=.1465; polka(.07,e,(F_,DM),.95,0,0,24); line('klar',.07,e,A1,66,.62); line('xyl',.07,e,A1,46,.4)
e=.150; polka(1.24,e,(GM,C7),.95,0,0,24); line('klar',1.24,e,A2,66,.62); line('xyl',1.24,e,A2,46,.4); n('glock',1.58,'C6',.6,50); n('glock',1.66,'F6',.6,46)
ch('pizz',2.50,'F2 C3 A3 F4',.2,78); ch('ens',2.50,'A3 C4 F4',.20,56); n('pauke',2.50,'F2',.4,60); line('fag',2.68,.155,'F3 1,E3 1,Eb3 1,D3 1,Db3 1,C3 1.7',54,.8); [ch('pizz',2.68+.155*(i+.5),c,.1,38) for i,c in enumerate(('A3 C4','A3 C4','A3 C4','Ab3 B3','G3 Bb3','G3 Bb3'))]; n('pizz',3.92,'C3',.14,46)
# --- 3  blau ---
e=.166; polka(4.16,e,((4,'Bb2','F2','D4 F4'),(4,'C3','G2','Bb3 E4')),.85,0,0,20); line('klar',4.16,e,'D5 1,F5 1,Bb5 1.5,A5 .5,G5 1,E5 1,C5 .5,E5 .5,G5 .8',60,.62); blues(5.49,0)
line('box',6.54,.205,'C5 1,F5 1,Ab5 1.5,G5 .5,F5 1,Db5 1,C5 1.5',46,1.0); n('cello',6.52,'F2',1.5,36); ch('flaeche',6.52,'F3 Ab3 C4',1.5,24)
# --- 4  die Kleinen ---
for k,(p,c) in enumerate((('F5','F3 A3 C4'),('A5','F3 A3 C4'),('C6','F3 A3 D4'),('F6','A3 C4 F4'))): q=8.23+.16*k; n('glock',q,p,.4,54+3*k); n('xyl',q,p,.1,58+3*k); ch('pizz',q,c,.12,56+3*k); n('bass',q,('F2','A2','D2','F2')[k],.12,54)
e=.1625; polka(8.94,e,(F_,(4,'C3','F2','A3 C4')),.8,0,0,20); line('klar',8.94,e,A3,58,.6); line('xyl',8.94,e,A3,38,.4)
# --- 5  der Keks ---
schleich(10.36,.155,'F2 C3 Ab3 C4 F3 C4 Ab3 E3',58,'F5 Ab5'); line('fag',10.36,.155,'F2 1,- 1,Ab2 1,- 1,B2 1,- 1,C3 1.4',50,.5); blues(11.64,1)
# --- 6-7  der Zahnarzt ---
ost(12.62,14.02,8,'D4 F4 Ab4 F4',50,1.6,'D2'); ch('trem',12.62,'F4 Ab4 D5',1.38,28); lauf('trem',14.06,.362,'D5 Eb5 E5 F5',34,3,.36); lauf('trem',14.06,.362,'Ab4 A4 Bb4 B4',30,3,.36); lauf('pizz',14.08,.181,'D3 F3 Ab3 B3 D4 F4 Ab4 B4',46,3,.1); n('cello',14.06,'D2',1.46,44); blues(15.59,2)
# --- 8-9  das Pferd ---
e=.155; walzer(16.62,e,[('Bb2','D4 F4'),('F2','C4 F4'),('C3','E4 Bb4')],.75); line('cel',16.62,e,'F5 1,D5 1,Bb4 1,A5 1,F5 1,C5 1,G5 1,E5 1,C5 1',50,.8); line('klar',16.62,e,'Bb4 3,A4 3,G4 2.8',38)
ch('ens',18.10,'Bb3 D4 F4',.40,50); lauf('harfe',18.10,.033,'Bb3 D4 F4 Bb4 D5 F5 Bb5 D6 F6',42,2,.2); line('klar',18.58,.160,'F5 1,G5 1,A5 1,Bb5 1,C6 1,D6 1,Eb6 1',54,.8); ch('ens',18.58,'G3 Bb3 Eb4',.62,40); ch('ens',19.22,'A3 C4 F4',.48,46); n('cello',18.58,'Eb2',.62,42); n('cello',19.22,'F2',.48,46); blues(19.76,3)
ch('trem',20.66,'Ab4 C5',.44,26); n('fag',21.20,'F2',.30,72); n('pizz',21.20,'F2',.2,78); n('pauke',21.20,'F2',.5,68); ch('mute',21.20,'Ab3 B3 D4',.24,54); n('fag',21.62,'E2',.36,60); [dr(22.02+.094*i,(WBH,WBL,WBL)[i%3] if i%3!=2 else WBL,(52,40,34)[i%3]) for i in range(6)]
# --- 10-11  Omas Suppe ---
e=.156; polka(22.72,e,((4,'D3','A2','F3 A3'),(4,'G2','D3','Bb3 D4'),(4,'A2','E3','C#4 G4'),(4,'D3','A2','F3 A3')),.85,0,0,20); line('fag',22.72,e,SU+',C#3 1,E3 .5,G3 .5,Bb3 1,A3 1,F3 1,E3 1,D3 1.8',62,.7,0); line('klar',22.72,e,SU+',C#3 1,E3 .5,G3 .5,Bb3 1,A3 1,F3 1,E3 1,D3 1.8',42,.6,12)
line('fag',25.36,.10,'A3 1,Bb3 1,B3 1',52,.8); ch('trem',25.70,'E4 G4 Bb4 C5',1.0,34); n('cello',25.70,'C2',1.0,44); lauf('pizz',25.74,.16,'G3 Bb3 C4 E4 G4 Bb4',44,3,.1); blues(26.75,5)
# --- 12  ich habe meine noch ---
schleich(27.92,.125,'F2 C3 F3 A3',46); lauf('harfe',28.42,.036,'C3 F3 A3 C4 F4 A4 C5 F5 A5 C6 F6',44,2,.3); ch('ens',28.46,'Bb3 D4 F4',.42,46); ch('flaeche',28.46,'Bb3 D4 F4',.42,40); n('cello',28.46,'Bb2',.42,46); ch('ens',28.90,'C4 E4 G4',.42,54); ch('flaeche',28.90,'C4 E4 G4',.42,46); n('cello',28.90,'C3',.42,52); wirbel(28.92,'C2',5,.083,40,6)
gross(29.35,1.02,'F2','A3 C4 F4',62); line('glock',29.36,.105,'C6 1,F6 1,A6 4',50); line('floete',29.36,.105,'C5 1,F5 1,A5 6',56,1.0,12); lauf('harfe',29.40,.06,'F3 A3 C4 F4 A4 C5 F5 A5 C6 F6',40,1,.4)
# --- 13  alle wollen sie ---
ch('trem',30.50,'A3 D4 F4',.38,40); ost(30.92,32.02,8,'D4 F4 A4 D5',62,2.4,'D2'); trab(30.92,.1375,8,'D2','A1',76,30,1); treffer(30.92,'D2','D3 F3 A3',72,.3); treffer(31.47,'D2','E3 G3 Bb3',76,.3)
# --- 14  das Auto ---
e=.1365; walzer(32.06,e,[('G2','Bb3 D4'),('D3','C4 F#4'),('G2','Bb3 D4'),('D3','C4 F#4')],.85); line('klar',32.06,e,'D5 1,Eb5 .5,D5 .5,C#5 1,D5 1,G5 2,F#5 1,G5 .5,F#5 .5,D5 1,C5 1,A4 1.6',56,.62)
treffer(33.70,'G1','G3 Bb3 C#4',76,.26); lauf('xyl',33.74,.048,'G6 F#6 Eb6 D6 C6 Bb5 A5 G5 F#5 Eb5 D5 C5',60,-2); [(n('mute',34.32+q,p,d,64),n('brass',34.32+q,P(p)-12,d,50)) for q,p,d in ((0,'Bb4',.15),(.17,'A4',.15),(.34,'Ab4',.15),(.51,'G4',.34))]
# --- 15-16  sag nein ---
e=.172; polka(35.24,e,((4,'G2','D3','Bb3 D4'),(4,'C3','G2','Eb4 G4'),(2,'D3','D3','C4 F#4')),.8,0,0,16); line('klar',35.24,e,'D5 1.5,C5 .5,Bb4 1,G4 1,Eb5 1.5,D5 .5,C5 1,G4 1,A4 1,F#4 .9',52,.92)
schleich(37.06,.14,'G2 D3 Bb2 D3',44); ch('pizz',37.62,'G2 D3 Bb3 G4',.2,76); n('pauke',37.62,'G2',.4,62); ch('ens',37.62,'Bb3 D4 G4',.18,54)
thB(38.17,.1435,B1+','+B2,((4,'F2','A3 C4 F4'),(4,'D2','A3 D4 F4'),(4,'Bb2','Bb3 D4 F4'),(4,'C3','G3 C4 E4')),52,38)
# --- 17-19  Oma ist krank: fast nur Klavier ---
n('piano',40.62,'D2',2.2,50); n('piano',40.62,'A2',2.2,38); n('cello',40.66,'D2',2.2,38); ch('flaeche',40.8,'D3 F3 A3',2.0,22); line('piano',41.92,.33,'F4 1,E4 1,D4 1.4',38,1.2)
ch('flaeche',43.04,'Bb2 D3 F3',.98,24); n('cello',43.04,'Bb1',.98,38); n('piano',43.06,'D4',.9,36); ch('flaeche',44.04,'A2 C#3 E3',.98,26); n('cello',44.04,'A1',.98,40); n('piano',44.72,'E4',.4,34)
line('piano',45.12,.192,'A4 1,D5 1,F5 1.5,E5 .5,D5 1,Bb4 1,A4 2',44,1.05); line('piano',46.66,.196,'G4 1,Bb4 1,E5 1.5,D5 .5,C#5 1,A4 2.4',42,1.05); [(ch('flaeche',q,c,d,25),n('cello',q,lo,d,38)) for q,c,lo,d in ((45.12,'D3 F3 A3','D2',.78),(45.90,'Bb2 D3 F3','Bb1',.76),(46.66,'G2 Bb2 E3','G1',.78),(47.44,'A2 C#3 G3','A1',.74))]
ch('flaeche',48.22,'D3 F3 A3 D4',1.42,26); n('cello',48.22,'D2',1.42,34); ch('flaeche',49.66,'Bb2 F3 Bb3 D4',1.42,28); n('cello',49.66,'Bb1',1.42,36); [n('cel',q,p,.8,v) for q,p,v in ((48.70,'A5',34),(50.22,'F5',34),(50.56,'A5',35),(50.86,'D6',34))]
# --- 20-22  dafuer habe ich sie aufgehoben ---
thB(51.22,.178,'D5 2,F5 1,A5 3,G5 1,F5 1,E5 2,F5 1,G5 3,A5 1,G5 1',((4,'Bb2','Bb3 D4 F4'),(4,'C3','G3 C4 E4'),(4,'D3','A3 D4 F4'),(4,'C3','G3 C4 E4')),44,30)
thB(54.13,.211,B2,((4,'Bb2','Bb3 D4 F4'),(4,'A2','A3 C4 F4')),46,34); thB(55.86,.153,B3,((4,'G2','G3 Bb3 D4'),(4,'C3','G3 Bb3 E4')),46,36); n('piano',57.10,'F5',.6,46); ch('flaeche',57.10,'A3 C4 F4',.60,38); n('cello',57.10,'F2',.60,42); n('piano',57.72,'Ab4',.6,38); ch('flaeche',57.72,'Ab3 C4 F4',.56,34); n('cello',57.72,'F2',.56,42)
# --- 23-24  warten ---
n('cello',58.40,'C2',3.5,46); ch('trem',58.42,'G4 Bb4 C5',1.66,24); ch('trem',60.11,'Ab4 C5 E5',.92,32); ch('trem',61.05,'Bb4 Db5 E5 G5',.90,44); wirbel(61.10,'C2',10,.086,26,4); lauf('piano',60.12,.19,'C4 E4 G4 Bb4 Db5 E5 G5 Bb5 Db6 E6',34,2,.3)
for q,lo,h,d,v in ((62.02,'C2','C6',1.45,66),(63.61,'B1','C#6',1.15,72),(64.91,'Bb1','D6',1.42,80)): n('pauke',q,lo,1.0,v); n('piano',q,lo,d,v-6); n('piano',q,P(lo)-12,d,v-10); n('trem',q+.06,h,d-.06,26+(v-66)*.4)
# --- 25-26  nichts. immer noch braun ---
[n('cel',q,p,1.0,v) for q,p,v in ((69.48,'C5',40),(69.98,'F5',42),(70.42,'A5',42))]; ch('flaeche',69.5,'C4 F4',1.22,22); ch('trem',70.74,'Bb4 D5',.48,28); ch('flaeche',70.74,'Bb3 D4 F4',.48,28)
lauf('harfe',71.24,.028,'C4 F4 A4 C5 F5 A5 C6 F6 A6',50,2,.4); ch('flaeche',71.24,'F3 C4 F4 A4',.64,42); n('glock',71.24,'C6',.7,50); n('glock',71.34,'A6',.7,46); n('cello',71.24,'F2',.64,46)
# --- 27  es war keine Luege: das warme Thema mit allen ---
thB(71.90,.1795,B1,((4,'F2','A3 C4 F4'),(4,'D2','A3 D4 F4')),54,42,1); thB(73.36,.105,'D5 2,F5 2,Bb5 2,D6 1.8',((4,'Bb2','Bb3 D4 F4'),(4,'C3','G3 C4 E4')),52,44,1); wirbel(73.80,'C2',5,.08,36,7)
t=74.22; thB(t,.1235,B3,((4,'Bb2','Bb3 D4 F4'),(4,'C3','Bb3 E4 G4')),60,50,2,1); ch('chor',t,'Bb3 D4 F4',.49,50); ch('chor',t+.5,'Bb3 E4 G4',.47,56); n('bass',t,'Bb1',.48,60); n('bass',t+.5,'C2',.46,64); wirbel(t+.62,'C2',5,.072,50,8)
t=75.21; e=.130; mel=A1+','+A4; line('floete',t,e,mel,72,.97,12); line('glock',t,e,mel,54,.97,12); line('ens',t,e,mel,76,.99,12); line('piano',t,e,mel,58,.98)
for k,nb,lo,c in ((0,4,'F2','A3 C4 F4'),(4,4,'D2','A3 D4 F4'),(8,2,'Bb1','Bb3 D4 F4'),(10,2,'C2','Bb3 E4 G4'),(12,4,'F1','A3 C4 F4')): ch('flaeche',t+k*e,c,nb*e*1.0,54); ch('chor',t+k*e,c,nb*e*1.0,66); n('bass',t+k*e,lo,nb*e*.95,72); n('cello',t+k*e,P(lo)+12,nb*e*.95,64); ch('ens',t+k*e,c,nb*e*.98,58)
ch('brass',t,'F3 C4 F4 A4',8*e*.95,68); n('pauke',t,'F2',1.0,86); dr(t,49,60); lauf('harfe',t,e/2,'F3 A3 C4 F4 A4 C5 F5 A5 F5 C5 A4 F4 A4 D5 F5 A5 Bb3 D4 F4 Bb4 C4 E4 G4 Bb4 F4 A4 C5 F5 A5 C6 F6 A6',44,.6,.5); n('pauke',t+12*e,'F2',.6,72); ch('brass',t+12*e,'F3 A3 C4 F4',.46,60)
# --- 28  Oma ist zurueck ---
e=.1535; polka(77.34,e,(F_,DM,(2,'Bb2','F2','D4 F4'),(2,'C3','G2','Bb3 E4'),F_,(4,'C3','G2','Bb3 E4')),1.,0,0,26); mel=A1+',Bb5 1,A5 1,G5 1,E5 1,F5 2,A5 1,C6 1,Bb5 1,G5 1,E5 1,C5 .8'; line('klar',77.34,e,mel,66,.62); line('xyl',77.34,e,mel,48,.4); line('glock',77.34,e,A1,40,.6,12); beat_=[dr(77.34+i*e,KICK if i%4==0 else CLAP,44 if i%4==0 else 34) for i in range(0,20,2)]
# --- 29-30  diese Augen ---
e=.163; polka(80.47,e,((4,'D3','A2','F3 A3'),(4,'G2','D3','Bb3 D4'),(4,'A2','E3','C#4 G4')),.85,0,0,20); line('fag',80.47,e,SU+',C#3 1,E3 1,G3 1,A3 .9',62,.7); line('klar',80.47,e,SU+',C#3 1,E3 1,G3 1,A3 .9',40,.6,12)
ch('trem',82.54,'C#4 E4 G4 Bb4',.66,40); n('fag',82.54,'A2',.3,52); n('fag',82.86,'Bb2',.3,54)
ch('flaeche',83.26,'D4 F#4 A4',.96,38); ch('flaeche',84.24,'D4 G4 B4',.98,38); n('cello',83.26,'D3',.96,44); n('cello',84.24,'G2',.98,44); line('ens',83.28,.238,'A4 1,D5 1,F#5 1.4,E5 .6,D5 1,B4 1,G5 2',52,1.0,12); lauf('harfe',83.26,.052,'D4 F#4 A4 D5 F#5 A5 D6 F#6 A6',38,1,.5); lauf('harfe',84.24,.052,'G3 B3 D4 G4 B4 D5 G5 B5 D6',38,1,.5); [n('cel',83.5+i*.36,p,.3,36) for i,p in enumerate(('A5','F#6','D6','B5','G6'))]
# --- 31  lecker: der letzte Blues ---
ch('trem',85.32,'E4 G4 Bb4 C5',1.18,36); lauf('pizz',85.34,.146,'C3 E3 G3 Bb3 C4 E4 G4 Bb4',46,3,.1); n('cello',85.32,'C2',1.18,46); wirbel(86.02,'C2',7,.071,34,6); blues(86.53,0,1.18,1); ch('pizz',87.42,'F2 C3 F3',.18,58); n('honk',87.42,'Ab4',.10,54); n('honk',87.50,'A4',.24,58); ch('pizz',87.72,'C3 E3 Bb3',.16,52)
# --- 32  willkommen im Club ---
t=88.04; e=.158; polka(t,e,(F_,DM,GM,C7,(2,'Bb2','F2','D4 F4'),(2,'C3','G2','Bb3 E4'),F_),1.,30,0,26); mel=','.join((A1,A2,A4)); line('klar',t,e,mel,68,.66); line('xyl',t,e,mel,48,.4); line('floete',t+8*e,e,A2+','+A4,54,.9,12); line('glock',t+8*e,e,A2+','+A4,46,.6,12); line('ens',t+16*e,e,A4,56,.95); [dr(t+i*e,KICK if i%4==0 else CLAP,50 if i%4==0 else 40) for i in range(0,20,2)]
q=t+20*e+.02; lauf('mute',q,.079,'C5 Eb5 E5 G5 Ab5 A5',56,3,.075); q=t+24*e; ch('honk',q,'F3 A3 C4 F4',.16,70); ch('pizz',q,'F2 C3 A3 F4',.16,76); ch('mute',q,'A4 C5 F5',.14,64); q=t+25*e+.02; ch('honk',q,'F2 A3 C4 F4',.24,78); ch('pizz',q,'F2 C3 A3 F4',.2,84); ch('mute',q,'A4 C5 F5',.2,70); n('bass',q,'F1',.24,78); n('pauke',q,'F2',.24,76); dr(q,KICK,80); n('glock',q,'F6',.3,56)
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
