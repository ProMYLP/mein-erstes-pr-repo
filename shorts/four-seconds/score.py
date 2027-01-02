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
# ---------- Eigene Hilfen ----------
def weich(q,d,lo,c,v=30,ens=0): ch('flaeche',q,c,d*1.02,v); n('cello',q,lo,d*.98,v+8); ch('ens',q,c,d*1.02,v+ens) if ens else None
def dampf(a,b,e,v=22): [dr(a+e/4*i,SNARE,(v+8,v-6,v+2,v-6)[i%4]) for i in range(int((b-a)/(e/4)))]                                       # der Zug auf der kleinen Trommel
def duo(a,e,mel,v=1.,ins=(('klar',56),('xyl',44)),tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
def eins(q,p,v,d=.27,gr=1):                                                                                                                # ein Ton der Vier-Sekunden-Melodie
    n('piano',q,p,d*1.6,v); n('ens',q,p,d,v-8); n('cello',q,P(p)-12,d,v-4); n('cel',q,p,d*1.5,v-14)
    if gr: n('brass',q,P(p)-12,d*.8,v-18); n('pauke',q,'G2',.12,v-14)
# G-Dur.  Die Idee: "One, two, three, four" sind vier Toene (g h d g).  Bei "One, two, three …" fehlt der vierte Ton.
# Er kommt erst, als Mamas roter Schuh auf den Bahnsteig tritt, und noch einmal, als der Stern auf die Karte springt.
G_,C_,D7,D_,EM,AM,H7=('G2','D3','G3 B3 D4'),('C3','G2','E3 G3 C4'),('D3','A2','F#3 C4 D4'),('D3','A2','F#3 A3 D4'),('E2','B2','G3 B3 E4'),('A2','E3','A3 C4 E4'),('B2','F#2','A3 B3 D#4')
Z1='G4 .5,B4 .5,D5 .5,G5 .5,E5 .75,D5 .25'; VIER=('G4','B4','D5','G5')
# --- 1  volle Fahrt, dann ist sie weg ---
e=.345; duo(.03,e,Z1+',B4 .9'); polka(.03,e,[(2,)+G_,(2,)+C_],1.,0,0,28); dampf(.03,1.40,e,26)
q=S['1.7']+.04; weich(q,1.8,'C3','G3 B3 E4',28); line('floete',q+.05,.40,'D5 1,B4 1,A4 1.7',46,.98); [n('cel',W('1',k),p,.6,36) for k,p in ((7,'G5'),(8,'E5'),(9,'D5'),(10,'B4'))]
# --- 2  Mama faehrt ---
q=S['2']+.02; e=E1(q,S['2.5'],6); duo(q,e,'G4 .5,B4 .5,D5 1,E5 .5,D5 .5,B4 1,G4 .5,A4 .5,B4 .8',1.,(('brass',46),('klar',50),('xyl',38))); polka(q,e,[(2,)+G_,(2,)+C_,(2,)+G_],.95,0,0,26); dampf(q,S['2.5']-.05,e,22)
q=S['2.5']+.04; a=W('2',9)-.03; [n('pizz',q+.155*i,p,.12,50) for i,p in enumerate('G3 B3 D4 B3 C4 A3'.split()) if q+.155*i<a-.05]; line('fag',a,.23,'D4 1,C#4 1,C4 1,B3 1.5',58,.85); [n('tuba',a+.46*i,('G2','F#2')[i],.2,56) for i in range(2)]
q=S['2.13']; ch('trem',q+.03,'F#4 A4 C5',.55,40); ch('trem',q+.58,'F#4 A4 C5',.52,48); wirbel(q+.10,'D2',10,.10,28,4); treffer(q+1.15,'G2','G3 B3 D4',50,.12); line('fag',q+1.40,.23,'D4 .5,B3 .5,G3 1',56,.7); ch('uku',q+1.40+.23,'B3 D4 G4',.3,42)
# --- 3  jeden Tag um 5 Uhr 14 ---
q=S['3']+.06; a=W('3',5)-.05; [n('pizz',q+.30*i,('G3','D3')[i%2],.12,46) for i in range(4) if q+.3*i<a-.05]; line('cel',q,.30,'D5 1,B4 1,D5 1,B4 .8',40,.9); ch('uku',a+.02,'B3 D4 G4',.4,54); n('cel',a+.02,'G5',.5,44)
q=S['3.6']+.06; line('cello',q,.47,'G3 .5,B3 .5,D4 2,A3 .5,B3 .45',58,1.); weich(q,1.85,'G2','D3 G3 B3',24); n('harfe',q+.47*1,'G4',1.,32); n('harfe',q+.47*1.5,'B4',1.,32); n('harfe',q+.47*2,'D5',1.,34)
q=S['3.13']+.03; e=E1(q,S['4']-.03,8); bossa(q,e,[(4,)+G_,(4,)+C_],.76,18); line('klar',q,e,'B4 .5,D5 .5,E5 .5,D5 .5,B4 .5,A4 .5,G4 1,E4 .5,G4 .5,A4 .5,G4 .5,C5 1.6',50,.75); n('cel',W('3',15)+.08,'D6',.4,46)
# --- 4  eins, zwei, drei, vier ---
q=S['4']; [eins(W('4',i)-.02,VIER[i],58+7*i,(.27,.27,.38,1.0)[i]) for i in range(4)]; ch('flaeche',q+.02,'G3 B3 D4',2.1,34); dampf(q+.04,W('4',3)+.9,.28,24); a=W('4',3)-.02; ch('ens',a,'B4 D5',.9,48); ch('brass',a,'G3 B3 D4',.6,50); n('bass',a,'G2',.9,52); line('floete',a+.42,.17,'F#5 1,E5 1,D5 1,B4 1,A4 1.5',40,1.)
q=S['4b']; line('mute',q+.92,.27,'B4 1,Bb4 1.4',50,.85); n('tuba',q+.92,'G2',.2,52); n('tuba',q+1.19,'Gb2',.22,50)
# --- 5  Schilder ---
q=S['5']+.02; e=E1(q,S['5.5'],4); bossa(q,e,[(4,)+C_],.8,20); line('klar',q,e,'E5 .5,D5 .5,C5 .5,G4 .5,A4 .5,C5 .5,E5 .8',52,.72)
q=S['5.5']; lauf('xyl',q+.03,.075,'G4 A4 B4 C5 D5 E5 F#5',46,2); [n('pizz',q+.03+.15*i,p,.1,48) for i,p in enumerate('D3 F#3 A3 C4'.split())]; n('mute',q+.77,'C#5',.5,50); line('fag',q+1.08,.20,'D4 .5,C#4 .5,C4 1.2',52,.8)
q=S['5b']+.02; e=E1(q,S['5b.9'],8); duo(q,e,'B4 .5,D5 .5,G5 1,E5 .5,C5 .5,E5 1,D5 .5,C5 .5,A4 1,B4 .5,A4 .5,G4 .8'); polka(q,e,[(2,)+G_,(2,)+C_,(2,)+D7,(2,)+G_],.95,0,0,24)
q=S['5b.9']+.05; line('box',q,.36,'G4 .5,B4 .5,D5 2,C5 .5,B4 .9',46,1.05); weich(q,1.62,'E2','B2 E3 G3',28)
# --- 6  Kekse, eine Karte, eine Lampe ---
q=S['6']+.02; e=E1(q,S['6.8'],7); duo(q,e,Z1+',C5 1,E5 .5,C5 .5,A4 .5,C5 .5,D5 .8'); polka(q,e,[(2,)+G_,(2,)+C_,(2,)+AM,(1,)+D7],.95,0,0,26); dampf(q,S['6.8']-.05,e,22)
q=S['6.8']; lauf('xyl',q+.02,.075,'G5 E5 F#5 D5 E5 C5 D5 B4',52,0); [n('pizz',q+.02+.15*i,p,.1,50) for i,p in enumerate('G3 B3 A3 G3'.split())]
q=S['6.10']; lauf('klar',q+.01,.045,'A4 B4 C5 D5',50,3); treffer(q+.20,'D2','F#3 A3 C4',58,.13); n('mute',q+.40,'A4',.26,46)
q=S['6.12']; a=W('6',14)-.03; k=7; lauf('floete',q+.03,(a-q-.06)/k,'G5 F#5 F5 E5 Eb5 D5 Db5',46,1.5); treffer(a,'G1','G2 D3 G3',64,.16); n('tuba',a,'G1',.3,66); b=a+.75; gl('harfe',b,.035,'G4 B4 E5 G5 B5',40,2,.35); weich(b,S['7']-b,'C3','G3 B3 E4',32); n('cel',b+.02,'D6',.7,42)
# --- 7  die anderen lachen ---
q=S['7']+.04; e=E1(q,S['7z'],6); bossa(q,e,[(4,)+AM,(2,)+D7],.74,18); line('fag',q,e,'E4 .5,A4 .5,C5 .5,A4 .5,E4 .5,C4 .5,A3 1,F#3 .5,A3 .5,D4 .8',50,.7)
q=S['7z']+.02; weich(q,.90,'E2','B2 E3 G3',28); line('box',q+.04,.30,'B4 1,G4 1.6',44,1.05)
# --- 8  vier Sekunden zum Abonnieren ---
q=S['8']; T0=W('8',1)-.05; a=W('8',5)+.05; [(n('xyl',T0+(a-T0)/4*i,'D5',.1,50+4*i),n('pizz',T0+(a-T0)/4*i,('D3','F#3','A3','C4')[i],.12,52+4*i)) for i in range(4)]; ch('trem',T0,'F#4 A4 C5',a-T0-.06,34); treffer(a,'G2','G3 B3 D4',70,.18); tada(a+.10,0,56,'D6','G6','G4')
z=a+.52; e=E1(z,S['9'],4); duo(z,e,Z1+',B4 .8',.95); polka(z,e,[(2,)+G_,(2,)+D7],.9,0,0,24); dampf(z,S['9']-.05,e,20)
# --- 9  bei der Bahn ---
q=S['9']+.02; e=E1(q,S['9b'],6); polka(q,e,[(2,)+EM,(2,)+AM,(2,)+H7],.95,0,0,0); duo(q,e,'E4 .5,E4 .5,G4 .5,F#4 .5,E4 .5,G4 .5,A4 1,F#4 .5,D#4 .5,B3 .8',1.,(('fag',62),('klar',50))); [dr(q+e*i/2,SNARE,(36,22)[i%2]) for i in range(11)]
q=S['9b']+.06; e=E1(q,S['9c'],8); line('tuba',q,e,'G2 1,D2 1,G2 .5,A2 .5,B2 1,A2 1,F#2 1,D2 1,G2 .8',60,.7); [ch('pizz',q+e*i+e/2,c,.12,38) for i,c in enumerate(('B3 D4','C4 D4','B3 D4','B3 D4','C4 D4','C4 D4','C4 D4'))]
q=S['9c']+.02; lauf('pizz',q,.06,'D4 F#4 A4 C5',48,3); a=EN('9c'); n('cel',a+.02,'C5',.2,40); n('cel',a+.24,'D5',.3,42)
for i,k in enumerate((1,3,6)): z=W('9d',k)-.02; n('xyl',z,VIER[i],.12,56); n('piano',z,VIER[i],.5,48); ch('uku',z,('G3 B3 D4','G3 B3 D4','F#3 A3 C4')[i],.35,48); n('pizz',z,('G2','D3','D3')[i],.2,54); n('fag',z+.26,('B3','G3','A3')[i],.16,44)
q=W('9d',6)+.55; ch('trem',q,'F#4 A4 C5',S['10']-q-.05,28); [n('harfe',q+.10+.11*i,p,.5,30+2*i) for i,p in enumerate('D4 F#4 A4 C5 D5 F#5'.split())]
# --- 10  Milo baut ---
q=S['10']+.02; e=E1(q,S['10z'],9); duo(q,e,Z1+',C5 1,E5 .5,C5 .5,A4 .5,C5 .5,D5 .5,E5 .5,F#5 .5,A5 .5,F#5 .8'); polka(q,e,[(2,)+G_,(2,)+C_,(2,)+AM,(3,)+D7],.98,0,0,26); dampf(q,S['10z']-.05,e,24)
q=S['10z']+.04; line('fag',q,.242,'D4 1,E4 1,F#4 1,G4 1,A4 .8',56,.6); [n('tuba',q+.242*i,('D2','A2')[i%2],.12,54) for i in range(5)]; q=S['10b']+.03; weich(q,.72,'C3','G3 B3 E4',26); line('box',q+.03,.34,'E5 1,D5 1',42,1.)
q=S['10b.5']+.04; gl('harfe',q-.24,.03,'D4 E4 F#4 A4 B4 D5 E5 F#5',42,2,.3); e=E1(q,S['11'],6); thB(q,e,'G5 .5,F#5 .5,E5 1,D5 1,B4 1,D5 1.8',[(2,'G2','G3 B3 D4'),(2,'C3','E3 G3 C4'),(1.9,'D3','F#3 A3 D4')],58,38,32,36)
# --- 11  es ist 5 Uhr 14 ---
q=S['11']; weich(q+.02,.60,'E2','B2 E3 G3',26); n('piano',q+.30,'B4',.6,42); q=S['11.4']; n('pizz',q+.08,'G3',.12,44); a=W('11',5)-.06; [ch('trem',a+x,'D4 A4',d,v) for x,d,v in ((0,S['11z']-a-.02,20),(S['11z']-a,.55,26),(S['11z']-a+.56,S['11b']-S['11z']-.58,32))]; [n('pauke',S['11z']+.28*i,'D2',.1,26+3*i) for i in range(4)]
# --- 11b  eins, zwei, drei … und der vierte Ton fehlt ---
[eins(W('11b',i)-.02,VIER[i],58+7*i,.28) for i in range(3)]; ch('flaeche',S['11b']+.02,'G3 B3 D4',.62,32); a=S['12a']+.20; b=W('11b',2)+.28; ch('trem',b,'F#4 A4 C5',a-b-.03,42); wirbel(b,'D2',max(2,int((a-b-.05)/.075)),.075,34,4); dampf(S['11b'],a-.05,.28,24)
q=S['12b']; ch('trem',q+.02,'D4 F#4 C5',.85,46); ch('trem',q+.90,'Eb4 G4 C5',.86,52); n('cello',q+.02,'D2',.85,50); n('cello',q+.90,'Eb2',.86,54); wirbel(q+.05,'D2',16,.108,26,2.6)
# --- 12  Stille; ein Akkord, der wartet ---
q=S['12.3']; n('cello',q+.30,'D3',S['13']+.55-q-.35,34); ch('flaeche',S['12z']+.02,'A3 C4 F#4',S['13']+.55-S['12z']-.06,22)
# --- 13  der rote Schuh ist die Vier ---
z=S['13']+.62; n('cel',z,'G5',.86,56); n('glock',z,'G6',.84,46); n('piano',z,'G5',.86,50); gl('harfe',z,.055,'G3 B3 D4 G4 B4 D5 G5',44,1.5,.5); weich(z,1.40,'G2','D3 G3 B3',32,4); line('floete',z+.02,.46,'G5 2,F#5 .5,E5 .5,D5 1,B4 1.5',48,1.); weich(z+1.40,1.05,'E2','B2 E3 G3',30,4)
q=S['13b']+.04; thB(q,.44,'G4 .5,B4 .5,D5 1.5,C5 .5,B4 .9',[(2,'C3','E3 G3 C4'),(1.95,'D3','F#3 A3 D4')],48,34,0,34); q=S['13b.5']; weich(q,.90,'E2','B2 E3 G3',30); n('cel',q+.10,'B4',.7,40)
q=S['13b.9']; weich(q,.96,'C3','E3 G3 C4',32,4); weich(q+.97,S['14a']-q-1.0,'D3','F#3 A3 C4',32,4); line('floete',q+.03,.46,'E5 1,G5 1,F#5 .5,E5 .5,D5 1',46,1.)
# --- 14  das lange Schild, dann die Umarmung ---
q=S['14a']+.16; m='G4 B4 D5 B4 G4 B4 D5 G5 A4 C5 E5 C5 A4 C5 E5 A5 F#4 A4 D5 A4 F#4 A4 D5 F#5'.split(); k=(1.56)/len(m); [(n('harfe',q+k*i,p,.22,38+.6*i),n('pizz',q+k*i,p,.1,36+.5*i)) for i,p in enumerate(m)]; weich(q,.52,'G2','D3 G3 B3',26); weich(q+.52,.52,'A2','E3 A3 C4',28); weich(q+1.04,.70,'D3','F#3 A3 D4',30)
z=W('14',7)-.02; e=E1(z,S['15']-.06,8); gross(z,2*e,'G2','G3 B3 D4',54); thB(z,e,'G4 .5,B4 .5,D5 1,G5 2,F#5 .5,E5 .5,D5 .5,B4 .5,G4 1.8',[(2,'G2','G3 B3 D4'),(2,'C3','E3 G3 C4'),(2,'D3','F#3 A3 D4'),(1.9,'G2','G3 B3 D4')],62,42,40,42)
# --- 15  der Chef ---
q=S['15']; ch('brass',q+.02,'E3 G3 Bb3',.34,72); ch('trem',q+.02,'E4 G4 Bb4',.5,48); n('pauke',q+.02,'E2',.5,84); line('tuba',q+.45,.24,'E2 1,F#2 1,G2 1,Bb2 1,A2 1,F#2 1,D2 1.4',62,.7); [n('pizz',q+.45+.12+.24*i,p,.1,44) for i,p in enumerate('B3 C4 D4 E4 D4 C4 A3'.split())]
for (i,k,p,(l1,l2)) in (('15b',4,'G4',('D3','F#3')),('15b.5',9,'B4',('E3','G3')),('15b.10',14,'D5',('F#3','A3'))): q=S[i]; n('pizz',q+.03,l1,.12,50); n('pizz',q+.20,l2,.12,52); z=W('15b',k)-.02; n('cel',z,p,.8,50); n('xyl',z,p,.12,50); n('piano',z,p,.6,46); ch('uku',z,('G3 B3 D4' if k<14 else 'F#3 A3 C4'),.4,42)
q=W('15b',14)+.50; ch('trem',q,'F#4 A4 C5',S['15c']+.35-q,26)
# --- 15c  der Stern ist die Vier ---
q=S['15c.1']; z=q+.32; n('cel',z,'G5',1.4,58); n('glock',z,'G6',1.3,48); n('piano',z,'G5',1.2,52); gl('harfe',z+.02,.04,'G4 B4 D5 G5 B5 D6',44,2,.4); treffer(z,'G2','G3 B3 D4',50,.2); weich(z+.05,.90,'G2','D3 G3 B3',30,4); z=q+1.33; line('klar',z,.26,'B4 .5,D5 .5,E5 1,D5 1.7',50,.95); weich(z,1.0,'C3','E3 G3 C4',30)
# --- 16  elf Minuten ---
q=S['16']+.02; e=E1(q,S['16.5'],5); duo(q,e,Z1+',C5 1,D5 .8'); polka(q,e,[(2,)+G_,(2,)+C_,(1,)+D7],.95,0,0,26); dampf(q,S['16.5']-.05,e,20)
q=S['16.5']+.02; e=E1(q,S['16.8'],4); thB(q,e,'G5 2,F#5 .5,E5 .5,D5 .9',[(2,'C3','E3 G3 C4'),(1.95,'D3','F#3 A3 D4')],54,38,30,36)
q=S['16.8']+.02; e=E1(q,S['16b'],9); gross(q,2*e,'G2','G3 B3 D4',56); thB(q,e,'G4 .5,B4 .5,D5 1,G5 2,F#5 .5,E5 .5,D5 .5,B4 .5,C5 1,A4 .5,F#4 .5,G4 .8',[(2,'G2','G3 B3 D4'),(2,'C3','E3 G3 C4'),(2,'A2','A3 C4 E4'),(2,'D3','F#3 A3 D4'),(.9,'G2','G3 B3 D4')],64,42,40,42); dampf(q,S['16b']-.05,e,20)
q=S['16b']+.02; e=np.pi/7; polka(q,e,[(2,)+G_,(2,)+C_,(1,)+D7],.95,0,0,24); duo(q,e,'G4 .5,D4 .5,G4 .5,B4 .5,C5 .5,B4 .5,A4 .5,G4 .5,F#4 .5,A4 .5,G4 .6',1.,(('fag',60),('uku',50),('klar',40)))
# --- 17  die Ente nimmt den Zug ---
q=S['17']; [(n('tuba',q+.15+x,p,.12,58),n('pizz',q+.15+x,P(p)+12,.12,50),dr(q+.15+x,SNARE,34)) for x,p in ((0,'G2'),(.36,'D2'),(.66,'G2'),(.90,'D2'),(1.09,'G2'))]; line('uku',q+.51,.27,'B4 .5,D5 .5,G5 .5,E5 .5',52,.6); line('fag',q+.51,.27,'B4 .5,D5 .5,G5 .5,E5 .5',50,.6,-12)
q=S['17.6']; [(n('xyl',q+o+.08,VIER[i],.12,58),n('cel',q+o+.08,VIER[i],.5,46),ch('uku',q+o+.08,('G3 B3 D4','G3 B3 D4','F#3 A3 C4','G3 B3 D4')[i],.26,50),n('tuba',q+o+.08,('G2','D2','D2','G2')[i],.14,56)) for i,o in enumerate((.05,.32,.60,.88))]
q=S['17z']+.30; e=.44; polka(q,e,[(2,)+G_,(2,)+C_,(2,)+AM,(1,)+D7],.86,0,0,22); line('uku',q,e,Z1+',B4 .5,G4 .5,A4 .5,C5 .5,E5 .5,C5 .5,D5 .8',50,.55); line('fag',q,e,Z1+',B4 .5,G4 .5,A4 .5,C5 .5,E5 .5,C5 .5,D5 .8',54,.66,-12); dampf(q,END-.05,e,18); a=q+7*e; ch('trem',a+.05,'F#4 A4 C5',END-a-.08,38); wirbel(a+.05,'D2',int((END-a-.1)/.07),.07,28,3)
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
