# Eigene Musik fuer den Mal-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Idee: Milos Kreide-Thema ist froehlich, aber der letzte Ton geht daneben. Kevins Motiv (D-F-E-A-G) klingt in Moll boese; am Ende ist es dasselbe Motiv in Dur.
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
        q=t0+k*e; ch('flaeche',q,c,nb*e*1.02,pad); n('cello',q,lo,nb*e*.98,pad+6); [n('harfe',q+i*e*nb/(2*len(c.split())),p,min(e*2.2,nb*e-i*e*nb/(2*len(c.split()))+.02),pad-2+i) for i,p in enumerate((c+' '+' '.join(x[:-1]+str(int(x[-1])+1) for x in c.split())).split())]
        if ens: ch('ens',q,c,nb*e*1.02,pad+4)
        k+=nb


W=lambda i,k: L[i]['words'][k][1]
def rahm(q,v=60,top='A6'): n('glock',q,top,.8,v-4); n('cel',q,P(top)-12,.8,v-10); n('box',q,P(top)-12,.7,v-14)
def warm(t0,e,mel,cs,v=60,pad=40,gr=1,oc=0):                # volles Thema mit Streichern, Harfe, Horn
    line('ens',t0,e,mel,v+4,.99,oc); line('piano',t0,e,mel,v-4,.99,oc); k=0
    if gr: line('brass',t0,e,mel,v-4,.96,oc-12); line('floete',t0,e,mel,v-8,.97,oc+12)
    for nb,lo,c in cs:
        q=t0+k*e; ch('flaeche',q,c,nb*e*1.02,pad); n('cello',q,lo,nb*e*.97,pad+8); n('bass',q,P(lo)-12 if P(lo)>45 else lo,nb*e*.95,pad+10); g=c.split(); [n('harfe',q+i*nb*e/6,p,min(.4,nb*e*(1-i/6)+.02),pad-4+i) for i,p in enumerate(g+[x[:-1]+str(int(x[-1])+1) for x in g])]
        if gr: n('pauke',q,lo,.6,pad+8)
        k+=nb
