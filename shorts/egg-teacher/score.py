# Eigene Musik fuer den Ei-Lehrer-Short, selbst komponiert.  Klaenge: FluidR3_GM (MIT)
# Idee: das Ei sagt immer nur einen einzigen Ton (G). Das Schullied ist um diesen Ton herum gebaut, am Ende steht er unter allem.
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


# Das Schullied (C-Dur): in jedem Takt steckt zweimal der Ton des Eis (G)
T1='C5 .5,G4 .5,G4 .5,E4 .5,F4 1,G4 1'; T2='A4 .5,G4 .5,G4 .5,E4 .5,D4 2'; T3='B4 .5,G4 .5,G4 .5,D4 .5,F4 1,A4 1'; T4='G4 .5,F4 .5,E4 .5,D4 .5,C4 2'
C_,F_,G_,DM,AM=('C3','G2','G3 C4 E4'),('F2','C3','A3 C4 F4'),('G2','D3','G3 B3 D4'),('D3','A2','A3 D4 F4'),('A2','E3','A3 C4 E4')
B1=[(2,C_),(1,F_),(1,G_)]; B2=[(2,C_),(2,G_)]; B3=[(2,G_),(1,DM),(1,F_)]; B4=[(1,C_),(1,G_),(2,C_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba') else .5,tr)
    polka(a,e,[(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
def ei(q,v=60): n('cel',q,'G5',1.0,v); n('glock',q,'G6',.7,v-20); n('box',q,'G5',.9,v-10); n('pizz',q,'G3',.2,v-8)      # das Ei antwortet
# --- 1  unser neuer Lehrer ist ein Ei ---
pk(.02,.25,T1,B1,1.05,(('fag',64),('klar',56),('xyl',44)),0,34); ei(1.07,70); [n('pizz',1.62+.17*i,p,.12,50) for i,p in enumerate(('G2','C3'))]
# --- 2  die Direktorin: wird es kalt, fallen alle durch ---
z=2.08; line('fag',z,.235,'A2 1,E3 1',62,.8); line('cello',z,.235,'A2 1,E3 1',58,.8); [(n('pizz',2.55+.157*i,'A3',.1,60),n('xyl',2.55+.157*i,'A5',.08,44)) for i in range(3)]; q=W('2',5)-.03; ch('trem',3.21,'G#3 B3 D4 F4',q-3.23,44); treffer(q,'D2','G#3 B3 D4 F4',96,.42); dr(q,49,40); [n('fag',4.10+.18*i,p,.14 if i<2 else .30,54) for i,p in enumerate(('E3','B2','E2'))]
# --- 3  die schlimmste Klasse im Land ---
z=5.06; e=E1(z,7.13,12); trab(z,e,12,'C3','G2',86,42,1); [line(s_,z,e,T1+','+T2+',B4 .5,G4 .5,G4 .5,D4 .5,F4 .5,A4 .5,B4 .9',v,.8,tr) for s_,v,tr in (('brass',84,0),('xyl',58,12),('pfeif',52,12),('klar',50,0))]; [ch('pizz',z+(i+.5)*e,c,.1,54) for i,c in enumerate(['G3 C4 E4']*2+['A3 C4 F4','G3 B3 D4']+['G3 C4 E4']*2+['G3 B3 D4']*4+['A3 D4 F4','G3 B3 D4'])]; dr(z,49,58)
# 3b: das Paket nach Peru: Panfloete im Takt der kleinen Fuesse
z=7.20; e=.1848; mel='E5 1,G5 1,A5 2,G5 1,E5 1,D5 2,E5 1,D5 1,C5 1,D5 1,A4 3'; line('floete',z,e,mel,64,.9); line('pfeif',z,e,mel,44,.85); line('uku',z,e,'A3 1,E4 1,A4 1,E4 1,A3 1,E4 1,A4 1,E4 1,G3 1,D4 1,G4 1,D4 1,A3 1,E4 1,A4 1',56,.8); [(n('pizz',z+4*k*e,p,.3,60),n('bass',z+4*k*e,p,.4,52)) for k,p in enumerate(('A2','A2','G2','A2'))]; [dr(z+i*e,SHAK,34 if i%2==0 else 24) for i in range(15)]; [dr(z+4*i*e,KICK,52) for i in range(4)]
# --- 4  sechs Papierflieger, jeder Treffer ein Ton hoeher ---
z=10.15; D4=te_4=EN('4')-S['4']; schleich(z,.146,'C3 G2 C3 E3',46)
for i,p in enumerate('C4 D4 E4 F4 A4 G4'.split()): q=S['4']+.12+i*D4/7.6+.55; [n(s_,q,P(p)+o_,.12,v+2*i) for s_,o_,v in (('pizz',0,60),('xyl',12,48),('klar',0,46))]; n('pizz',q+.146,('C3','B2','C3','D3','F3','E3')[i],.1,46); dr(q,WBL,36)
ch('trem',12.56,'B3 D4 F4 Ab4',.58,56); wirbel(12.58,'G2',10,.056,34,5); ei(13.42,52)
# --- 5  es schreit nicht, es weint nicht ---
line('pizz',13.80,.20,'C3 1,E3 1,G3 1',48,.5); ei(14.80,62); line('pizz',15.0,.17,'C3 1,E3 1',46,.5); ei(15.66,62)
z=S['5b']+.12; lauf('pizz',z,.06,'G4 F#4 F4 E4',44,0); lauf('pizz',z+.47,.055,'Eb4 D4 Db4 C4 B3 Bb3 A3',46,0); line('fag',z+.92,.30,'E3 1,Eb3 1,D3 1.5',52,.98); line('cello',z+.92,.30,'E3 1,Eb3 1,D3 1.5',40,.98)
line('floete',17.86,.15,'G4 1,F4 1,E4 1.6',40,.98)
# --- 6  und dann wurde es kalt ---
z=S['6']; ch('trem',z+.1,'E4 A4 C5 E5',1.02,40); lauf('cel',z+.25,.085,'E7 D7 C7 B6 A6 E6 D6 C6 B5 A5',46,-1); n('cello',z+.1,'A2',1.0,44)
z=S['6.4']+.55; e=E1(z,20.68,8); ost(S['6.4']+.02,20.68,18,'A3 E4 A4 E4 A3 F4 A4 F4 G#3 E4 B4 E4',52,1.8,'A2'); wirbel(20.1,'A2',11,.052,34,4); line('brass',S['6.4']+.02,E1(S['6.4'],20.68,6),'E4 1,A4 1,C5 1,B4 2,G#4 .9',66,.9)
# --- 7  Gus setzt sich drauf: die Tuba setzt sich dazu ---
q=S['7']+.54; lauf('xyl',S['7']+.12,.045,'C6 B5 A5 G5 F5 E5 D5 C5 B4',50,1); [n('tuba',q,p,.5,96) for p in ('C2','G1')]; ch('pizz',q,'C3 G3 C4 E4',.2,78); n('pauke',q,'C2',.7,80); dr(q,49,48); [(n('fag',q+.55+.2*i,p,.15,58),n('pizz',q+.55+.2*i,p,.12,54)) for i,p in enumerate(('E3','D3','C3'))]
z=S['7b']; e=E1(z,24.62,6); line('tuba',z,e,'C2 1,G2 1,E2 1,G2 1,C2 1.8',74,.8); line('fag',z,e,'C3 1,G3 1,E3 1,G3 1,C3 1.8',58,.8); [ch('pizz',z+(i+.5)*e,'G3 C4 E4',.1,40) for i in range(5)]
z=S['7c']; [(dr(z+.2094*i,SHAK,54),dr(z+.2094*i+.1,SHAK,34),n('pizz',z+.2094*i,('C3','G2')[i%2],.1,50)) for i in range(4)]
# --- 8  leise: dasselbe Lied gefluestert ---
q=W('8',3)-.10; n('pizz',S['8']+.02,'C3',.15,50); n('pizz',S['8']+.22,'G2',.15,50); treffer(q,'D2','G#3 B3 D4 F4',66,.2)
z=S['8.4']+.02; e=E1(z,28.62,8); line('box',z,e,T1+','+T2,40,.8); line('cel',z,e,T1+','+T2,34,.5); [n('pizz',z+i*e,p,.1,38) for i,p in enumerate(('C3','G2','F2','G2','C3','G2','G2','D3'))]; [dr(z+(i+.5)*e,SHAK,16) for i in range(8)]
q=W('8b',4)+.12; lauf('harfe',q,.045,'C6 A5 G5 E5 C5 A4 G4 E4 C4',46,1,.14); n('tuba',q+.45,'C2',.5,88); n('pauke',q+.45,'C2',.7,70); ei(q+.95,46)
# --- 9  Mathe ---
z=S['9']+.02; e=E1(z,33.12,8); pk(z,e,T1+','+T2,B1+B2,1.,(('klar',58),('xyl',50),('uku',48)),26,34); q=W('9',7)-.05; rahm(q,58,'D7')
# --- 10  Lesen: Schlaflied ---
z=S['10']+.03; e=E1(z,36.72,8); line('box',z,e,T3+','+T4,52,1.); line('floete',z,e,T3+','+T4,40,.98); k=0
for nb,(lo,l2,c) in B3+[(1,G_),(1,C_),(2,C_)]: ch('flaeche',z+k*e,c,nb*e*1.0,34); n('cello',z+k*e,lo,nb*e*.98,38); gl('harfe',z+k*e,.11,c,32,1,.6); k+=nb
# --- 11  Gus kann nicht lesen, also bringen wir es ihm bei ---
z=36.84; line('fag',z,.19,'G3 1,F3 1,Eb3 1.3',52,.95); z=S['11.3']+.02; q=W('11b',1)-.06; ost(z,39.22,11,'C4 E4 G4 E4 D4 F4 G4 F4 E4 G4 C5',44,1.8,'C3'); line('klar',z,E1(z,39.22,5.5),'C4 1,D4 1,E4 1,F4 1,G4 1.4',46,.9)
ei(W('11b',0),60); lauf('harfe',q-.24,.03,'G4 B4 D5 F5 G5 B5 D6',44,3,.3); treffer(q,'C2','G3 C4 E4 G4',98,.30); dr(q,49,70); e=E1(q,41.24,6); line('brass',q,e,T1+',C5 2',90,.88); line('ens',q,e,T1+',C5 2',66,.94,12); line('pfeif',q,e,T1+',C5 2',52,.85,12); trab(q,e,6,'C3','G2',82,38,0); [ch('ens',q+k_*e,c_,w_*e*.95,54) for k_,w_,c_ in ((0,2,'G3 C4 E4'),(2,1,'A3 C4 F4'),(3,1,'G3 B3 D4'),(4,2,'G3 C4 E4'))]
# --- 11c  Klassenfoto ---
q=W('11c',2)+.32; z=S['11c']+.03; [n('pizz',z+.15*i,p,.12,54) for i,p in enumerate(('G3','A3','B3','B3'))]; ch('pizz',q,'C3 G3 C4 E4',.2,72); rahm(q,60,'G6'); z=q+.30; e=E1(z,44.70,8); line('uku',z,e,'C4 .5,G4 .5,E4 .5,G4 .5,F4 .5,A4 .5,G4 .5,B4 .5,C4 .5,G4 .5,E4 .5,G4 .5,D4 .5,G4 .5,B4 .5,G4 .4',50,.8); line('pfeif',z,e,'C5 .5,G4 .5,G4 .5,E4 .5,F4 1,G4 .9',48,.86,12); ei(W('11c',9)+.38,62); [n('pizz',z+i*e,p,.14,44) for i,p in enumerate(('C3','G2','F2','G2','C3','G2','G2'))]
# --- 11d  Elternabend: es hat nur zugehoert ---
z=S['11d']+.02; m_=S['11d.6']; e=E1(z,m_,5); k=0
for nb,(lo,l2,c) in ((2,AM),(2,DM),(1,G_)): ch('flaeche',z+k*e,c,nb*e*1.0,34); n('cello',z+k*e,lo,nb*e*.98,40); k+=nb
line('piano',z,e,'E4 .5,A4 .5,C5 1,D5 .5,C5 .5,A4 1,B4 .9',42,1.); q=m_+.05; e=E1(q,48.45,4); warm(q,e,'C5 1.5,G4 .5,G4 .5,E4 .5,D4 .45',[(1.5,F_),(1.5,C_),(1,G_)],52,40,1,0)
# --- 12  Abo ---
q=W('12',3); z=S['12']+.02; e=E1(z,q,4); [(n('pizz',z+i*e,p,.12,58),n('xyl',z+i*e,P(p)+24,.08,44)) for i,p in enumerate(('G3','A3','B3','B3'))]; wirbel(q-.40,'G2',8,.048,40,5); treffer(q,'C2','G3 C4 E4 G4',94,.24); rahm(q+.10,64,'C7'); z=q+.02; e=E1(z,S['12.7'],3); line('brass',z,e,'C5 .5,G4 .5,G4 .5,E4 .5,G4 .9',74,.85)
z=S['12.7']+.01; e=E1(z,51.36,5); trab(z,e,5,'C3','G2',62,30,0); [(n('klar',z+.12+.12*i,p,.1,58),n('xyl',z+.12+.12*i,P(p)+12,.1,46)) for i,p in enumerate(('E4','G4','C5'))]; line('klar',z+2*e,e,'A4 .5,G4 .5,G4 .5,E4 .5,D4 .9',52,.8)
z=S['12.11']+.72; line('pfeif',z,.17,'G5 1,E5 1,F5 1.6',40,.9); n('pizz',z+.62,'C3',.2,46)
# --- 13  die beste Klasse im Land ---
z=53.12; q=W('13',5)-.30; h_=q+.46; ost(z,q-.02,5,'G3 C4 E4 G4 A4',50,2,'C3'); lauf('xyl',q,.05,'G5 F5 E5 D5 C5 B4 A4 G4',44,0); wirbel(q+.02,'G2',8,.054,40,6)
gross(h_,.5,'C2','G3 C4 E4 G4',98); dr(h_,49,80); n('tuba',h_,'C2',.4,88); e=E1(h_,56.30,8); mel=T1+','+T2.replace('D4 2','D4 1,G4 .9'); line('brass',h_,e,mel,90,.9); line('ens',h_,e,mel,70,.95,12); line('pfeif',h_,e,mel,52,.86,12); line('xyl',h_,e,mel,46,.45,12); trab(h_,e,8,'C3','G2',84,38,0); k=0
for nb,(lo,l2,c) in B1+B2: ch('ens',h_+k*e,c,nb*e*.95,50); ch('chor',h_+k*e,c,nb*e*.95,46); k+=nb
# --- 14  und am letzten Tag ... Knacks: die Musik bricht ab ---
z=56.36; q=W('14',6)-.02; e=E1(z,q,3.5); line('box',z,e,'C5 .5,G4 .5,G4 .5,E4 .5,F4 1,G4 .5',56,.9); line('klar',z,e,'C5 .5,G4 .5,G4 .5,E4 .5,F4 1,G4 .4',48,.85); polka(z,e,[(2,)+C_,(1,)+F_],.8,0,0,20)
q=S['14b']; [(n('bass',q+.48*i,'C2',.14,56),n('pauke',q+.48*i,'C2',.2,40)) for i in range(2)]; ch('trem',q,'G4 C5',.78,22)
q=S['14c']; D5=ts_=L['15']['t0']-.06-q; ch('trem',q,'G3 B3 D4 F4 A4',D5-.44,44); lauf('cel',q,(D5-.44)/9,'G4 A4 B4 D5 F5 G5 A5 B5 D6',36,3); z=q+D5-.42; [n(s_,z,p,1.0,v) for s_,p,v in (('glock','G6',50),('cel','G6',54),('harfe','C5',46),('harfe','G5',46),('flaeche','G4',30),('flaeche','C5',28))]
# --- 15  leer: nur noch der eine Ton, ganz allein ---
z=W('15',2)+.06; n('piano',z,'G3',1.9,40); n('piano',z,'G4',1.8,30); n('cel',z+.02,'G5',1.2,26); ch('flaeche',z+.3,'A3 E4',1.55,24); n('piano',61.35,'E4',.7,30)
# --- 16  der Brief: das Lied, langsam, warm ---
z=62.20; m_=W('16',13)-.05; e=E1(z,m_,8); mel='C5 1,G4 .5,G4 .5,E4 1,F4 .5,G4 .5,A4 1,G4 .5,G4 .5,E4 1,D4 .5,E4 .5'
warm(z,e,mel,[(3,C_),(1,F_),(2,AM),(1,('C3','G2','G3 C4 E4')),(1,G_)],50,36,0,0); [n('cel',z+2*k_*e+.0,'G5',.9,26) for k_ in range(4)]
e=E1(m_,67.62,4); warm(m_,e,'C5 1,G5 1,E5 .5,D5 .5,C5 .95',[(1,C_),(1,AM),(1,F_),(1,('C3','G2','G3 C4 E4'))],62,46,2,1); ch('chor',m_,'G3 C4 E4',e,44); ch('chor',m_+e,'A3 C4 E4',e,44); ch('chor',m_+2*e,'A3 C4 F4',e,42); ch('chor',m_+3*e,'G3 C4 E4',.95*e,42); gl('harfe',m_,.05,'C4 E4 G4 C5 E5 G5 C6',40,2,.5)
# --- 17  Moment mal ---
z=W('17',1)-.02; line('fag',z,.215,'C3 1,D3 1,E3 1,F#3 1.4',54,.7); line('pizz',z,.215,'C3 1,D3 1,E3 1,F#3 1.4',56,.4); q=W('17',5)-.05; ch('trem',q+.02,'C4 F#4',1.15,34); n('pizz',EN('17')+.02,'G2',.2,54)
# --- 18  der Drache ---
q=S['18']; ch('trem',q+.06,'B3 D4 F4 Ab4',.66,44); [n('pizz',S['18b']+.02+.1*i,p,.1,46+4*i) for i,p in enumerate(('G2','A2','B2','C3','D3'))]; z=S['18c']+.10; ch('pizz',z+.26,'C3 G3 C4 E4',.2,76); line('brass',z,.13,'G4 1,C5 1,E5 1.4',78,.85); line('klar',z,.13,'G4 1,C5 1,E5 1.4',58,.85); q=S['18c']+L['19']['t0']-.06-S['18c']-.62; n('tuba',q,'F#1',.34,92); n('fag',q,'F#2',.34,72)
# --- 19  das steht nicht im Lehrplan ---
z=73.70; [n('pizz',z+.45*i,p,.14,46) for i,p in enumerate(('C3','G2','C3'))]; line('mute',75.44,.20,'E4 1,Eb4 1,D4 1.5',60,.95)
# --- 20  Finale: das ganze Lied ---
z=S['20']+.03; e=.31; mel=T1+','+T2+','+T3+','+T4; bars=B1+B2+B3+B4; line('klar',z,e,mel,66,.85); line('xyl',z,e,mel,54,.45,12); line('pfeif',z,e,mel,58,.86,12); line('brass',z+4*e,e,T2+','+T3+','+T4,84,.88); line('ens',z+4*e,e,T2+','+T3+','+T4,68,.94,12); polka(z,e,[(nb,)+c for nb,c in bars],1.15,36,0,28); trab(z+4*e,e,10,'C3','G2',78,36,0); k=0
for nb,(lo,l2,c) in bars:
    if k>=4: ch('ens',z+k*e,c,nb*e*.95,48); ch('chor',z+k*e,c,nb*e*.95,42); n('tuba',z+k*e,lo,.3,72)
    k+=nb
[dr(z+(k_+1)*e,CLAP,44) for k_ in range(4,13,2)]; dr(z+4*e,49,56); q=z+14*e; gross(q,END-q-.03,'C2','G3 C4 E4 G4',98); dr(q,49,74); dr(q,KICK,96); ei(q+.02,84); n('tuba',q,'C2',.4,90)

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
