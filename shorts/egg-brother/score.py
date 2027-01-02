# Eigene Musik fuer den Ei-Bruder-Short, selbst komponiert.
# Idee: Ein Schlaflied in G-Dur, das nie zu Ende gespielt wird: Es bricht immer vor der letzten Zeile ab, genau wie Milos Geschichten.
# Erst wenn er in der Kissenhoehle die Enden erzaehlt, kommt die vierte Zeile, und das Lied loest sich auf.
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


# Das Schlaflied (3/4): L1 L2 L3 sind offen, L4 ist das Ende.  Die lustige Fassung (4/4): Z1 bis Z4
L1='D4 1,G4 1,B4 1,A4 2,F#4 1'; L2='E4 1,G4 1,C5 1,B4 3'; L3='D5 1,B4 1,G4 1,A4 2,F#4 1'; L4='G4 1,A4 1,F#4 1,G4 3'
Z1='D4 .5,G4 .5,B4 .5,B4 .5,A4 .5,G4 .5,A4 1'; Z2='E4 .5,G4 .5,C5 .5,C5 .5,B4 1,G4 1'; Z3='D5 .5,B4 .5,G4 .5,B4 .5,A4 .5,F#4 .5,D4 1'; Z4='G4 .5,A4 .5,B4 .5,F#4 .5,G4 2'
G_,D7,C_,EM,AM=('G2','D3','G3 B3 D4'),('D3','A2','F#3 A3 C4'),('C3','G2','E3 G3 C4'),('E3','B2','E3 G3 B3'),('A2','E3','E3 A3 C4')
Q1=[(2,G_),(2,D7)]; Q2=[(2,C_),(2,G_)]; Q3=[(2,G_),(2,D7)]; Q4=[(2,D7),(2,G_)]
W1=[G_,D7]; W2=[C_,G_]; W3=[EM,D7]; W4=[('D3','A2','A3 C4 D4'),G_]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
    polka(a,e,tb([(nb,)+c for nb,c in bars],tr) if tr else [(nb,)+c for nb,c in bars],v,pad,0,tick)
def wieg(a,e,mel,ws,v=50,ins=(('box',12),),pad=26,harfe=1,ens=0):                   # das Schlaflied: Spieluhr, Harfe, darunter weiche Streicher
    for s_,tr in ins: line(s_,a,e,mel,v,1.0,tr)
    for b,(lo,l2,c) in enumerate(ws):
        q=a+3*b*e; ch('flaeche',q,c,3*e*1.02,pad); n('cello',q,lo,3*e*.98,pad+6)
        if harfe: k_=c.split(); [n('harfe',q+i*e/2,p,min(e*2.,(6-i)*e/2+.02),pad+8-i) for i,p in enumerate([lo]+k_+[x[:-1]+str(int(x[-1])+1) for x in k_[:2]])]
        if ens: ch('ens',q,c,3*e*1.02,pad+ens)
def tutti(a,e,mel,bars,v=1.,tr=12):
    line('brass',a,e,mel,84*v,.88); line('ens',a,e,mel,68*v,.94,tr); line('pfeif',a,e,mel,54*v,.86,tr); line('xyl',a,e,mel,48*v,.45,tr); trab(a,e,int(sum(nb for nb,c in bars)),'G2','D2',78*v,36,0); k=0
    for nb,(lo,l2,c) in bars: ch('ens',a+k*e,c,nb*e*.95,50*v); ch('chor',a+k*e,c,nb*e*.95,44*v); k+=nb