# Kreide-Thema (Milo) und Drachen-Motiv (Kevin: erst Moll und Blech, am Ende Dur)
K1='D5 .5,F#5 .5,A5 1,B5 .5,A5 .5,F#5 1,G5 .5,F#5 .5,E5 1,A5 .5,B5 .5,C#6 1'; K2='D5 .5,F#5 .5,A5 1,B5 .5,A5 .5,F#5 1,G5 .5,F#5 .5,E5 .5,C#5 .5,D5 2'
D2h,B2h,G2h,A2h,E2h=(2,'D2','A2','A3 D4 F#4'),(2,'B2','F#3','B3 D4 F#4'),(2,'G2','D3','B3 D4 G4'),(2,'A2','E3','C#4 E4 G4'),(2,'E2','B2','G3 B3 E4'); G1h,A1h=(1,'G2','G2','B3 D4 G4'),(1,'A2','A2','C#4 E4 G4')
KM='D5 1,F5 .5,E5 .5,A5 1.5,G5 .5'; KD='D5 1,F#5 .5,E5 .5,A5 1.5,G5 .5'
# --- 1  gemaltes wird lebendig ---
q=W('1',6)-.10; e=(q-.07)/8; polka(.07,e,(D2h,B2h,G2h,A2h),1.,0,0,26); line('klar',.07,e,K1,64,.62); line('xyl',.07,e,K1,48,.4); line('pfeif',.07,e,K1,50,.8)
treffer(q,'D2','A3 D4 F#4',82,.28); n('klar',q,'D6',.28,62); n('pfeif',q,'D6',.30,54); rahm(q,64); gl('harfe',q+.08,.045,'D4 F#4 A4 D5 F#5 A5 D6 F#6',44,2,.8); ch('ens',q+.32,'D4 F#4 A4',.46,46); lauf('cel',q+.12,.08,'D6 A5 F#6 D6 A6 F#6 D6',40,1)
# --- 2  und ich kann nicht malen: eine Treppe nach unten, Platsch ---
q=W('2',3)+.52; e=(q-2.90)/4; line('fag',2.90,e,'D3 1,C#3 1,C3 1,B2 1',60,.7); line('pizz',2.90,e,'D3 1,C#3 1,C3 1,B2 1',58,.5); ch('pizz',q,'A#2 E3',.2,76); n('bass',q,'A#1',.24,66); n('fag',q,'A#2',.24,66)
# das ist eine Katze: das Thema auf der Troete, letzter Ton falsch
q=4.40; e=.196; m='D4 .5,F#4 .5,A4 1,B4 .5,A4 .5,F4 1.6'; line('honk',q,e,m,60,.86); line('mute',q,e,m,50,.86,12); [(n('pizz',q+i*e,('D3','A2','D3','A2','C#3')[i],.16,54)) for i in range(5)]
# --- 3  das Pferd meiner Schwester: edel ---
q=W('3',4)-.06; ch('trem',6.98,'A3 C#4 E4 G4',q-7.02,40); wirbel(q-.42,'A2',7,.058,38,5); lauf('harfe',q-.40,.057,'A3 C#4 E4 G4 A4 C#5 E5',42,2,.3); e=(9.10-q)/12; m='D5 2,D5 1,F#5 2,F#5 1,A5 3,B5 2,A5 1'
gross(q,6*e,'D2','D4 F#4 A4',74); line('brass',q,e,m,78,.94); line('ens',q,e,m,74,.96); line('floete',q,e,m,54,.94,12); ch('flaeche',q+6*e,'D4 G4 B4',3*e,44); ch('flaeche',q+9*e,'C#4 E4 A4',3*e,44); n('cello',q+6*e,'G2',3*e,58); n('cello',q+9*e,'A2',3*e,58); [n('pauke',q+i*e,'D2' if i<6 else 'A1',.2,54+(12 if i%3==0 else 0)) for i in (0,2,3,5,6,8,9,11)]; rahm(q,60)
# --- 4  mein Pferd: dieselbe Melodie, stolpert ueber den fuenften Schlag ---
q=9.22; e=(10.21-q)/8; m='D5 1,D5 .5,D5 .5,F5 1.5,F#5 .5,G#5 1,G5 .5,A#5 .5,B5 1,A5 1'; line('honk',q,e,m,60,.8,-12); line('xyl',q,e,m,52,.4); line('klar',q,e,m,56,.7); line('pizz',q,e,'D3 1,G#2 1,D3 .5,D3 .5,A2 1,C3 1,F2 1,B2 1,E2 1',62,.4); [dr(q+i*e*.8,WBH if i%5 else WBL,36+(10 if i%5==0 else 0)) for i in range(10)]
ch('pizz',10.21,'D2 G#2 C#3',.2,80); n('honk',10.21,'G#2',.3,64); lauf('xyl',10.25,.046,'D6 B5 G#5 F5 D5 B4 G#4 F4',56,-2)
# --- 5  fuenf Beine ---
schleich(10.84,.2,'D3 A2 D3 G#2',54); [(n('pizz',S['5.4']+.03+.15*k,p,.14,62+2*k),n('cel',S['5.4']+.03+.15*k,P(p)+12,.2,48+2*k)) for k,p in enumerate(('D4','E4','F#4','G#4','A#4'))]; ch('trem',S['5.4']+.72,'E4 G#4 A#4',.50,30); n('fag',S['5.4']+1.06,'D2',.22,60); n('pizz',S['5.4']+1.06,'D2',.2,66)
# --- 6  Torte: Spieluhr-Walzer ---
q=13.62; e=.152; m='A5 1,D6 1,F#6 1,E6 2,C#6 1,B5 1,E6 1,G6 1,F#6 3'; line('box',q,e,m,60,.9); line('cel',q,e,m,46,.9); line('floete',q,e,m,46,.9,-12); walzer(q,e,(('D3','F#3 A3 D4'),('A2','G3 C#4 E4'),('G2','G3 B3 E4'),('D3','F#3 A3 D4')),.85)
ch('trem',15.53,'D#4 F#4 A4 C5',.17,60); q=15.72; treffer(q,'D2','D3 G#3 C4 F#4',90,.24); n('xyl',q+.01,'C6',.1,60); q=15.96; e=(16.98-q)/8; m='D5 .5,C#5 .5,C5 .5,B4 .5,C5 .5,C#5 .5,D5 .5,D#5 .5,E5 .5,D#5 .5,D5 .5,C#5 .5,D5 .5,F5 .5,G#5 .5,B5 .5'; line('xyl',q,e,m,56,.4); line('klar',q,e,m,60,.6); line('ens',q,e,m,48,.6); trab(q,e,8,'D2','G#2',70,24,1)
# --- 7  der Buergermeister nimmt mir die Stifte weg: wichtiger Marsch ---
q=17.08; e=(17.63-q)/3; m='D3 .5,D3 .5,D3 1,F3 1'
for j,(z,tr) in enumerate(((q,0),(17.64,2))): ee=e if j==0 else (18.16-17.64)/3; line('fag',z,ee,m,68,.8,tr); line('cello',z,ee,m,60,.8,tr); line('brass',z,ee,m,58,.7,tr); [(dr(z+i*ee,KICK if i%2==0 else SNARE,46),dr(z+(i+.5)*ee,SNARE,26)) for i in range(3)]
treffer(18.17,'D2','D3 F3 A3',92,.32); n('honk',18.17,'D2',.32,64); lauf('xyl',17.66,.045,'D6 E6 F6 G6 A6',46,1); n('fag',18.68,'A2',.15,62); n('fag',18.86,'D2',.26,66); n('pizz',18.68,'A2',.15,56); n('pizz',18.86,'D2',.2,60)
# --- 8  Fahndungsbild: Pfeifen wie im Wilden Westen; dann stolz ---
q=19.73; ch('trem',19.30,'A3 D4 F4',.40,34); treffer(q,'D2','D3 A3 D4 F4',76,.2); lauf('uku',19.92,.0825,'D3 A3 D4 F4 A4 F4 D4 A3 D3 A3',50,0,.3); line('pfeif',19.92,.165,'D5 1,F5 .5,G5 .5,A5 1.5,F5 .5,D5 .9',62,.94)
q=20.80; e=.168; m='A4 .5,A4 .5,D5 1,F#5 1,A5 2.3'; line('mute',q,e,m,62,.8); line('klar',q,e,m,56,.8); ch('ens',q+2*e,'D4 F#4 A4',.80,48); n('bass',q+2*e,'D2',.6,54); ch('pizz',q+2*e,'D3 A3 D4',.2,60); rahm(W('8',8)+.06,52)
# --- 9  Nein, der nicht ---
line('fag',22.28,.2,'F3 1,D3 1.4',62,.8); line('pizz',22.28,.2,'F3 1,D3 1',54,.5); ch('pizz',22.90,'D2 A2',.2,68); n('fag',22.90,'D2',.3,60); lauf('uku',23.80,.105,'A3 C#4 E4 G4',50,3,.3)
# --- 10  Abo-Knopf: froehlich ... und faellt um ---
q=24.29; z=W('10',5)-.06; e=(z-q)/6; m='D5 .5,F#5 .5,A5 1,B5 .5,A5 .5,G5 1,E5 .5,G5 .5,C#6 1'; polka(q,e,(D2h,G2h,A2h),1.05,0,0,26); line('klar',q,e,m,66,.62); line('xyl',q,e,m,50,.4); line('pfeif',q,e,m,54,.8); [dr(q+i*e,CLAP,44) for i in (1,3,5)]
lauf('klar',z+.02,.044,'C#6 B5 A#5 A5 G#5 G5 F#5',58,-2); treffer(z+.34,'D2','D3 G#3 C4',80,.18); line('mute',z+.66,.138,'D5 1,C#5 1,C5 1,B4 2.2',54,.92)
# --- 11  die beste Malerin malt einen Drachen: alles waechst ---
q=26.80; z=S['11.8']; e=(z-.02-q)/8
for i,(lo,c,a) in enumerate((('D3','D4 F#4 A4','D4 F#4 A4 D5 F#5 A5'),('Bb2','D4 F4 Bb4','D4 F4 Bb4 D5 F5 Bb5'),('C3','E4 G4 C5','E4 G4 C5 E5 G5 C6'),('A2','E4 A4 C#5','E4 A4 C#5 E5 A5 C#6'))): qq=q+2*i*e; ch('flaeche',qq,c,2*e,38+4*i); n('cello',qq,lo,2*e,44+5*i); [n('harfe',qq+k_*e/3,p,min(.4,2*e-k_*e/3+.02),40+4*i+k_) for k_,p in enumerate(a.split())]; (ch('trem',qq,c,2*e,34+5*i),ch('chor',qq,c,2*e,34+5*i)) if i>0 else None
line('ens',q,e,'A5 2,Bb5 2,C6 2,C#6 2',56,1.0); line('floete',q,e,'A5 2,Bb5 2,C6 2,C#6 2',50,1.0); wirbel(z-.44,'A1',9,.047,40,5)
gross(z,1.02,'D2','D3 A3 D4 F4',92); dr(z,49,72); e=.212; m='D4 1,F4 .5,E4 .5,A4 2.8'; line('brass',z,e,m,86,.96); line('ens',z,e,m,80,.98,12); line('honk',z,e,m,50,.9,-12)
# --- 12  wunderschoen: dasselbe Motiv in Dur ---
q=29.71; e=.236; warm(q,e,KD+',F#5 2',((2,'D2','D4 F#4 A4'),(2,'G2','D4 G4 A4'),(2,'D2','D4 F#4 A4')),62,46); ch('chor',q,'D4 F#4 A4',2*e,46); ch('chor',q+2*e,'D4 G4 A4',2*e,46); ch('chor',q+4*e,'D4 F#4 A4',2*e,46); lauf('cel',q+.1,.118,'D6 F#6 A6 F#6 D6 A6 G6 D6 A6 F#6 A6',38,0,.3)
# --- 12b  und sehr, sehr wuetend ---
z=S['12b.3']; ch('trem',31.16,'D4 Eb4 A4',z-31.22,52); n('cello',31.16,'D2',z-31.22,66); n('fag',31.16,'D2',z-31.22,60); wirbel(z-.40,'D2',8,.049,46,6)
treffer(z,'D2','D3 F3 A3 D4',96,.3); dr(z,49,74); e=(33.68-z)/8; ost(z,33.66,16,'D3 A3 D4 F4 D3 A3 Eb4 F4',64,1.0,'D2'); line('brass',z,e,'D4 1,F4 .5,E4 .5,A4 1.5,G4 .5,G#4 1,A4 1,A#4 1,B4 .9',86,.92); trab(z,e,8,'D2','Eb2',76,30,1)
# --- 13  Ritter: Fanfare und Marsch ---
q=33.77; e=.30; m='A4 .5,A4 .25,A4 .25,D5 1,D5 .5,E5 .5,F#5 1,A5 .95'; line('brass',q,e,m,66,.8); line('mute',q,e,m,54,.8); k=0
for nb,lo,c in ((1,'A2','A3 C#4 E4'),(2,'D2','A3 D4 F#4'),(2,'A2','A3 D4 F#4')): ch('ens',q+k*e,c,nb*e*.96,48); n('bass',q+k*e,lo,nb*e*.9,54); k+=nb
[(dr(q+i*e,SNARE,40),dr(q+(i+.5)*e,SNARE,24),dr(q+(i+.75)*e,SNARE,24)) for i in range(5)]
for z,lo,c,v in ((35.50,'D2','A3 D4 F#4',84),(35.80,'G2','B3 D4 G4',86)): treffer(z,lo,c,v,.22); dr(z,KICK,80); dr(z+.15,SNARE,34); dr(z+.225,SNARE,34)
gross(36.10,.64,'D2','D4 F#4 A4 D5',84); dr(36.10,49,64); rahm(36.12,62); n('brass',36.10,'D5',.62,80)
# --- 14  wie Kartoffelchips: Fresspolka ---
lauf('xyl',36.87,.044,'D5 E5 F#5 G#5 A#5 C6 D6 E6 F#6',54,1); lauf('klar',36.87,.044,'D5 E5 F#5 G#5 A#5 C6 D6 E6 F#6',50,1); z=37.27
for k,(p,c,m) in enumerate((('D2','A2 D3 F#3','D5 F#5'),('C#2','G2 C#3 E3','E5 G5'),('D2','A2 D3 F#3','D5 F#5'),('A1','E2 A2 C#3','A5'))): t=z+.37*k; n('fag',t,p,.16,72); n('honk',t,p,.14,58); ch('pizz',t,c,.14,74); n('bass',t,p,.18,62); [n('xyl',t+.185+.0925*j,x,.08,52) for j,x in enumerate(m.split())]; [n('klar',t+.185+.0925*j,x,.07,54) for j,x in enumerate(m.split())]
n('pizz',39.44,'A2',.16,58); n('pizz',39.60,'D2',.2,62); n('fag',39.60,'D2',.14,54)
# --- 15  etwas, das er noch nie gesehen hat ---
schleich(39.86,.2,'D3 A3 D3 Bb3 D3 A3 D3',50,'A5 D6'); ch('flaeche',39.80,'D3 F3 A3',1.44,28); n('cello',39.80,'D2',1.44,40)
schleich(41.30,.2,'D3 G#3 D3 A3 D3 Bb3',52,'D6 F6'); ch('flaeche',41.28,'D3 F3 Bb3',1.18,30); n('cello',41.28,'D2',1.18,42); [(n('pizz',z,p,.16,68),n('klar',z,p,.13,60),n('xyl',z,P(p)+12,.09,50)) for z,p in ((42.51,'D4'),(42.65,'F4'),(42.79,'G#4'))]; ch('trem',42.95,'D4 F4 G#4 B4',.55,34); n('cel',43.60,'B5',.3,50); n('cel',43.76,'B5',.3,42); ch('trem',43.58,'D4 F4 G#4 B4',.88,24)
# --- 16  Oh nein ---
line('fag',W('16',1)+.02,.27,'D3 1,C#3 1.5',62,.84); line('pizz',W('16',1)+.02,.27,'D3 1,C#3 1',60,.5); line('honk',W('16',1)+.02,.27,'D2 1,C#2 1.5',46,.84)
# --- 17  der beste Ritter, den ich kann: mit voller Kraft ---
q=46.02; z=S['18']-.09; e=(z-q)/16; polka(q,e,(D2h,B2h,G2h,A2h)+tb((D2h,B2h,G2h,A2h),2),.95,0,0,0) if 0 else None
def umst(bars,k): return tuple((nb,tp(a,k),tp(b,k),tp(c,k)) for nb,a,b,c in bars)
polka(q,e,(D2h,B2h,G2h,A2h)+umst((D2h,B2h,G2h,A2h),2),.95); trab(q,e,16,'D2','A2',58,22,1.6)
for j,tr in enumerate((0,2)): [line(st,q+8*j*e,e,K1,v+6*j,l,tr) for st,v,l in (('klar',60,.62),('xyl',46,.4),('ens',46,.8))]
lauf('trem',z-.40,.05,'E5 F#5 G#5 A5 B5 C#6 D#6 E6',46,2,.06)
# --- 18  Gary ---
q=48.53; e=.104; m='A4 1,A4 .5,A4 .5,D5 3.2'; line('mute',q,e,m,70,.82); line('honk',q,e,m,62,.82); line('klar',q,e,m,56,.82); ch('uku',q+2*e,'D3 A3 D4 F#4',.4,54,.014); n('pizz',q+2*e,'D2',.2,64); lauf('mute',49.13,.055,'C#5 C5 B4 A#4 A4',56,-4,.06); n('fag',49.44,'D2',.16,54); n('pizz',49.44,'D2',.16,56)
# --- 19  Hallo. Ich bin Gary. ---
q=49.78; e=.258; m='F#5 1,E5 .5,F#5 .5,A5 1,D5 2.4'; line('box',q,e,m,56,.96); line('pfeif',q,e,m,46,.92); lauf('uku',q,e/2,'D3 A3 D4 F#4 G3 B3 D3 A3 D4 F#4 A3',46,0,.2); ch('flaeche',q,'A3 D4 F#4',2*e,26); ch('flaeche',q+2*e,'B3 D4 G4',e,26); ch('flaeche',q+3*e,'A3 D4 F#4',2.4*e,26)
# --- 20  der lange Weg ---
q=S['20']+.02; e=.2416
for i,p in enumerate('D4 A3 D4 A3 Eb4 Bb3 Eb4 Bb3 E4 B3 F4'.split()): n('pizz',q+i*e,p,.13,56+1.6*i); n('xyl',q+i*e,P(p)+12,.06,36+1.2*i); (n('cel',q+(i+.5)*e,P(p)+24,.1,30) if i%2 else None)
ch('trem',q,'D3 A3',4*e,30); ch('trem',q+4*e,'Eb3 Bb3',4*e,36); ch('trem',q+8*e,'E3 B3 F4',3*e,42); n('cello',q,'D2',4*e,48); n('cello',q+4*e,'Eb2',4*e,54); n('cello',q+8*e,'E2',3*e,60); [n('pauke',q+2*i*e,('D2','D2','Eb2','Eb2','E2','E2')[i],.3,44+4*i) for i in range(6)]
z=S['21']-.06; ch('trem',q+11*e,'E4 G4 Bb4 C#5',z-(q+11*e),50); n('cello',q+11*e,'E2',z-(q+11*e),58); wirbel(z-.52,'E2',10,.051,36,5)
# --- 21  Boo.  -  Stille.  Dann lacht er: Thema mit ganzem Orchester ---
q=57.05; z=wt_=W('22',9)-.05; e=(z-q)/20; bars=(D2h,B2h,G2h,A2h,D2h,B2h,G1h,A1h,D2h,A2h,A2h); polka(q,e,bars,1.15,30,0,30); up='E5 .5,F#5 .5,G5 .5,G#5 .5,A5 .5,B5 .5,C#6 .5,D6 .4'
[line(st,q,e,K1+','+K2+','+up,v,l,tr) for st,v,l,tr in (('klar',72,.62,0),('pfeif',62,.8,0),('xyl',56,.4,0),('ens',62,.86,0),('brass',58,.7,-12))]; [dr(q+i*e,CLAP,48) for i in range(1,20,2)]; dr(q,49,66)
lauf('mute',z+.03,.062,'A4 G#4 G4 F#4 F4 E4',54,-4,.08); q=z+.80; line('klar',q,.108,'A5 .5,F#5 .5,D5 .5,F#5 .5,A5 1,D6 1.2',58,.6); line('xyl',q,.108,'A5 .5,F#5 .5,D5 .5,F#5 .5,A5 1,D6 1.2',46,.4); [ch('pizz',q+i*.108,c,.12,50) for i,c in ((0,'D3 A3'),(2,'A2 E3'),(3,'D3 A3 D4'))]
# --- 23  das Gesicht bleibt boese: sein Motiv, ganz leise ---
line('fern',62.30,.36,'D5 1,F5 .5,E5 .5,A5 1.9',50,1.0); n('cello',62.30,'D3',1.45,38); ch('flaeche',62.66,'D4 F4',1.05,24)
# --- 24  jetzt versteh ich's ---
q=W('24',4)-.04; ch('flaeche',63.97,'G3 D4 E4',q-63.97,30); gl('harfe',q-.34,.048,'A3 D4 E4 A4 D5 E5 A5',40,2,.6); ch('flaeche',q,'A3 D4 E4 A4',.46,38); ch('flaeche',q+.46,'A3 C#4 E4 A4',.46,36); n('cello',q,'A2',.92,44); rahm(q,58); n('piano',q,'A5',.9,48)
# --- 25  er war nie boese: Klavier, Moll ---
e=.33; thB(65.45,e,KM,((2,'D3','D4 F4 A4'),(2,'Bb2','D4 F4 Bb4')),54,34); thB(65.45+4*e,e,'F5 1,E5 .5,C#5 .5,D5 1',((2,'G2','D4 G4 Bb4'),(1,'A2','C#4 E4 A4')),52,36); q=68.10; ch('flaeche',q,'D4 F4 Bb4',.94,38); ch('trem',q,'D4 F4 Bb4',.94,26); n('cello',q,'Bb2',.94,50); n('piano',q,'D5',.9,50); n('piano',q,'Bb2',.9,46); n('pauke',q,'Bb1',.8,60)
e=.38; thB(69.12,e,KM+',F5 1,E5 2.9',((2,'G2','Bb3 D4 G4'),(2,'F2','A3 C4 F4'),(1,'Bb2','Bb3 D4 F4'),(2.9,'A2','A3 D4 E4')),50,36,1); line('klar',69.12,e,KM+',F5 1,E5 2.9',40,.98)
# --- 26  also mach ich's richtig ---
q=72.31; z=S['27']; e=(z-.03-q)/12; m='D5 .5,F#5 .5,A5 1,B5 .5,A5 .5,F#5 1,G5 .5,F#5 .5,E5 1,A4 .5,B4 .5,C#5 1,E5 .5,F#5 .5,G5 .5,A5 .5,B5 .5,C#6 1.4'; line('floete',q,e,m,54,.96); line('klar',q,e,m,50,.94); line('piano',q,e,m,44,1.); k=0
for nb,lo,c in ((2,'F#2','A3 D4 F#4'),(2,'B2','B3 D4 F#4'),(2,'G2','B3 D4 G4'),(2,'A2','A3 C#4 E4'),(4,'A2','A3 C#4 G4')):
    t=q+k*e; ch('flaeche',t,c,nb*e*1.01,32+k); ch('ens',t,c,nb*e*1.0,26+2*k); n('cello',t,lo,nb*e*.98,40+k); a=(c.split()+c.split()[1:2]); [n('pizz',t+i*e/2,a[i%4],.14,40+1.6*k+i) for i in range(nb*2)]; k+=nb
