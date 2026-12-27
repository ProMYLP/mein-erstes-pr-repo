# Eigene Musik fuer den Waschbaeren-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Drei Ideen: das watschelnde Waschbaer-Thema (A), das warme Lehrer-Thema (B) und das Dreiklang-Motiv A-C#-E: immer wenn DREI in einem Mantel sprechen, hoert man es - beim Lehrer, beim Pruefer und bei den Eltern.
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

A1='E4 .5,A4 .5,C#5 1,B4 .5,A4 .5,F#4 1,E4 1,C#4 1,E4 2'; A2='F#4 .5,B4 .5,D5 1,C#5 .5,B4 .5,G#4 1,E4 1,F#4 1,G#4 2'; A3='E4 .5,A4 .5,C#5 1,E5 1.5,D5 .5,C#5 1,B4 1,A4 2'
B1='E4 1,A4 2,B4 1,C#5 3,A4 1'; B2='D5 2,C#5 1,B4 1,E5 4'; B3='F#5 2,E5 1,D5 1,C#5 2,B4 2'; B4='D5 1,C#5 1,B4 1,G#4 1,A4 4'
AD,FM,BM,DD,E7=(4,'A2','E2','C#4 E4'),(4,'F#2','C#3','A3 C#4'),(4,'B2','F#2','B3 D4'),(4,'D3','A2','A3 F#4'),(4,'E2','B2','G#3 D4')
def drei(ts,v=1.,oc=0,cs=('A3 C#4 E4','A3 C#4 E4','A3 C#4 E4'),lo=('A2','A2','A2'),hell=1,weich=0):     # Dreiklang-Motiv: eins, zwei, drei uebereinander
    for k,q in enumerate(ts):
        p=('A3','C#4','E4')[k]; m=P(p)+oc; ch('pizz',q,cs[k],.18,62*v); n('pizz',q,lo[k],.22,68*v); n('bass',q,lo[k],.24,56*v)
        n('fag',q,m,.30,72*v) if not weich else None
        if k>0 or weich: n('klar',q,m+12,.28,58*v)
        if k>1: n('mute',q,m+12,.22,54*v)
        if hell: n('glock',q,m+24,.5,46*v); n('xyl',q,m+24,.1,48*v)
        if k<2: d=ts[k+1]-q; n('pizz',q+d*.5,('E3','G#3')[k],.12,40*v); n('pizz',q+d*.75,('G#3','B3')[k],.12,38*v); dr(q+d*.5,WBH,26*v)
        dr(q,WBL,42*v)
