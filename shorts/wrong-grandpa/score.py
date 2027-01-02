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
def duo(a,e,mel,v=1.,ins=(('klar',56),('xyl',44)),tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
FAN=((0,.30,'C5'),(.36,.18,'F5'),(.58,.18,'F5'),(.80,.42,'A5'))                                                                             # die Trompeten-Melodie: lang, kurz, kurz, lang
def fanfare(q,k=1.,v=60,voll=1,tr=0,bass=1):
    for o,d,p in FAN:
        m=P(p)+tr; n('mute',q+o*k,m,d*k,v); n('brass',q+o*k,m-12,d*k,v-6*voll)
        if voll: n('ens',q+o*k,m,d*k,v-14); n('cel',q+o*k,m,d*k*1.5,v-18)
    if bass: [n('tuba',q+o*k,P(p)+tr,.16,v-4) for o,p in ((0,'F2'),(.36,'C2'),(.80,'F2'))]
# F-Dur.  "Kevin" ist eine fallende Terz (a-f).  Als er "Milo" liest, faellt sie nicht mehr: sie steigt (f-a).
# Die Trompete, mit der er schnarcht, ist die Melodie des ganzen Shorts; jeder Buchstabe von MILO bekommt einen Ton davon.
F_,BB,C7,DM,GM,A7=('F2','C3','A3 C4 F4'),('Bb2','F2','Bb3 D4 F4'),('C3','G2','Bb3 C4 E4'),('D3','A2','A3 D4 F4'),('G2','D3','Bb3 D4 G4'),('A2','E3','G3 C#4 E4')
T1='C5 1,F5 .5,F5 .5,A5 1,C6 .5,A5 .5,G5 1,A5 .5,G5 .5,F5 1.4'; T2='C5 1,F5 .5,F5 .5,A5 1,D6 .5,C6 .5,Bb5 .5,A5 .5,G5 .5,E5 .5,F5 1.4'
# --- 1  Opa kommt mit der Post ---
q=.03; e=E1(q,S['1b']-.02,8); duo(q,e,T1,1.,(('brass',50),('klar',54),('xyl',42))); polka(q,e,[(2,)+F_,(2,)+DM,(2,)+C7,(2,)+F_],1.,0,0,28)
q=S['1b']; a=W('1b',1)+.05; line('fag',q+.02,.10,'C4 1,Bb3 1',56,.6); treffer(a,'C2','E3 G3 Bb3',58,.14); b=a+.30; e=E1(b,S['1c']-.02,3); bossa(b,e,[(2,)+C7,(1,)+F_],.8,20); line('klar',b,e,'E5 .5,G5 .5,Bb5 .5,G5 .5,A5 .8',52,.7)
q=S['1c']; ch('trem',q+.02,'B3 D4 F4 Ab4',S['1c.4']-q,42); wirbel(q+.05,'G2',10,.06,30,3)
q=S['1c.4']; [n('pizz',q+.10+.10*i,p,.1,50+2*i) for i,p in enumerate('F3 Ab3 B3 D4 F4'.split())]; line('fag',q+.10,.10,'F3 1,G3 1,Ab3 1,Bb3 1,B3 1',52,.7); [n('xyl',q+.72+.052*i,p,.08,48+2*i) for i,p in enumerate('C5 D5 E5 F5 G5'.split())]; fanfare(q+1.02,.42,64); ch('brass',q+1.02+.80*.42,'A3 C4 F4',.34,54)
# --- 2  Das ist nicht Opa ---
q=S['2']; line('fag',EN('2')+.06,.16,'F3 1,E3 1.2',56,.7); n('tuba',q+.05,'F2',.2,46)
q=S['2b']+.04; [n('pizz',q+.186*i,p,.1,46) for i,p in enumerate('D3 A3 F3 A3 C#3 A3 E3 A3'.split()) if q+.186*i<S['2c']-.05]; line('klar',EN('2b')+.04,.17,'Bb4 1,A4 1.5',46,.8)
q=S['2c']
for i,(o,c,lo) in enumerate(((.28,'F3 A3 C4','F2'),(.66,'Ab3 C4 Eb4','Ab2'),(1.02,'B3 D4 F4 Ab4','B2'))): ch('brass',q+o,c,.24,48+5*i); n('tuba',q+o,lo,.2,54+3*i); n('pauke',q+o,lo,.2,40+6*i); [n('klar',q+o-.12+.04*j,P(('F5','Ab5','B5')[i])-3+j,.05,48) for j in range(3)]
line('tuba',q+1.44,.13,'G2 1,F2 1,E2 1,Eb2 1',56,.8); line('fag',q+1.44,.13,'G3 1,F3 1,E3 1,Eb3 1',52,.8)
# --- 3  die Post hat zu ---
q=S['3']+.02; a=W('3',4)-.02; e=.29; bossa(q,e,[(3,)+DM],.8,18); line('klar',q,e,'A4 .5,D5 .5,F5 .5,E5 .5,D5 .8',50,.72); treffer(a,'A1','C#3 G3 A3',54,.14); b=W('3',5); [n('pizz',b+.155*i,p,.1,46) for i,p in enumerate('A3 C#4 E4 C#4 G3 E3 C#3 A2'.split())]
q=S['3.7']+.02; e=E1(q,S['4']-.02,5); bossa(q,e,[(2,)+BB,(2,)+C7,(1,)+F_],.86,20); line('klar',q,e,'D5 .5,F5 .5,Bb5 .5,A5 .5,G5 .5,E5 .5,C5 .5,E5 .5,F5 .8',54,.72); line('fag',q,e,'D5 .5,F5 .5,Bb5 .5,A5 .5,G5 .5,E5 .5,C5 .5,E5 .5,F5 .8',46,.6,-24)
# --- 4  Ketchup, Trompete ---
q=S['4']+.02; e=E1(q,S['4b']-.03,6); polka(q,e,[(2,)+F_,(2,)+C7,(2,)+F_],.96,0,0,26); duo(q,e,'C5 1,F5 .5,F5 .5,G5 .5,E5 .5,C5 .5,E5 .5,F5 .5,A5 .5,F5 .8',1.,(('uku',50),('klar',52)))
q=S['4b']+.02; line('box',q,.29,'A5 1,F5 1,C5 1,F5 .9',44,1.1); weich(q,1.15,'F2','C3 F3 A3',26)
q=EN('4b')
for o,d,p in FAN: n('mute',q+o,p,d,72); n('brass',q+o,P(p)-12,d,66); n('tuba',q+o,('F2','C2','C2','F2')[[0,.36,.58,.80].index(o)],.15,56)
q=S['4c']+.05; gl('harfe',q,.030,'C4 F4 A4 C5 F5 A5 C6',44,2,.5); weich(q+.18,1.35,'F2','F3 A3 C4 F4',30); line('floete',q+.20,.22,'C5 1,F5 1,G5 1',44,.9); a=EN('4c')+.02; [(n('cel',a+.17*i,p,.5,56),n('brass',a+.17*i,P(p)-12,.16,48),n('klar',a+.17*i,p,.16,50)) for i,p in enumerate(('A5','F5'))]
a=EN('4d')+.10; [n('mute',a+.26*i,p,.22,50) for i,p in enumerate(('A4','Ab4'))]; n('tuba',a+.52,'Db2',.12,46)
q=S['4e']+.02; e=E1(q,S['4e.6']-.02,5); polka(q,e,[(2,)+F_,(1,)+BB,(2,)+C7],.98,0,0,28); duo(q,e,'A5 .5,F5 .5,A5 .5,F5 .5,D5 .5,F5 .5,G5 .5,A5 .5,Bb5 .5,G5 .4',1.,(('klar',54),('xyl',46),('uku',44))); a=S['4e.4']+.50; ch('brass',a,'F4 A4 C5',.3,54); n('pauke',a,'F2',.2,50)
q=S['4e.6']+.03; weich(q,1.3,'Bb2','D3 F3 A3',30); line('klar',q,.33,'D5 1,C5 1,A4 1,F4 .9',44,.95); q=S['4e.9']+.60; a=W('4e',12)+.10; weich(q,a+.38-q,'C3','G3 C4',28); [(n('cel',a+.24*i,p,.6,46),n('harfe',a+.24*i,P(p)-12,.8,40)) for i,p in enumerate(('A5','F5'))]; weich(a+.40,.62,'F2','A3 C4 F4',30); line('klar',a+.50,.12,'C5 1,F5 1,A5 1.4',44,.9)
# --- 5  er repariert alles ---
q=S['5']+.02; a=S['5.12']+.05; e=E1(q,a,8); polka(q,e,[(2,)+F_,(2,)+BB,(2,)+GM,(2,)+C7],1.,0,0,30); duo(q,e,'C5 1,F5 .5,F5 .5,D5 .5,F5 .5,Bb5 1,G5 .5,Bb5 .5,D6 .5,Bb5 .5,A5 .5,G5 .5,E5 .5,C5 .3',1.,(('klar',56),('xyl',48),('uku',44)))
[dr(S['5.4']+.2417*i,SNARE,30) for i in range(4)]; treffer(a,'F1','B2 F3 Ab3',66,.16); fanfare(a+.52,.62,60); q=a+.52+.80; e=.30; polka(q,e,[(1,)+F_],1.,0,0,26)
q=S['5b']+.03; e=E1(q,S['5b.8'],6); walzer(q,e,[('F2','A3 C4'),('Bb2','D4 F4')],.72,0,0,0); line('box',q,e,'A5 1,C6 .5,A5 .5,F5 1,D5 1,F5 .5,D5 .5,Bb4 .9',46,1.05)
q=S['5b.8']; ch('trem',q+.02,'B4 D5 F5',.36,46); line('klar',q+.42,.09,'A5 1,Ab5 1,G5 1,F5 1',52,.7); n('tuba',q+.82,'F1',.36,60); n('fag',q+.82,'F2',.36,56)
q=S['5b.13']; ch('trem',q+.03,'F3 Ab3 B3',EN('5b')-q-.05,30); b=EN('5b')+.72; n('pizz',b,'F3',.1,52); n('pizz',b+.13,'C3',.1,48)
# --- 6  Abonnieren ---
q=S['6']+.03; a=S['6']+.42; lauf('xyl',q,.06,'C5 D5 E5 G5 A5 C6',50,2); treffer(a,'F2','F3 A3 C4 F4',62,.14); e=.30; b=a+.13; fanfare(b,.66,62); polka(b,e,[(2,)+F_,(2,)+C7],1.,0,0,28); line('xyl',b+.86,e,'C6 .5,A5 .5,F5 .4',50,.5)
q=S['6.7']; z1=q+W('6',8)-W('6',7)+.10; z2=q+W('6',10)-W('6',7)+.08; [n('pizz',x,p,.1,48) for x,p in ((q+.02,'C4'),(z1-.10,'E4'))]; treffer(z1,'C2','E3 G3 Bb3',54,.10); treffer(z2,'C2','E3 G3 Db4',56,.10); ch('trem',z2+.10,'E4 G4 Bb4',.24,34); n('xyl',z2+.36,'C6',.1,58); n('cel',z2+.36,'C6',.5,48); [n('pizz',z2+.95+.13*i,p,.1,50) for i,p in enumerate(('G4','C4'))]; n('tuba',z2+1.32,'F2',.14,50); ch('uku',z2+1.32,'A3 C4 F4',.2,48)
# --- 7  zurueck zur Post ---
q=S['7']+.05; e=E1(q,S['7b']+.05,6); weich(q,2.05*e,'D2','A2 D3 F3',34,-4); weich(q+2*e,2.05*e,'Bb1','F2 Bb2 D3',34,-4); weich(q+4*e,2.*e,'C2','G2 C3 E3',32,-6); line('klar',q,e,'A4 1,D5 .5,D5 .5,F5 1.5,E5 .5,D5 1,C5 .9',52,1.); [n('piano',q+e*i,p,.9*e,34) for i,p in enumerate('D3 A3 Bb2 F3 C3 G3'.split())]
q=S['7b']; [n('pizz',q+.10+.15*i,p,.1,42+i) for i,p in enumerate('A2 C#3 E3 G3 A3 C#4'.split())]; a=EN('7b')+.08; [n('fag',a+.20*i,p,.18,44) for i,p in enumerate(('E3','A2'))]
# --- 8  kein Name ---
q=S['8']+.03; weich(q,1.45,'D3','F3 A3 D4',26); [n('harfe',q+.24*i,p,1.2,34) for i,p in enumerate('D4 F4 A4 D5 F5 A5'.split())]; q=S['8.6']; weich(q,.86,'A2','F3 A3 D4',24); a=W('8',9)-.03; n('bass',a,'D2',1.3,46); n('piano',a,'D2',1.6,36); ch('flaeche',a,'F3 A3',1.4,24); n('piano',EN('8')+.05,'A4',1.2,34)
a=W('8b',4)-.02; [(n('piano',x,p,1.4,v),n('cel',x,p,1.2,v-10)) for x,p,v in ((S['8b']+.08,'A4',36),(a,'D5',42),(a+.52,'D5',36),(a+.98,'F5',42))]; ch('flaeche',a,'Bb3 D4',S['9']-a+.1,26); n('cello',a,'Bb2',S['9']-a,38)
# --- 9  ich bin die Kiste gewohnt ---
q=S['9']+.04; weich(q,1.05,'G2','D3 G3 Bb3',32); line('cello',q,.34,'D4 1,Bb3 1,G3 1',52,1.); q=S['9.3']; [(n('pizz',q+o,p,.12,54),n('xyl',q+o,p2,.1,44)) for o,p,p2 in ((.50,'C4','C5'),(1.0,'E4','E5'))]; line('fag',q+1.42,.085,'C4 1,Bb3 1,A3 1,G3 1',48,.9); ch('flaeche',q+.05,'Bb3 C4 E4',1.4,22); a=q+1.80; n('cello',a,'C3',.45,42); n('flaeche',a,'G3',.45,28)
a=EN('9b')+.04; ch('trem',S['9b']+.02,'C4 F4',a-S['9b'],22); [(n('cel',a+.27*i,p,.9,46),n('piano',a+.27*i,p,.9,34)) for i,p in enumerate(('A5','F5'))]
q=S['9c']+.05; weich(q,1.10,'D3','A3 D4 F4',30); weich(q+1.08,1.06,'Bb2','F3 D4',30); a=W('9c',1); line('cello',a,.36,'A3 1,F3 1,D4 1,C4 .5,A3 .9',54,1.); [n('piano',a+.36*i,p,.8,34) for i,p in enumerate('A4 F4 D5 F4'.split())]
q=S['9c.6']; weich(q,1.0,'G2','D3 G3 Bb3',28); weich(q+.98,1.0,'C3','G3 C4 F4',30); [n('box',q+.38+.10*i,p,1.1,46) for i,p in enumerate('C5 D5 F5 G5 A5'.split())]; line('cello',q+.95,.32,'G3 1,A3 1,C4 1',50,1.)
q=S['9c.m']; weich(q+.02,.75,'D3','A3 D4 F4',30); [n('piano',q+.05+.33*i,p,.9,38) for i,p in enumerate(('A4','F4'))]; b=q+.75; ch('ens',b,'Bb3 D4 F4',.60,34); wirbel(b,'C2',8,.07,24,3); line('ens',b,.145,'F4 1,G4 1,A4 1,Bb4 1',42,1.)
# --- 10  der Stift: MILO ---
q=S['10']+.03; e=E1(q,S['10.w'],4); [(n('pizz',q+e*.5*i,p,.1,48),dr(q+e*.5*i,SNARE,20+i)) for i,p in enumerate('F3 C4 A3 C4 Bb3 D4 C4 E4'.split()[:7])]; a=W('10',5)-.03; gl('harfe',a,.030,'C5 F5 G5 A5 C6',42,2,.4); weich(q,1.4,'F2','A3 C4 F4',26)
q=S['10.w']; ch('trem',q+.04,'Bb3 C4 E4',.52,34); [(n('harfe',q+.62+.255*i,p,1.3,54),n('cel',q+.62+.255*i,p,1.,48),n('klar',q+.62+.255*i,p,.25,46),n('ens',q+.62+.255*i,P(p)-12,.27,38)) for i,p in enumerate(('C5','F5','F5','A5'))]; n('cello',q+.62,'F2',1.2,42); ch('flaeche',q+.62,'A3 C4',1.3,30)
q=S['10b']; weich(q+.04,1.55,'D3','A3 D4 F4',30); a=EN('10b')+.02; [(n('cel',a+.24*i,p,.9,50),n('harfe',a+.24*i,P(p)-12,1.,46),n('klar',a+.24*i,p,.3,46)) for i,p in enumerate(('F5','A5'))]
q=S['10c']+.05; b=S['10c.d']+.62; e=E1(q,S['11']-.04,7); thB(q,e,'C5 1,F5 .5,F5 .5,A5 1.5,C6 .5,Bb5 .5,A5 .5,G5 .5,A5 .5,F5 .9',[(2,'F2','F3 A3 C4'),(2,'D2','F3 A3 D4'),(2,'Bb1','F3 Bb3 D4'),(1,'F2','F3 A3 C4')],54,26,38,30); treffer(b,'Bb1','F3 Bb3 D4',50,.14); gl('harfe',b+.05,.028,'F4 Bb4 D5 F5 Bb5 D6',40,2,.35)
# --- 11  es klingelt ---
q=S['11']+.02; ch('uku',q,'A3 C4 F4',.16,48); ch('uku',q+.18,'A3 C4 F4',.10,44); n('tuba',q,'F2',.12,48); q=S['11.4']; ch('trem',q+.10,'B3 D4 F4 Ab4',.92,36); [n('pizz',q+.10+.143*i,p,.1,46) for i,p in enumerate('B2 D3 F3 Ab3 B3 D4'.split())]
q=S['11b']+.02; treffer(q+.03,'F2','F3 Ab3 B3',62,.14); e=E1(q+.25,S['11c'],7); [n('tuba',q+.25+e*i,('F2','C2')[i%2],.14,54) for i in range(7)]; line('fag',q+.25,e,'F3 .5,Ab3 .5,C4 .5,Ab3 .5,F3 .5,Ab3 .5,B3 1,C4 .5,Ab3 .5,F3 1,E3 .8',56,.62); [ch('uku',q+.25+e*(i+.5),('F3 Ab3 C4','F3 Ab3 C4','F3 Ab3 C4','F3 Ab3 B3','E3 G3 C4','F3 Ab3 C4','E3 G3 Bb3')[i],.10,40) for i in range(7)]
q=S['11c']+.03; e=.30; bossa(q,e,[(4,)+F_],.82,18); line('klar',q,e,'C5 .5,A4 .5,F4 .5,A4 .5,C5 1,D5 .5,C5 .4',50,.8); a=EN('11c')+.50; n('tuba',a,'C2',.14,52); n('tuba',a+.17,'F2',.16,54)
# --- 12  das Ketchup-Duell ---
q=S['12']+.03; [n('pizz',q+.19*i,p,.1,46) for i,p in enumerate('D3 A3 F3 A3 D3 A3'.split()) if q+.19*i<S['12.a']-.06]; line('fag',W('12',4)+.02,.23,'A3 1,D3 1',52,.8)
q=S['12.a']; [(n('bass',x,'D2',.42,58),n('pauke',x,'D2',.3,46)) for x in (q+.02,S['12.b']+.02)]; ch('trem',q+.02,'D3 A3',.92,32); line('pfeif',q+.06,.115,'A5 1,D6 1,C#6 1.6',50,.95); line('pfeif',S['12.b']+.06,.115,'A5 1,D6 1,E6 1.6',52,.95); n('glock',S['12.b']+.02,'D6',.8,30)
q=S['12.c']; [n('pizz',q+.10+.035*i,p,.05,52) for i,p in enumerate('A3 C#4 E4 G4'.split())]; treffer(q+.24,'A1','C#3 G3 A3',60,.10); fanfare(q+.76,.40,62)
# --- 13  noch ein Paket ---
q=S['13']+.04; a=W('13',6)-.05; gl('harfe',q,.045,'F4 A4 C5 E5 G5 C6',38,1.5,.5); weich(q,1.2,'Bb2','D3 F3 A3',28); line('floete',q+.10,.31,'C5 1,D5 .5,F5 .5,E5 1.2',44,.95); [n('pizz',a+.2417*i,('C4','E4','G4')[i],.1,50) for i in range(3)]; ch('trem',a,'Bb3 C4 E4',S['13.o']-a,38); wirbel(a+.35,'C2',8,.065,28,4)
q=S['13.o']+.08; fanfare(q,.80,66); ch('brass',q+.64,'A3 C4 F4',.5,56); gl('harfe',q+.02,.030,'F4 A4 C5 F5 A5 C6 F6',44,2,.6); b=q+1.02; e=E1(b,END-.62,8); polka(b,e,[(2,)+BB,(2,)+F_,(2,)+GM,(2,)+C7],.9,0,0,22)
duo(b,e,'D6 .5,C6 .5,Bb5 .5,D6 .5,C6 1,A5 .5,C6 .5,Bb5 .5,A5 .5,G5 .5,Bb5 .5,A5 .5,G5 .5,E5 .5,C5 .4',.96,(('ens',50),('klar',52),('cel',40))); a=END-.60; [(n('mute',a+o,p,d,58),n('klar',a+o,p,d,54),n('xyl',a+o,p,.1,50)) for o,d,p in ((0,.12,'F5'),(.15,.12,'F5'),(.30,.26,'A5'))]; n('tuba',a,'F2',.12,56); n('tuba',a+.30,'F2',.2,58); ch('uku',a+.30,'A3 C4 F4',.24,52)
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