gl('harfe',z-.42,.05,'A3 C#4 E4 G4 A4 C#5 E5 G5',42,2,.5); wirbel(z-.36,'A1',7,.05,30,4)
# --- 27  Hallo. Ich bin Kevin.: sein Motiv in Dur ---
q=z+.01; e=(77.80-q)/8; warm(q,e,KD+',F#5 1,E5 .5,C#5 .5,D5 1.95',((2,'D2','A3 D4 F#4'),(2,'G2','B3 D4 G4'),(1,'B2','B3 D4 F#4'),(1,'A2','A3 C#4 E4'),(1.95,'D2','A3 D4 F#4')),64,46); rahm(q,62); ch('chor',q,'A3 D4 F#4',2*e,42); ch('chor',q+2*e,'B3 D4 G4',2*e,42); ch('chor',q+6*e,'A3 D4 F#4',1.95*e,42); lauf('cel',q+6*e,.075,'D6 F#6 A6 D6 F#6 A6',42,-1,.3)
# --- 28  jetzt wollen alle ein Bild von mir ---
q=77.88; e=(80.47-q)/12; m=K2+',E5 .5,F#5 .5,G5 .5,G#5 .5,A5 1.8'; polka(q,e,(D2h,B2h,G1h,A1h,D2h,A2h,A2h),1.1,26,0,28); [line(st,q,e,m,v,l,0) for st,v,l in (('klar',66,.62),('pfeif',56,.8),('xyl',50,.4),('ens',46,.86))]; [dr(q+i*e,CLAP,46) for i in range(1,12,2)]
# --- 29  Pferderennen: Galopp, ab dem dritten Schlag mit fuenf Beinen ---
q=80.50; z=S['30']; e=(z-q)/6; m='A4 .25,A4 .25,A4 .5,A4 .25,B4 .25,C#5 .5,D5 .25,D5 .25,D5 .5,D5 .25,E5 .25,F#5 .5,A5 .25,A5 .25,A5 .5,A5 .25,B5 .25,C#6 .46'; line('brass',q,e,m,80,.72); line('ens',q,e,m,72,.76); line('klar',q,e,m,58,.7); k=0
for nb,lo,c in ((2,'A2','A3 C#4 E4'),(2,'D3','A3 D4 F#4'),(1,'G2','B3 D4 G4'),(1,'A2','C#4 E4 G4')):
    for b in range(nb): t=q+(k+b)*e; [(n('bass',t+o*e,lo,.12,62+2*k),ch('pizz',t+o*e,c,.1,46+2*k),dr(t+o*e,SNARE,34+2*k)) for o in (0,.25,.5)]; dr(t,KICK,74); n('pauke',t,lo if P(lo)<46 else P(lo)-12,.3,56+3*k)
    k+=nb
