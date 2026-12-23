# Eigene Musik fuer das Superkraft-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Ein Heldenthema: am Anfang riesig in Moll, wenn Milo die Erde rueckt in Dur, am Ende als Schlaflied. Nach jedem Zoll ein winziges "Ta-daa" der Spieluhr.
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

HM='Bb3 1,F4 1,Bb4 1.5,C5 .5,Db5 1,Eb5 .5,Db5 .5,C5 1'                     # Heldenthema, 7 Schlaege
HD='Bb3 1,F4 1,Bb4 1.5,C5 .5,D5 1,Eb5 .5,D5 .5,C5 1'
RT='C3 1,C3 .5,C3 .5,Eb3 1,D3 1,Db3 1,C3 1'                                # der Felsen, 6 Schlaege
def lauf(st,t,e,ps,v=56,dv=1.5,d=None): [n(st,t+i*e,p,d or e*.9,v+dv*i) for i,p in enumerate(ps.split())]
def trab(t0,e,k,lo,l2,v=70,hat=26,dv=0):
    for i in range(k): dr(t0+i*e,KICK if i%2==0 else SNARE,(v if i%2==0 else v*.66)+dv*i); dr(t0+(i+.5)*e,HAT,max(8,hat+dv*i*.4)); n('bass',t0+i*e,lo if i%4<2 else l2,e*.8,v-12+dv*i) if i%2==0 else None
def tada(t,tr=0,v=62,a='F5',b='Bb5',c='Bb3'): n('box',t,P(a)+tr,.1,v); n('box',t+.13,P(b)+tr,.42,v+4); n('cel',t,P(a)+tr,.1,v-14); n('cel',t+.13,P(b)+tr,.4,v-12); n('pizz',t+.13,P(c)+tr,.2,v-8)
def schleich(a,e,ps,v=58,top=None):                                        # auf Zehenspitzen
    for i,p in enumerate(ps.split()): n('pizz',a+i*e,p,.14,v+(4 if i%4==0 else 0)); dr(a+i*e,WBL if i%2==0 else WBH,28); (n('cel',a+(i+.5)*e,top.split()[i%len(top.split())],.1,34) if top else None)