# --- 1  drei Waschbaeren in einem Mantel ---
e=.155; polka(.07,e,(AD,FM,AD,(2,'E2','B2','G#3 D4'),(2,'A2','E2','C#4 E4')),1.,0,0,26); m=A1+','+A3; line('fag',.07,e,m,72,.7,-12); line('klar',.07,e,m,62,.62); line('xyl',.07,e,m,46,.4)
# --- 2  niemand sagt etwas ---
ch('pizz',2.56,'A2 E3 C#4',.2,72); n('pauke',2.56,'A2',.4,56); line('fag',2.80,.20,'E3 1,D#3 1,D3 1,C#3 1.6',52,.8); [n('pizz',2.80+.20*(i+.5),p,.1,36) for i,p in enumerate(('B3','B3','A3','G#3'))]
# --- 3  Good. Morning. Class. ---
drei((s('3')+.04,s('3b')+.04,s('3c')+.04),1.)
# --- 4  linke Hand, rechte Hand, DIE Hand ---
e=.155; schleich(7.42,e,'A2 E3 C#4 E3 D3 A3',58); line('klar',7.42,e,'- 1,C#5 .5,E5 .5,C#5 1,- 1,D5 .5,F#5 .5,D5 .8',54,.6); schleich(8.36,.152,'B2 F#3 D4 F#3 E3 B3',62); line('klar',8.36,.152,'- 1,D5 .5,F#5 .5,D5 1,- 1,E5 .5,G#5 .5,E5 .8',58,.6); line('xyl',8.36,.152,'- 1,D5 .5,F#5 .5,D5 1,- 1,E5 .5,G#5 .5,E5 .8',42,.4)
ch('trem',9.30,'G#4 B4 D5',1.40,30); n('cello',9.30,'E2',1.40,46); lauf('pizz',9.32,.174,'E3 G#3 B3 D4 E4 G#4 B4 D5',42,3.2,.1); wirbel(10.20,'E2',6,.083,34,6)
q=s('4b')+.07; treffer(q,'A2','A3 C#4 E4',80,.22); n('xyl',q,'A5',.1,66); n('glock',q,'E6',.6,54); lauf('mute',q+.24,.10,'E5 C#5 A4',58,2,.09); e=.147; polka(11.36,e,((3,'A2','E2','C#4 E4'),(2,'E2','B2','G#3 D4')),.9,0,0,22); line('klar',11.36,e,'C#5 1,E5 1,A5 1,G#5 1,B4 .8',58,.6)
# --- 5  Parkplatz: gepfiffen, dann der Muelltonnen-Blues ---
e=.1475; polka(12.10,e,(AD,(2,'E2','B2','G#3 D4'),(2,'A2','E2','C#4 E4')),.85,0,0,24); line('pfeif',12.10,e,A3,64,.8,12)
q=s('5.7'); treffer(q,'A1','G3 C4 Eb4',70,.22); e=.182; line('honk',q+.10,e,'A3 1,C4 .5,C#4 .5,E4 1,G4 1,F#4 1,E4 .5,D4 .5,C4 1,A3 1,G3 1,A3 1.6',58,.8,-12); line('mute',q+.10,e,'- 4,E5 .5,G5 .5,E5 1,- 2,C5 .5,Eb5 .5,D5 .5,C5 .5,A4 1.4',56,.7)
for k,p in enumerate(('A2','E2','G2','E2','D3','A2','C3','A2','E2','G#2','A2','E2')): n('bass',q+.10+k*e,p,e*.8,60); n('pizz',q+.10+k*e,p,.14,52); dr(q+.10+k*e,HAT,24+10*(k%2)); (dr(q+.10+(k+.66)*e,HAT,18),dr(q+.10+k*e,STICK,30)) if k%2 else None
# --- 6  Ha... Ha... HATSCHI ---
NI=L['6']['t1']+.16; n('pizz',15.60,'A2',.2,54); n('fag',15.60,'A2',.2,54); ch('trem',15.74,'D4 F4 G#4',.42,28); ch('trem',16.18,'E4 G4 A#4',.36,38); lauf('pizz',15.76,.105,'E3 F3 G3 G#3 A#3 B3 C#4 D4',42,4,.09)
q=NI; treffer(q,'A1','A3 C#4 E4 G4',96,.30); dr(q,49,76); dr(q,KICK,100); lauf('floete',q+.05,.034,'A4 B4 C#5 D5 E5 F#5 G#5 A5 B5 C#6 D6 E6',56,2); lauf('xyl',q+.05,.034,'A4 B4 C#5 D5 E5 F#5 G#5 A5 B5 C#6 D6 E6',50,2); lauf('xyl',q+.50,.036,'E6 D6 C#6 B5 A5 G#5 F#5 E5 D5 C#5 B4 A4',60,-2); lauf('klar',q+.50,.036,'E6 D6 C#6 B5 A5 G#5 F#5 E5 D5 C#5 B4 A4',52,-2)
q=NI+.98; [ (n('pauke',q-.10+k*.05,('E2','C#2','A1')[k],.3,84),ch('pizz',q-.10+k*.05,('E3 B3','C#3 G#3','A2 E3')[k],.1,72)) for k in range(3)]; tada(q+.30,0,56,'E5','A5','A3')
# --- 7  der beste Lehrer, den wir je hatten ---
ch('flaeche',18.58,'F#3 A3 D4',.46,36); ch('flaeche',19.06,'G#3 B3 E4',.42,42); n('cello',18.58,'D3',.46,42); n('cello',19.06,'E3',.42,48); lauf('harfe',18.62,.075,'D4 F#4 A4 D5 F#5 A5 E4 G#4 B4 E5 G#5 B5',38,1.4,.16)
def warm(t0,e,mel,cs,v=60,pad=40,gr=1):                     # Lehrer-Thema mit Streichern, Harfe, Horn
    line('ens',t0,e,mel,v+4,.99); line('piano',t0,e,mel,v-4,.99); k=0
    if gr: line('brass',t0,e,mel,v-4,.96,-12); line('floete',t0,e,mel,v-8,.97,12)
    for nb,lo,c in cs:
        q=t0+k*e; ch('flaeche',q,c,nb*e*1.02,pad); n('cello',q,lo,nb*e*.97,pad+8); n('bass',q,P(lo)-12 if P(lo)>45 else lo,nb*e*.95,pad+10); g=c.split(); lauf('harfe',q,nb*e/6,' '.join(g+[x[:-1]+str(int(x[-1])+1) for x in g]),pad-4,1,.4)
        if gr: n('pauke',q,lo,.6,pad+8)
        k+=nb
