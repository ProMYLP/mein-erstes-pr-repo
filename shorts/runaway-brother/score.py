# Eigene Musik fuer den Schildkroeten-Short, selbst komponiert.
# Idee: Ein geduldiges Thema in F-Dur, Schritt fuer Schritt wie sie.  Erst komisch (Tuba, Klarinette), dann als Spieluhr beim alten Foto,
# dann mit allen, wenn die ganze Strasse das Licht ausmacht.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(31)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,uku=24,pfeif=78,tuba=58,mute=59,honk=3,kit=0); ST={k:[] for k in PR}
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


W=lambda i,k: L[i]['words'][k][1]; EN=lambda i: L[i]['t1']
def rahm(q,v=60,top='G6'): n('glock',q,top,.8,v-4); n('cel',q,P(top)-12,.8,v-10); n('box',q,P(top)-12,.7,v-14)
W=lambda i,k: L[i]['words'][k][1]; EN=lambda i: L[i]['t1']
E1=lambda a,b,k: (b-a)/k
def rahm(q,v=60,top='G6'): n('glock',q,top,.8,v-4); n('cel',q,P(top)-12,.8,v-10); n('box',q,P(top)-12,.7,v-14)


import numpy as np
# ---------- Eigene Hilfen (Marschtempo e = zwei Schritte im Bild) ----------
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
    polka(a,e,tb([(nb,)+c for nb,c in bars],tr) if tr else [(nb,)+c for nb,c in bars],v,pad,0,tick)