for b,a in enumerate(('A4 D5 F#5 D5 A4','D5 F#5 A5 F#5 D5','G5 B5 D6 B5 G5','A5 C#6 E6 G6 A6')): [n('xyl',q+(2+b+i/5)*e,p,.07,54+2*b) for i,p in enumerate(a.split())]; [n('pfeif',q+(2+b+i/5)*e,p,.07,44+3*b) for i,p in enumerate(a.split())]
wirbel(z-.45,'A1',9,.05,44,5)
# --- 30  Darum also ---
q=z; gross(q,.46,'D2','D4 F#4 A4 D5',92); dr(q,49,76); rahm(q,66); n('brass',q,'D5',.42,84); q=83.78; e=.172; polka(q,e,(D2h,G2h,D2h),.8,20,0,0); line('klar',q,e,'D5 .5,F#5 .5,A5 1,B5 .5,A5 .5,F#5 1,A5 1.4',50,.7); lauf('uku',84.86,.085,'A3 C#4 E4 A4',50,2,.2)
q=S['30e']+.01; e=.167; m='D5 .5,F#5 .5,A5 1,B5 .5,A5 .5,F#5 .5,E5 .5,G5 .5,F#5 .5,E5 .5,C#5 .5'; polka(q,e,(D2h,B2h,A2h),1.1,30,0,28); [line(st,q,e,m,v,l,0) for st,v,l in (('klar',68,.62),('pfeif',58,.8),('xyl',52,.4),('ens',50,.86))]; [dr(q+i*e,CLAP,48) for i in (1,3,5)]
q+=6*e; gross(q,.66,'D2','A3 D4 F#4 A4',74); [n(st,q,p,.68,v) for st,p,v in (('ens','D5',70),('piano','D5',62),('klar','D5',58),('pfeif','D6',52),('brass','D4',66))]; ch('piano',q,'D3 A3 F#4',.7,56); rahm(q,62); dr(q,49,56); gl('harfe',q+.03,.04,'D4 F#4 A4 D5 F#5 A5 D6',42,2,.6)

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
