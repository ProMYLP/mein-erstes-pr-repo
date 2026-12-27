# Eigene Musik fuer den 3-Uhr-Short, selbst komponiert.  Klaenge: FluidR3_GM (MIT)
# Idee: ein Anruf-Lied. Zweimal fragen, dann eine Antwort. Erst als Polka, nachts allein auf der Spieluhr, in Moll im Schneesturm, und bei der Lichterkette mit allen.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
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


# Das Anruf-Lied (D-Dur): A-D-Fis fragt, zweimal, dann kommt die Antwort
Q1='A4 .5,D5 .5,F#5 1,E5 .5,D5 .5,E5 1'; Q2='A4 .5,D5 .5,G5 1,F#5 .5,E5 .5,F#5 1'; Q3='B4 .5,D5 .5,F#5 1,G5 .5,F#5 .5,E5 1'; Q4='E5 .5,F#5 .5,C#5 1,D5 2'; M1='F#4 .5,B4 .5,D5 1,C#5 .5,B4 .5,C#5 1'
D_,A_,G_,HM,EM,FS,C_=('D3','A2','F#3 A3 D4'),('A2','E3','E3 A3 C#4'),('G2','D3','G3 B3 D4'),('B2','F#3','F#3 B3 D4'),('E2','B2','G3 B3 E4'),('F#2','C#3','F#3 A#3 C#4'),('C3','G2','G3 C4 E4')
B1=[(2,D_),(2,A_)]; B2=[(2,G_),(2,HM)]; B3=[(2,HM),(2,EM)]; B4=[(2,A_),(2,D_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba') else .5,tr)
    polka(a,e,[(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
def tutti(a,e,mel,bars,v=1.,tr=0):
    line('brass',a,e,mel,86*v,.88); line('ens',a,e,mel,68*v,.94,tr); line('pfeif',a,e,mel,54*v,.86,tr+12); line('xyl',a,e,mel,48*v,.45,tr+12); trab(a,e,int(sum(nb for nb,c in bars)),'D2','A2',78*v,36,0); k=0
    for nb,(lo,l2,c) in bars: ch('ens',a+k*e,c,nb*e*.95,48*v); ch('chor',a+k*e,c,nb*e*.95,44*v); k+=nb
def held(q,schluss):       # Omas Heldenmusik
    treffer(q,'D2','D4 F#4 A4',88,.22); line('brass',q+.28,.115,'A3 1,D4 1,F#4 1,A4 3.6',58,.85); ost(q+.28,schluss,8,'D3 D3 A3 D3',44,1.5,'D2',('ens',))
RIFF='B1 .75,B1 .25,D2 .5,E2 .5,F#2 .75,E2 .25,D2 .5,A1 .5'
def cool(a,e,k,v=1.):      # Chads Angeber-Musik
    for i in range(k): line('bass',a+4*e*i,e,RIFF,82*v,.7); ch('brass',a+(4*i+1.5)*e,'A3 D4 F#4',.09,58*v); ch('brass',a+(4*i+3.5)*e,'A3 E4 G4',.09,60*v)
    for i in range(4*k): dr(a+i*e,KICK if i%2==0 else SNARE,56*v); dr(a+(i+.5)*e,42,34*v); dr(a+i*e,42,26*v)
# --- 1  jeder hat eine Zahl ---
e=(S['1b']-.10)/16; pk(.02,e,','.join((Q1,Q2,Q3,Q4.replace('D5 2','D5 1.6'))),B1+B2+B3+B4,1.0,(('pfeif',54),('klar',54),('xyl',48)),0,32)
z=S['1b']+.02; q=W('1b',3)-.10; schleich(z,.17,' '.join(['B2','F#3','B2','D3','F#3'][:max(1,int((q-z)/.17))]),44)
for i,p in enumerate(('D4 F#4','F#4 A4','A4 D5','D5 F#5','F#5 A5')): ch('pizz',q+.17*i,p,.14,58+3*i); n('glock',q+.17*i,('D6','F#6','A6','D7','F#7')[i],.5,38+2*i)
ch('flaeche',q+.86,'F#3 A3 D4',max(.2,S['1b.10']-q-.92),34)
z=S['1b.10']+.03; q=W('1b',11)-.03; ch('trem',z,'D4 A4',q-z,32); n('piano',q,'D2',1.3,60); n('pauke',q,'D2',.8,50); line('box',q+.16,.27,'F5 1,D5 1,A4 2',42,1.); n('cello',q,'D2',1.2,34)
# --- 2  meine Zahl ist eins: ein einziger Ton ---
q=W('2',2)-.03; n('box',q,'D5',1.1,60); n('uku',q,'D4',.6,42); line('fag',EN('2')+.10,.12,'D3 1,C#3 1,A2 1.4',50,.8)
# --- 3  Oma schlaeft.  Klingeln (still).  Dann Heldenmusik ---
z=S['3']+.04; e=E1(z,S['3k']-.05,9); walzer(z,e,[('D3','F#3 A3 D4'),('A2','E3 A3 C#4'),('D3','F#3 A3 D4')],.9,0); line('box',z,e,'F#5 2,E5 1,C#5 2,E5 1,D5 2.6',44,1.)
held(S['3b']+.02,EN('3b')+.02); q=EN('3b')+.10; ch('pizz',q,'D3 A3 D4 F#4',.2,76); n('tuba',q,'D2',.3,74); rahm(q+.02,48,'A6'); lauf('klar',q+.30,.085,'D4 E4 F#4 A4',44,3)
# --- 4  der Baecker (G-Dur) ---
z=S['4']+.03; e=E1(z,S['4b']-.06,12); mel='D4 .5,G4 .5,B4 1,A4 .5,G4 .5,A4 1,D4 .5,G4 .5,C5 1,B4 .5,A4 .5,B4 1,C5 .5,B4 .5,A4 .5,F#4 .5,G4 1.7'; bossa(z,e,[(2,)+G_,(2,)+D_,(2,)+C_,(2,)+EM,(2,)+D_,(2,)+G_],1.05,26); line('klar',z,e,mel,54,.86); line('uku',z,e,mel,42,.7); line('floete',z+4*e,e,'D5 .5,G5 .5,C6 1,B5 .5,A5 .5,B5 1',36,.85); q=W('4',3)-.05; n('glock',q,'B6',.6,48)
# --- 4b  die Ente: feierlich.  Dann weiss keiner warum ---
q=W('4b',3)-.04; z=S['4b']+.02; k=max(3,int((q-z)/.055)); lauf('harfe',q-.055*min(k,8),.055,' '.join(('A3 D4 F#4 A4 D5 F#5 A5 D6').split()[-min(k,8):]),38,3,.4); e=E1(q,S['4b.5']-.05,7); line('brass',q,e,'A4 1,A4 .5,A4 .5,D5 2,F#5 2.8',72,.82); ch('chor',q,'F#3 A3 D4',6.6*e,58); ch('ens',q,'F#3 A3 D4',6.6*e,50); n('pauke',q,'D2',.8,70); n('bass',q,'D2',6.4*e,60); dr(q,49,56)
z=S['4b.5']+.04; line('fag',z,.17,'D3 1,F3 1,G#3 2',56,.85); ch('pizz',z+.55,'D3 G#3 D4',.2,46); rahm(EN('4b')+.10,44,'G#6')
# --- 5  Chad ---
z=S['5']+.02; cool(z,E1(z,S['5.5']-.03,8),2); z=S['5.5']+.02; schleich(z,.155,'B2 A#2 B2 D3',50); lauf('xyl',z,.155,'F#5 F5 F#5 B5',50,1,.1)
z=S['5.9']+.02; line('box',z,.25,'F#5 1,D5 1,B4 2.4',42,1.); ch('flaeche',z,'F#3 B3',1.05,26)
# --- 6  der Wind nimmt den Hut.  Null ---
z=S['6']+.02; q=S['6w']; ost(z,q-.03,8,'B3 D4 F#4 D4',42,3.,'B1',('ens',)); ch('trem',z,'F#4 B4',q-z-.02,34); treffer(q,'B1','B3 D4 F#4',88,.18); dr(q,49,62); lauf('floete',q+.03,.035,'B5 A5 F#5 D5',54,-2); n('tuba',q+.20,'F#1',.8,86); ch('mute',q+.20,'F#3 A#3 E4',.75,60); ch('trem',q+.22,'E4 A#4',.95,30)
line('fag',S['6r']+.06,.17,'B2 1,C#3 1,D3 1,C#3 2',50,.8); n('pizz',S['6r']+.52,'F#3',.14,56)
z=S['6b']+.02; e=E1(z,S['7']-.14,4); warm(z,e,M1.replace('C#5 .5,B4 .5','C#5 .5,A#4 .5'),[(2,HM),(2,FS)],44,32)
# --- 7  Abo-Knopf ---
q=S['7']+.62; lauf('harfe',S['7']+.10,.05,'A3 D4 F#4 A4 B4 D5 F#5 A5 B5 D6',42,2,.3); treffer(q,'D2','D4 F#4 A4 D5',92,.2); e=E1(q+.03,S['7w']-.03,5); tutti(q+.03,e,Q1+',F#5 .8',[(2,D_),(2,A_),(1,D_)],.88)
q=S['7w']+.62; ost(S['7w']+.01,q-.02,10,'A3 C#4 E4 G4 E4 C#4',48,3.,'A2',('pizz',)); ost(S['7w']+.01,q-.02,10,'A4 C#5 E5 G5 E5 C#5',44,2.5,None,('xyl',)) ; n('tuba',q,'D2',.16,90); n('pauke',q,'D2',.3,70); line('tuba',q+.20,.13,'C#2 1,C2 1,B1 1.6',68,.8); line('mute',q+.20,.13,'F4 1,E4 1,D#4 1.6',56,.9); n('pizz',EN('7b')+.40,'D3',.2,48)
# --- 8  drei Uhr nachts.  Das Telefon (still).  Die leere Villa ---
z=S['8']+.05; line('box',z,.30,'F#5 1,D5 1,B4 1.3',44,1.); ch('flaeche',z,'F#3 B3',.98,28); n('cello',z,'B2',.98,34)
z=S['8b']+.12; line('piano',z,.42,'D5 1,C#5 1,B4 1,F#4 2.2',46,1.); ch('flaeche',z+.42,'B2 F#3',1.8,28); n('flaeche',z+1.26,'D4',1.,24); n('cello',z,'B2',2.2,36)
# --- 9  niemand verwaehlt sich nachts um drei ---
z=S['9']+.03; schleich(z,.198,'B2 D3 F#3 D3 B2 A#2',46,'F#5 D5'); z=S['9.5']+.02; q=EN('9'); schleich(z,.198,'B2 D3 E3 F#3 E3 F#3',46); line('klar',z,.198,'B4 1,D5 1,C#5 1,E5 1,D5 1.4',48,.85); wirbel(q+.02,'F#2',5,.045,30,6); treffer(q+.26,'F#2','F#3 A#3 C#4',72,.18)
# --- 10  also ging ich hin ---
z=S['10']+.02; trab(z,.209,6,'D2','A2',72,28); line('klar',z,.209,Q1+',F#5 1,A5 .8',60,.7); line('pfeif',z,.209,Q1+',F#5 1,A5 .8',40,.7,12); q=S['10t']+1.0; lauf('harfe',q,.05,'D4 F#4 A4 D5 F#5 A5',36,2,.6); ch('chor',q+.05,'F#3 A3',.7,30); n('flaeche',q+.05,'D3',.7,30)
# --- 11  "You came?"  "I brought cereal." ---
z=S['11']+.12; ch('flaeche',z,'D3 A3',1.3,30); line('piano',z,.30,'A4 1,D5 1,F#5 2',42,1.); z=S['11b']+.02; line('uku',z,.16,'D4 1,F#4 1,A4 1,F#4 1,D4 1,F#4 1,A4 1,D5 1',44,.9); line('pfeif',z+.32,.16,'A5 1,D6 1,F#6 2',32,.85); q=EN('11b')+.10; ch('pizz',q,'D3 A3 D4 F#4',.2,54); n('glock',q,'D7',.6,38)
# --- 12  zwei Schuesseln auf der Treppe: das Lied, ganz warm ---
z=S['12']+.02; e=E1(z,S['13']-.02,8); warm(z,e,Q1+','+Q2,B1+B2,54,40,1,0)
# --- 13  die Null ist weg ---
z=S['13']+.02; q=W('13',5)-.02; h=q+.10; ost(z,q,10,'A3 C#4 E4 C#4',38,2.4,'A2',('ens',)); ch('trem',z,'A4 C#5',q-z,32); lauf('harfe',q-.10,.03,'A4 C#5 E5 A5 C#6 E6',44,3,.18); gross(h,.42,'D2','F#3 A3 D4',78); e=E1(h,S['14']-.05,4); warm(h,e,'A4 .5,D5 .5,F#5 1,A5 2',[(4,D_)],66,48,2,1); line('glock',h,e,'A5 .5,D6 .5,F#6 1,A6 2',42,1.); ch('chor',h,'F#3 A3 D4',3.9*e,52)
# --- 14  jetzt rufen alle an: jedes Mal einen Ton hoeher ---
for i,(a,b,ps,lo,c) in enumerate(((S['14'],S['14.2'],'D4 F4 A4 F4','D2','D4 F4 A4'),(S['14.2'],S['14.4'],'E4 G4 B4 G4','E2','E4 G4 B4'),(S['14.4'],S['14b'],'F#4 A4 C#5 A4','F#2','F#4 A4 C#5'))): treffer(a+.02,lo,c,82+4*i,.14); ost(a+.10,b-.04,int((b-a-.12)/.075),ps,52,1.,lo,('xyl','ens'))
z=S['14b']+.04; schleich(z,.2,'B2 F#3 B2 D3 F#3 E3',44); line('fag',z,.2,'D3 1,F#3 1,B3 1,A3 1,G#3 1.8',50,.8); rahm(EN('14b')+.07,48,'E7')
# --- 15  nicht geschlafen seit Dienstag: betrunkener Walzer ---
z=S['15']+.06; q=EN('15')+.58; walzer(z,.30,[('D3','F#3 A3'),('C#3','F3 A3')],.8,0); line('box',z,.30,'F#5 2,E5 1,C#5 2,A4 1.4',42,1.); n('fag',q-.18,'E2',.14,44); n('tuba',q,'D1',.42,86); ch('pizz',q,'D3 G#3',.2,60)
# --- 16  die kaelteste Nacht.  Die Heizung stirbt ---
z=S['16']+.02; q=W('16',11)-.06; ost(z,S['16.8']-.02,14,'B2 F#3 B3 F#3 C3 G3 C4 G3',52,1.4,'B1',('ens',)); line('brass',z+.16,.30,'B3 1,D4 1,F#4 1.5,F4 2',62,.9); ch('chor',z,'B3 D4',1.85,40); dr(z,49,40)
ost(S['16.8']+.02,q-.03,max(4,int((q-S['16.8'])/.13)),'B2 F#3 B3 F#3',56,-1.5,'B1',('ens',)); treffer(q,'B1','B3 D4 F4',80,.18); lauf('cel',q+.06,.05,'F6 D6 B5 G#5 F5 D5 B4',42,-2)
z=S['16b']+.05; line('box',z,.36,'F#5 1,D5 1,B4 2',40,1.); n('trem',z,'F#4',1.4,22); n('cello',z,'B2',1.45,28)
# --- 17  ich rufe Chad an.  "I'm coming!" ---
z=S['17']+.02; [n('pizz',z+.24*i,('B2','F#3')[i%2],.14,50) for i in range(4)]; line('klar',z+.02,.24,'F#4 .5,B4 .5,D5 1,C#5 1.6',46,.95); ch('flaeche',z,'F#3 B3',.92,30); z=S['17.5']+.02; ch('trem',z,'F#3 C#4',S['17b']-z-.05,30); [n('pizz',z+.24*i,'F#2',.14,44+3*i) for i in range(6)]
q=S['17b']; treffer(q+.02,'D2','D4 F#4 A4',90,.2); z=q+.26; e=.2417; k=int((S['18']-.03-z)/e); trab(z,e,k,'D2','A2',76,34,1); mel='A4 .5,D5 .5,F#5 1,E5 .5,D5 .5,E5 1,F#5 .5,G5 .5,A5 1.6'; line('brass',z,e,mel,68,.85); line('ens',z,e,mel,58,.9)
# --- 18  aber er kommt nicht.  Dann geht das Licht aus: Stille ---
z=S['18']+.06; n('cello',z,'B2',1.7,38); n('trem',z,'F#3',1.7,30); line('klar',z+.26,.34,'F#4 .5,B4 .5,D5 1,C#5 2',42,1.); q=S['18b']+.12; n('piano',q,'B1',1.4,48); [n('pizz',q+.36*i,'F#3',.12,42-5*i) for i in range(3)]
# --- 19  die Lichter: erst ein Ton, dann alle ---
q=W('19',3)-.05; line('box',q,E1(q,S['19w'],3),'A5 1,D6 1,F#6 1',42,1.); ch('chor',q,'A3 D4',S['19w']-q,28); lauf('harfe',S['19w']-.26,.032,'D4 F#4 A4 D5 F#5 A5 D6 F#6',36,3,.25)
z=S['19w']; e=E1(z,S['20']-.03,8); warm(z,e,Q1+','+Q2,B1+B2,64,50,2,1); line('glock',z,e,Q1+','+Q2,36,1.,12); k=0
for nb,(lo,l2,c) in B1+B2: ch('chor',z+k*e,c,nb*e*1.0,50+4*k); n('bass',z+k*e,lo,nb*e*.98,48+3*k); (ch('brass',z+k*e,c,nb*e*.96,46+3*k) if k>=4 else None); k+=nb
[n('pauke',z+i*e,('D2','A2','A2','A2','G2','D2','B2','B2')[i],.3,40+4*i) for i in range(8)]; [dr(z+i*e/2,SNARE,16+2*i) for i in range(16)]; dr(S['19x'],49,54); sl(z,e/2,16,24)
# --- 20  "Sorry I'm late" ---
z=S['20']+.02; e=E1(z,S['21']-.05,8); warm(z,e,Q3+','+Q4.replace('D5 2','D5 1.7'),B3+B4,46,36,0,0); sl(z,e,8,18)
# --- 21  "Look up": die Zahl steigt ---
z=S['21']+.03; ch('flaeche',z,'D3 A3 D4',1.0,30); ch('trem',W('21',1)-.05,'A4 D5',max(.3,S['21w']-W('21',1)),28); a=S['21w']+.16; h=S['21w']+1.0; ost(a,h-.02,12,'D4 F#4 A4 D5',46,5.,'D2'); wirbel(a+.06,'D2',12,.06,32,5); lauf('harfe',h-.26,.032,'D4 F#4 A4 D5 F#5 A5 D6 F#6',48,4,.2); gross(h,.36,'D2','D4 F#4 A4 D5',100); dr(h,49,84); e=E1(h+.02,S['22']-.05,5); tutti(h+.02,e,Q1+',F#5 .8',[(2,D_),(2,A_),(1,D_)],1.0)
# --- 22  Chads Musik.  Aber die Null bleibt ---
z=S['22']+.03; q=W('22',9)-.05; e=.2175; cool(z,e,int((q-z)/(4*e)),.72); lauf('cel',S['22']+.26,.04,'B5 C#6 D6 F#6 A6 B6',38,2); line('mute',q,.17,'F#4 1,F4 1,E4 2',56,.9); n('tuba',q,'B1',.5,76); n('pizz',q+.34,'E3',.14,44)
# --- 22b  sie steigt, wenn DU anrufst ---
z=S['22b']+.02; e=E1(z,S['23']-.03,5); mel='A4 .5,D5 .5,F#5 1,E5 .5,C#5 .5,D5 1.9'; warm(z,e,mel,[(2,D_),(1,A_),(2,D_)],62,46,2,1); line('glock',z,e,mel,34,1.,12); ch('chor',z,'F#3 A3 D4',2*e,46); ch('chor',z+2*e,'E3 A3 C#4',e,46); ch('chor',z+3*e,'F#3 A3 D4',1.95*e,48)
# --- 23  die Ente (still).  Die Stadt ist wach ---
n('pizz',S['23']+.06,'D3',.2,52); q=S['23f']+.02; treffer(q,'D2','D4 F4 G#4',84,.16); e=E1(q+.18,S['24']-.05,7); line('tuba',q+.18,e,'D2 1,D2 1,F2 1,D2 1,G#2 1,F2 1,D2 .8',80,.7); line('brass',q+.18,e,'D4 1,D4 1,F4 1,D4 1,G#4 1,F4 1,D4 .8',62,.6); [dr(q+.18+i*e,KICK if i%2==0 else SNARE,54) for i in range(7)]
# --- 24  "Who do I hit?" ---
held(S['24']+.20,EN('24')+.02)
q=S['end']+.10; treffer(q,'D2','D4 F#4 A4 D5',92,.18); Q=S['end']+2.15; z=q+.26; e=E1(z,Q-.07,8); pk(z,e,Q1+','+Q2.replace('F#5 1','F#5 .7'),B1+B2,.95,(('fag',58),('xyl',46),('klar',50)),0,26); q=Q+.28; treffer(q,'A1','A3 C#4 E4 G4',76,.14); h=Q+1.0; lauf('klar',h-.30,.072,'A4 B4 C#5 E5',56,4); lauf('xyl',h-.30,.072,'A5 B5 C#6 E6',48,4); gross(h,END-h-.03,'D2','D4 F#4 A4 D5',98); dr(h,49,72); rahm(h+.02,60,'D7'); n('tuba',h,'D2',.34,88)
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
