# Eigene Musik fuer das Zukunfts-Geschenk-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Ein Motiv (E A B C / G C D E): in a-Moll = das Raetsel, in C-Dur = die Loesung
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
mA='E5 .5,A5 .5,B5 1,C6 .5,B5 .5,A5 1,F5 .5,A5 .5,B5 1,G#5 2'; MA='G5 .5,C6 .5,D6 1,E6 .5,D6 .5,C6 1,A5 .5,C6 .5,D6 1,B5 2'; MB='G5 .5,C6 .5,D6 1,E6 .5,F6 .5,G6 1,F6 .5,E6 .5,D6 1,C6 2'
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
# --- A  0-2.95  Jedes Weihnachten ein Geschenk: das Motiv in a-Moll, flott und raetselhaft ---
e=s('2')/8; line('cel',0,e,mA,70,.95); line('xyl',0,e,mA,50,.5); line('pizz',0,e,mA,50,.5,-12); polka(0,e,((4,'A2','E3','A3 C4 E4'),(2,'F2','C3','A3 C4 F4'),(2,'E2','B2','G#3 B3 E4')),1.,34,0,42); n('glock',0,'A6',1.,54); n('pauke',0,'A2',.8,80); ch('chor',0,'A3 E4 A4',.9,44)
# --- B  2.95-4.46  Sie ergeben nie einen Sinn ---
ch('trem',s('2')+.04,'D#4 F#4 A4',1.0,34); [(n('pizz',q,p,.2,64),n('fag',q,P(p)-12,.16,60)) for q,p in ((3.07,'A3'),(3.29,'C4'),(3.51,'D#4'))]; line('fag',3.86,.17,'D3 1,C#3 1,C3 1.4',56,.7); n('pizz',4.2,'C3',.2,50)
# --- C  4.46-6.58  Mit sechs: ein Regenschirm (C-Dur) ---
gag(s('3'),5.73,'G4 .5,C5 .5,D5 .5,E5 .5,F5 .5,F#5 .5','C3','G2','E4 G4','G6','C5 E5 G5 C6 E6 G6 C7 E7')
# --- D  6.58-8.88  Die Suppenfabrik ---
t=s('3b'); ch('trem',t,'B3 D4',.52,38); ch('trem',t+.52,'B3 F4 G#4',.54,52); n('cello',t,'B2',1.0,46); wirbel(t+.2,'B1',10,.083,30,6); [n('ens',t+i*.136,p,.12,44+5*i) for i,p in enumerate('B3 C4 D4 D#4 E4 F4 F#4 G4'.split())]
t=7.7; treffer(t,'C2','C3 G3 C4 Eb4',100,.8); ch('chor',t,'C4 Eb4 G4',.8,72); dr(t,KICK,100); dr(t,49,78); ch('trem',t+.1,'C4 Eb4 G4',.68,48); [n('fag',8.36+i*.12,p,.1,54) for i,p in enumerate('Bb2 A2 Ab2 G2'.split())]; [n('pizz',8.36+i*.12,P(p)+12,.12,48) for i,p in enumerate('Bb2 A2 Ab2 G2'.split())]
# --- E  8.88-11.12  Suppe fuer alle. Ausser mir. ---
a=s('3c'); e=(s('3c.3')-a)/4; line('floete',a,e,'G5 .5,E5 .5,G5 .5,C6 .5,E6 .5,D6 .5,C6 1',66,.7); line('xyl',a,e,'G5 .5,E5 .5,G5 .5,C6 .5,E6 .5,D6 .5,C6 1',58,.5); polka(a,e,((4,'C3','G2','E4 G4 C5'),),1.05,38,0,44)
ch('flaeche',s('3c.3')+.05,'C4 Eb4 G4',1.0,26); line('fag',10.4,.15,'Eb3 1,D3 1,Db3 1,C3 1.4',62,.8); n('pizz',10.86,'C3',.2,54)
# --- F  11.12-13.91  Mit sieben: ein Schuh (D-Dur) ---
gag(s('4'),12.28,'A4 .5,D5 .5,E5 .5,F#5 .5,G5 .5,G#5 .5','D3','A2','F#4 A4','A6','D5 F#5 A5 D6 F#6 A6 D7')
[(n('fag',q,p,.1,58),n('pizz',q,P(p)+12,.12,54)) for q,p in ((13.0,'D3'),(13.14,'D3'),(13.28,'D3'),(13.42,'A2'))]
# --- G  13.91-16.97  Die Gans ---
a=s('4b'); e=(s('4c')-a)/12
for i,p in enumerate('D5 E5 F5 D5 E5 F5 G5 E5 F5 G5 A5 F5'.split()): n('klar',a+i*e,p,e*.6,66); n('xyl',a+i*e,p,e*.5,50); (n('pizz',a+i*e,('D3','A2','D3','C#3','D3','A2')[i//2],.14,70),n('bass',a+i*e,('D3','A2','D3','C#3','D3','A2')[i//2],.14,56),dr(a+i*e,WBL,46)) if i%2==0 else (ch('pizz',a+i*e,'F4 A4' if i//2 not in(3,) else 'E4 A4',.1,48),dr(a+i*e,STICK,40))
t=s('4c'); e=.17; line('brass',t,e,'D4 .5,D4 .5,F#4 1,A4 1,D5 1.6',74,.8); line('brass',t,e,'A3 .5,A3 .5,D4 1,F#4 1,A4 1.6',62,.8); n('pauke',t,'D2',.4,74); n('pauke',t+3*e,'D2',.6,82); n('bass',t,'D2',.4,58); n('bass',t+3*e,'D2',.4,64); dr(t+3*e,CLAP,50)
# --- H  16.97-18.76  Mit acht: eine Trillerpfeife (E-Dur) ---
gag(s('5'),18.04,'B4 .5,E5 .5,F#5 .5,G#5 .5,A5 .5,A#5 .5','E3','B2','G#4 B4','B6','E5 G#5 B5 E6 G#6 B6 E7'); n('pauke',18.62,'E2',.5,70)
# --- I  18.76-22.86  Verlaufen. Papa! ---
t=s('5b'); ch('trem',t,'E4 G4',1.0,34); ch('trem',t+1.0,'D#4 F#4',.82,34); n('cello',t,'E2',1.0,46); n('cello',t+1.0,'B2',.82,44); line('klar',t+.14,.42,'B3 .5,E4 .5,F#4 1,G4 .5,F#4 .5,D#4 1',54,.95)
ch('trem',20.86,'F#4 A4 C5',1.02,44); n('cello',20.86,'D3',1.0,44); [n('pizz',21.28+i*.105,p,.12,50+4*i) for i,p in enumerate('D4 E4 F#4 A4 C5 D5'.split())]
t=21.92; ch('piano',t,'G2 D3 B3 D4',.95,58,.012); ch('flaeche',t,'G3 D4 G4 B4',.95,56); ch('ens',t,'G3 B3 D4',.92,46); line('fern',t,.235,'D5 .5,G5 .5,A5 1,B5 2.2',60,1.05); line('ens',t,.235,'D5 .5,G5 .5,A5 1,B5 2',56,1.0); n('cello',t,'G2',.92,52)
# --- J  22.86-26.36  Zukunfts-Ich hat immer recht: kleiner Marsch ---
a=s('6'); e=(s('7')-a)/8; line('klar',a,e,MA,64,.7,-12); line('floete',a,e,MA,54,.7); line('cel',a,e,MA,40,.9); polka(a,e,((4,'C3','G2','E4 G4'),(2,'F2','C3','F4 A4'),(2,'G2','D3','F4 B4')),1.,34,0,30); [dr(a+(4+i*.25)*e,SNARE,20+3*i) for i in range(4)]; dr(a+5*e,SNARE,48); line('brass',a+6*e,e,'D4 .5,G4 1.3',60,.9); line('brass',a+6*e,e,'B3 .5,D4 1.3',50,.9)
# --- K  26.36-28.38  Deckel auf ... leer ---
gl('harfe',26.5,.04,'E4 G4 A4 B4 D5 E5 G5 A5 B5 D6 E6',42,3,.6); ch('trem',26.42,'E4 G4 B4',1.0,44); ch('flaeche',26.42,'C4 E4 G4 B4',1.0,38); n('bass',26.42,'C3',.9,40); [n('cel',26.98+i*.13,p,.4,48) for i,p in enumerate('B5 E6 F#6'.split())]
t=27.47; ch('piano',t,'A1 A2',1.4,60); n('cello',t,'A2',.85,44); ch('flaeche',t,'A2 E3 C4',.85,30); n('fern',t+.1,'B4',1.6,44)
# --- L  28.38-32.35  Der Zettel ---
for i in range(3): dr(28.42+i*.5,WBH,40); dr(28.67+i*.5,WBL,30)
n('trem',28.4,'E5',1.5,26); n('cello',28.4,'A2',1.45,32)
for t,lo,c,x in ((29.92,'A1','A2 E3 A3 C4','E6'),(30.49,'F1','F2 C3 A3 C4','C6')): ch('piano',t,lo+' '+c.split()[0],.6,72); ch('trem',t,c.split(' ',2)[2],.56,40); n('cel',t,x,.6,46); n('pauke',t,P(lo)+12,.5,62)
t=31.11; treffer(t,'E2','E3 B3 D4 G#4',92,.5); ch('piano',t,'E1 E2',1.0,86); ch('trem',t+.1,'D4 G#4 B4',1.1,46); [(n('ens',31.5+i*.119,'E3',.09,48+5*i),n('cello',31.5+i*.119,'E2',.09,50+5*i),n('pizz',31.5+i*.119,'E3',.1,44+5*i)) for i in range(7)]
# --- M  32.35-35.49  Das leere Bett ---
t=s('9'); ch('trem',t,'A3 C4 E4',1.74,42); n('cello',t,'A2',1.74,46); line('piano',t+.04,.42,'E5 .5,A5 .5,B5 1,C6 1.6',56,1.1)
t=34.15; ch('piano',t,'F1 F2',1.2,78); ch('trem',t,'Ab3 B3 D4',1.28,40); n('cello',t,'F2',1.28,50); n('pauke',t,'F2',.8,70); n('fern',t+.05,'D5',1.4,42); wirbel(34.98,'E2',7,.07,30,6)
# --- N  35.49-38.92  Regenschirm, Schuh, Pfeife. Lauf! ---
ost(35.49,36.22,6,'A3 E4 A3 C5 A3 E4',60,2,'A1'); ost(36.22,36.92,6,'C4 G4 C4 E5 C4 G4',66,2,'C2'); ost(36.92,37.72,7,'D4 A4 D4 F#5 D4 A4 D4',72,2,'D2')
for t,lo,c in ((36.22,'C2','C4 E4 G4'),(36.92,'D2','D4 F#4 A4'),(37.16,'D2','D4 F#4 A4')): treffer(t,lo,c,76,.18)
a=s('10.9'); ost(a,s('11'),16,'A3 E4 A4 E4 C5 E4 A4 E4 F3 C4 F4 C4 G3 D4 G4 D4',66,1); line('brass',a,.15,'E4 1,A4 1,B4 2,C5 1,B4 1,D5 1.8',82,.92); line('ens',a,.15,'E5 1,A5 1,B5 2,C6 1,B5 1,D6 1.8',78,.95); [(n('bass',a+i*.15,('A1','A1','A1','A1','F1','F1','G1','G1')[i],.12,74),dr(a+i*.15,KICK if i%2==0 else SNARE,(86 if i%2==0 else 60) if i>4 or i==0 else (58 if i%2==0 else 30)),dr(a+i*.15+.075,HAT,36 if i>4 else 22)) for i in range(8)]; n('pauke',a,'A1',.5,88); n('pauke',a+.6,'F1',.4,84); n('pauke',a+.9,'G1',.3,84)
# --- O  38.92-45.83  Der See: weit und still. Lily und die Gans. ---
t=s('11'); ch('flaeche',t,'F3 C4 E4 A4',2.0,44); ch('chor',t,'A3 E4 A4',1.95,36); n('cello',t,'F2',1.95,44); n('bass',t,'F1',1.9,38); arp('harfe',t+.06,.17,'F3 C4 E4 A4 B4 E5 B4 A4 E4 C4',38,3.); line('cel',t+.1,.42,'E6 .5,A6 .5,B6 1,E6 1.6',48,1.1)
a=s('11b'); e=(42.31-a)/4; line('box',a,e,'C5 .5,F5 .5,G5 1,A5 .5,G5 .5,F5 1',76,1.); polka(a,e,((4,'F2','C3','A3 C4 F4'),),.8,28); xs='F6 D6 C6 A5 F5 D5 C5'.split(); [n('xyl',42.32+i*.05,p,.08,62-3*i) for i,p in enumerate(xs)]; n('pizz',42.32,'C3',.2,64); n('fag',42.78,'F2',.14,54); n('fag',42.96,'C2',.2,56)
t=s('12'); n('cello',t,'E2',2.5,30); n('trem',t+.1,'B4',2.4,26); line('box',t+.12,.46,'E5 .5,A5 .5,B5 1.6',50,1.2); n('trem',44.32,'A#4',1.3,28); n('bass',44.32,'E1',1.4,34)
# --- P  45.83-48.43  Es bricht ---
t=45.83; ch('piano',t,'E1 E2',1.0,78); ch('trem',t,'E4 A#4',1.06,44); n('pauke',t,'E2',.7,72); n('cello',t,'E2',1.0,54); t=46.92; treffer(t,'E1','E3 A#3 C#4 G4',90,.45); ch('piano',t,'E1 E2',1.2,88); ch('trem',t+.1,'G4 A#4 C#5',.66,52); ch('trem',t+.78,'G#4 B4 D5',.68,62); [(n('ens',47.18+i*.1175,p,.1,52+4*i),n('cello',47.18+i*.1175,P(p)-12,.1,54+4*i)) for i,p in enumerate('E3 F3 E3 F3 F#3 G3 F#3 G3 G#3 G#3'.split())]; wirbel(47.6,'E2',9,.085,40,6)
# --- Q  48.43-50.64  Der Schuh hatte Spikes ---
[n('ens',48.47+i*.13,p,.12,66+6*i) for i,p in enumerate('G4 A4 B4'.split())]; [n('brass',48.47+i*.13,P(p)-12,.12,60+6*i) for i,p in enumerate('G4 A4 B4'.split())]; treffer(48.86,'C2','C4 E4 G4',92,.26); ost(49.13,50.64,12,'C4 G4 C5 G4 E5 G4 C5 G4 D4 G4 B4 G4',62,1.6,'C2'); line('brass',49.13,.252,'G4 .5,C5 .5,D5 1,E5 1,D5 1,G5 1.9',80,.95); [dr(49.13+i*.252,KICK if i%2==0 else SNARE,84 if i%2==0 else 58) for i in range(6)]; n('pauke',49.13,'C2',.4,78)
# --- R  50.64-53.19  Der Schirm hatte einen Haken ---
[n('ens',50.68+i*.14,p,.13,68+5*i) for i,p in enumerate('A4 B4 C#5 D5'.split())]; [n('brass',50.68+i*.14,P(p)-12,.13,62+5*i) for i,p in enumerate('A4 B4 C#5 D5'.split())]; treffer(51.24,'D2','D4 F#4 A4',94,.3); [n('glock',51.24+i*.07,p,.5,56) for i,p in enumerate('D6 F#6 A6'.split())]; ch('trem',51.4,'D4 F#4 A4',.36,50)
ost(51.8,52.84,8,'D4 A4 D5 A4 F#5 A4 D5 A4',68,2,'D2'); line('brass',51.8,.26,'A4 .5,D5 .5,E5 1,F#5 2',84,.95); [dr(51.8+i*.26,KICK if i%2==0 else SNARE,86 if i%2==0 else 60) for i in range(4)]; gl('harfe',52.44,.045,'A4 B4 C#5 D5 E5 F#5 G5 A5',48,3,.4); t=52.84; treffer(t,'E2','E4 G#4 B4',90,.3)
# --- S  53.19-57.88  Es bricht wirklich. Die Pfeife. ---
ch('trem',53.2,'D4 G#4',.38,50); t=53.6; treffer(t,'E1','E3 A#3 C#4 G4',100,.4); ch('piano',t,'E1 E2',1.4,96); dr(t,KICK,100); dr(t,49,70); n('trem',t+.3,'E5',.9,34); n('cello',t+.3,'E2',.85,42); [n('pizz',54.3+i*.118,'E3',.1,44+4*i) for i in range(4)]
ost(54.77,55.57,8,'E3 B3 E4 B3 G4 B3 E4 B3',58,3,'E2'); treffer(54.99,'E2','E4 G4 B4',78,.16)
for i,(q0,q1,o,lo,c) in enumerate(((55.57,56.17,'A3 E4 A4 E4 C5 E4','A1','A3 C4 E4'),(56.17,56.77,'F3 C4 F4 C4 A4 C4','F1','A3 C4 F4'),(56.77,57.36,'G3 D4 G4 D4 B4 F4','G1','B3 D4 F4 G4'))): ost(q0,q1,6,o,64+6*i,2,lo); ch('trem',q0,c,q1-q0,50+7*i); ch('brass',q0,c,.5,56+8*i); n('pauke',q0,P(lo)+12,.4,76+5*i); [dr(q0+j*.2,KICK if j==0 else SNARE,80 if j==0 else 44+4*j) for j in range(3)]
wirbel(56.82,'G1',7,.078,50,6); gl('harfe',57.4,.042,'G4 A4 B4 D5 F5 G5 A5 B5 D6 F6 G6',46,3,.5); n('trem',57.38,'G5',.48,44)
# --- T  57.88-60.29  Ich hab euch: das Motiv in C-Dur, ganz gross ---
a=57.88; e=(s('16')-a)/8; line('ens',a,e,MB,88,1.0); line('trem',a,e,MB,50,1.0); line('glock',a,e,MB,50); line('brass',a,e,MB,70,.95,-12); gross(a,4*e,'C2','E4 G4 C5',86); gross(a+4*e,2*e,'G1','D4 F4 B4',82); gross(a+6*e,2*e,'C2','E4 G4 C5',84); [dr(a+i*e/2,JING,50 if i%2==0 else 34) for i in range(13)]
# --- U  60.29-65.42  Es ging immer um heute Nacht ---
a=s('16'); e=(s('16b')-a)/8; line('piano',a,e,MA,58,1.05); line('fern',a,e,MA,44,1.05,-12); [arp('harfe',a+i*e,e/2,x,38,q) for i,x,q in ((0,'C3 G3 C4 E4 G4 E4 C4 G3',2.4),(4,'F2 C3 F3 A3',1.6),(6,'G2 D3 G3 B3',1.1))]; ch('flaeche',a,'G3 C4 E4',4*e*.99,38); ch('flaeche',a+4*e,'A3 C4 F4',2*e*.98,40); ch('flaeche',a+6*e,'G3 B3 D4',2*e*.98,42); n('cello',a,'C3',4*e*.98,42); n('cello',a+4*e,'F2',2*e*.96,42); n('cello',a+6*e,'G2',2*e*.96,44)
t=s('16b'); voll(t,.75,'F2 C3 A3','A3 C4 F4',62,'C5'); n('cello',t,'F2',.74,54); line('ens',t,.375,'A5 1,C6 1',66,1.0); t=64.22; voll(t,1.16,'C2 G2 E3 C4','G3 C4 E4',72,'C5'); n('cello',t,'C3',1.15,58); n('bass',t,'C2',1.1,52); n('ens',t,'G5',1.16,72); n('glock',t+.02,'E6',1.0,46); arp('harfe',t,.13,'C3 G3 C4 E4 G4 C5 E5 G5',44,3.)
# --- V  65.42-68.56  Aber woher wusste er das? ---
a=s('17'); e=(67.06-a)/4; line('cel',a,e,'E5 .5,A5 .5,B5 1,C6 .5,D6 .5,E6 1',52,1.); ch('flaeche',a,'A2 E3 C4',4*e*.99,34); n('cello',a,'A2',4*e*.97,38); [n('pizz',a+i*e,('A2','E3')[i%2],.2,44) for i in range(4)]; t=67.08; ch('flaeche',t,'F#3 C4 D4 A4',.8,40); ch('harfe',t,'F#3 C4 D4 A4 D5 F#5',.8,44,.04); n('cello',t,'F#2',.78,40); ch('trem',67.9,'F3 B3 D4',.62,32); n('cello',67.9,'E2',.62,38)
# --- W  68.56-73.32  Beim ersten Mal hatte er nichts ---
a=68.72; e=.58; line('piano',a,e,'E5 .5,A5 .5,B5 1,C6 .5,B5 .5,A5 1',50,1.15); ch('flaeche',68.6,'A2 E3 C4',2.4,26); n('cello',68.6,'A2',2.4,34); n('piano',68.72,'A2',2.2,40)
a=71.12; line('piano',a,.52,'F5 .5,A5 .5,G#5 2.6',48,1.15); ch('flaeche',71.06,'D3 F3 A3',.6,28); ch('flaeche',71.68,'E3 G#3 B3',1.25,28); n('cello',71.06,'D3',.6,38); n('cello',71.68,'E2',1.25,38); n('piano',71.12,'D3',.7,38); n('piano',71.68,'E2',1.6,40)
# --- X  73.32-78.26  Dreissig Jahre fuer drei Geschenke ---
a=s('19'); e=(75.03-a)/12
for i,p in enumerate('A3 E4 A4 B4 F3 C4 F4 A4 G3 D4 G4 B4'.split()):
    n('pizz',a+i*e,p,.13,56+2*i); n('harfe',a+i*e,P(p)+12,.3,40+2*i); dr(a+i*e,WBH if i%2 else WBL,34+i)
    if i>=4: n('ens',a+i*e,p,.12,50+3*i); (n('cello',a+i*e,'F2' if i<8 else 'G2',.24,56+2*i) if i%2==0 else None)
    if i>=8: n('brass',a+i*e,p,.12,46+3*i); n('klar',a+i*e,P(p)+12,.12,50+3*i)
wirbel(74.5,'G1',7,.074,44,7); t=75.03; ch('chor',t,'C4 E4 G4 D5',.98,72); ch('flaeche',t,'C3 G3 E4 G4 D5',.98,62); ch('ens',t,'E4 G4 C5',.95,60); n('bass',t,'C2',.95,70); n('pauke',t,'C2',1.0,90); gl('harfe',t+.02,.045,'C4 E4 G4 C5 D5 E5 G5 C6 D6 E6 G6 C7',46,2,.9); line('glock',t+.06,.225,'G5 .5,C6 .5,D6 1,E6 1.8',60,1.); line('ens',t+.06,.225,'G5 .5,C6 .5,D6 1,E6 1.8',74,1.)
t=s('19.9'); ch('flaeche',t,'F3 A3 C4 E4',1.1,38); ch('flaeche',t+1.1,'G3 C4 E4',1.1,36); n('cello',t,'F2',1.08,42); n('cello',t+1.1,'C3',1.1,40); line('piano',t+.02,.366,'A5 1,G5 1,E5 1,D5 1,C5 2',50,1.1); arp('harfe',t,.183,'F3 C4 E4 A4 E4 C4 C3 G3 C4 E4 C4 G3',34,2.4)
# --- Y  78.26-83.32  Jetzt schicke ich sie: beide Haelften, froehlich ---
a=s('20'); e=(s('21')-a)/16; [(line('ens',a+o,e,m,74,.98),line('floete',a+o,e,m,60,.9),line('glock',a+o,e,m,48),line('klar',a+o,e,m,52,.8,-12)) for o,m in ((0,MA),(8*e,MB))]
polka(a,e,((4,'C3','G2','E4 G4 C5'),(2,'F2','C3','F4 A4 C5'),(2,'G2','D3','F4 G4 B4'),(4,'C3','G2','E4 G4 C5'),(2,'G2','D3','F4 G4 B4'),(2,'C3','G2','E4 G4 C5')),1.1,42,46,0); [dr(a+i*e,CLAP,40) for i in range(1,16,2)]; line('brass',a+8*e,e,'E4 2,G4 2,F4 1,D4 1,E4 1.8',52,.9); [n('pauke',a+k*e,p,.4,64) for k,p in ((0,'C2'),(4,'F2'),(6,'G1'),(8,'C2'),(12,'G1'),(14,'C2'))]
# --- Z  83.32-88.23  Nicht mehr allein. Die Schleife. ---
a=s('21'); e=(s('22')-a)/8; m='A5 .5,C6 .5,D6 1,E6 .5,D6 .5,C6 1,D6 .5,E6 .5,F6 1,D6 1.8'; line('floete',a,e,m,60,.95); line('box',a,e,m,54); line('ens',a,e,m,48,1.0,-12); polka(a,e,((2,'A2','E3','A3 C4 E4'),(2,'F2','C3','A3 C4 F4'),(2,'D3','A2','A3 D4 F4'),(2,'G2','D3','B3 D4 F4')),.95,38,30)
a=s('22'); e=(s('23')-a)/8; n('pizz',a+.02,'C3',.2,54); n('pizz',a+e,'G3',.2,44); n('pizz',a+2*e,'E3',.2,46); [n('xyl',86.69+i*.055,p,.1,60) for i,p in enumerate('G5 C6 E6 G6'.split())]; n('glock',86.86,'C7',.8,52); t=87.02; line('klar',t,.15,'E5 1,C5 1,E5 1,G5 1,F5 1,D5 1,B4 1.4',56,.55); line('fag',t,.15,'C3 2,C3 2,G2 2,G2 1',54,.5); ch('pizz',t+.15,'E4 G4',.12,42); ch('pizz',t+.45,'E4 G4',.12,42); ch('pizz',t+.75,'F4 B4',.12,42)
# --- ZZ  88.23-92.27  Was wuerdest du schicken? ---
a=s('23'); e=(90.38-a)/8; line('ens',a,e,MB,66,1.0); line('box',a,e,MB,60); line('piano',a,e,MB,48,1.0,-12); ch('flaeche',a,'E3 G3 C4 E4',4*e*.99,44); ch('flaeche',a+4*e,'D3 G3 B3 F4',2*e*.98,46); ch('flaeche',a+6*e,'E3 G3 C4 E4',2*e*.98,46); n('cello',a,'C3',4*e,46); n('cello',a+4*e,'G2',2*e*.96,46); n('cello',a+6*e,'C3',2*e*.96,46); [n('pizz',a+i*e,('C3','G3','E3','G3','G2','D3','C3','G2')[i],.2,50) for i in range(8)]
gl('harfe',90.4,.042,'G4 A4 B4 D5 F5 G5 A5 B5 D6 F6 G6',46,3,.5); ch('trem',90.4,'F4 G4 B4 D5',.48,50); wirbel(90.5,'G1',5,.076,50,8)
t=90.9; voll(t,1.36,'C2 G2 E3 C4 G4','C4 E4 G4 C5',84,'E5 G5 C6'); n('bass',t,'C2',1.3,72); n('pauke',t,'C2',1.2,92); ch('brass',t,'E4 G4 C5',.9,66); n('cello',t,'C3',1.3,56); [n('glock',t+.02+i*.13,p,1.2,58) for i,p in enumerate('C6 E6 G6 C7'.split())]; dr(t,JING,54); dr(t,49,46)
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