warm(19.55,.1435,B1+','+B2,((4,'A2','A3 C#4 E4'),(4,'F#2','A3 C#4 F#4'),(4,'D3','A3 D4 F#4'),(4,'E3','G#3 B3 E4')),62,42)
# --- 8  Dosen zaehlen, Zaeune klettern ---
q=s('8'); [ (n('pizz',q+.01+k/9.4,p,.1,54+2*k),n('xyl',q+.01+k/9.4,P(p)+12,.08,46+2*k)) for k,p in enumerate('A3 B3 C#4 D4 E4 F#4 G#4 A4 B4 C#5'.split())]; n('bass',q,'A2',.5,54); n('bass',q+.55,'E2',.45,54); q=L['8']['words'][4][1]+.02; lauf('fag',q,.085,'C#3 C3 B2 A#2 A2',58,2,.08); n('pizz',q+.42,'E2',.2,64)
q=s('8.6'); e=1.88/14; trab(q,e,14,'A2','E2',72,28); line('klar',q,e,'E5 .5,F#5 .5,G#5 .5,A5 .5,E5 1,C#5 1,D5 .5,E5 .5,F#5 .5,G#5 .5,D5 1,B4 1,C#5 .5,D5 .5,E5 .5,F#5 .5,G#5 .5,A5 .5,B5 1,E5 1,A5 1.6',60,.6); line('xyl',q,e,'E5 .5,F#5 .5,G#5 .5,A5 .5,E5 1,C#5 1,D5 .5,E5 .5,F#5 .5,G#5 .5,D5 1,B4 1,C#5 .5,D5 .5,E5 .5,F#5 .5,G#5 .5,A5 .5,B5 1,E5 1,A5 1.6',46,.4); [ch('pizz',q+(i+.5)*e,('C#4 E4','C#4 E4','C#4 E4','C#4 E4','D4 F#4','D4 F#4','D4 G#4','D4 G#4','C#4 E4','C#4 E4','D4 G#4','D4 G#4','C#4 E4')[i],.1,42) for i in range(13)]
# --- 8b  Hausaufgaben sind lecker ---
e=.179; q=s('8b')+.02; polka(q,e,((4,'F#2','C#3','A3 C#4'),(4,'C#3','G#2','F4 B4')),.75,0,0,16); line('fag',q,e,'F#3 1,A3 .5,G#3 .5,F#3 1,C#3 1,D3 1,C#3 .5,B2 .5,C#3 1.6',56,.8); line('klar',q,e,'F#3 1,A3 .5,G#3 .5,F#3 1,C#3 1,D3 1,C#3 .5,B2 .5,C#3 1.6',38,.7,12)
a=L['8b']['words'][9][1]-.06; n('pizz',s('8b.7'),'F#2',.2,64); ch('pizz',s('8b.7'),'A3 C#4 F#4',.2,54); [ (n('pizz',a+k*.20,p,.12,56),n('fag',a+k*.20,p,.11,56),n('xyl',a+k*.20+.10,x,.08,38)) for k,(p,x) in enumerate((('F#2','A5'),('A2','C#6'),('D3','D6'),('C#3','C#6'),('B2','B5'),('C#3','F5'),('F#2','F#5')))]
# --- 8c  niemand, neben dem ich sitzen kann ---
q=s('8c')+.04; line('piano',q,.297,'C#5 2,A4 1,F#4 2,G#4 1,E4 1.8',46,1.15); ch('flaeche',q,'F#3 A3 C#4',1.16,26); ch('flaeche',q+1.19,'D3 F#3 B3',.60,28); ch('flaeche',q+1.79,'E3 G#3 B3',.52,28); n('cello',q,'F#2',1.16,40); n('cello',q+1.19,'B1',.6,40); n('cello',q+1.79,'E2',.52,40)
a=L['8d']['words']; pl=(a[0][1]-.03,a[1][1]+.12,a[4][1]+.02)
for k,(q,p,c,lo) in enumerate(zip(pl,('A5','C#6','E6'),('A3 C#4 E4','A3 C#4 F#4','G#3 B3 E4'),('A2','F#2','E2'))): q+=.05; n('glock',q,p,.6,58); n('cel',q,P(p)-12,.6,56); ch('pizz',q,c,.2,58); n('pizz',q,lo,.2,64); n('bass',q,lo,.26,56)
warm(32.02,.112,'F#5 2,E5 1,D5 1,E5 1.5,C#5 .5,B4 2,A4 3.6',((4,'D3','A3 D4 F#4'),(4,'E3','G#3 B3 E4'),(4,'A2','A3 C#4 E4')),54,38,0); n('glock',32.92,'A5',.5,40); n('glock',33.02,'E6',.5,40)
# --- 9  eine Eins ("an A": A-Dur!) ---
ch('trem',33.46,'A3 D4 F#4',.66,30); ch('trem',34.13,'B3 D4 G#4',.64,40); n('cello',33.46,'D3',.66,44); n('cello',34.13,'E3',.64,50); lauf('harfe',33.50,.1,'D4 F#4 A4 D5 F#5 A5 E5 G#5 B5 D6 E6 G#6',38,2,.3); wirbel(34.18,'E2',8,.075,36,6)
q=s('9.8')+.04; gross(q,1.10,'A1','A3 C#4 E4 A4',70); dr(q,49,64); line('brass',q,.108,'E5 1,E5 .5,E5 .5,A5 7',62,.96); line('glock',q,.108,'E5 1,E5 .5,E5 .5,A5 7',50,.96,12); lauf('harfe',q+.04,.05,'A3 C#4 E4 A4 C#5 E5 A5 C#6 E6 A6 C#7 E7',46,1,.4); ch('trem',q,'C#5 E5 A5',1.08,40)
ts=(s('9b')+.05,s('9c')+.05,s('9d')+.05)
for k,(q,p,c,lo) in enumerate(zip(ts,('A4','C#5','E5'),('F#3 A3 D4','A3 C#4 F#4','A3 C#4 E4'),('D3','F#2','A2'))): d=(.84,.84,1.0)[k]; ch('flaeche',q,c,d,38); n('cello',q,lo,d,46); n('piano',q,p,d,56); n('cel',q,P(p)+12,.6,46); n('ens',q,p,d,46); lauf('harfe',q+.05,.12,' '.join(c.split()+[x[:-1]+str(int(x[-1])+1) for x in c.split()]),34,1,.4)
q=38.86; line('piano',q,.13,'D5 1,C#5 1,B4 1,A4 2.6',48,1.1); ch('flaeche',q,'G#3 B3 D4',.38,34); ch('flaeche',q+.39,'A3 C#4 E4',.34,34); n('cello',q,'E2',.38,42); n('cello',q+.39,'A2',.34,42)
# --- 10  der Pruefer ---
q=s('10')+.34; treffer(q,'A1','A2 Eb3 C4 F#4',92,.42); n('pauke',q,'A1',1.4,92); n('bass',q,'A1',1.2,84); ch('trem',q+.06,'A3 C4 Eb4 F#4',1.68,42); [ (n('pauke',z_,p,.5,72),n('brass',z_,P(p)+12,.30,66),n('bass',z_,p,.30,72),n('fag',z_,P(p)+12,.28,64)) for z_,p in ((40.42,'A1'),(40.86,'G#1'),(41.28,'G1'))]
def spion(t0,e,k,v=1.,top=1,tr=0):                          # der Pruefer: A-Moll, tief gezupft, mit Halbton-Schritt
    bl='A2 - E3 - D#3 E3 - C3 A2 - F3 - E3 D#3 - E3'.split(); tl='- - - A5 - - G#5 - - - - C6 - B5 - -'.split()
    for i in range(k):
        p=bl[i%16]; x=tl[i%16]
        if p!='-': n('pizz',t0+i*e,P(p)+tr,.14,62*v); n('bass',t0+i*e,P(p)+tr,.16,54*v); n('fag',t0+i*e,P(p)+tr,.12,44*v)
        if x!='-' and top: n('cel',t0+i*e,P(x)+tr,.24,44*v); n('klar',t0+i*e,P(x)+tr-12,.12,36*v)
        dr(t0+i*e,HAT,22*v if i%2 else 30*v)
