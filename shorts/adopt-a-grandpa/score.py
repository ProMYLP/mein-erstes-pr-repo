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


# Das Thema ist der Umzugs-Marsch von damals (B-Dur).  M1 und M2 bleiben offen.  Im Umzug bricht M3 mitten im letzten Ton ab.  Erst bei der Umarmung geht es genau dort weiter, und M4 landet auf dem Stempel ZU HAUSE
M1='F4 .75,F4 .25,Bb4 1,D5 1,C5 .5,Bb4 .5'; M2='C5 .75,C5 .25,D5 .5,C5 .5,A4 2'; M3='Eb5 .75,D5 .25,C5 .5,Bb4 .5,D5 1,F5 1'; M4='Eb5 .5,C5 .5,A4 .5,C5 .5,Bb4 2'
BB_,F7_,EB_,GM_,CM_,DM_=('Bb2','F2','Bb3 D4 F4'),('F2','C3','A3 C4 Eb4'),('Eb2','Bb2','G3 Bb3 Eb4'),('G2','D3','G3 Bb3 D4'),('C3','G2','G3 C4 Eb4'),('D3','A2','F3 A3 D4')
Q1=[(4,BB_)]; Q2=[(4,F7_)]; Q3=[(2,EB_),(2,BB_)]; Q4=[(2,F7_),(2,BB_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
    polka(a,e,tb([(nb,)+c for nb,c in bars],tr) if tr else [(nb,)+c for nb,c in bars],v,pad,0,tick)
def marsch(a,e,mel,bars,v=1.,tr=0,trom=1):                                            # die ganze Kapelle: Melodie, hohe Pfeifen, Tuba, Nachschlag, kleine und grosse Trommel
    line('brass',a,e,mel,84*v,.88,tr); line('pfeif',a,e,mel,56*v,.84,tr+12); line('klar',a,e,mel,60*v,.86,tr+12); line('ens',a,e,mel,56*v,.92,tr); k=0
    for nb,(lo,l2,c) in bars:
        for i in range(int(nb)):
            q=a+(k+i)*e; n('tuba',q,(lo,l2)[i%2],e*.62,80*v); n('bass',q,(lo,l2)[i%2],e*.6,60*v); ch('ens',q+e/2,c,e*.36,52*v); ch('honk',q+e/2,c,e*.3,30*v)
            if trom: dr(q,KICK if i%2==0 else SNARE,72*v); [dr(q+e*j/4,SNARE,(30+6*j)*v) for j in (2,3)]; dr(q+e/2,HAT,30*v)
        k+=nb
def allein(a,e,mel,v=50,s_='klar',tr=0): line(s_,a,e,mel,v,.98,tr)
def weich(q,d,lo,c,v=30,ens=0): ch('flaeche',q,c,d*1.02,v); n('cello',q,lo,d*.98,v+8); ch('ens',q,c,d*1.02,v+ens) if ens else None
# --- 1  der Laden voller Opas ---
z=.10; e=E1(z,S['1b']-.10,8); pk(z,e,M1+','+M2,Q1+Q2,1.02,(('klar',62),('uku',56),('xyl',48)),0,32); ch('pizz',S['1.9']+.18,'Bb2 F3',.14,60)
a=W('1b',2); b=W('1b',4)+.30; [(n('pizz',a+(b-a)*i/14,p,.10,46+2*i),n('xyl',a+(b-a)*i/14,P(p)+12,.10,36+2*i)) for i,p in enumerate('F4 Eb4 D4 C4 Bb3 A3 G3 F3 Eb3 D3 C3 Bb2 A2 G2'.split(),1)]
q=b; treffer(q,'F1','F3 A3 C4',72,.2); z=q+.24; e=E1(z,S['2']-.10,4); line('mute',z,e,'D4 1,Db4 1,C4 1.8',58,.8); [n('tuba',z+i*e,('Bb2','A2','F2')[i],e*.7,62) for i in range(3)]
# --- 2  kleine Schilder ---
z=S['2']+.05; e=E1(z,S['2.6']-.02,2); pk(z,e,'F4 .5,Bb4 .5,D5 .5,F5 .4',[(2,BB_)],.94,(('klar',56),('uku',54)),0,26)
z=S['2.6']+.02; e=E1(z,S['2.9']-.03,4); [n('tuba',z+i*e,('G2','D2','C3','F2')[i],e*.5,66) for i in range(4)]; line('fag',z,e,'G3 .5,Bb3 .25,D4 .25,G4 .5,D4 .5,Eb4 .5,C4 .25,A3 .25,F3 .8',62,.6); line('xyl',z,e,'G4 .5,Bb4 .25,D5 .25,G5 .5,D5 .5,Eb5 .5,C5 .25,A4 .25,F4 .8',50,.5); [ch('pizz',z+(i+.5)*e,('G3 Bb3 D4','G3 C4 Eb4')[i//2],.1,42) for i in range(4)]
z=S['2.9']+.02; e=E1(z,S['2.12']-.02,2); pk(z,e,'D5 .5,Bb4 .5,F5 .5,D5 .4',[(2,BB_)],.96,(('klar',58),('uku',52)),0,28)
z=S['2.12']+.04; e=E1(z,S['2b']-.16,3); line('box',z,e,'F4 1,D4 .5,C4 .5,Bb3 .9',50,1.,12); [n('fag',z+i*e,('Bb2','F2','Bb2')[i],e*.8,44) for i in range(3)]; weich(z,2.9*e,'Bb2','F3 Bb3 D4',24)
z=S['2b']+.06; q=W('2b',3)-.04; ch('pizz',z,'F3 A3 C4',.14,40); z=q+.30; e=E1(z,S['3']-.10,4); allein(z,e,'D4 .75,D4 .25,G4 1,Bb4 1.9',50); weich(z,3.9*e,'G2','G3 Bb3 D4',30)
# --- 3  ein bisschen kaputt ---
z=S['3']+.05; e=E1(z,S['3.4']-.03,4); bossa(z,e,[(2,'Eb3','Bb2','G3 Bb3 D4'),(2,'F3','C3','A3 C4 Eb4')],.84,20); line('klar',z,e,'Bb4 .5,D5 .5,C5 .5,Bb4 .5,A4 .5,C5 .5,Eb5 .8',50,.8)
q=W('3',8)+.02; z=S['3.4']+.03; e=E1(z,q-.04,3); [n('pizz',z+i*e,p,.1,50) for i,p in enumerate(('F3','A3','C4'))]; treffer(q+.09,'F1','F3 A3 Eb4',84,.18); z=q+.42; n('tuba',z,'D2',.16,66); n('tuba',z+.20,'Bb1',.22,66)
z=S['3z']+.03; e=E1(z,S['4']-.05,2); pk(z,e,'F4 .5,Bb4 .5,D5 .5,C5 .4',[(2,BB_)],.86,(('klar',52),('uku',50)),0,22)
# --- 4  jeden Tag dieselbe Geschichte ---
t_=[S['4']+.04,W('4',2)-.05,W('4',5)-.05]; u_=[t_[1]-.03,t_[2]-.03,S['4b']-.05]
for i in range(2): e=(u_[i]-t_[i])/2; line('uku',t_[i],e,'F4 .75,F4 .25,Bb4 .9',(60,52)[i],.6); line('klar',t_[i],e,'F4 .75,F4 .25,Bb4 .9',(56,46)[i],.8); n('tuba',t_[i],'Bb2',e*.6,60); ch('pizz',t_[i]+e,'Bb3 D4 F4',.12,46)
z=t_[2]; e=E1(z,u_[2],4); line('fag',z,e,'F3 .75,F3 .25,Bb3 1,D4 1,C4 .5,Bb3 .4',54,.8); [n('tuba',z+i*e,('Bb2','F2')[i%2],e*.5,54) for i in range(4)]; ch('pizz',z+e,'Bb3 D4 F4',.1,38); ch('pizz',z+3*e,'Bb3 D4 F4',.1,34)
z=S['4b']+.12; e=E1(z,S['5']-.10,8); line('box',z,e,M1+','+M2,46,1.,0); [n('fag',z+i*e,('Bb2','F2')[(i//2)%2] if i<4 else 'F2',e*1.6,44) for i in range(0,8,2)]; [ch('pizz',z+(2*i+1)*e,('Bb3 D4 F4','A3 C4 Eb4')[i//2],.1,34) for i in range(4)]
# --- 5  ein Teller zu viel ---
z=S['5']+.05; q=W('5',3)+.05; e=E1(z,q-.02,2); bossa(z,e,[(2,'Eb3','Bb2','G3 Bb3 D4')],.8,18); ch('pizz',q,'F2 F3 C4',.14,56)
for i,(q,p) in enumerate(((W('5',4)+.05,'D5'),(W('5',5)+.05,'F5'),(W('5',6)+.05,'E5'))): n('cel',q,p,.3+.5*(i==2),50); n('pizz',q,P(p)-12,.14,52); n('klar',q,P(p)-12,(.16,.16,.5)[i],50)
z=W('5',6)+.62; e=E1(z,S['6']-.16,3); line('fag',z,e,'E3 1,Eb3 1,D3 .9',46,.8); ch('flaeche',z,'G3 Bb3 E4',.92*e,24)
# --- 6  jede Nacht zurueck ---
z=S['6']+.08; e=E1(z,S['6.9']-.02,4); allein(z,e,M1,54); [n('pizz',z+i*e,('Bb2','F2')[i%2],.2,46) for i in range(4)]; weich(z,4*e,'Bb2','F3 Bb3 D4',26)
z=S['6.9']; e=E1(z,S['6b']-.10,4); allein(z,e,M2,52); weich(z,3.9*e,'F2','A3 C4 Eb4',28); [n('pizz',z+i*e,('F2','C3')[i%2],.2,40) for i in range(2)]
z=S['6b']+.06; q=W('6b',5)+.10; weich(z,q-.32-z,'G2','D3 G3 Bb3',30); line('piano',z,E1(z,q-.40,3),'D4 1,Bb3 1,G3 .9',46,1.)
[n('piano',q,p,1.7,60) for p in ('G1','G2')]; z=q+.34; e=E1(z,S['7']-.06,4); allein(z,e,'D4 1.5,C4 .5,A3 1.9',50); weich(z,2*e,'G2','G3 Bb3 D4',28); weich(z+2*e,1.9*e,'F2','F3 A3 C4',28)
# --- 7  ich warte genau hier ---
z=S['7']+.08; weich(z,S['7b']-z-.02,'Eb2','G3 Bb3 D4',26); n('box',EN('7')+.10,'D5',.9,38); n('box',EN('7')+.42,'Bb4',.9,34)
z=S['7b']+.10; e=E1(z,S['8']-.34,8); thB(z,e,M1+','+M2,[(2,'Bb2','Bb3 D4 F4'),(2,'G2','Bb3 D4 G4'),(2,'C3','G3 C4 Eb4'),(2,'F2','A3 C4 Eb4')],44,28); line('box',z,e,M1+','+M2,34,1.,12)
# --- 8  der Umzug: M1 von weitem, M3 mit der ganzen Kapelle, und dann nichts mehr ---
e=.2417*2; z=S['8.7']-4*e; [dr(z-e+e*i/6,SNARE,18+5*i) for i in range(6)]; marsch(z,e,M1,Q1,.70,0,1); q=W('8',15); marsch(S['8.7'],e,'Eb5 .75,D5 .25,C5 .5,Bb4 .5,D5 1,F5 .66',[(2,EB_),(1.7,BB_)],1.0,0,1); dr(S['8.7'],49,70); ch('brass',S['8.7'],'G3 Bb3 Eb4',.5,70)
n('piano',q+.10,'D2',2.,44); n('piano',q+.10,'D1',2.,40)
z=W('8b',3)-.02; [n('piano',z,p,2.,54) for p in ('G1','G2','D3')]; e=E1(z+.30,S['9']-.12,4); allein(z+.30,e,'D5 1,C5 1,Bb4 1,G4 .9',44); weich(z,S['9']-.10-z,'G2','G3 Bb3 D4',30)
# --- 9  er wuerde gern abonnieren ---
z=S['9']+.05; q=W('9',9)+.02; e=E1(z,q-.05,8); schleich(z,e,'Bb3 F4 A3 F4 Bb3 F4 C4 F4',50,'D5 Bb4'); line('fag',z,e,'Bb2 1,F2 1,Bb2 1,F2 1,G2 1,D2 1,F2 1,F2 .8',48,.6); tada(q+.12,0,56); z=q+.55; e=E1(z,S['10']-.06,4) if S['10']-z>.7 else .2; line('klar',z,e,'F5 .5,D5 .5,Bb4 .5,D5 .5,F5 .8',54,.7); [n('tuba',z+i*e,('Bb2','F2')[i%2],e*.6,60) for i in range(3)]
# --- 10  ich habe mitgewartet ---
z=S['10']+.40; e=E1(z,S['10b']-.08,4); line('fag',z,e,'F3 .75,F3 .25,Bb3 1,D4 1,C4 .5,Bb3 .4',54,.72); line('klar',z,e,'D4 .75,D4 .25,F4 1,Bb4 1,A4 .5,F4 .4',46,.72); [n('pizz',z+i*e,('Bb2','F2')[i%2],.14,50) for i in range(4)]
z=S['10b']+.05; e=E1(z,S['10c']-.03,4); ch('harfe',z,'Eb4 G4 Bb4 D5',1.4,46,.04); bossa(z,e,[(2,'Eb3','Bb2','G3 Bb3 D4'),(2,'F3','C3','A3 C4 Eb4')],.80,18); line('floete',z,e,'D5 .5,Eb5 .5,D5 .5,Bb4 .5,C5 .5,D5 .5,Eb5 .7',46,.85)
q=S['10c']+.10; ch('pizz',q,'E3 Bb3 Db4',.16,66); n('tuba',q,'C2',.16,66); n('tuba',q+.36,'F1',.26,62); n('fag',q+.36,'F2',.26,50)
# --- 11  Gesichter aus Rosinen ---
z=S['11']+.06; e=E1(z,S['11.9']-.02,8); thB(z,e,'F4 .75,F4 .25,Bb4 1,D5 1,C5 .5,Bb4 .5,G4 .75,A4 .25,Bb4 1,C5 1,A4 .9',[(2,'Bb2','Bb3 D4 F4'),(2,'G2','G3 Bb3 D4'),(2,'Eb2','G3 Bb3 Eb4'),(2,'F2','A3 C4 Eb4')],50,30); line('klar',z,e,'F4 .75,F4 .25,Bb4 1,D5 1,C5 .5,Bb4 .5,G4 .75,A4 .25,Bb4 1,C5 1,A4 .9',42,.95)
q=S['11.9']; n('cel',q,'D5',.3,48); n('pizz',q,'D4',.14,54); z=q+.30; w=W('11',13)-.05; e=E1(z,w-.05,3); [n('pizz',z+i*e,p,.10,44+3*i) for i,p in enumerate(('F3','G3','A3'))]; [n('tuba',w,p,.42,80) for p in ('Bb1',)]; ch('pizz',w,'Bb2 F3 Bb3 D4',.2,70); n('honk',w+.02,'Bb2',.34,50); ch('cel',w+.04,'F5 Bb5',.5,44); z=w+.62; line('klar',z,.2,'D5 1,C5 1,Bb4 2.5',46,.85); n('fag',z+.4,'Bb2',.5,44)
# --- 12  das Broetchen in meiner Hand ---
z=S['12']+.06; ch('trem',z,'D4 G4',S['12.4']+.40-z,28); q=S['12.4']+.44; [n('piano',q,p,2.4,50) for p in ('G1','G2')]; ch('trem',q,'G3 Bb3 D4',S['12b']-q-.05,32); line('cel',q+.10,.40,'D5 .75,D5 .25,G5 1,Bb5 2',48,1.)
z=S['12b']+.02; q=W('12b',3)-.10; ch('trem',z,'G3 C4 Eb4',q-z,34); ch('trem',q,'A3 C4 Eb4',S['12c']-q,38); n('cello',z,'C3',q-z,40); n('cello',q,'F2',S['12c']-q,44); [n('pauke',q+.17*i,'F2',.12,24+3*i) for i in range(8)]
q=S['12c']+.02; lauf('harfe',q,.05,'F3 A3 C4 Eb4 F4 A4 C5 Eb5 F5 A5 C6',44,1.5,.22); ch('ens',q,'A3 C4 Eb4 F4',.74,48); ch('ens',q+.78,'Bb3 D4 F4 Bb4',.42,58); ch('flaeche',q+.78,'Bb3 D4 F4',.42,44); n('cello',q+.78,'Bb2',.4,52); n('glock',q+.78,'D6',.7,42)
# --- 13  der Baecker ---
z=S['13']+.05; b_=[W('13',5)-.05,W('13',6)+.18,W('13',7)+.20]; e=E1(z,b_[0]-.04,4); pk(z,e,M1,Q1,.86,(('xyl',50),('pfeif',46)),24,22,0)
for i,(q,lo,c) in enumerate(((b_[0],'C3','C4 Eb4 G4'),(b_[1],'D3','D4 F4 A4'),(b_[2],'Eb2','Eb4 G4 Bb4'))): ch('brass',q,c,.24+.2*(i==2),62+5*i); ch('pizz',q,c,.16,60); n('tuba',q,lo,.22,64); n('pauke',q,lo,.4,54+6*i); dr(q,SNARE,40+6*i)
z=b_[2]+.36; e=E1(z,S['13.10']-.04,4); line('ens',z,e,'Bb4 1,G4 1,A4 1,C5 .9',50,.96); weich(z,2*e,'Eb2','G3 Bb3 Eb4',34); weich(z+2*e,1.9*e,'F2','A3 C4 Eb4',34)
z=S['13.10']+.04; e=E1(z,S['14']-.12,8); mel='G4 1,Bb4 1,D5 1,C5 .5,Bb4 .5,A4 2,F4 1.8'; line('ens',z,e,mel,50,.99); thB(z,e,mel,[(2,'G2','G3 Bb3 D4'),(2,'Eb2','G3 Bb3 Eb4'),(2,'F2','A3 C4 F4'),(2,'D3','A3 D4 F4')],46,30,1)
# --- 14  beide Seiten derselben Strasse: einer fragt, einer antwortet ---
z=S['14']+.04; e=E1(z,S['14.4']-.02,2); allein(z,e,'F4 .75,F4 .25,Bb4 .95',54); weich(z,2*e,'Bb2','F3 Bb3 D4',28)
z=S['14.4']+.02; e=E1(z,S['14.9']-.04,4); allein(z,e,'D4 1,C4 .5,Bb3 .5,F3 .75,F3 .25,Bb3 .95',54,'fag'); weich(z,4*e,'G2','G3 Bb3 D4',28)
z=S['14.9']; e=E1(z,S['14y']-.05,4); allein(z,e,M2,56); allein(z,e,'A3 .75,A3 .25,C4 .5,A3 .5,F3 2',52,'fag'); [ch(s_,z,'F3 A3 C4 Eb4',4*e,v) for s_,v in (('flaeche',38),('ens',36),('chor',34))]; n('cello',z,'F2',4*e,46); [n('harfe',z+i*e/2,p,1.6,38+i) for i,p in enumerate('F3 A3 C4 Eb4 F4 A4 C5 Eb5'.split())]
z=S['14y']+.02; k=12; e=E1(z,S['15']-.04,k); trab(z,e,k,'F2','F2',74,36,1); line('brass',z,e,'F4 1,F4 .5,G4 .5,A4 1,F4 .5,A4 .5,C5 1,A4 .5,C5 .5,Eb5 1,C5 .5,Eb5 .5,F5 1,Eb5 1,F5 1,A5 .8',74,.8); line('ens',z,e,'F4 1,F4 .5,G4 .5,A4 1,F4 .5,A4 .5,C5 1,A4 .5,C5 .5,Eb5 1,C5 .5,Eb5 .5,F5 1,Eb5 1,F5 1,A5 .8',62,.86,12); [ch('ens',z+4*i*e,'A3 C4 Eb4',3.9*e,46+3*i) for i in range(3)]; wirbel(z+8*e,'F2',8,e/2,40,3)
# --- 15  du kommst spaet, Tommy ---
z=S['15']+.02; n('ens',z,'F5',S['15y']-.14-z,30); n('flaeche',z,'F4',S['15y']-.14-z,28)
z=S['15y']+.30; n('piano',z,'F4',.6,42); n('piano',z+.34,'A4',.8,40); z=S['15b']+.02; ch('flaeche',z,'F3 Bb3 C4 F4',S['15z']+.20-z,32); ch('ens',z,'F3 Bb3 C4',S['15z']+.20-z,26); n('cello',z,'F2',S['15z']+.20-z,40)
z=S['15z']+.28; e=E1(z,S['16']-.0,4); [n('pauke',z-.30+.05*i,'F2',.1,34+5*i) for i in range(6)]; dr(z,49,66); marsch(z,e,M3,Q3,.88,0,0); ch('chor',z,'Eb4 G4 Bb4',2*e,58); ch('chor',z+2*e,'F4 Bb4 D5',2*e,60); ch('flaeche',z,'G3 Bb3 Eb4',2*e,56); ch('flaeche',z+2*e,'F3 Bb3 D4',2*e,56); n('pauke',z,'Eb2',1.,74); n('pauke',z+2*e,'Bb1',1.,70); rahm(z+.02,48,'G6')
# --- 16  zurueckgegeben: der letzte Ton ist der Stempel ZU HAUSE ---
z=S['16']; q=W('16',6)+.06; e=E1(z,q,4); line('piano',z,e,'Eb5 1,C5 1,A4 1,C5 .95',54,1.); line('ens',z,e,'Eb5 1,C5 1,A4 1,C5 .95',52,.99); weich(z,2*e,'C3','G3 C4 Eb4',38,4); weich(z+2*e,2*e,'F2','A3 C4 Eb4',38,4)
[ch(s_,q,c,1.2,v) for s_,c,v in (('piano','Bb2 F3 Bb3 D4 Bb4',62),('ens','Bb3 D4 F4 Bb4',54),('flaeche','Bb3 D4 F4',44),('brass','Bb3 D4 F4',46),('chor','Bb3 D4 F4',42))]; n('cello',q,'Bb2',1.2,54); n('pauke',q,'Bb1',.8,62); lauf('harfe',q+.04,.05,'Bb3 D4 F4 Bb4 D5 F5 Bb5 D6',44,1.5,1.2); rahm(q+.06,54,'D7')
z=S['16z']+.02; e=E1(z,S['17']-.06,3); allein(z,e,'Bb4 1,A4 .5,F4 1.3',42)
# --- 17  still.  Dann klopft es ---
q=S['17z']+.98; n('cel',q,'F5',.4,40); n('cel',q+.16,'A5',.6,40)
# --- 18  ein Teller zu viel ---
z=S['18']+.06; e=E1(z,S['18z']-.04,4); thB(z,e,'F4 .75,F4 .25,Bb4 1,D5 1,C5 .5,Bb4 .4',[(2,'Bb2','Bb3 D4 F4'),(2,'G2','Bb3 D4 G4')],52,34,1); line('box',z,e,M1,42,1.,12)
z=S['18z']; e=E1(z,S['19']-.02,4); marsch(z,e,M2,Q2,.86,0,1); dr(z,49,54)
# --- 19  und diesmal war es meiner ---
z=S['19']+.03; q=W('19',5)+.02; e=E1(z,q,3); line('ens',z,e,'Eb5 1,D5 .5,C5 .5,Bb4 .98',52,.99); line('piano',z,e,'Eb5 1,D5 .5,C5 .5,Bb4 .98',48,1.); weich(z,2.98*e,'Eb2','G3 Bb3 Eb4',38,4)
z=q; c=S['20']-.02; e=E1(z,c,6); line('ens',z,e,'D5 1,F5 1.98,Eb5 .5,C5 .5,A4 1,C5 .98',58,.99); line('piano',z,e,'D5 1,F5 1.98,Eb5 .5,C5 .5,A4 1,C5 .98',50,1.); weich(z,3*e,'D3','F3 Bb3 D4',40,6); weich(z+3*e,3*e,'F2','A3 C4 Eb4',40,6); lauf('harfe',z+.04,.06,'D4 F4 Bb4 D5 F5 Bb5',42,1.5,.40); rahm(z+.30,42,'F6')
# --- 20  und jetzt erzaehlt er von mir ---
z=S['20']+.02; e=E1(z,EN('20')+.10,8); pk(z,e,M1+','+M3,Q1+Q3,.84,(('klar',52),('uku',50),('box',44)),30,16); ch('flaeche',z,'Bb3 D4 F4',4*e,30)
q=S['20z']+.50; z=q+.06; [n('tuba',z+.10*i,p,.16,58-4*i) for i,p in enumerate(('Bb2','G2','Eb2','C2','A1'))]; z=q+.80; e=E1(z,END-.12,8); line('box',z,e,'Eb5 1,C5 1,A4 1,C5 1,Bb4 2,A4 1,C5 .9',44,1.); weich(z,4*e,'F2','A3 C4 Eb4',26); weich(z+4*e,2*e,'Bb2','F3 Bb3 D4',26); weich(z+6*e,1.9*e,'F2','A3 C4 Eb4',26); line('fag',z,e,'F2 4,Bb2 2,F2 1.9',38,.9)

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
