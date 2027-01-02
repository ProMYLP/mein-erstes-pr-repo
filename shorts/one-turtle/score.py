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


# Das Thema: Schritt fuer Schritt ueber die Strasse (F-Dur)
T1='C4 .5,F4 .5,A4 1,G4 .5,E4 .5,G4 1'; T2='D5 .5,C5 .5,A4 1,C5 .5,A4 .5,G4 1'; T3='C4 .5,F4 .5,A4 1,C5 .5,D5 .5,F5 1'; T4='E5 .5,D5 .5,C5 .5,G4 .5,F4 2'
F_,C7,BB,DM,GM=('F2','C3','F3 A3 C4'),('C3','G2','E3 G3 Bb3'),('Bb2','F2','F3 Bb3 D4'),('D3','A2','F3 A3 D4'),('G2','D3','G3 Bb3 D4')
Q1=[(2,F_),(2,C7)]; Q2=[(1,BB),(1,F_),(2,C7)]; Q3=[(2,F_),(2,DM)]; Q4=[(2,C7),(2,F_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba','fag','mute') else .5,tr)
    polka(a,e,tb([(nb,)+c for nb,c in bars],tr) if tr else [(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
def tutti(a,e,mel,bars,v=1.,tr=12):
    line('brass',a,e,mel,84*v,.88); line('ens',a,e,mel,68*v,.94,tr); line('pfeif',a,e,mel,54*v,.86,tr); line('xyl',a,e,mel,48*v,.45,tr); trab(a,e,int(sum(nb for nb,c in bars)),'F2','C2',78*v,36,0); k=0
    for nb,(lo,l2,c) in bars: ch('ens',a+k*e,c,nb*e*.95,50*v); ch('chor',a+k*e,c,nb*e*.95,44*v); k+=nb
# --- 1  STOPP ---
treffer(.12,'F1','F3 A3 C4 F4',86,.24); dr(.12,49,54); z=.42; e=E1(z,S['1.9']-.04,8); pk(z,e,T1+','+T2,Q1+Q2,1.02,(('klar',60),('xyl',52),('tuba',0)),0,32); [n('tuba',z+i*e,('F2','C2')[i%2],e*.7,66) for i in range(8)]
z=S['1.9']+.06; e=E1(z,S['2']-.08,4); [n('tuba',z+i*e,('F2','C2','D2','C2')[i],e*.55,64) for i in range(4)]; line('fag',z,e,T1.replace('G4 1','G4 .8'),54,.8,-12); line('cel',z,e,T1.replace('G4 1','G4 .8'),38,.9,12); [ch('pizz',z+(i+.5)*e,'F3 A3 C4' if i<2 else 'E3 G3 Bb3',.12,40) for i in range(4)]
# --- 2  er verkauft Sofas ---
z=S['2']+.04; q=S['2.5']-.02; e=E1(z,q,3); bossa(z,e,[(2,'G2','D3','G3 Bb3 D4'),(1,'C3','G2','E3 G3 Bb3')],.86,20); line('klar',z,e,'D5 .5,C5 .5,Bb4 .5,A4 .5,G4 .9',50,.8); treffer(q+.02,'F2','F3 A3 C4 F4',66,.18); z=q+.22; e=E1(z,S['3']-.08,6); bossa(z,e,[(2,'F2','C3','F3 A3 C4'),(2,'Bb2','F2','F3 Bb3 D4'),(2,'F2','C3','F3 A3 C4')],.88,22); line('fern',z,e,'A4 .5,C5 .5,F5 1,D5 .5,C5 .5,A4 1,C5 .5,A4 .5,F4 .9',50,.9); line('klar',z,e,'A4 .5,C5 .5,F5 1,D5 .5,C5 .5,A4 1,C5 .5,A4 .5,F4 .9',40,.86)
# --- 3  Montag: so viele Autos ---
z=S['3']+.03; q=S['3.7']-.03; k=14; e=E1(z,q,k); [n('pizz',z+i*e,p,.12,50+1.4*i) for i,p in enumerate(('D3 F3 A3 F3 '*4).split()[:k])]; [n('cel',z+(i+.5)*e,p,.12,30) for i,p in enumerate(('A5 F5 '*7).split()[:k])]; [n('bass',z+i*2*e,('D2','C2')[i%2],e*1.6,46) for i in range(7)]; ch('trem',z+.9,'D4 F4 A4',.8,34)
z=S['3.7']+.03; q=S['3.7']+.62; ost(z,q-.02,6,'D4 F4 A4 D5 F5 A5',58,6.,'D2',('ens','pizz')); treffer(q,'F1','F3 A3 C4 F4',94,.30); dr(q,49,64); dr(q,KICK,96); n('tuba',q+.52,'F2',.3,64); ch('pizz',q+.52,'F3 A3 C4',.16,50)
z=S['3b']+.05; e=E1(z,S['3c']-.10,8); [n('tuba',z+i*e,('F2','Gb2')[i%2],e*.6,66) for i in range(7)]; line('mute',z,e,'F4 .5,F4 .5,Gb4 .5,F4 .5,Eb4 1,F4 1,F4 .5,Gb4 .5,F4 .5,Eb4 .5,F4 1.5',60,.7)
z=S['3c']+.03; q=S['4']-.10; e=E1(z,q,4); warm(z,e,T1,Q1,50,34,0,0); line('floete',z,e,T1,42,.98,12)
# --- 4  Dienstag bis zum Baecker, Mittwoch bis in die naechste Stadt ---
z=S['4']+.02; q=S['4.8']-.03; e=E1(z,q,8); pk(z,e,T1+','+T2,Q1+Q2,1.04,(('klar',62),('xyl',52),('brass',46)),0,34); [n('tuba',z+i*e,('F2','C2')[i%2],e*.7,68) for i in range(8)]
z=S['4.8']+.02; q=S['4.8']+1.75; e=E1(z,q,8); pk(z,e,T1+','+T2.replace('G4 1','G4 .8'),Q1+Q2,1.06,(('pfeif',56),('xyl',56),('klar',58)),0,36,2); wirbel(q-.45,'D2',8,.055,34,6); treffer(q,'G1','G3 B3 D4 G4',86,.26); rahm(q,56,'D7'); [n('tuba',q+.30+.17*i,p,.13,64) for i,p in enumerate(('G2','A2','B2'))]
z=S['4b']+.02; q=S['5']-.06; e=E1(z,q,8); trab(z,e,8,'C2','G2',76,34); line('brass',z,e,'G4 .5,G4 .5,C5 1,E5 .5,D5 .5,C5 1,G4 .5,A4 .5,C5 1,D5 .5,B4 .5,D5 .9',74,.8); line('ens',z,e,'G4 .5,G4 .5,C5 1,E5 .5,D5 .5,C5 1,G4 .5,A4 .5,C5 1,D5 .5,B4 .5,D5 .9',58,.92,12); [ch('chor',z+i*2*e,c,2*e*.95,46) for i,c in enumerate(('C4 E4 G4','C4 E4 G4','C4 F4 A4','B3 D4 G4'))]; [ch('ens',z+i*2*e,c,2*e*.95,48) for i,c in enumerate(('C4 E4 G4','C4 E4 G4','C4 F4 A4','B3 D4 G4'))]
# --- 5  die Schule lacht.  Ist das dein Papa?  Nein ---
z=S['5']+.03; q=S['5b']-.04; e=E1(z,q,8); line('xyl',z,e,'C5 1,A4 1,D5 .5,C5 .5,A4 1,C5 .5,C5 .5,A4 1,D5 .5,C5 .5,A4 .9',58,.5); line('klar',z,e,'C5 1,A4 1,D5 .5,C5 .5,A4 1,C5 .5,C5 .5,A4 1,D5 .5,C5 .5,A4 .9',50,.8); polka(z,e,[(4,)+F_,(4,)+F_],.86,0,0,26)
z=S['5b']+.04; e=E1(z,EN('5b')-.02,6); bossa(z,e,[(2,'D3','A2','F3 A3 D4'),(2,'G2','D3','G3 Bb3 D4'),(2,'A2','E3','E3 G3 C#4')],.80,18); line('klar',z,e,'A4 .5,D5 .5,F5 .5,E5 .5,D5 1,Bb4 1,C#5 .5,Bb4 .5,A4 .9',46,.8); q=EN('5b')+.10; n('pizz',q,'A2',.2,50)
z=S['5d']+.05; line('piano',z,.30,'A4 1,F4 1,D4 1',46,1.); ch('flaeche',z,'D3 F3 A3',.84,30); n('cello',z,'D2',.84,38)
# --- 6  abonnieren, dann wird sie schneller ---
z=S['6']+.03; q=S['6.3']-.02; e=E1(z,q,4); pk(z,e,T1,Q1,.90,(('klar',54),('uku',48)),0,24); lauf('harfe',q-.22,.03,'C4 E4 G4 Bb4 C5 E5 G5',46,3,.2)
z=S['6.3']+.01; q=S['6.7']-.02; e=E1(z,q,12); trab(z,e,12,'D2','D2',96,48); line('brass',z,e,'D4 1,D4 .5,F4 .5,G4 1,F4 .5,D4 .5,A4 2,G4 .5,F4 .5,D4 1,F4 .5,G4 .5,A4 1,C5 2',88,.8); line('ens',z,e,'D4 1,D4 .5,F4 .5,G4 1,F4 .5,D4 .5,A4 2,G4 .5,F4 .5,D4 1,F4 .5,G4 .5,A4 1,C5 2',72,.86,12); [ch('ens',z+i*4*e,c,4*e*.92,60) for i,c in enumerate(('D3 F3 A3 D4','G3 Bb3 D4','A3 C4 E4'))]
z=S['6.7']+.10; n('tuba',z,'F2',.18,58); n('tuba',z+.24,'C2',.22,56)
z=S['6.9']+.02; q=W('6',10)+.12; ost(z,q-.02,5,'C4 E4 G4 Bb4 C5',50,5.,'C2',('pizz','ens')); treffer(q,'F1','F3 A3 C4 F4',94,.24); dr(q,49,58); z=q+.02; e=E1(z,S['7']-.06,4); tutti(z,e,T3.replace('F5 1','F5 .9'),Q3,.80)
# --- 7  der Buergermeister kommt ueber die Daecher ---
z=S['7']
for i in range(5): q=z+.15+.40*i; tr=i; ch('pizz',q,tp('F2 F3 A3 C4',tr*2 if i<4 else 7),.16,62+4*i); n('tuba',q,P('F2')+tr*2-(0 if i<4 else 1),.2,68+3*i); (line('brass',q+.02,.10,'C4 1,F4 1,A4 1.4',58+4*i,.8,tr*2) if i<4 else None)
treffer(z+1.76,'C2','C3 E3 G3 C4',88,.2)
z=S['7b']+.05; q=EN('7b')+.14; e=E1(z,q,8); [n('tuba',z+i*e,('C2','G1')[i%2],e*.6,66) for i in range(8)]; line('brass',z,e,'G3 .75,G3 .25,C4 1,E4 .75,D4 .25,C4 1,D4 .5,D4 .5,E4 .5,F4 .5,G4 1.6',56,.7)
z=S['7c']+.10; ch('flaeche',z,'F3 C4',1.0,26); line('piano',W('7c',0)+.0,.32,'C4 1,F4 1,A4 1,G4 2.4',44,1.); ch('flaeche',z+1.05,'E3 G3 C4',1.0,26)
# --- 8  das alte Foto: Spieluhr, dann Streicher ---
z=S['8']+.10; q=S['8.6']-.04; e=E1(z,q,4); line('box',z,e,T1,52,1.,12); line('cel',z,e,T1,34,1.,12); ch('flaeche',z,'F3 A3 C4',2*e,26); ch('flaeche',z+2*e,'E3 G3 Bb3',2*e,26)
z=S['8.6']+.02; q=S['8.15']-.04; e=E1(z,q,4); warm(z,e,T2,Q2,52,40,1,1); line('box',z,e,T2,40,1.,12)
z=S['8.15']+.02; q=S['8.22']-.04; e=E1(z,q,4); line('brass',z,e,T3.replace('F5 1','F5 .95'),50,.9); line('klar',z,e,T3.replace('F5 1','F5 .95'),48,.9); [dr(z+i*e/2,SNARE,30+(8 if i%2==0 else 0)) for i in range(8)]; [ch('pizz',z+i*e,c,.16,50) for i,c in enumerate(('F2 F3 A3 C4','C3 F3 A3','D3 F3 A3 D4','A2 F3 A3'))]; ch('flaeche',z,'F3 A3 C4',2*e,32); ch('flaeche',z+2*e,'F3 A3 D4',2*e,32)
z=S['8.22']+.03; q=S['9']-.10; e=E1(z,q,6); warm(z,e,'E5 .5,D5 .5,C5 1,A4 .5,C5 .5,Bb4 .5,G4 .5,F4 2',[(2,C7),(1,F_),(1,C7),(2,F_)],56,42,1,1); line('box',z,e,'E5 .5,D5 .5,C5 1,A4 .5,C5 .5,Bb4 .5,G4 .5,F4 2',42,1.,12)
# --- 9  das stimmt wirklich: 30 Jahre, einmal um die Welt ---
z=S['9']+.04; q=S['9.5']-.04; e=E1(z,q,5); bossa(z,e,[(2,'Bb2','F2','F3 Bb3 D4'),(3,'C3','G2','E3 G3 Bb3')],.80,18); line('klar',z,e,'D5 .5,Bb4 .5,F4 .5,Bb4 .5,C5 .5,D5 .5,E5 .5,G5 .5,E5 .9',44,.8)
z=S['9.5']+.02; q=S['9.16']-.04; e=E1(z,q,8); line('ens',z,e,T3+',E5 .5,D5 .5,C5 .5,D5 .5,E5 .5,F5 .5,G5 1',58,.98); line('brass',z,e,T3+',E5 .5,D5 .5,C5 .5,D5 .5,E5 .5,F5 .5,G5 1',44,.94)
for i,c in enumerate(('F2 C3 F3 A3 C4 F4 A4 C5','D3 F3 A3 D4 F4 A4 D5 F5','Bb2 F3 Bb3 D4 F4 Bb4 D5 F5','C3 G3 Bb3 C4 E4 G4 Bb4 C5')): lauf('harfe',z+2*i*e,e/4,c,44,1.5,e*(1.2 if i<3 else .25)); ch('flaeche',z+2*i*e,' '.join(c.split()[1:4]),2*e*1.02,38); n('cello',z+2*i*e,c.split()[0],2*e*.98,44)
z=S['9.16']+.02; q=S['9b']-.06; e=E1(z,q,6); warm(z,e,'A4 1,C5 .5,D5 .5,C5 2,G4 .5,A4 .5,F4 1',[(2,F_),(2,DM),(1,C7),(1,F_)],56,42,1,1); rahm(z,50,'C7')
# --- 9b  ich habe versprochen, ich halte ihr die Tuer auf ---
z=S['9b']+.05; q=S['9h']; e=E1(z,q,4); warm(z,e,T1,Q1,46,34,0,0); z=q+.02; q=S['10']-.08; e=E1(z,q,4); warm(z,e,T4,Q4,50,38,1,0); line('box',z,e,T4,44,1.,12)
# --- 10  dann bin ich hingegangen ---
z=S['10']+.04; q=W('10',8)-.02; k=8; e=E1(z,q,k); [n('pizz',z+i*e,p,.16,50+2*i) for i,p in enumerate(('F3','A3','Bb3','C4','D4','E4','F4','G4'))]; [n('cello',z+2*i*e,p,2*e*.9,42+3*i) for i,p in enumerate(('F2','G2','A2','Bb2'))]; ch('trem',q-.6,'E4 G4 Bb4',.58,40)
q=q+.10; ch('piano',q,'F2 C3 F3 A3 C4',1.1,60,.02); ch('ens',q,'F3 A3 C4 F4',1.0,56); ch('chor',q,'F3 A3 C4',1.0,48); lauf('harfe',q,.035,'F3 A3 C4 F4 A4 C5 F5 A5 C6',50,2,.7); rahm(q+.06,54,'C7'); n('pauke',q,'F2',.6,64)
z=S['10b']+.02; e=E1(z,S['10p']-.02,4); tutti(z,e,'C5 .5,D5 .5,F5 1,A5 1.6',[(2,BB),(2,F_)],.78,0); z=S['10p']+.08; line('piano',z,.27,'A4 1,C5 1,F5 1.6',44,1.); ch('flaeche',z,'F3 A3 C4',.95,30)
# --- 11  sie steigen alle aus.  Und machen das Licht aus ---
z=S['11']+.02; q=S['11.9']-.02; e=E1(z,q,4); [ch(s_,z+i*2*e,c,2*e*1.0,v) for i,c in enumerate(('F3 A3 C4 F4','E3 G3 C4 G4')) for s_,v in (('ens',62),('chor',58),('flaeche',50),('brass',46))]; line('ens',z,e,T1,70,.98,12); line('brass',z,e,T1,66,.94); line('floete',z,e,T1,54,.96,24); [n('pauke',z+i*2*e,('F2','C2')[i],.8,72) for i in range(2)]; [n('bass',z+i*2*e,('F1','C2')[i],2*e*.96,62) for i in range(2)]; lauf('harfe',z,e/6,'F3 A3 C4 F4 A4 C5 F5 A5 C6 A5 F5 C5',46,1,.16); dr(z,49,50)
z=S['11.9']+.02; q=S['11c']-.06; e=E1(z,q,8); vv=(62,54,40,28)
for i,(lo,c) in enumerate((('Bb1','F3 Bb3 D4 F4'),('F1','F3 A3 C4 F4'),('D2','F3 A3 D4'),('C2','E3 G3 Bb3 C4'))): [ch(s_,z+2*i*e,c,2*e*1.02,vv[i]+d_) for s_,d_ in (('ens',0),('chor',-2),('flaeche',2))]; n('cello',z+2*i*e,P(lo)+12,2*e,vv[i]); n('bass',z+2*i*e,lo,2*e,max(20,vv[i]-6))
line('ens',z,e,T2,62,.98,12); line('floete',z,e,T2,50,.98,12); line('piano',z+4*e,e,'C5 .5,D5 .5,F5 1,E5 .5,D5 .5,C5 1',46,1.)
z=S['11c']+.06; q=S['12']+.0; e=E1(z,q,4); line('cel',z,e,'C5 .5,F5 .5,A5 1,G5 1.8',36,1.); ch('flaeche',z,'F3 A3 C4',2*e,22); ch('flaeche',z+2*e,'E3 G3 Bb3',2*e,22)
# --- 12  21 Uhr 14.  Sogar der Laster weint ---
z=S['12']+.03; q=S['12.6']-.04; e=E1(z,q,4); warm(z,e,'D5 .5,E5 .5,F5 1,A5 .5,G5 .5,F5 .9',[(2,BB),(2,F_)],54,42,1,1); lauf('harfe',z+2*e,.045,'F3 A3 C4 F4 A4 C5 F5 A5 C6 F6',44,1,.7); rahm(z+2*e,48,'A6')
z=S['12.6']+.05; e=.27; line('fag',z,e,'A3 1.5,G3 .5,F3 1,E3 1,D3 1.5,E3 .5,F3 1,E3 1.6',54,.95); line('mute',z,e,'- 4,A4 .5,G4 .5,F4 1,G4 .5,E4 .5,D4 1',46,.9); [n('pizz',z+i*2*e,p,.2,46) for i,p in enumerate(('D3','A2','Bb2','A2'))]; ch('flaeche',z,'D3 A3 D4',4*e,26); ch('flaeche',z+4*e,'Bb2 Bb3 D4',2*e,26); ch('flaeche',z+6*e,'E3 G3 C#4',1.6*e,26)
# --- 13  104 Eier.  Und dann drehte sie sich um ---
z=W('13',1); q=EN('13'); k=24; e=E1(z,q,k); SK='F3 G3 A3 Bb3 C4 D4 E4 F4 G4 A4 Bb4 C5 D5 E5 F5 G5 A5 Bb5 C6 D6 E6 F6 G6 A6'; lauf('xyl',z,e,SK,46,.7,.06); lauf('pizz',z,e,SK,46,.7,.10); [n('tuba',z+i*4*e,('F2','C2')[i%2],.14,60) for i in range(6)]; treffer(q+.02,'F2','F3 A3 C4 F4',78,.22); tada(q+.24,0,58)
z=S['13b']+.05; q=W('13b',3)-.10; line('klar',z,(q-z)/4,'C5 1,Bb4 1,A4 1,G4 1',48,.8); ch('pizz',z,'F3 A3 C4',.2,46); [(n('pizz',q+.20*i,p,.14,60),n('fag',q+.20*i,p,.17,56)) for i,p in enumerate(('F3','E3','Eb3','D3','Db3'))]; n('tuba',q+1.0,'C2',.5,64)
q=EN('13c')+.0; [(n('mute',q-.02+.0*i,p,.001,20)) for i,p in enumerate(())]; z=S['13d']+.05; n('pizz',z,'C3',.16,54); n('pizz',z+.22,'C4',.16,54); q=S['13d']+.62; ch('pizz',q,'F2 F3 A3 C4',.2,72); ch('ens',q,'F3 A3 C4 F4',.4,60); n('tuba',q,'F1',.3,66); rahm(q+.04,50,'C7')
# --- 14  Sommer: alle hundertvier ---
z=S['14']+.02; q=S['14.4']-.02; ost(z,q,10,'C4 E4 G4 Bb4 C5 E5 G5 Bb5 C6 E6',46,4.,'C2',('pizz','klar'))
z=S['14.4']+.0; treffer(z,'F1','F3 A3 C4 F4',92,.24); dr(z,49,62); e=E1(z,S['14.8']-.02,2); tutti(z,e,'C5 .5,D5 .5,F5 .9',[(2,F_)],.92,12); z=S['14.8']; q=S['15']-.04; e=E1(z,q,8); tutti(z,e,T1+','+T2,Q1+Q2,.98); polka(z,e,[(nb,)+c for nb,c in Q1+Q2],.8,0,0,30)
# --- 15  wir sind bei Nummer zwoelf.  Der letzte Akkord bleibt offen und fuehrt an den Anfang zurueck ---
z=S['15']+.02; q=EN('15')+.05; e=E1(z,q,12); pk(z,e,T1+','+T2+','+T3,Q1+Q2+Q3,.92,(('klar',56),('uku',50),('xyl',42)),0,26); [n('tuba',z+i*e,('F2','C2')[i%2],e*.6,54) for i in range(12)]
z=q; q=END-.64; e=E1(z,q,12); pk(z,e,T4+','+T1+','+T2,Q4+Q1+Q2,1.0,(('klar',60),('xyl',50),('pfeif',46)),0,30); [n('tuba',z+i*e,('C2','G1','F2','C2')[i%4],e*.6,60) for i in range(12)]; ost(q+.02,END-.10,6,'C4 E4 G4 Bb4 C5 E5',58,5.,'C2',('ens','pizz')); lauf('harfe',q+.02,.045,'C4 E4 G4 Bb4 C5 E5 G5 Bb5 C6 E6',44,3,.2)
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