spion(41.80,.112,13,1.); ch('trem',41.80,'A3 C4',1.42,24)
q=L['11']['words'][9][1]-.06; ch('trem',43.26,'B3 D4 F4',max(.2,q-43.28),36); n('cello',43.26,'G#2',max(.2,q-43.28),48); treffer(q,'E1','E3 G#3 D4 F4',84,.34); n('pauke',q,'E2',1.0,84); ch('trem',q+.05,'G#4 B4 D5 F5',.50,44)
lauf('xyl',s('11c')+.05,.034,'F5 E5 D5 C5 B4 A4 G#4 F4',56,-2); n('pizz',s('11c')+.34,'E2',.2,70)
# --- 12  Mensch, Mensch ... und dann er ---
spion(45.22,.1165,10,1.1); a=L['12']['words'][1][1]; [ch('pizz',q_,c,.16,74) for q_,c in ((a-.02,'A3 C4 E4 A4'),(a+.70,'A3 C4 F4 A4'))]
q=L['12']['words'][5][1]; ost(46.42,48.42,10,'A2 A2 E3 A2 F3 A2 E3 A2 D#3 E3',50,2.4,None,('cello','pizz')); ch('trem',46.42,'A3 C4 E4',1.0,28); ch('trem',47.42,'A3 C4 F4 A4',1.0,40); [n('pauke',46.42+k*.5,'A1',.4,54+6*k) for k in range(4)]
n('pauke',48.46,'A1',1.2,60); n('cello',48.46,'A1',2.1,48); ch('trem',48.52,'E4 A4 B4',2.1,22); [n('cel',48.60+k*.5,p,.4,38) for k,p in enumerate(('E5','F5','E5','D#5'))]
drei((s('12e')+.05,s('12f')+.05,s('12g')+.05),1.,0,('A3 C4 E4','A3 C#4 G4','A3 C#4 E4 A4'),('A2','G2','A2'),0); tada(52.96,0,62,'E5','A5','A3')
# er zittert, alle drei
for i in range(31): q=54.02+i*.098; n('xyl',q,('A4','C5','D#5','C5')[i%4] if i<16 else ('A4','D5','F5','D5')[i%4],.06,34+.9*i); n('pizz',q,('A2','D#3')[i%2],.07,30+.9*i)
ch('trem',54.02,'A3 C4 D#4',1.40,32); ch('trem',55.45,'B3 D4 F4 G#4',1.56,44); n('cello',54.02,'A1',1.40,46); n('cello',55.45,'E2',1.56,54); wirbel(55.9,'E2',13,.085,30,3.2)
# --- 13  da stehe ich auf ---
q=L['13']['words'][2][1]-.10; n('pizz',q,'E3',.1,58); q+=.29; gross(q,.86,'A1','A3 C#4 E4',64); line('brass',q,.108,'E4 1,A4 1,E5 5.8',72,.96); [dr(q+.216+k*.108,SNARE,34+6*k) for k in range(6)]
# --- 14-16b  Ich bin drei Waschbaeren! ---
def heer(t0,e,k,mel,cs,v=1.,st=1):                         # Marsch, der mit jedem Kind waechst
    line('klar',t0,e,mel,66*v,.8); line('ens',t0,e,mel,62*v,.95) if st>0 else None; (line('brass',t0,e,mel,62*v,.9,-12 if st<3 else 0),line('glock',t0,e,mel,44*v,.6,12)) if st>1 else None
    b=0
    for nb,lo,l2,c in cs:
        ch('flaeche',t0+b*e,c,nb*e*.98,(28+7*st)*v)
        if st>1: ch('chor',t0+b*e,c,nb*e*.98,(30+8*st)*v)
        for i in range(nb):
            q=t0+(b+i)*e
            if i%2==0: p=lo if i%4==0 else l2; n('bass',q,p,e*.85,(56+6*st)*v); n('pizz',q,p,.16,58*v); dr(q,KICK,(52+9*st)*v); n('pauke',q,p,.3,(40+8*st)*v)
            else: ch('pizz',q,c,.12,46*v); dr(q,SNARE,(26+9*st)*v)
            if st>1: dr(q,SNARE,(18+6*st)*v); dr(q+.5*e,SNARE,(14+6*st)*v)
        b+=nb