def allein(a,e,mel,v=50,s_='klar',tr=0): line(s_,a,e,mel,v,.98,tr)
def weich(q,d,lo,c,v=30,ens=0): ch('flaeche',q,c,d*1.02,v); n('cello',q,lo,d*.98,v+8); ch('ens',q,c,d*1.02,v+ens) if ens else None
# Zwei Themen in C-Dur.  Der Wegrenn-Marsch bleibt immer auf dem Leitton stehen (er darf nicht ueber die Strasse).  Mamas Thema ("There you are") gehoert erst Mama, dann Milo, am Ende allen dreien.
# Die elf Schritte sind elf Toene nach oben.  Beim ersten Mal hoeren sie offen auf, bei "It took her eleven steps" kommen sie an.
W1='C5 .5,E5 .5,G5 .5,E5 .5,A5 .75,G5 .25,E5 1'; W2='D5 .5,F5 .5,A5 .5,F5 .5,G5 .75,F5 .25,D5 1'; W3='C5 .5,D5 .5,E5 .5,F5 .5,G5 .5,A5 .5,B5 .9'
MA='G4 .5,C5 .5,E5 1.5,D5 .5,C5 1'; MB='A4 .5,C5 .5,F5 1.5,E5 .5,D5 1'; MC='G4 .5,C5 .5,E5 1,G5 1,A5 1'; MD='G5 1,E5 .5,D5 .5,C5 2'
C_,G_,G7,F_,AM,DM,EM=('C3','G2','E3 G3 C4'),('G2','D3','G3 B3 D4'),('G2','D3','F3 B3 D4'),('F2','C3','F3 A3 C4'),('A2','E3','E3 A3 C4'),('D3','A2','F3 A3 D4'),('E2','B2','E3 G3 B3')
TK=np.pi/9*2; gr=lambda q: np.ceil((q-.02)/TK)*TK                                                  # naechster Schlag im Schrittraster
# --- 1  er marschiert los ---
a=W('1b',1)-.03; z=0.03; line('fag',z,TK,W1+',C5 .5,D5 .5,E5 .5,F5 .4',66,.7,-12); line('uku',z,TK,W1+',C5 .5,D5 .5,E5 .5,F5 .4',58,.5); line('xyl',z,TK,W1+',C5 .5,D5 .5,E5 .5,F5 .4',44,.4); polka(z,TK,[(2,)+C_,(2,)+AM,(2,)+F_],1.,0,0,30); [dr(z+TK*i/2,SNARE,(34,22)[i%2]) for i in range(12)]
treffer(a,'G2','F3 B3 D4',62,.16); n('mute',a+.22,'B4',.5,50); schleich(a+.78,.24,'G3 B3 D4 F4 D4 B3',44)
# --- 2  bis zum Briefkasten: elf Toene, Schluss offen ---
q=S['2']; b=W('2',8)+.05; weich(q,b-q,'C3','E3 G3 C4',26); [n('pizz',q+.05+i*.42,('C3','G2','F2','G2','C3')[i],.2,46) for i in range(5)]; ch('pizz',b,'G2 F3 B3 D4',.3,58); line('fag',b+.35,.34,'G3 .5,F3 .5,B2 1.4',50,.8)
# --- 3  der Rucksack ---
q=S['3']; bossa(q+.05,.30,[(4,'C3','G2','E3 G3 C4')],.72,18) if W('3',5)-q>1.3 else None
for i,k in enumerate((5,6,10)): z=W('3',k)-(.11,.07,.15)[i]; n('pizz',z,('C4','D4','G3')[i],.16,64); ch('uku',z,('E4 G4 C5','F4 A4 D5','F4 B4 D5')[i],.3,52); n('fag',z+.24,('G3','A3','B3')[i],.2,48)
q=S['3.11']; line('mute',q+.08,.30,'B4 1,Bb4 1,A4 1,Ab4 1.9',58,.85); [n('tuba',q+.08+.30*i,('G2','F#2','F2','E2')[i],.2,56) for i in range(4)]
# --- 4  Brokkoli ---
q=S['4']; [n('xyl',q+.03+TK/4*i,p,.1,50+2*i) for i,p in enumerate('C5 E5 G5 C6 B5 G5'.split())]; trab(q+.03,TK/2,3,'C3','G2',64,26)
q=S['4.4']; ch('brass',q+.02,'C3 Eb3 G3',.40,74); n('pauke',q+.02,'C2',.4,84); z=W('4',6)-.02; dd=max(.2,S['4.6']-z-.10); ch('brass',z,'Ab2 C3 F#3',dd,86); ch('trem',z,'Ab3 C4 F#4',dd,56); n('pauke',z,'Ab1',.6,92); wirbel(q+.45,'C2',6,.07,38,5)
# der Mond laeuft mit: Celesta-Walzer, der jedes Mal einen Moment spaeter stehen bleibt
q=S['4.6']; line('cel',q+.10,.155,'G5 1,E5 1,B5 1,A5 1,E5 1,C5 .8',50,1.1); [n('pizz',q+.10+.31*i,('C3','G3','E3')[i],.14,48) for i in range(3)]; ch('flaeche',q+.10,'E4 G4 B4',.95,24)
[n('xyl',q+1.36+.115*i,p,.09,48) for i,p in enumerate('E5 G5 A5 B5 A5 G5'.split())]; [n('cel',q+1.64+.115*i,p,.12,46) for i,p in enumerate('E6 G6 A6 B6'.split())]; n('pizz',q+1.36,'A2',.2,54); [n('xyl',q+2.37+.112*i,p,.09,50+2*i) for i,p in enumerate('A5 B5 C6 B5 A5 G5 E5'.split())]; n('pizz',q+2.37,'F2',.2,56); n('pizz',q+2.75,'G2',.2,56)
# --- 4b  vergessen, dass er schon weg ist ---
q=S['4b']; a=W('4b',4)-.20; line('pfeif',q+.08,.27,'G5 1,E5 .5,F5 .5,D5 .9',44,.8); ch('uku',q+.08,'E4 G4 C5',.4,42); treffer(a,'G2','F3 B3 D4',58,.14); q=S['4b.5']; line('fag',q+.02,.24,'G4 .5,E4 .5,C4 .5,A3 .5,G3 .5,E3 .5,C3 .5,B2 .4',60,.7); [n('tuba',q+.02+.24*i,('C2','G2','C2','G2')[i],.14,58) for i in range(4)]
q=S['4bz']+.55; line('fag',q,.24,'C4 .5,E4 .5,G4 .5,B4 .8',62,.7); [n('tuba',q+.24*i,('C2','G2')[i%2],.14,60) for i in range(3)]
# --- 5  Mama kommt ---
q=S['5']+.04; e=(S['5b']-q)/6.; line('floete',q,e,'E5 1,D5 .5,C5 .5,A4 1,C5 1,D5 1.9',48,.96); [weich(q+e*i,e*d_,lo,c,26) for i,d_,lo,c in ((0,2,'C3','E3 G3 C4'),(2,2,'A2','E3 A3 C4'),(4,1.9,'G2','D3 G3 B3'))]; arp('harfe',q,e/2,'C4 E4 G4 C5 A3 C4 E4 A4 G3 B3 D4 G4',38)
q=S['5b']; line('cello',q+.06,.52,'G3 .5,C4 .5,E4 1.4,D4 .5,C4 1.2',52,1.); weich(q+.06,2.2,'C3','E3 G3 C4',24); n('cel',S['5c']+.60,'B5',.9,40); n('cel',S['5c']+.60,'D5',.9,32); q=S['5d']; ch('piano',q+.02,'F3 A3 C4',.8,38); n('cello',q+.02,'F2',.8,38)
q=S['5z']+.22; gl('harfe',q-.24,.03,'G4 A4 B4 C5 D5 E5 G5 A5',44,2,.3); thB(q,.24,'G5 .5,C6 .5,E6 1,D6 .4',[(2.2,'C2','E3 G3 C4')],62,40,34,38)
# --- 6  vom Kuechenfenster aus ---
q=S['6']+.10; e=(S['7']-.15-q)/6; line('piano',q,e,'E5 1,G4 1,D5 1,G4 1,C5 1.8',44,1.05); weich(q,2*e,'C3','E3 G3 C4',22); weich(q+2*e,2*e,'B2','D3 G3 B3',22); weich(q+4*e,1.8*e,'A2','E3 A3 C4',22)
# --- 7  lass ihn doch ---
q=S['7']+.06; e=E1(q,S['7b'],4); bossa(q,e,[(2,'A2','E3','E3 G3 C4'),(2,'D3','A2','F3 A3 C4')],.74,18); line('fag',q,e,'E4 .5,G4 .5,A4 .5,G4 .5,F4 .5,D4 .5,A3 .7',50,.7)
q=S['7b']+.04; e=E1(q,S['7c'],4); bossa(q,e,[(2,'G2','D3','F3 B3 D4'),(2,'C3','G2','E3 G3 C4')],.74,18); line('fag',q,e,'D4 .5,F4 .5,B4 .5,A4 .5,G4 .5,E4 .5,C4 .6',50,.7)
q=S['7c']+.04; line('cello',q,.50,'G3 .5,C4 .5,E4 1.4,D4 .5,C4 1.2',46,1.); weich(q,2.1,'C3','E3 G3 C4',24)
# --- 8  Abo ---
q=S['8']; a=W('8',2)+.07; z=gr(a+.55); [n('pizz',q+.08+.21*i,p,.12,50+3*i) for i,p in enumerate('G3 A3 B3 D4 F4'.split()) if q+.08+.21*i<a-.05]; treffer(a,'C2','E3 G3 C4',72,.2); tada(a+.10,0,56,'E5','G5','C4')
k=(S['8.7']-z)/TK; line('fag',z,TK,'C5 .5,E5 .5,G5 .5,E5 .5,A5 .5',60,.6,-12); line('uku',z,TK,'C5 .5,E5 .5,G5 .5,E5 .5,A5 .5',52,.5); polka(z,TK,[(2,)+C_],.86,0,0,26)
q=S['8.7']; [n('xyl',q+x,p,.1,54) or ch('pizz',q+x,c,.12,52) for x,p,c in ((.04,'E5','C4 E4'),(.18,'G5','E4 G4'),(.32,'C6','G4 C5'))]; line('fag',q+.62,TK,'D4 .5,F4 .5,A4 .5,G4 .5',56,.6); polka(q+.62,TK,[(1,)+DM,(1,)+G7],.8,0,0,24)
# --- 9  Donnerstag ---
q=S['9']+.02; weich(q,S['9.3']-q,'A2','E3 A3 C4',28); line('piano',q,.26,'E5 1,C5 1,A4 1.8',46,1.1); q=S['9.3']; weich(q,.98*(S['9.7']-q),'F2','C3 F3 A3',28); line('piano',q+.04,.38,'A4 1,C5 1,F5 .5,E5 .5,C5 .9',44,1.1)
q=S['9.7']; a=W('9',11)-.07; ch('trem',q,'D4 F4 G#4',a-q-.05,26); n('cel',a,'B5',.5,46); weich(a+.55,S['10']-a-.6,'E2','B2 E3 G#3',28)
# --- 10  im Regen: der Marsch ganz langsam, auf der Spieluhr ---
q=S['10']+.05; e=E1(q,S['10b'],7); line('box',q,e,'A4 .5,C5 .5,E5 .5,C5 .5,F5 .75,E5 .25,C5 1,B4 .5,D5 .5,E5 1.7',44,1.05); [weich(q+e*i,e*d_,lo,c,28) for i,d_,lo,c in ((0,2,'A2','E3 A3 C4'),(2,2,'F2','C3 F3 A3'),(4,2.9,'E2','B2 E3 G#3'))]; [n('pizz',q+e*i,p,.2,40) for i,p in enumerate('A2 E3 F2 C3 E2 B2 E2'.split())]
q=S['10b']; ch('trem',q+.02,'D4 F4 A4',.9,34); n('cello',q+.02,'D3',1.6,46); weich(q+1.0,1.2,'D3','F3 A3 D4',26); q=S['10c']; n('piano',q+1.55,'E5',1.2,40); n('piano',q+1.95,'C5',1.0,36); n('cello',q+1.55,'A2',1.2,38)
# --- 11  Milo versteht ---
q=S['11']; a=W('11',3)-.05; [n('bass',q+.12+.40*i,'A1',.2,34) for i in range(3)]; gl('harfe',a-.02,.05,'C5 E5 G5 B5',44,2,.3); line('piano',a+.04,.30,'G4 1,C5 1,E5 2.2',50,1.05); weich(a+.04,S['11b']-a-.10,'C3','E3 G3 C4',28)
# --- 11b  jemand soll kommen: es wird immer groesser ---
q=S['11b']; [(ch('piano',q+.62*i,c,.55,42+3*i),n('cello',q+.62*i,lo,.58,44+2*i)) for i,(lo,c) in enumerate((('F2','C4 F4 A4'),('G2','B3 D4 G4'),('A2','C4 E4 A4')))]; z=q+1.86; e=E1(z,S['11z'],8); ost(z,S['11z']-.05,16,'C4 G4 E4 G4',40,.8,'C2',('piano','pizz')); weich(z,4*e,'F2','C4 F4 A4',34,6); weich(z+4*e,3.8*e,'G2','B3 D4 G4',36,8); line('floete',z,e,'A4 .5,C5 .5,F5 2.8,G4 .5,B4 .5,D5 2.8',50,.98)
q=S['11z']; [(n('ens',q+.08+.182*i,p,.21,50+2.4*i),n('piano',q+.08+.182*i,p,.3,50+2*i),n('horn' if 0 else 'cello',q+.08+.182*i,P(p)-12,.2,48+2*i)) for i,p in enumerate('C5 D5 E5 F5 G5 A5 B5 C6 D6 E6 G6'.split())]; weich(q,.95,'A2','E3 A3 C4',38,8); weich(q+.95,.95,'F2','C4 F4 A4',40,10); wirbel(q+1.35,'G2',9,.07,28,4)
# --- 12  Da bist du: Mamas Thema gehoert jetzt Milo ---
q=S['12']; line('cello',q+.08,.52,'G3 .5,C4 .5,E4 1.4,D4 .5,C4 1.5',58,1.); weich(q+.08,2.3,'C3','E3 G3 C4',28); n('cel',S['12b']+.62,'B5',.9,42); n('cel',S['12b']+.62,'D5',.9,34); q=S['12c']; ch('piano',q+.02,'F3 A3 C4',.8,42); n('cello',q+.02,'F2',.8,42)
q=S['12z']+.22; gl('harfe',q-.26,.03,'G4 A4 B4 C5 D5 E5 G5 A5 B5',48,2,.3); thB(q,.25,'G5 .5,C6 .5,E6 1,D6 .5,C6 1',[(3.6,'C2','E3 G3 C4')],68,44,42,44)
# --- 13  schwerer als er aussieht ---
q=S['13']; line('tuba',q+.10,.24,'C2 1,D2 1,Eb2 1,E2 1,F2 .9',68,.8); line('fag',q+.10,.24,'C3 1,D3 1,Eb3 1,E3 1,F3 .9',56,.8); a=q+1.58; treffer(a,'C2','E3 G3 C4',58,.14); line('klar',a+.42,.17,'G4 1,A4 1,B4 1,C5 1.6',48,.7); ch('uku',a+.93,'E4 G4 C5',.4,46); n('tuba',a+.93,'C2',.2,54)
# --- 14  Mama rennt nach Hause ---
q=S['14']; [n('pizz',q+.04+.075*i,p,.07,48+i) for i,p in enumerate('E4 F4 G4 A4 G4 F4 E4 D4 E4 F4 G4 A4 B4'.split())]; trab(q+.04,.15,6,'C3','G2',54,20); q=S['14.4']; weich(q+.02,1.15,'A2','E3 A3 C4',26); line('box',q+.12,.30,'E5 1,C5 1,A4 1.4',44,1.05)
q=S['14.8']; weich(q,1.0,'F2','C3 F3 A3',28); weich(q+1.0,.95,'G2','D3 G3 B3',28); line('box',W('14',11)-.02,.26,'C5 1,E5 1,G5 1,E5 .9',46,1.05); q=S['14z']; weich(q,.70,'C3','E3 G3 C4',30); gl('harfe',q+.36,.05,'G4 C5 E5 G5',42,2,.3); q=S['14y']; line('cello',q,.20,'G3 .5,C4 .5,E4 2.6',52,1.); weich(q,.74,'A2','E3 A3 C4',30)
# --- 15  elf Schritte: jetzt kommen sie an ---
q=S['15']; [(n('ens',q+.08+1.48*i/11,p,.17,54+3*i),n('piano',q+.08+1.48*i/11,p,.3,52+2.6*i),n('cello',q+.08+1.48*i/11,P(p)-12,.16,50+2*i),n('brass',q+.08+1.48*i/11,P(p)-12,.12,34+3*i)) for i,p in enumerate('C5 D5 E5 F5 G5 A5 B5 C6 D6 E6 G6'.split())]; weich(q,.74,'F2','C4 F4 A4',38,8); weich(q+.74,.74,'G2','B3 D4 G4',42,10); wirbel(q+.75,'G2',10,.07,30,4)
z=S['15z']-.02; e=E1(z,S['16b']-.05,8); gross(z,2.*e,'C2','E3 G3 C4',60); thB(z,e,MA+','+MD,[(2,'C2','E3 G3 C4'),(2,'A1','E3 A3 C4'),(2,'G1','D3 G3 B3'),(1.9,'C2','E3 G3 C4')],64,42,40,42); line('floete',z,e,MA+','+MD,46,.98,12); [dr(z+e*i,TOM if 0 else KICK,40) for i in (0,2,4,6)]
# --- 16b  Nummer 414 ---
q=S['16b']+.03; a=W('16b',4)-.10; e=.33; k=int((a-q-.1)/e); [n('uku',q+e*i/1.,p,.2,50) for i,p in enumerate('C5 E5 G5 E5'.split()[:max(1,k)])]; [n('pizz',q+e*i,('C3','G2','C3','G2')[i],.14,54) for i in range(min(4,k))]; treffer(a+.06,'C2','E3 G3 C4',62,.14); line('tuba',a+.34,.17,'C2 1,E2 1,G2 1,E2 .8',66,.6)
q=S['16b.5']; z=W('16b',9)-.02; line('fag',q+.05,.24,'A3 1,C4 1,E4 1,D#4 .8',52,.7); line('mute',z+.10,.25,'E4 1,Eb4 1,D4 1,Db4 1.5',62,.85); [n('tuba',z+.10+.25*i,('C2','B1','Bb1')[i],.18,60) for i in range(3)]
z=S['16z']+.10; e=E1(z,END-.62,12); line('fag',z,e,W1+','+W3.replace('B5 .9','B5 .5')+',C6 .4',56,.66,-12); line('uku',z,e,W1+','+W3.replace('B5 .9','B5 .5')+',C6 .4',50,.5); polka(z,e,[(2,)+C_,(2,)+AM,(2,)+F_,(1,)+G7],.84,0,0,24)
z=z+8*e; thB(z,e,'G5 .5,C6 .5,E6 1,D6 .5,C6 1.4',[(1.5,'F2','C3 F3 A3'),(.5,'G2','D3 F3 B3'),(2.,'C2','E3 G3 C4')],58,38,34,36); ch('pizz',END-.55,'C3 G3 C4 E4',.3,60); rahm(END-.55,56,'C6')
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