# --- A  0-2.76  Die groesste Kraft der Welt ---
e=.25; a=.02; line('brass',a,e,HM+',F5 3.86',94,.96); line('ens',a,e,HM+',F5 3.86',76,.98,12); ost(a,a+2.72,22,'Bb3 F4 Db4 F4 Bb3 F4 Db4 F4 Gb3 Db4 Bb3 Db4 F3 C4 A3 C4 F3 C4 A3 C4 F3 C4',70,1.5,None)
for t,d,lo,c in ((a,.98,'Bb1','Bb3 Db4 F4 Bb4'),(a+1.,.49,'Gb1','Gb3 Bb3 Db4 Gb4'),(a+1.5,1.24,'F1','F3 A3 C4 F4')): ch('chor',t,c,d,84); ch('flaeche',t,c,d,60); n('bass',t,lo,d,84); n('cello',t,P(lo)+12,d,72); n('pauke',t,P(lo)+12,min(.8,d*.9),96)
wirbel(1.76,'F2',13,.076,62,5); [(dr(a+i*.25,KICK if i%2==0 else SNARE,86 if i%2==0 else 64),dr(a+(i+.5)*.25,HAT,30)) for i in range(11)]; dr(0,49,88); gl('harfe',2.3,.028,'F4 A4 C5 F5 A5 C6 F6 A6 C7',48,3,.4)
# --- B  4.86  "Das war's." ---
n('pizz',4.84,'F2',.16,56); n('fag',4.84,'F2',.14,52); n('pizz',5.03,'Bb1',.18,58); n('fag',5.03,'Bb1',.16,54)
# --- C  5.24-8.76  Geburtstag in einer netten Stadt ---
a=5.26; e=.286; polka(a,e,((2,'Bb2','F2','Bb3 D4 F4'),(2,'Eb3','Bb2','Bb3 Eb4 G4'),(2,'F2','C3','A3 Eb4 F4'),(2,'Bb2','F2','Bb3 D4 F4')),1.,28,0,26); m='Bb4 .5,D5 .5,F5 1,G5 .5,F5 .5,Eb5 1,C5 .5,Eb5 .5,A4 1,Bb4 1,D5 .9'; line('klar',a,e,m,62,.75); line('glock',a,e,m,42); line('floete',a,e,m,46,.7)
ch('trem',7.56,'A3 C4 Eb4 F4',.4,42); lauf('pizz',7.58,.062,'F3 G3 A3 Bb3 C4 D4',46,3); t=8.0; gl('harfe',t,.03,'Eb4 G4 Bb4 Eb5 G5 Bb5 Eb6 G6',48,2,.6); line('brass',t+.02,.25,'Bb4 .5,Eb5 .5,G5 1.9',74,.9); ch('ens',t,'Eb4 G4 Bb4',.72,60); ch('chor',t,'Eb4 G4 Bb4',.72,50); n('bass',t,'Eb2',.7,60); n('pauke',t,'Eb2',.6,74); [n('glock',t+.1+i*.09,p,.4,48) for i,p in enumerate('Eb6 G6 Bb6 Eb7'.split())]
# --- D  8.76-10.32  Fliegen ---
a=8.78; e=.31; m='Bb4 .5,Eb5 .5,G5 1.5,F5 .5,Eb5 1,F5 .9'; line('ens',a,e,m,72,1.); line('floete',a,e,m,48,1.); [(ch('flaeche',t,c,d,44),n('cello',t,lo,d,46),n('bass',t,lo,d*.9,40)) for t,d,lo,c in ((a,.765,'Eb2','Eb3 Bb3 G4'),(a+.775,.455,'Ab2','Eb3 Ab3 C4'),(a+1.24,.29,'Bb2','F3 Bb3 D4'))]; lauf('harfe',a,.0775,'Eb4 G4 Bb4 Eb5 G5 Bb5 G5 Eb5 Bb4 G4 Ab4 C5 Eb5 Ab5 Eb5 C5 Bb4 D5 F5 Bb5',40,.2,.3)
# --- E  10.32-11.98  Papa ---
a=10.34; e=.2; m='Bb2 1,Bb2 .5,Bb2 .5,D3 1,F3 1,G3 1,F3 1,D3 1,Bb2 .8'; line('brass',a,e,m,84,.8); line('fag',a,e,m,68,.7); line('cello',a,e,m,56,.8,-12); polka(a,e,((8,'Bb1','F2','F3 Bb3 D4'),),1.1); [n('pauke',a+i*.4,('Bb2','F2')[i%2],.3,72) for i in range(4)]
# --- F  11.98-15.3  Badewanne ---
a=12.0; e=.2; walzer(a,e,[('F2','A3 C4 F4'),('C3','Bb3 E4 G4'),('F2','A3 C4 F4')],.95,26); m='A5 1,C6 1,A5 1,G5 1,Bb5 1,G5 1,F5 1.5,A5 .5,F5 .9'; line('floete',a,e,m,60,.8); line('cel',a,e,m,40); ch('trem',12.69,'G4 Bb4 C5',.48,34)
ch('brass',13.93,'E3 Bb3 Db4',.16,58); lauf('xyl',13.95,.045,'Db6 Bb5 G5 E5 Db5 Bb4',50,-1); n('pizz',13.93,'C3',.2,62); line('fag',14.72,.155,'C3 1,Bb2 1,A2 1.5',56,.8); line('klar',14.72,.155,'E4 1,D4 1,C4 1.5',44,.8)
# --- G  15.35-23.8  Und ich? (nach jedem Zoll das Ta-daa) ---
schleich(15.38,.1925,'G2 D3 Bb2 D3 G2 D3 C3 D3',58,'D5 Eb5 D5 C#5'); line('fag',16.15,.1925,'G2 1,Bb2 1,D3 1,F#2 .8',54,.7); tada(17.2,-3)
schleich(17.95,.152,'G2 D3 Bb2 D3',58,'D5 Eb5'); tada(18.76,-2); schleich(19.05,.146,'Ab2 Eb3 B2 Eb3',60,'Eb5 E5')
schleich(20.22,.147,'A2 E3 C3 E3 A2 C3',64,'E5 F5 E5 D#5'); [n('pauke',20.22+i*.294,'A2',.2,54+6*i) for i in range(3)]; line('brass',20.51,.147,'A2 1,C3 1,E3 1,G#2 .7',60,.7); tada(21.42,-1)
a=21.77; ost(a,a+1.56,12,'Bb2 F3 Db3 F3 Bb2 F3 Db3 F3 Gb2 Db3 Bb2 Db3',50,3.2,'Bb1',('ens','cello')); ch('chor',a+.5,'Bb3 Db4 F4',.52,50); ch('chor',a+1.04,'Bb3 Db4 Gb4',.5,62); ch('brass',a+1.04,'Gb2 Db3 Gb3',.5,70); wirbel(22.55,'Gb2',11,.072,40,5.5); [dr(a+i*.13,SNARE,20+4*i) for i in range(12)]; tada(23.52,0)
# --- H  23.8-26.2  Immer ein Zoll, immer nach links ---
a=23.82; e=.23; polka(a,e,((4,'Bb2','F2','Bb3 D4 F4'),(4,'F2','C3','A3 Eb4 F4'),(2,'Bb2','F2','Bb3 D4 F4')),1.05,30,0,30); m='F4 .5,G4 .5,Bb4 1,D5 1,Bb4 1,C5 .5,D5 .5,Eb5 1,C5 1,A4 1,Bb4 1.6'; line('klar',a,e,m,64,.65); line('xyl',a,e,m,46,.5)
# --- I  26.25-28.05  Alle lachen, Milo nicht ---
line('brass',26.3,.17,'F4 1,E4 1,Eb4 1,D4 2.2',70,.8); line('fag',26.3,.17,'Bb2 1,A2 1,Ab2 1,G2 2.2',64,.7); lauf('xyl',26.32,.085,'F5 D5 F5 D5 E5 C#5 E5 C#5 Eb5 C5',46,0)
ch('piano',27.24,'G2 D3 Bb3',.8,44); line('floete',27.26,.2,'D5 1,C5 1,Bb4 1.9',46,1.); ch('flaeche',27.24,'G3 Bb3 D4',.8,34); n('cello',27.24,'G2',.8,36)
# --- J  28.08-32.7  Omas Melodie ---
a=28.1; e=.43; m='G4 1,Bb4 1,Eb5 1.5,D5 .5,C5 1,Bb4 1.3'; line('piano',a,e,m,64,1.05); line('ens',a,e,m,48,1.); line('box',a,e,m,40); [(ch('flaeche',t,c,d,40),n('cello',t,lo,d*.98,44)) for t,d,lo,c in ((a,3.4*e,'Eb2','Eb3 Bb3 G4'),(a+4*e,.98*e,'Ab2','Eb3 Ab3 C4'),(a+5*e,1.3*e,'Bb2','F3 Ab3 D4'))]; lauf('harfe',a,e/2,'Eb3 Bb3 Eb4 G4 Bb4 G4 Eb4 Bb3 Ab3 C4 F4 Ab4',36,.2,.4)
t=30.86; ch('flaeche',t,'B2 Gb3 B3 Eb4',.72,46); ch('chor',t,'Gb3 B3 Eb4',.72,40); lauf('cel',t,.078,'Eb5 Gb5 B5 Eb6 Gb6 Eb6 B5 Gb5 Eb5',44,.6,.4); n('cello',t,'B2',.72,40); t=31.62; ch('flaeche',t,'Bb2 F3 Bb3 Eb4',.5,38); ch('flaeche',t+.52,'Bb2 F3 Ab3 D4',.55,36); line('box',t+.06,.22,'Eb5 1,D5 1,F5 2.2',52,1.1); n('pizz',t+.5,'Bb2',.2,46)
# --- K  32.76-35.1  Ein Morgen ... rot ---
a=32.78; e=.19; m='Bb5 1,G5 1,Eb5 1,G5 1,F5 1,D5 .9'; line('floete',a,e,m,60,.8); line('glock',a,e,m,34); polka(a,e,((4,'Eb3','Bb2','G3 Bb3 Eb4'),(2,'Bb2','F2','Ab3 Bb3 D4')),.9,26)
t=34.09; ch('trem',33.95,'C4 Eb4 Gb4',1.12,50); n('cello',33.95,'C2',1.14,50); ch('brass',t,'C3 Gb3 C4',.9,70); ch('piano',t,'C1 C2',1.,80); n('pauke',t,'C2',.8,92); ch('chor',t+.1,'C4 Eb4 Gb4',.86,54); n('bass',t,'C2',.9,62)
# --- L  35.13-38.7  Der Felsen ---
def fels(a,e,v=80,hoch=0): line('brass',a,e,RT+',G2 1,C3 .8',v,.85); line('ens',a,e,RT+',G2 1,C3 .8',v-14,.9,12); line('cello',a,e,RT+',G2 1,C3 .8',v-14,.9,-12); [n('pauke',a+i*e,('C2','C2','C2','C2','Db2','C2','G2','C2')[i],.3,v-4) for i in range(8)]; [(ch('chor',a+q*e,c,d*e*.98,v-20),ch('trem',a+q*e,c,d*e*.98,v-34)) for q,d,c in ((0,4,'C4 Eb4 G4'),(4,1,'Db4 F4 Ab4'),(5,1,'C4 Eb4 G4'),(6,1,'B3 D4 G4'),(7,.8,'C4 Eb4 G4'))]
fels(35.14,.236,82)
ch('trem',37.05,'C4 Eb4 Gb4 A4',1.62,44); lauf('pizz',37.1,.1,'A4 Ab4 G4 Gb4 F4 E4 Eb4 D4 Db4 C4 B3 Bb3 A3 Ab3 G3',44,1.2,.1); wirbel(37.86,'C2',11,.076,38,6); n('cello',37.05,'C2',1.62,46)
# --- M  38.74-42.2  Papa gegen den Felsen ---
line('brass',38.76,.07,'G3 1,C4 1,Eb4 1,G4 1,C5 4',80,.9); line('ens',38.76,.07,'G4 1,C5 1,Eb5 1,G5 1,C6 4',62,.9); ch('trem',39.06,'C4 Eb4 G4',.26,56); t=39.35; treffer(t,'C2','C4 E4 G4',98,.42); ch('chor',t,'C4 E4 G4 C5',.42,70); dr(t,49,84); n('glock',t,'C7',.8,50)
[n('xyl',q,'G5',.06,44) for q in (40.0,40.16)]; lauf('cello',40.42,.062,'C3 Db3 D3 Eb3 E3 F3',50,5); t=40.80; treffer(t,'C2','C3 Gb3 C4 Db4',100,.34); dr(t,49,70); lauf('klar',40.9,.045,'C6 B5 Bb5 A5 Ab5 G5 Gb5 F5 E5 Eb5 D5',62,-1); lauf('xyl',40.9,.045,'C6 B5 Bb5 A5 Ab5 G5 Gb5 F5 E5 Eb5 D5',54,-1)
n('pizz',41.61,'C3',.2,68); n('pauke',41.61,'C2',.4,66); n('fag',41.61,'C2',.2,58); lauf('cel',41.76,.092,'G6 Eb6 G6 Eb6 G6',40,-2)
# --- N  42.26-45.4  Die schnellste Frau ---
a=42.28; e=.13; trab(a,e,8,'G2','D2',72,30); line('brass',a,e,'D4 1,G4 1,B4 1,D5 2.5,B4 .5,G5 1.8',78,.85); ch('ens',a,'G3 B3 D4',.98,56); ch('trem',43.3,'G3 Bb3 C#4 E4',.14,50); [dr(43.46+i*.035,SNARE,42+6*i) for i in range(8)]; treffer(43.74,'G2','G3 B3 D4',84,.16)
for st,o,v in (('xyl',0,64),('klar',0,56)): lauf(st,43.8,.075,'G5 B5 D6 B5 G5 B5 D6 B5 A5 C6 D6 C6 G5 B5 D6 B5 G5 B5 D6 B5',v,-2.3)
trab(43.8,.15,10,'G2','D2',74,28,-6)
# --- O  45.95-50.0  Der Unsichtbare ---
a=45.98; e=.205; line('fag',a,e,'E3 .67,G3 .33,Bb3 1,A3 .67,G3 .33,E3 1,D#3 1,E3 .67,G3 .33,E3 1.4',68,.7); line('klar',a,e,'E4 .67,G4 .33,Bb4 1,A4 .67,G4 .33,E4 1,D#4 1,E4 .67,G4 .33,E4 1.4',44,.7); [(n('pizz',a+i*e,('E2','B2')[i%2],.2,60),dr(a+(i+.67)*e,HAT,32),dr(a+i*e,WBL,26)) for i in range(8)]; n('glock',47.62,'E6',.8,44); n('pizz',47.62,'E2',.2,66)
n('pizz',49.0,'E3',.15,46); n('pizz',49.5,'B2',.15,46); n('fag',49.5,'B2',.14,40)
# --- P  50.1-51.5 ---
fels(50.12,.172,86)
# --- Q  51.57-53.3  Milo, tu was! ---
for t,d,c in ((51.6,.55,'C4 Eb4 G4'),(52.15,.5,'Db4 F4 Ab4'),(52.65,.64,'D4 F4 Ab4 B4')): ch('trem',t,c,d,50); ch('flaeche',t,c,d,34)
line('ens',51.6,.275,'G4 1,G4 1,Ab4 1,F4 .9,F4 1,Ab4 1,B4 .3',58,.95); [(n('cello',51.6+i*.183,'C2',.12,52+2*i),n('pizz',51.6+i*.183,'C3',.1,46+2*i)) for i in range(9)]
# --- R  53.35-55.9  Ich kann nur, was ich beruehre ---
a=53.42; e=.31; m='G4 1,F4 1,Eb4 1.5,D4 .5,C4 1,D4 1,B3 1.8'; line('piano',a,e,m,60,1.05); line('ens',a,e,m,40,1.); [(ch('flaeche',a+q*e,c,d*e*.98,36),n('cello',a+q*e,lo,d*e*.96,44)) for q,d,lo,c in ((0,1,'C3','Eb3 G3 C4'),(1,1,'F2','F3 Ab3 C4'),(2,2,'C3','Eb3 G3 C4'),(4,1,'Ab2','Eb3 Ab3 C4'),(5,1,'F2','F3 Ab3 C4'),(6,1.8,'G2','G3 B3 D4'))]
# --- S  55.98-57.8  Er schaut nach unten ---
n('fern',56.1,'G4',.9,46); ch('flaeche',56.0,'C4 G4',1.1,30); n('piano',56.54,'C3',.7,44); n('piano',56.54,'G3',.7,34); t=57.14; ch('flaeche',t,'Ab3 C4 Eb4',.7,40); ch('chor',t,'Ab3 C4 Eb4',.7,30); n('cello',t,'Ab2',.7,40); [n('cel',t+.06+i*.2,p,(.5,.35,.16)[i],46+4*i) for i,p in enumerate('Ab5 C6 Eb6'.split())]
# --- T  57.82-60.25  Von den Schuhen bis ins Weltall ---
a=57.84; e=.1513; line('ens',a,e,'Bb3 1,D4 1,F4 1,Bb4 1,D5 1,F5 1,Bb5 1.9',66,1.); line('brass',a+4*e,e,'Bb3 1,D4 1,F4 1.9',66,.9); ch('chor',a,'Bb3 D4 F4',1.18,58); ch('trem',a,'F3 Bb3 D4 F4',1.18,56); gl('harfe',a+.1,.05,'Bb3 D4 F4 Bb4 D5 F5 Bb5 D6 F6 Bb6 D7 F7',44,3,.5); wirbel(58.2,'F2',11,.076,42,6); n('cello',a,'F2',1.18,52)
t=59.05; voll(t,1.15,'Bb1 F2 D3 Bb3 F4','Bb3 D4 F4 Bb4',90,'D5 F5 Bb5'); n('bass',t,'Bb1',1.15,76); n('pauke',t,'Bb1',1.,92); dr(t,49,80); line('brass',59.08,.15,'F4 1,Bb4 1,D5 1.5,C5 .5,Bb4 1,F5 2.4',84,.95); [n('glock',t+.1+i*.12,p,.8,50) for i,p in enumerate('Bb5 D6 F6 Bb6 F6 D6 F6 Bb6'.split())]
# --- U  60.28-61.85  Die Erde ---
ch('trem',60.3,'F3 A3 C4 Eb4',.7,56); n('bass',60.3,'F1',.7,64); n('cello',60.3,'F2',.7,56); wirbel(60.32,'F2',10,.07,46,6); lauf('brass',60.62,.1,'F4 A4 C5 Eb5',76,5); t=61.03; gross(t,.8,'Bb1','Bb3 D4 F4 Bb4',104); ost(t,t+.8,8,'Bb4 F4 D4 F4 Bb4 F4 D4 F4',86,2,'Bb1'); line('brass',t,.2,'Bb4 1,D5 1,F5 2',98,.95); line('ens',t,.2,'Bb5 1,D6 1,F6 2',74,.95); dr(t,49,96); wirbel(61.3,'Bb1',7,.075,70,6)
tada(62.64,0,58)
# --- W  63.54-66.7  Haeh? ---
line('fag',63.56,.13,'C3 1,C3 .5,C3 .5,Eb3 1,D3 .9',66,.7); line('brass',63.56,.13,'C3 1,C3 .5,C3 .5,Eb3 1,D3 .9',54,.7); n('pizz',64.18,'Gb3',.2,56); n('xyl',64.18,'Gb5',.1,46); n('fag',64.4,'Gb2',.26,48)
lauf('floete',64.92,.1,'C6 B5 Bb5 A5 Ab5 G5 Gb5 F5 E5 Eb5 D5 Db5 C5 B4 Bb4 A4 Ab4',52,-.6,.105); lauf('xyl',64.92,.1,'C6 B5 Bb5 A5 Ab5 G5 Gb5 F5 E5 Eb5 D5 Db5 C5 B4 Bb4 A4 Ab4',34,-.4); n('cello',64.92,'F2',1.7,36)
# --- Y  66.77-68.7  Um einen Zoll - Jubel ---
ch('trem',66.78,'F3 A3 C4 Eb4',1.02,60); n('bass',66.78,'F1',1.02,68); n('cello',66.78,'F2',1.02,58); wirbel(66.8,'F2',14,.074,46,3.6); lauf('ens',67.5,.045,'F4 G4 A4 Bb4 C5 D5 Eb5 E5',60,3)
t=67.88; gross(t,.41,'Bb1','Bb3 D4 F4 Bb4',96); gross(t+.42,.2,'F2','A3 C4 Eb4 F4',84); gross(t+.63,.2,'Bb1','Bb3 D4 F4 Bb4',96); line('brass',t,.105,'Bb4 1,D5 1,F5 2,Eb5 1,C5 1,Bb4 1.8',92,.9); line('ens',t,.105,'Bb5 1,D6 1,F6 2,Eb6 1,C6 1,Bb5 1.8',72,.9); dr(t,49,84); [dr(t+i*.105,(KICK,HAT,SNARE,HAT)[i%4],(80,36,60,36)[i%4]) for i in range(8)]
# --- Z  68.73-71.6  Kaffee ---
for a,e,k,lo,l2,c,m in ((68.99,.1575,4,'Eb3','Bb2','G3 Bb3 Eb4','Eb5 .5,F5 .5,G5 .5,Ab5 .5,Bb5 1,G5 .9'),(69.62,.17,4,'Bb2','F2','Ab3 Bb3 D4','F5 .5,G5 .5,Ab5 .5,Bb5 .5,C6 1,Ab5 .9'),(70.30,.16,3,'Eb3','Bb2','G3 Bb3 Eb4','G5 .5,F5 .5,Eb5 1.8')): polka(a,e,((k,lo,l2,c),),1.1,30,0,30); line('xyl',a,e,m,60,.5); line('klar',a,e,m,60,.6); ch('brass',a,c,.12,66); n('pauke',a,lo,.3,66)
lauf('pizz',68.75,.06,'Bb3 C4 D4 D4',54,3); ch('flaeche',70.84,'Eb4 Bb4 F5',.74,34); ch('chor',70.84,'Eb4 Bb4',.74,28)
# --- AA  71.63-73.3  Nachrichten ---
[n('xyl',71.66+i*.083,'Bb5',.05,46) for i in range(7)]; line('brass',71.66,.166,'Bb3 .5,Eb4 .5,F4 1,Bb4 1',72,.85); n('pauke',71.99,'Bb2',.3,58); n('bass',71.66,'Bb2',.48,54); line('fag',72.24,.17,'F3 1,E3 1,Eb3 1.7',56,.8); n('pizz',72.98,'Bb2',.2,54)
# --- BB  73.32-75.7  Die Statue ---
[dr(73.34+i*.04,SNARE,24+3.4*i) for i in range(13)]; ch('trem',73.34,'F3 A3 C4 Eb4',.5,46); a=73.88; e=.17; m=HD+',F5 2.8'; line('brass',a,e,m,90,.95); line('ens',a,e,m,74,.98,12); [(ch('chor',a+q*e,c,d*e*.98,66),ch('flaeche',a+q*e,c,d*e*.98,54),n('bass',a+q*e,lo,d*e*.95,64),n('cello',a+q*e,P(lo)+12,d*e*.95,56),n('pauke',a+q*e,P(lo) if P(lo)>34 else P(lo)+12,.5,74)) for q,d,lo,c in ((0,2,'Bb1','Bb3 D4 F4'),(2,2,'Eb2','Bb3 Eb4 G4'),(4,2,'Bb1','Bb3 D4 F4'),(6,1,'F2','A3 C4 F4'),(7,2.8,'Bb1','Bb3 D4 F4 Bb4'))]; dr(a,49,84); gl('harfe',a+.04,.032,'Bb3 D4 F4 Bb4 D5 F5 Bb5 D6 F6 Bb6',46,2,.3); [n('glock',a+7*e+i*.085,p,.5,46) for i,p in enumerate('F6 Bb6 D7 Bb6 F6 Bb6'.split())]
# --- CC  75.75-79.65  Etwas zu weit rechts ---
schleich(75.8,.19,'G2 D3 Bb2 D3 G2 D3 C3 D3 G2 D3',58,'D5 Eb5 D5 C#5'); line('fag',76.94,.19,'G2 1,Bb2 1,D3 1,F#2 .8',52,.7); ch('trem',77.9,'F3 A3 C4 Eb4',.56,42); lauf('pizz',77.92,.08,'F3 F3 F3 F3 F3 F3 F3',44,3); tada(78.68,0,66); n('glock',78.81,'Bb6',.8,46)
line('klar',79.0,.13,'F4 .5,G4 .5,A4 .5,C5 .5,Bb4 1.8',58,.75); n('pizz',79.0,'F2',.2,54); n('pizz',79.26,'Bb2',.2,56); ch('pizz',79.26,'D4 F4',.2,42)
# --- EE  79.7-82.7  Zehn Kerzen ---
a=79.72; e=.2; walzer(a,e,[('Bb2','D4 F4'),('F2','A3 Eb4'),('F2','A3 C4')],.8,28); m='D5 1,F5 1,Bb5 1,A5 1,F5 1,G5 1,Eb5 1,C5 1,A4 .9'; line('box',a,e,m,68); line('floete',a,e,m,40,.8)
ch('trem',81.54,'Gb3 Bb3 C4 Eb4',.44,38); t=82.0; ch('chor',t,'Eb3 Gb3 Bb3 Eb4',.7,68); ch('brass',t,'Eb2 Bb2 Eb3',.6,66); n('cello',t,'Eb2',.7,56); n('pauke',t,'Eb2',.8,82); gl('harfe',t+.02,.035,'Eb4 Gb4 A4 C5 Eb5 Gb5 A5 C6',46,2,.5); line('box',82.16,.105,'Bb5 1,A5 1,Gb5 1,Eb5 2',58,.95)
# --- FF  82.74-84.95  Ein Zoll nach rechts ---
schleich(82.78,.16,'Eb3 Bb3 Gb3 Bb3 Eb3 Bb3 F3 Bb3',56,'Gb5 F5 Gb5 A5'); tada(84.24,0,64,'Bb5','Gb5','Eb3'); t=84.51; treffer(t,'Eb2','A3 Eb4 Gb4 C5',86,.2); ch('trem',t+.02,'A4 C5 Eb5 Gb5',.38,50)
# --- GG  84.98-89.17  Links! Rechts! ---
line('brass',84.99,.125,'D4 1,F#4 .9',66,.8); HOCH='G4 .5,A4 .5,Bb4 .5,C5 .5,D5 .5,E5 .5,F#5 .5,G5 .4'; RUNT='G5 .5,F5 .5,Eb5 .5,D5 .5,C5 .5,Bb4 .5,A4 .5,G4 .4'
for a,e,m,st in ((85.25,.2375,RUNT,'klar'),(86.20,.245,HOCH,'floete'),(87.18,.2025,RUNT,'klar'),(87.99,.127,HOCH,'floete')): polka(a,e,((2,'G2','D3','G3 Bb3 D4'),(2,'D3','A2','F#3 A3 C4')),1.12,28,0,32); line(st,a,e,m,70,.65); line('xyl',a,e,m,56,.5); ch('brass',a,'G3 Bb3 D4',.12,68); n('pauke',a,'G2',.3,68); dr(a,SNARE,54)
ost(88.5,89.17,8,'G4 D4 A4 D4 Bb4 D4 C5 D4',78,3.5,'D2'); ch('trem',88.5,'D4 F#4 A4 C5',.66,64); ch('brass',88.84,'D3 F#3 C4',.32,76); wirbel(88.5,'D2',9,.073,52,6); lauf('xyl',88.5,.055,'D6 C#6 D6 C#6 D6 C#6 D6 C#6 D6 C#6 D6 C#6',50,1.5)
# --- HH  89.2-92.8  Sechs Stunden spaeter: das Heldenthema als Schlaflied ---
a=89.25; e=.3; m='Bb4 1,F5 1,Bb5 1.5,A5 .5,G5 1,F5 1,D5 1,C5 .95'; line('box',a,e,m,72,1.1); line('cel',a,e,m,46,1.1); line('ens',a,e,m,34,1.,-12); [(ch('flaeche',a+q*e,c,d*e*.99,40),n('cello',a+q*e,lo,d*e*.97,40),n('pizz',a+q*e,lo,.3,44)) for q,d,lo,c in ((0,2,'Bb2','F3 Bb3 D4'),(2,3,'Eb3','G3 Bb3 Eb4'),(5,2,'Bb2','F3 Bb3 D4'),(7,1,'F2','F3 A3 Eb4'))]; lauf('harfe',a,.15,'Bb3 D4 F4 D4 Eb4 G4 Bb4 G4 Eb4 G4 Bb3 D4 F4 D4 A3 Eb4',34,0,.15)
t=91.65; ch('piano',t,'Bb1 F2 D3 Bb3 F4',1.1,66,.012); ch('flaeche',t,'Bb2 F3 Bb3 D4',1.12,46); ch('ens',t,'D4 F4 Bb4',1.1,44); n('box',t,'Bb4',1.1,70); n('cel',t,'Bb5',1.,50); n('cello',t,'Bb1',1.1,52); n('bass',t,'Bb1',1.,48); gl('harfe',t,.05,'Bb3 D4 F4 Bb4 D5 F5 Bb5 D6',42,1,.8); [n('glock',t+.1+i*.13,p,.9,46) for i,p in enumerate('F6 Bb6 D7'.split())]; n('pauke',t,'Bb1',.8,50)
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
