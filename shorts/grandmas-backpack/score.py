# Eigene Musik fuer den Rucksack-Short, selbst komponiert.  Klaenge: FluidR3_GM (MIT)
# Idee: Omas Pack-Thema.  Montag C, Dienstag D, Mittwoch E: jedes Mal frech.  In der Aufloesung kommen dieselben drei Tonarten noch einmal, aber zaertlich.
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


# Omas Pack-Thema (C-Dur)
O1='G4 .5,E4 .5,C5 1,B4 .5,A4 .5,G4 1'; O2='F4 .5,A4 .5,D5 1,C5 .5,A4 .5,B4 1'; O3='G4 .5,E4 .5,C5 1,D5 .5,C5 .5,E5 1'; O4='D5 .5,B4 .5,G4 .5,B4 .5,C5 2'
C_,G7,DM,F_,AM=('C3','G2','E3 G3 C4'),('G2','D3','F3 G3 B3'),('D3','A2','F3 A3 D4'),('F2','C3','F3 A3 C4'),('A2','E3','E3 A3 C4')
P1=[(2,C_),(1,G7),(1,C_)]; P2=[(2,DM),(1,F_),(1,G7)]; P3=[(2,C_),(1,G7),(1,C_)]; P4=[(2,G7),(2,C_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
    polka(a,e,tb([(nb,)+c for nb,c in bars],tr) if tr else [(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
def warmt(a,e,mel,bars,tr,v=52,pad=36,ens=0,fl=0): thB(a,e,','.join((tp(x.split()[0],tr) if x.split()[0]!='-' else '-')+' '+x.split()[1] for x in mel.split(',')),[(nb,tp(c[0],tr),tp(c[2],tr)) for nb,c in bars],v,pad,ens,fl)
def tutti(a,e,mel,bars,v=1.,tr=12):
    line('brass',a,e,mel,84*v,.88); line('ens',a,e,mel,68*v,.94,tr); line('pfeif',a,e,mel,54*v,.86,tr); line('xyl',a,e,mel,48*v,.45,tr); trab(a,e,int(sum(nb for nb,c in bars)),'C2','G2',78*v,36,0); k=0
    for nb,(lo,l2,c) in bars: ch('ens',a+k*e,c,nb*e*.95,50*v); ch('chor',a+k*e,c,nb*e*.95,44*v); k+=nb
# --- 1  Oma huepft auf dem Fallschirm herum ---
z=.03; e=E1(z,S['1.7']-.02,8); pk(z,e,O1+','+O2,P1+P2,1.05,(('klar',60),('xyl',52),('pfeif',44)),0,32); q=S['1.7']+.14; treffer(q,'G2','F3 G3 B3 D4',74,.2); z=q+.30; e=.235; pk(z,e,O4,P4,.92,(('klar',54),('xyl',46)),0,26); rahm(z+4.2*e,48,'C7')
# --- 1b  heute ist es ein Fallschirm ---
q=W('1b',3)-.06; ch('trem',S['1b']+.02,'D4 F4 G4',max(.2,q-S['1b']-.05),42); treffer(q,'G1','F3 G3 B3 F4',92,.26); dr(q,49,58); lauf('floete',q+.30,.06,'G6 E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4',48,-1,.07); lauf('harfe',q+.30,.06,'G5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3',42,-1,.2); q+=1.25; n('tuba',q,'C2',.36,78); ch('pizz',q,'C3 E3 G3',.18,58)
# --- 2  Montag (C-Dur), nur auf mich ---
z=S['2']+.03; q=W('2',4)-.18; e=E1(z,q,4); pk(z,e,O1.replace('G4 1','G4 .8'),P1,1.,(('klar',58),('uku',48),('xyl',44)),0,28); lauf('harfe',q,.03,'C4 E4 G4 C5 E5 G5 C6',44,3,.3); ch('pizz',q+.02,'C3 G3 C4 E4',.18,70)
z=S['2b']+.40; line('fag',z,.27,'A3 1,G3 .5,F3 .5,E3 1,D3 1,C3 2.4',56,.9); [n('pizz',z+.27*i,p,.12,46-1.5*(i%4)) for i,p in enumerate(('A4','C5','A4','E4','F4','A4','D4','G4'))]; ch('flaeche',z,'F3 A3 C4',.52,24); ch('flaeche',z+.54,'E3 G3 C4',.26,24); ch('flaeche',z+.81,'D3 G3 B3',.26,24); ch('flaeche',z+1.09,'E3 G3 C4',.62,24)
# --- 3  Dienstag (D-Dur) ---
z=S['3']+.03; q=W('3',3)-.16; e=E1(z,q,4); pk(z,e,O1.replace('G4 1','G4 .8'),P1,1.,(('klar',60),('uku',50),('xyl',46)),0,28,2); ch('pizz',q+.02,'D3 A3 D4 F#4',.18,70); q=S['3r']; lauf('xyl',q+.05,.05,'D5 E5 F#5 G5 A5 B5 C#6',46,2,.05)
z=S['3b']+.04; e=.19; line('tuba',z,e,'D2 1,A1 1,D2 1,A1 1,D2 1,A1 1,D2 1.6',68,.7); line('fag',z,e,'F#3 .5,A3 .5,F#3 1,E3 .5,G3 .5,E3 1,F#3 .5,A3 .5,F#3 1,D3 1.4',58,.7); [ch('pizz',z+(i+.5)*e,'F#3 A3 D4' if i%4<2 else 'E3 G3 C#4',.1,42) for i in range(6)]
# --- 4  Mittwoch (E-Dur), ein Fisch.  Ein Pinguin ---
z=S['4']+.03; q=W('4',3)-.16; e=E1(z,q,4); pk(z,e,O1.replace('G4 1','G4 .8'),P1,1.,(('klar',62),('uku',52),('xyl',48)),0,28,4); ch('pizz',q+.02,'E3 B3 E4 G#4',.18,70); line('mute',q+.24,.15,'E4 1,D#4 1,D4 1,C#4 1.8',62,.9)
z=S['4b']+.05; e=E1(z,S['4c']-.04,6); bossa(z,e,[(2,'A2','E3','E3 A3 C4'),(2,'D3','A2','F3 A3 D4'),(2,'E3','B2','E3 G#3 B3')],.86,20); line('klar',z,e,'E4 .5,A4 .5,C5 .5,B4 .5,A4 1,F4 1,G#4 .5,F4 .5,E4 .9',50,.8); line('pizz',z,e,'E5 .5,A5 .5,C6 .5,B5 .5,A5 1,F5 1,G#5 .5,F5 .5,E5 .9',32,.5)
z=S['4c']+.04; q=EN('4c')+.24; e=E1(z,q,4); bossa(z,e,[(2,'A2','E3','E3 A3 C4'),(2,'E3','B2','E3 G#3 B3')],.80,18); line('klar',z,e,'C5 .5,B4 .5,A4 1,G#4 1.8',46,.8); q=EN('4c')+.34; n('tuba',q+.24,'A1',.3,64); n('pizz',q+.24,'A2',.16,54)
# --- 5  heute bleibe ich am Boden ---
z=S['5']+.04; e=E1(z,S['5b']-.06,12); schleich(z,e,'A2 E3 A2 C3 B2 E3 G#2 B2 A2 C3 E3 E2',56); line('fag',z,e,'A3 1.5,C4 .5,B3 1.5,G#3 .5,A3 1,E3 1,F3 1,E3 1,C4 1,B3 1,A3 1.7',52,.82)
for i,(k,lo,c,m) in enumerate((('5b','A2','E3 A3 C4','A4 1,G#4 1,G4 1'),('5b.2','D3','F3 A3 D4','D5 1,C#5 1,C5 1'),('5b.4','E3','E3 G#3 B3','E5 1,D#5 1,D5 1'))): q=S[k]+.02; ch('pizz',q,lo+' '+c,.18,70); n('tuba',q,P(lo)-12,.2,62); line('klar',q+.16,.12,m,48,.7)
z=S['5c']+.03; q=S['5d']-.05; e=E1(z,q,8); trab(z,e,8,'C2','G2',72,30); line('brass',z,e,'C4 .5,C4 .5,E4 .5,G4 .5,A4 .5,G4 .5,E4 1,C4 .5,D4 .5,E4 .5,G4 .5,E4 1,C4 .8',62,.72); line('uku',z,e,'C5 .5,E5 .5,G5 .5,E5 .5,C5 .5,E5 .5,G5 .5,E5 .5,C5 .5,E5 .5,G5 .5,E5 .5,C5 .5,E5 .5,G5 .5',36,.6)
q=S['5d']+.02; treffer(q,'F#1','C3 E3 A3 D#4',82,.18); q=EN('5d')+.12; [(n('tuba',q+.17*i,p,.15,66),n('pizz',q+.17*i,P(p)+12,.12,50)) for i,p in enumerate(('E2','D2','C2'))]
# --- 6  abonnieren, dann packt sie auch deinen ---
z=S['6']+.04; q=(W('6',5) if len(L['6']['words'])>5 else EN('6')-.6)+.10; e=E1(z,q,4); line('box',z,e,O1.replace('G4 1','G4 .8'),46,.9,12); line('klar',z,e,O1.replace('G4 1','G4 .8'),48,.86); polka(z,e,[(nb,)+c for nb,c in P1],.86,0,0,20); treffer(q,'C2','E3 G3 C4 E4',92,.22); dr(q,49,52); e=E1(q+.02,S['6b']-.05,3); tutti(q+.02,e,'G4 .5,E4 .5,C5 1,E5 .9',[(3,C_)],.80)
z=S['6b']+.03; q=W('6b',3)-.04; e=E1(z,q,2); schleich(z,e/2,'C3 E3 G3 B3',52); treffer(q,'G2','F3 G3 B3 D4',72,.16); q=S['6b.4']+.03; ch('trem',q,'D3 F3 Ab3',S['7']-q-.12,36); n('cello',q,'D2',S['7']-q-.15,44); n('bass',q,'D1',S['7']-q-.15,44); ch('chor',q+.4,'D3 Ab3',S['7']-q-.55,34); n('pauke',q,'D2',.9,60)
# --- 7  drei Uhr.  Und es passiert... nichts ---
z=S['7.5']+.10; line('pizz',z,.21,'G4 1,E4 1,C4 1,G3 1',46,.5); line('klar',z+.86,.20,'C5 1,D5 .5,E5 .5,D5 1,C5 1.4',48,.86); ch('flaeche',z+.86,'E3 G3 C4',1.05,24)
# --- 8  du hast dich geirrt!  9  das Flugzeug sprang nicht an ---
z=S['8']+.03; q=S['9']-.12; e=E1(z,q,8); tutti(z,e,O3+','+O4.replace('C5 2','C5 1.7'),P3+P4,.92); rahm(q-1.9*e,52,'C7')
z=S['9']+.05; ch('flaeche',z,'F3 A3 C4',S['9.5']-z-.05,30); line('klar',z+.08,.26,'A4 1,G4 .5,F4 .5,G4 1.6',44,.92); z=S['9.5']+.02; ost(z,z+.58,7,'G3 B3 D4 F4 G4 B4 D5',46,5.,None,('pizz','ens')); q=z+.62; line('tuba',q+.30,.21,'G2 1,F#2 1,F2 1,E2 1,D#2 2.2',70,.9); line('mute',q+.30,.21,'B3 1,A#3 1,A3 1,G#3 1,G3 2.2',58,.94)
# --- 10  WAS? ---
q=EN('10')+.06; ch('trem',q,'G3 B3 F4',max(.3,S['11r']-q-.02),46); [n('harfe',q+.045*i,p,.3,40+2*i) for i,p in enumerate(('G3','B3','D4','F4','G4','B4','D5','F5','G5'))]
# --- 11  so war es wirklich: Montag, Dienstag, Mittwoch noch einmal, jetzt zaertlich ---
for k,b_,tr in (('11r',S['11s'],0),('11s',S['11p'],2),('11p',S['12v'],4)):
    z=S[k]+.04; e=E1(z,b_-.05,4); warmt(z,e,O1.replace('G4 1','G4 .95'),P1,tr,54+tr,40+tr,1,0); line('box',z,e,O1.replace('G4 1','G4 .9'),40,1.,12+tr)
# --- 12/13  ich wollte nur, dass du mich noch brauchst ---
z=S['12v']+.06; q=S['13']-.05; e=E1(z,q,8); warm(z,e,'C5 1,B4 .5,A4 .5,G4 2,A4 .5,B4 .5,C5 1,B4 1.9',[(2,AM),(2,C_),(2,F_),(2,G7)],44,32,0,0)
z=S['13']+.05; q=S['13b']-.03; e=E1(z,q,4); warm(z,e,O1,P1,46,34,0,0); z=S['13b']+.03; q=S['13c']-.02; e=E1(z,q,4); warm(z,e,'A4 .5,C5 .5,E5 1,D5 .5,C5 .5,B4 1',[(2,AM),(1,F_),(1,G7)],48,38,1,0); z=S['13c']+.03; q=S['14']-.08; e=E1(z,q,3); warm(z,e,'E5 .5,D5 .5,C5 1.9',[(1,G7),(2,C_)],48,38,1,0); line('cel',z+.62,.09,'E6 1,G6 1,C7 3',40,1.)
# --- 14  am naechsten Morgen: vergessen ---
z=S['14']+.04; q=S['14.4']+.60; e=E1(z,q,8); pk(z,e,O1+','+O2,P1+P2,.88,(('uku',54),('floete',48)),0,22); lauf('floete',S['14.4']+.64,.035,'B5 A5 G5 F5 E5 D5 C5 B4',46,-1,.05); z=S['14.4']+1.02; line('pizz',z,.22,'G3 1,B3 1,D4 1,F4 1',46,.5); line('fag',z,.22,'G2 1,B2 1,D3 1,F3 2',46,.7)
# --- 15  Oma?  Kannst du mir helfen? ---
z=S['15']+.05; q=S['15b']-.06; e=E1(z,q,4); line('box',z,e,'E5 .5,D5 .5,C5 1,B4 .5,C5 .5,D5 .9',46,1.); ch('flaeche',z,'E3 G3 C4',2*e,28); ch('flaeche',z+2*e,'F3 G3 B3',1.95*e,28)
z=S['15b']+.02; q=S['15c']-.02; e=E1(z,q,4); tutti(z,e,O3.replace('E5 1','E5 .9'),P3,.86); z=S['15c']+.03; q=S['16']-.05; e=E1(z,q,4); warm(z,e,'D5 .5,B4 .5,G4 .5,B4 .5,C5 1.95',P4,56,44,1,1)
# --- 16  das Flugzeug reparieren, und los ---
z=S['16']+.03; q=S['16f']-.02; e=E1(z,q,8); pk(z,e,O1+','+O2,P1+P2,1.,(('klar',58),('xyl',52),('uku',46)),0,32); wirbel(q-.5,'G2',9,.055,34,5)
z=q+.03; b_=S['17']-.03; e=E1(z,b_,4); tutti(z,e,O3.replace('E5 1','E5 .9'),P3,1.02); dr(z,49,60); z=S['17']+.02; q=EN('17')-.02; e=E1(z,q,4); warm(z,e,'D5 .5,B4 .5,G4 .5,B4 .5,D5 1.7',[(2,G7),(2,G7)],44,34,0,0)
q=EN('17')+.05; ch('trem',q,'F3 B3 D4',max(.3,S['18']-q+.02),36); n('tuba',q,'G1',.4,66); z=S['18']+.04; [n('pizz',z+.24*i,p,.14,54) for i,p in enumerate(('G3','G3','A3','B3'))]
# --- 18p  der Pinguin.  Das Thema fliegt davon, der letzte Akkord bleibt offen und fuehrt zum Anfang zurueck ---
z=S['18p']+.02; q=END-.66; e=E1(z,q,12); tutti(z,e,O1+','+O2+','+O3,P1+P2+P3,1.0); polka(z,e,[(nb,)+c for nb,c in P1+P2+P3],.9,0,0,26); dr(z,49,60); ost(q+.02,END-.08,6,'G3 B3 D4 F4 G4 B4',60,5.,'G2',('ens','pizz')); lauf('harfe',q+.02,.05,'G3 B3 D4 F4 G4 B4 D5 F5 G5 B5',44,3,.2)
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