# --- 1  das ist mein Bruder ---
z=.10; e=E1(z,S['1.6']-.04,4); pk(z,e,Z1,Q1,1.04,(('klar',62),('uku',58),('xyl',48)),0,32); q=W('1',8)+.16; [(n('tuba',q+.17*i,p,.13,70),n('pizz',q+.17*i,P(p)+12,.13,60)) for i,p in enumerate(('D2','G1'))]; n('cel',q+.02,'G5',.5,40)
z=S['1b']+.05; e=E1(z,S['2']-.12,6); [n('tuba',z+i*e,('G2','Gb2')[i%2],e*.6,64) for i in range(6)]; line('mute',z,e,'D4 .5,D4 .5,Eb4 1,D4 .5,C4 .5,D4 1,Bb3 1,C4 .5,D4 .9',58,.72); [ch('pizz',z+(i+.5)*e,('G3 Bb3 D4','F#3 A3 C4')[i%2],.12,40) for i in range(6)]
# --- 2  Babys kommen in Eiern ---
z=S['2']+.04; e=E1(z,S['2.7']-.04,4); pk(z,e,Z1,Q1,.92,(('klar',56),('uku',50)),26,24)
z=S['2.7']; D_=S['2.14']-z; e=(D_-.55)/8.99; [(n('pizz',z+.15+e*i,p,.12,48+2*i),n('cel',z+.15+e*i,P(p)+12,.12,34+i)) for i,p in enumerate('G3 A3 B3 C4 D4 E4 F#4 G4 A4'.split())]; ch('trem',z+D_-.42,'F#4 A4 C5',.40,40)
z=S['2.14']+.10; treffer(z,'G1','G3 B3 D4 G4',74,.2); e=E1(z,S['2b']-.05,4); tutti(z,e,Z2,Q2,.80); rahm(z+.02,50,'D7')
z=S['2b']+.05; q=W('2b',4); e=E1(z,q-.05,4); [n('tuba',z+i*e,('G2','D2')[i%2],e*.6,68) for i in range(4)]; line('brass',z,e,'D3 .75,D3 .25,G3 1,B3 .75,A3 .25,G3 .9',60,.72)
ch('pizz',q,'G2 G3 B3 D4',.16,64); lauf('xyl',q+.44,.085,'G4 A4 B4 C5 D5 E5 F#5 G5 A5',50,1.5,.08); lauf('pizz',q+.44,.085,'G3 A3 B3 C4 D4 E4 F#4 G4 A4',46,1.5,.08); tada(q+1.26,2,54)
# --- 3  dreitausend Tage ---
n('pizz',S['3']+.12,'D4',.14,46); n('pizz',S['3']+.28,'G4',.14,48)
for i,(k,c) in enumerate((('3.2','G3 B3 D4'),('3.3','A3 C4 E4'),('3z','B3 D4 G4'))): q=S[k]; ch('pizz',q,c,.2,56+4*i); ch('cel',q,tp(c,12),.4,38+3*i); n('tuba',q,('G2','A2','B2')[i],.18,60+3*i)
z=S['3z']+.22; line('box',z,.17,'D4 1,G4 1,B4 1,A4 2',44,1.,12)
# --- 4  ein Stein, ein Omelett, mein Bruder ---
z=S['4']+.06; e=E1(z,S['4b']-.05,4); [n('tuba',z+i*e,('G2','F#2','F2','E2')[i],e*.55,62) for i in range(4)]; line('fag',z,e,'G3 1,F#3 1,F3 1,E3 .9',52,.7)
z=S['4b']+.06; e=E1(z,S['4c']-.05,4); bossa(z,e,[(2,'C3','G2','E3 G3 B3'),(2,'D3','A2','F#3 A3 C4')],.84,20); line('klar',z,e,'G4 .5,B4 .5,A4 .5,G4 .5,F#4 .5,A4 .5,C5 .9',50,.78)
z=S['4c']+.10; q=EN('4c')+.02; e=E1(z,q,3); line('brass',z,e,'D4 1,G4 1,B4 1',62,.9); line('ens',z,e,'D4 1,G4 1,B4 1',56,.94,12); treffer(q,'G1','G3 B3 D4 G4',74,.34); q+=.38; line('box',q,.16,'D5 1,A4 1',40,1.,12)
# --- 5  Tag 611, er klopft ---
z=S['5']+.14; q=W('5',9)-.10; e=E1(z,q,6); wieg(z,e,L1,W1,48,(('box',12),),24,1); z=S['5k']; n('cel',z+.94,'D5',.5,42); n('cel',z+1.06,'A5',.6,40); ch('trem',z+.95,'D4 F#4 A4',.62,30)
z=S['5b']+.08; e=E1(z,S['6']-.12,4); line('klar',z,e,'E4 1,D4 1,C4 1,A3 .9',46,.92); line('fag',z,e,'E3 2,A2 1.9',44,.9); ch('flaeche',z,'E3 G3 B3',2*e,26); ch('flaeche',z+2*e,'E3 A3 C4',1.9*e,26)
# --- 6  jeden Tag eine Geschichte ---
z=S['6']+.03; q=S['6.9']-.05; e=E1(z,q,8); pk(z,e,Z1+','+Z2,Q1+Q2,.98,(('klar',58),('uku',54),('xyl',46)),0,30)
z=S['6.9']+.04; e=E1(z,S['6b']-.04,6); wieg(z,e,L1,W1,54,(('ens',12),('box',12)),32,1,2)
q=S['6b']; ch('brass',q,'E3 G3 Bb3',.26,74); n('tuba',q,'E2',.26,74); ch('trem',q,'E4 G4 Bb4',.28,46)
z=S['6b.2']+.0; e=E1(z,S['6b.4']-.03,6); line('klar',z,e,'A4 1,A4 .5,B4 .5,C5 1,B4 .5,A4 .5,E4 1,A4 .9',58,.8); [(n('bass',z+2*i*e,('A2','E2','A2')[i],e*1.6,58),ch('uku',z+(2*i+1)*e,'A3 C4 E4',.14,50)) for i in range(3)]
z=S['6b.4']+.02; e=.262; line('brass',z,e,'G4 .5,G4 .25,G4 .25,C5 1,B4 .5,C5 .5,D5 1,G4 .5,A4 .5,B4 1.5',74,.78); [(n('tuba',z+i*e,('C2','G2')[i%2],e*.6,70),dr(z+i*e,KICK if i%2==0 else SNARE,58),dr(z+(i+.5)*e,HAT,24)) for i in range(7)]; [ch('ens',z+2*i*e,c,1.9*e,48) for i,c in enumerate(('E3 G3 C4','F3 A3 D4','G3 B3 D4'))]
# --- 7  Geburtstage und das Schulfoto ---
z=S['7']+.06; e=E1(z,S['7.3']-.03,3); line('xyl',z,e,'B4 .5,C5 .5,D5 .5,E5 .5,F#5 .9',58,.5); line('brass',z,e,'G4 1,A4 1,D5 .9',58,.7); [n('tuba',z+i*e,('G2','D2','G2')[i],e*.6,62) for i in range(3)]
z=S['7.3']+.05; e=E1(z,S['7.7']-.04,2); bossa(z,e,[(2,'C3','G2','E3 G3 B3')],.86,20); line('klar',z,e,'E4 .5,G4 .5,B4 .5,A4 .4',50,.8); ch('pizz',S['7.7']+.02,'D3 F#3 C4',.2,62); q=W('7',11)+.12; n('cel',q,'D6',.6,44); n('cel',q+.10,'G6',.8,42); n('glock',q+.10,'G6',.8,34)
# --- 8  leise abonnieren ---
z=S['8']+.06; e=.155; schleich(z,e,'G3 D4 F#3 D4 G3 D4 A3 D4 G3 D4',48,'B5 G5'); q=W('8',7)-.10; e=E1(q,S['9']-.10,6); wieg(q,e,L3,W3,42,(('box',12),),22,1)
# --- 9  der Wagen kommt.  Regel 8 ---
z=S['9']+.04; q=W('9',8)+.15; k=12; e=E1(z,q,k); ost(z,q-.02,k,'G3 Bb3 D4 Bb3',50,2.,'G1',('ens','pizz')); line('brass',z+6*e,e,'D4 2,Eb4 2,D4 1.8',52,.9); treffer(q,'G1','G3 Bb3 D4 G4',84,.32); n('tuba',q+.42,'G1',.4,60)
z=S['9b']+.05; e=E1(z,EN('9b')-1.42,8); [n('tuba',z+i*e,('G2','D2')[i%2],e*.6,64) for i in range(8)]; line('fag',z,e,'D3 .75,D3 .25,G3 1,Bb3 .75,A3 .25,G3 1,F#3 .5,F#3 .5,G3 .5,A3 .5,D3 1.6',54,.72); [ch('pizz',z+(i+.5)*e,('G3 Bb3 D4','F#3 A3 C4')[i//4],.12,40) for i in range(8)]
z=S['9c']+.04; e=E1(z,S['10']-.05,4); line('ens',z,e,'D5 1,C5 1,Bb4 1,A4 .9',60,.98); ch('flaeche',z,'G3 Bb3 D4',2*e,38); ch('flaeche',z+2*e,'C3 Eb3 G3',e,38); ch('flaeche',z+3*e,'D3 F#3 A3',.9*e,40); n('cello',z,'G2',2*e,46); n('cello',z+2*e,'C2',e,46); n('cello',z+3*e,'D2',.9*e,48)
# --- 10  hinterher ---
z=S['10']+.02; q=W('10b',5)+.08; k=16; e=E1(z,q,k); trab(z,e,k,'G2','G2',84,44); line('brass',z,e,'G4 1,G4 .5,A4 .5,Bb4 1,A4 .5,G4 .5,D5 2,C5 1,Bb4 1,G4 1,G4 .5,A4 .5,Bb4 1,C5 1,D5 1,Eb5 1,F#5 1.6',78,.82); line('ens',z,e,'G4 1,G4 .5,A4 .5,Bb4 1,A4 .5,G4 .5,D5 2,C5 1,Bb4 1,G4 1,G4 .5,A4 .5,Bb4 1,C5 1,D5 1,Eb5 1,F#5 1.6',64,.88,12)
[ch('ens',z+4*i*e,c,3.9*e,52) for i,c in enumerate(('G3 Bb3 D4','G3 C4 Eb4','G3 Bb3 D4','F#3 A3 D4'))]; treffer(q,'D1','D3 F#3 C4 D4',94,.24); dr(q,49,60)
q=S['10z']-.04; lauf('harfe',q-.10,.035,'D4 F#4 A4 C5 D5 F#5 A5 C6 D6',48,1.5,.9); ch('chor',q,'A3 D4 F#4',.95,50); ch('flaeche',q,'D4 A4 D5',.95,42); n('glock',q+.10,'D6',.8,40)
# --- 11  durch die Baeckerei, durch die Hochzeit, vor meine Fuesse ---
z=S['11']+.02; e=E1(z,S['11.5']-.02,8); trab(z,e,8,'G2','D2',74,34); line('xyl',z,e,Z1+','+Z2,62,.5,12); line('klar',z,e,Z1+','+Z2,64,.84); line('brass',z,e,Z1+','+Z2,60,.8); [ch('pizz',z+(i+.5)*e,('G3 B3 D4','F#3 A3 C4','E3 G3 C4','G3 B3 D4')[i//2],.12,48) for i in range(8)]
z=S['11.5']+.04; q=S['11.5']+.93; e=E1(z,q,4); [ch(s_,z+2*i*e,c,1.95*e,v) for i,c in enumerate(('C4 E4 G4','D4 G4 B4')) for s_,v in (('brass',56),('flaeche',50),('chor',44))]; line('floete',z,e,'G4 1,C5 .5,E5 .5,D5 1,G5 .9',52,.94); rahm(z,50,'G6')
z=q+.04; e=E1(z,S['11b']-.03,8); treffer(z,'G1','G3 B3 D4 G4',78,.18); tutti(z,e,Z3+','+Z1,Q3+Q1,.84); 
z=S['11b']+.06; q=te_=EN('11b')+.12; u_=[0,.16,.34,.54,.80,1.10,1.40]; [(n('box',z+(q-z)*x/1.40,P(p)+12,.5,48-2*i),n('pizz',z+(q-z)*x/1.40,p,.2,44-2*i)) for i,(x,p) in enumerate(zip(u_,('D4','G4','B4','A4','G4','E4','F#4')))]; ch('flaeche',z,'D3 A3',q-z+.4,26)
# --- 12  und dann habe ich es gehoert ---
z=S['12']+.10; ch('flaeche',z,'D3 A3',1.5,24); [n('cel',S['12k']+x,p,1.1,40+4*i) for i,(x,p) in enumerate(((.16,'D6'),(.82,'F#6'),(1.46,'A6')))]; ch('trem',S['12k']+1.0,'D4 F#4 A4 C5',S['13']-S['12k']-1.06,36); wirbel(S['13']-.42,'D2',8,.05,34,6)
# --- 13  Schlafanzug und Wachsmaler ---
z=S['13']+.0; gross(z,.62,'G1','G3 B3 D4 G4',88); dr(z,49,66); lauf('harfe',z,.028,'G3 B3 D4 G4 B4 D5 G5 B5 D6 G6',58,2,.8); e=.15; line('brass',z+.30,e,'D5 1,B4 1,G4 1,A4 1,B4 1.6',70,.84); line('xyl',z+.30,e,'D5 1,B4 1,G4 1,A4 1,B4 1.6',56,.5,12); line('ens',z+.30,e,'D5 1,B4 1,G4 1,A4 1,B4 1.6',60,.9,12); rahm(z+.05,58,'D7')
z=S['13.4']+.04; n('pizz',z+.06,'D4',.14,50); n('pizz',z+.18,'F#4',.14,52); tada(z+.28,2,56); ch('uku',z+.78,'G3 B3 D4',.3,44); ch('uku',z+1.04,'G3 B3 D4',.3,40)
# --- 14  innen ist alles bemalt ---
z=S['14']+.10; q=S['14.5']; ch('trem',z,'D4 G4 A4',q-z,38); lauf('harfe',q-.48,.04,'D4 G4 A4 B4 D5 G5 A5 B5 D6 G6',46,2,.6)
z=S['14.5']+.0; q=S['14b']-.02; e=E1(z,q,12); wieg(z,e,L1+','+L2,W1+W2,60,(('ens',12),('floete',12),('box',12)),40,1,2); lauf('harfe',z,.035,'G3 D4 G4 B4 D5 G5 B5 D6',52,2,.6); rahm(z+.02,54,'D7'); n('pauke',z,'G2',.6,52)
z=S['14b']+.04; q=S['15']-.10; e=E1(z,q,6.4); wieg(z,e,L3,W3,64,(('ens',12),('piano',0),('box',12)),46,1,4); ch('chor',z,'E3 G3 B3',3*e,52); ch('chor',z+3*e,'F#3 A3 D4',3.2*e,50); rahm(z+3*e,50,'A6')
# --- 15, 16  warum bist du nicht rausgekommen? ---
z=S['15']+.10; line('piano',z,.42,'D4 1,G4 1,B4 2',44,1.); ch('flaeche',z,'G3 D4',1.5,26); q=EN('15')+.12; [n('pizz',q+.24*i,p,.14,46) for i,p in enumerate(('G4','D4'))]
z=S['15b']+.10; line('piano',z,.42,'E4 1,G4 1,C5 2',44,1.); ch('flaeche',z,'C3 G3 E4',1.7,28)
z=S['16']+.30; q=S['17']-.20; e=E1(z,q,6.3); wieg(z,e,L3,W3,50,(('box',12),),30,1)
# --- 17  immer an der besten Stelle.  Die Musik hoert auch auf ---
z=S['17']+.05; q=W('17',4)+.04; e=E1(z,q,4); line('klar',z,e,'D4 .5,G4 .5,B4 .5,B4 .5,A4 .5,G4 .5,A4 .5,C5 .4',56,.84); [n('pizz',z+i*e,('G2','D3')[i%2],.16,54) for i in range(4)]; [ch('pizz',z+(i+.5)*e,'G3 B3 D4',.12,42) for i in range(4)]
n('tuba',q+.46,'D2',.16,54); n('tuba',q+.68,'D2',.16,50)
# --- 18  die Enden: jetzt kommt endlich die vierte Zeile ---
z=S['18']+.05; q=S['18b']-.16; e=E1(z,q,12); wieg(z,e,L3+','+L4,W3+W4,58,(('ens',12),('piano',0),('box',12),('floete',12)),42,1,4); q=z+9*e; ch('chor',q,'G3 B3 D4',3*e,48); n('pauke',q,'G2',.6,50); lauf('harfe',q,.04,'G3 B3 D4 G4 B4 D5 G5 B5 D6 G6',48,1.5,.8); rahm(q+.04,52,'G6')
z=S['18b']; T0=W('18b',3)-z; [n('xyl',z+T0*i/5,p,.09,50+2*i) for i,p in enumerate(('G4','A4','B4','C5','D5','E5'))]; q=z+T0+.10; line('fag',q,.27,'G3 1,F#3 1,F3 1,E3 1,Eb3 1,D3 1.5',50,.86); line('klar',q,.27,'B4 1,Bb4 1,A4 1,Ab4 1,G4 1,F#4 1.5',44,.92); [n('pizz',q+2*i*.27,p,.18,44) for i,p in enumerate(('G2','F2','Eb2'))]
# --- 19  nochmal ---
q=EN('19')+.50; lauf('xyl',q+.02,.045,'G5 F#5 E5 D5 C5 B4 A4 G4 F#4',46,1,.06); lauf('pizz',q+.02,.045,'G4 F#4 E4 D4 C4 B3 A3 G3 F#3',44,1,.06); treffer(q+.46,'G1','G3 B3 D4 G4',70,.18); n('tuba',q+.72,'D2',.14,56); n('tuba',q+.90,'G1',.2,60)
z=q+1.18; q=END-.62; e=E1(z,q,8); pk(z,e,Z1+','+Z2,Q1+Q2,1.02,(('klar',60),('uku',56),('xyl',48),('pfeif',44)),0,30); [n('tuba',z+i*e,('G2','D2')[i%2],e*.6,60) for i in range(8)]; ost(q+.02,END-.10,6,'D4 F#4 A4 C5 D5 F#5',58,5.,'D2',('ens','pizz')); lauf('harfe',q+.02,.045,'D4 F#4 A4 C5 D5 F#5 A5 C6 D6 F#6',44,3,.2)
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