t=s('14'); e=(s('15')-t)/12; heer(t+.02,e,12,'E4 1,A4 1.5,B4 .5,C#5 2,A4 1,E5 1.5,D5 .5,C#5 2,B4 1,A4 1',((4,'A2','E2','A3 C#4 E4'),(4,'F#2','C#3','A3 C#4 F#4'),(4,'E2','B2','G#3 B3 E4')),.92,1)
t=s('15'); e=(s('16')-t)/12; heer(t+.02,e,12,'C#5 1,F#5 1.5,G#5 .5,A5 2,F#5 1,E5 1.5,F#5 .5,E5 2,D5 1,C#5 1',((4,'F#2','C#3','A3 C#4 F#4'),(4,'D3','A2','A3 D4 F#4'),(4,'A2','E2','A3 C#4 E4')),.98,2)
t=s('16'); e=(s('16b')-t)/8; heer(t+.02,e,8,'E5 1,G#5 1.5,A5 .5,B5 2,G#5 1,E5 1.8',((4,'E2','B2','G#3 B3 E4'),(4,'E2','B2','G#3 D4 E4')),1.0,3)
t=s('16b'); q=L['16b']['words'][5][1]-.08; e=(q-.06-t)/6; heer(t+.02,e,6,'E5 1,A5 1.5,B5 .5,C#6 2,B5 .9',((4,'A2','E2','A3 C#4 E4'),(2,'D3','D3','A3 D4 F#4')),1.05,3); tada(q+.62,0,58,'E5','A5','A3'); n('fag',q+.75,'A2',.3,56)
# --- 17  er schaut sehr lange ---
n('cello',65.70,'E2',2.96,42); ch('trem',65.72,'E4 B4',1.2,22); ch('trem',66.96,'F4 B4 D5',1.70,30); [n('cel',65.9+k*.5,p,.3,34) for k,p in enumerate(('E5','F5'))]
# --- 18-19  Good. ... und dann sehe ich ihn ---
n('fag',70.11,'A2',.5,66); n('bass',70.11,'A1',.5,62); ch('pizz',70.11,'A2 E3 A3',.2,56); spion(71.42,.150,8,.85,1); ch('trem',71.42,'A3 C4',1.2,22)
q=L['19']['words'][6][1]+.04; treffer(q,'F1','F3 A3 C#4',84,.24); lauf('harfe',q+.03,.030,'F4 A4 C#5 F5 A5 C#6 F6 A6 C#7',52,1,.4); [(n('mute',q+z_,p,d,66)) for z_,p,d in ((.20,'C#5',.13),(.35,'C5',.13),(.50,'B4',.30))]
ch('trem',s('19c')+.03,'A4 C#5 F5 A5',.80,44); n('cello',s('19c')+.03,'F2',.80,52)
# --- 20  Keep. Him. Safe.: dasselbe Motiv, eine Oktave tiefer ---
ts=(s('20')+.05,s('20b')+.05,s('20c')+.05)
for k,(q,p,c,lo) in enumerate(zip(ts,('A2','C#3','E3'),('F#3 A3 D4','A3 C#4 F#4','A3 C#4 E4'),('D2','F#2','A1'))): d=(.80,.72,1.0)[k]; n('fag',q,p,.4,76); n('brass',q,p,d,64); n('cello',q,p,d,62); n('pizz',q,p,.2,66); n('pauke',q,lo,.7,62); n('bass',q,lo,d*.9,60); ch('flaeche',q,c,d,40); ch('ens',q,c,d,38); n('glock',q,P(p)+36,.5,46); n('cel',q,P(p)+24,.5,44)
q=76.86; line('klar',q,.118,A3,58,.7); line('xyl',q,.118,A3,40,.4); polka(q,.118,(AD,(2,'E2','B2','G#3 D4'),(2,'A2','E2','C#4 E4')),.8,0,0,20)
# --- 21  meine Eltern ---
schleich(77.90,.144,'A2 E3 C4 E3 F3 C4 D#3 E3',56,'A5 C6'); line('fag',77.90,.144,'A2 1,- 1,C3 1,- 1,F3 1,- 1,D#3 1,E3 .8',46,.5)
q=s('21.8'); ch('trem',q+.02,'A3 C4 F4',.80,34); ch('trem',q+.84,'B3 D4 G#4',.70,28); n('cello',q+.02,'F2',.80,46); n('cello',q+.84,'E2',.70,44); [n('cel',q+.06+k*.17,p,.2,40) for k,p in enumerate('A5 C6 F6 C6 A5 G#5 B5 D6 B5'.split())]
# --- 22  Dinner. Is. Ready. ---
drei((s('22')+.05,s('22b')+.05,s('22c')+.05),1.,0,('A3 C#4 E4','A3 C#4 F#4','A3 C#4 E4'),('A2','F#2','A2'),1,1); [ch('flaeche',s(i)+.05,c,.7,34) for i,c in (('22','A3 C#4 E4'),('22b','A3 C#4 F#4'),('22c','A3 C#4 E4'))]
# --- 23  wessen Hand ist das? ---
q=s('22z'); GR=q+1.02; schleich(q+.10,.151,'E2 F2 F#2 G2 G#2 A2',52); n('cello',q+.10,'E2',.9,38); n('pizz',GR,'A#2',.2,72); ch('pizz',GR,'E4 G4 A#4',.16,60); ch('trem',GR+.12,'E4 G4 A#4',.66,30); ch('trem',s('23')+.03,'E4 G#4 B4 D5',1.02,34); n('cello',s('23')+.03,'E2',1.02,46); lauf('pizz',s('23')+.06,.125,'E3 G#3 B3 D4 E4 G#4 B4 D5',38,3,.1)
t=L['23']['t1']+.16; e=.149; m=A1+','+A3; polka(t,e,(AD,FM,AD,(2,'E2','B2','G#3 D4')),1.05,30,0,28); line('fag',t,e,m[:m.rindex(',')],74,.7,-12); line('klar',t,e,m[:m.rindex(',')],66,.62); line('xyl',t,e,m[:m.rindex(',')],48,.4); line('floete',t+8*e,e,A3[:A3.rindex(',')],56,.8,12); line('glock',t+8*e,e,A3[:A3.rindex(',')],44,.6,12); [dr(t+i*e,KICK if i%4==0 else CLAP,52 if i%4==0 else 42) for i in range(0,14,2)]
q=t+14*e; k=(END-.30-q)/3
for j,(p,c,lo) in enumerate((('A4','A3 C#4 E4','A2'),('C#5','A3 C#4 E4','A2'),('E5','G#3 B3 E4','E2'))): z_=q+j*.125; n('klar',z_,p,.1,68); n('xyl',z_,P(p)+12,.08,56); n('glock',z_,P(p)+12,.2,48); ch('pizz',z_,c,.1,62); n('pizz',z_,lo,.1,68); n('fag',z_,P(p)-24,.1,66)
q+=.42; ch('brass',q,'A3 C#4 E4 A4',.24,76); ch('pizz',q,'A2 E3 C#4 A4',.2,86); ch('ens',q,'C#4 E4 A4',.24,70); n('bass',q,'A1',.26,80); n('pauke',q,'A1',.26,82); dr(q,KICK,84); n('glock',q,'A6',.3,58); n('xyl',q,'A5',.1,66); ch('honk',q,'A2 C#4 E4',.20,66); print('Schlusston',round(q,2),'Ende',END)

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
