# Eigene Musik fuer den Opa-Short: ein selbst komponiertes Lied, das mit Opa kleiner und dann riesig wird.  Klaenge: FluidR3_GM (MIT)
# Idee: dieselbe Melodie, erst im Orchester, dann immer kleiner (Spieldose), nach der Stille so gross wie ein Berg.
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

# Opas Lied (F-Dur)
T1='A4 1,C5 .5,F5 1.5,E5 1'; T2='D5 1,C5 .5,Bb4 1.5,A4 1'; T3='G4 1,Bb4 .5,D5 1.5,C5 1'; T4='G4 1,A4 .5,G4 .5,F4 2'
F_,B_,G_,C_,AM_=('F2','C3','A3 C4 F4'),('Bb2','F2','Bb3 D4 F4'),('G2','D3','Bb3 D4 G4'),('C3','G2','Bb3 C4 E4'),('A2','E3','A3 C4 E4')
M1='F4 1,A4 .5,D5 1.5,C5 1'; M2='Bb4 1,A4 .5,G4 1.5,F4 1'; M4='E4 1,F4 .5,E4 .5,D4 2'
D_,GM,A7=('D2','A2','A3 D4 F4'),('G2','D3','Bb3 D4 G4'),('A2','E3','A3 C#4 E4 G4')
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba') else .5,tr)
    polka(a,e,[(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
# --- 1  Opas schrumpfen: vier Plopps, jedes Mal ein kleineres Instrument ---
q0=[W('1',k) for k in (4,5,6)]; q0.append(q0[2]+.32); e=E1(.02,q0[0]-.02,4)
pk(.02,e,T1,[(4,F_)],1.1,(('klar',64),('xyl',52),('brass',58)),30,34)
for i,(q,(s_,p,v)) in enumerate(zip(q0,(('brass','F4',84),('klar','A4',74),('floete','C5',70),('box','F6',72)))): n(s_,q,p,.13 if i<3 else .5,v); n('pizz',q,('F3','A3','C4','F4')[i],.14,66-5*i); n('xyl',q,P(('F4','A4','C5','F5')[i])+12,.1,48-4*i); dr(q,WBL if i<2 else WBH,40)
n('glock',q0[3],'F6',.5,46)
# 1b: er reitet auf der Schulter
z=2.84; e=E1(z,4.52,6); pk(z,e,'A4 1,C5 .5,F5 1.5,E5 1,D5 .5,C5 .5,A4 .9',[(4,F_),(2,B_)],.95,(('pfeif',60),('uku',52)),0,28)
# 1c: morgen hat er Geburtstag
z=4.62; e=E1(z,W('1c',4)-.03,4); line('klar',z,e,'C5 .5,C5 .5,D5 1,C5 1,E5 .9',58,.75); line('pizz',z,e,'C3 1,G3 1,C3 1,G3 .9',56,.4); q=W('1c',4)-.02; line('brass',q,.13,'F4 1,F4 1,A4 1,C5 2.4',70,.8); ch('pizz',q,'F2 A3 C4 F4',.2,64); q=EN('1c')+.02; ch('trem',q,'F4 Ab4 B4 D5',.42,46); n('fag',q,'B2',.4,52)
# --- 2  schneller! Der Gehstock gibt den Takt vor ---
z=6.515; e=.24167
line('klar',z,e,'A4 1,C5 .5,F5 1.5,E5 1,D5 1',60,.8); line('fag',z,e,'A4 1,C5 .5,F5 1.5,E5 1,D5 1',56,.8,-24); polka(z,e,[(5,)+F_],1.,0,0,34)
z=S['2.2']+.02; e=E1(z,9.74,12); trab(z,e,12,'F2','C3',78,34,1); lauf('xyl',z,e/2,'C5 A4 C5 F5 E5 C5 D5 E5 D5 Bb4 D5 F5 E5 D5 C5 Bb4 C5 E5 G5 Bb5 A5 F5 C5',52,.8); lauf('pfeif',z,e/2,'C5 A4 C5 F5 E5 C5 D5 E5 D5 Bb4 D5 F5 E5 D5 C5 Bb4 C5 E5 G5 Bb5 A5 F5 C5',44,.6); [ch('pizz',z+(i+.5)*e,c,.1,50) for i,c in enumerate(['A3 C4 F4']*4+['Bb3 D4 F4']*4+['Bb3 C4 E4']*2+['A3 C4 F4']*2)]
# --- 3  Dusche in der Teetasse: Harfe und Celesta plaetschern ---
z=9.86; e=E1(z,11.58,16); lauf('harfe',z,e,'F4 A4 C5 F5 A5 F5 C5 A4 Bb4 D5 F5 Bb5 F5 D5 C5 E5',44,.6,.2); lauf('cel',z+e/2,e,'A5 C6 F6 C6 A5 C6 F6 C6 Bb5 D6 F6 D6 Bb5 D6 G5 Bb5',34,.3,.12); line('pfeif',z,4*e,'A4 1,C5 .5,F5 .5,D5 1,C5 .9',46,.9); n('pizz',z,'F2',.3,54); n('pizz',z+8*e,'Bb2',.3,54)
# 3b: das Spielzeugauto: Rennmusik, dann der Unfall
z=11.68; c_=S['3b.5']; e=E1(z,c_-.02,7); trab(z,e,7,'F2','C3',82,40,1); line('brass',z,e,'F4 1,F4 .5,A4 .5,C5 2,D5 1,C5 1,A4 .9',80,.8); line('ens',z,e,'F5 1,F5 .5,A5 .5,C6 2,D6 1,C6 1,A5 .9',56,.8); [ch('pizz',z+(i+.5)*e,'A3 C4 F4',.1,52) for i in range(7)]
treffer(c_,'B1','F3 Ab3 B3 D4',92,.3); lauf('xyl',c_+.06,.055,'B5 Ab5 F5 D5 B4 Ab4 F4 D4',56,-2); q=c_+.62; line('mute',q,.17,'C5 1,B4 1,Bb4 1,A4 1.8',60,.95); n('pizz',c_+1.13,'F2',.2,50)
# 3c: Wiegenlied, der Laster schnarcht dazwischen
z=14.42; line('box',z,.30,'A4 1,C5 .5,F5 1.5,E5 1,C5 1.4',50,1.); ch('flaeche',z,'F3 C4 F4',2.1,30)
for k in (0,1): q=S['3c']+.47+k/.95; n('tuba',q,'F1',.42,84); n('fag',q,'F2',.42,70); n('tuba',q,'C2',.42,66)
# --- 4  Schule: er fluestert vor ---
z=16.76; e=E1(z,18.70,12); schleich(z,e,'D3 A2 D3 F3 E3 A2 E3 G3 F3 D3 A2 A2',58,'D6 F6 A5 D6'); line('fag',z,2*e,'D3 1,F3 .5,A3 1.5,G3 1,E3 1',48,.8)
for k,(q,v) in enumerate(((W('4b',1)-.01,88),(W('4b',4)-.01,94))): [n(s_,q,p,.26+.14*k,v-x) for s_,p,x in (('brass','B3',4),('brass','B4',0),('xyl','B5',36),('ens','B4',24),('tuba','B1',14))]; dr(q,49,44+8*k) if k else None      # "B!" ist hier wirklich der Ton B
z=W('4b',1)+.34; [n('pizz',z+.13*i,p,.1,46) for i,p in enumerate(('A3','G3','F3'))]
z=21.24; line('klar',z,.22,'B4 1,A4 1,G4 .9',50,.9); q=W('4c',3)-.02; [n(s_,q,p,.62,v) for s_,p,v in (('tuba','F1',88),('fag','F2',70),('mute','F3',58),('pizz','F2',66))]; n('pauke',q,'F2',.5,74)       # Note F: der Ton F
# --- 5  er erzaehlt vier Stunden lang ---
z=23.12; e=E1(z,S['5.7']-.03,4); pk(z,e,T1,[(4,F_)],.95,(('klar',56),('uku',46)),0,24)
z=S['5.7']; line('brass',z,.16,'C4 .5,F4 .5,A4 .5,C5 1.4',78,.9); ch('ens',z,'F3 A3 C4 F4',.45,56); gl('harfe',z,.03,'F4 A4 C5 F5 A5 C6',42,2,.4); wirbel(z,'F2',7,.055,40,5)
z=S['5.9']; k=0; d=.20; q=z
while q<z+1.12: n('xyl',q,P('F4')+k,.08,44+k); n('pizz',q,P('F3')+k,.08,42+k); dr(q,WBH if k%2 else WBL,34); q+=d; d=max(.05,d*.88); k+=1
z+=1.22; line('fag',z,.21,'A3 1,G3 1,F3 1,C3 1.6',46,.98); line('box',z,.21,'A5 1,G5 1,F5 1,C5 1.6',38,1.); ch('flaeche',z,'F3 A3 C4',.9,28)
# --- 6  andere stellen sie ins Regal ---
z=26.96; q=W('6',6)-.05; line('box',z,.30,'F4 1,A4 .5,D5 1.4',40,1.); ch('ens',z,'D3 A3 D4 F4',q-z-.05,34); n('cello',z,'D2',q-z-.05,40); n('pizz',q+.02,'A2',.2,60); lauf('cel',q+.05,.05,'A6 F6 D6 C#6 A5',34,-2)
# 6b: aber er hat mich ueberall hingetragen (das Lied zum ersten Mal warm)
z=29.24; m_=S['6b.9']+.02; e=E1(z,m_,6); warm(z,e,'A4 1,C5 .5,F5 1.5,E5 1,D5 .5,C5 .5,Bb4 1',[(3,F_),(1,AM_),(2,B_)],58,38,1,1); line('klar',z,e,'A4 1,C5 .5,F5 1.5,E5 1,D5 .5,C5 .5,Bb4 1',40,.95)
e=E1(m_,33.95,6); warm(m_,e,'G4 1,Bb4 .5,D5 .5,C5 2,F5 1.9',[(2,G_),(2,C_),(2,F_)],60,40,1,1); line('klar',m_,e,'G4 1,Bb4 .5,D5 .5,C5 2,F5 1.9',42,.95); gl('harfe',m_+4*e,.045,'F4 A4 C5 F5 A5 C6',38,2,.5)
# --- 7  der Abo-Knopf ist zu schwer ---
z=S['7']; [(n('pizz',z+.16+.46*k,p,.14,70),n('xyl',z+.16+.46*k,P(p)+24,.1,54),n('klar',z+.16+.46*k,P(p)+12,.14,58),n('tuba',z+.16+.46*k,'F1',.12,56)) for k,p in enumerate(('F3','G3','A3'))]; [n('pizz',z+.39+.46*k,'C4',.1,46) for k in range(2)]
z=S['7.4']; lauf('brass',z+.02,.088,'Bb3 B3 C4 C#4 D4 Eb4 E4 F4',52,4); lauf('klar',z+.02,.088,'Bb4 B4 C5 C#5 D5 Eb5 E5 F5',44,3); ch('trem',z+.02,'E3 Bb3',.68,40)
z=S['7.8']; line('mute',z+.03,.19,'E5 1,Eb5 1,D5 1,C5 1',58,.95); n('tuba',z+.80,'F1',.4,70); n('pizz',z+.80,'F2',.2,62); line('uku',z+1.05,.17,'C4 1,F4 1,A4 1.6',42,.8)
# --- 8  der Strich an der Tuer: Spieldose ---
z=38.60; w_=W('8',8)-.05; e=E1(z,w_,8) if w_-z>2 else .33; e=(41.18-z)/8; line('box',z,e,T1+','+T3,54,1.); line('piano',z,e,T1+','+T3,42,1.,-12); ch('flaeche',z,'F3 A3 C4',4*e,32); ch('flaeche',z+4*e,'G3 Bb3 D4',2*e,32); ch('flaeche',z+6*e,'G3 Bb3 E4',2*e,32); n('cello',z,'F2',4*e,38); n('cello',z+4*e,'G2',2*e,38); n('cello',z+6*e,'C2',2*e,38)
z=41.22; q=W('8',13)-.05; [n('pizz',z+E1(z,q,4)*i,p,.14,50+2*i) for i,p in enumerate(('A3','F3','D3','C3'))]; [n(s_,q,p,1.1,v) for s_,p,v in (('tuba','D1',62),('cello','D2',58),('trem','A3',44),('trem','F4',42),('piano','D2',54),('piano','D3',50))]
# --- 9  Oma: das Lied in Moll ---
z=43.80; e=E1(z,48.20,8); thB(z,e,M1+','+M2.replace('F4 1','F4 .9'),((4,'D2','A3 D4 F4'),(4,'G2','Bb3 D4 G4')),52,34,1); line('floete',z,e,M1,34,.98,12)
# --- 10  Geburtstag abgesagt! ---
z=S['10']; q=W('10',2)+.12; line('brass',z,E1(z,q,3),'A3 1,D4 1,F4 .9',74,.8); treffer(q,'D2','D3 A3 D4 F4',94,.34); dr(q,49,48); e=E1(q+.42,50.30,4); [n('pizz',q+.42+i*e,p,.14,56) for i,p in enumerate(('D3','A2','Bb2','C#3'))]; [n('fag',q+.42+i*e,p,.14,50) for i,p in enumerate(('D3','A2','Bb2','C#3'))]
z=S['10b']+.02; e=E1(z,S['10b.4']-.02,6); schleich(z,e,'D3 F3 A3 D4 A3 F3',58,'D6 A5'); line('klar',z,e,'D4 1,F4 1,A4 1.5,G4 .5,F4 1,E4 .9',50,.7)
z=S['10b.4']+.02; k_=int((W('10b',7)-S['10b.4'])/.17); [(n('xyl',z+.17*i,('E5','G5')[i%2],.08,46),n('pizz',z+.17*i,('A3','C#4')[i%2],.08,48)) for i in range(k_)]; q=W('10b',7); ch('trem',q+.04,'C#4 E4 G4',.34,36)
z=S['10b.8']+.02; e=E1(z,EN('10b')-.02,4); [(n('tuba',z+i*e,p,.16,70),n('fag',z+i*e,P(p)+12,.16,58)) for i,p in enumerate(('D2','A1','D2','F2'))]; [ch('pizz',z+(i+.5)*e,'A3 D4 F4',.1,46) for i in range(4)]
# --- 11/12  leise: die Kerze ---
z=54.92; line('piano',z,.62,'F4 1,A4 1,C5 1.4',44,1.); ch('flaeche',z+.1,'F3 C4 F4',2.1,30); n('cello',z+.1,'F2',2.1,34)
z=57.42; e=E1(z,59.34,3); line('piano',z,e,'D5 1,C5 .5,Bb4 1.4',44,1.); ch('ens',z,'G3 Bb3 D4',1.5*e,34); ch('ens',z+1.5*e,'G3 Bb3 C#4',1.45*e,36); n('cello',z,'G2',1.5*e,38); n('cello',z+1.5*e,'Bb2',1.45*e,38)
# --- 13  jedes Jahr kleiner ... jedes Jahr groesser: genau auf den Strichen ---
q=S['13']; D1=W('13',6)-q; A_=[q+.15+D1*k/9.99 for k in range(1,10)]; z2=W('13',8); D2=W('13',14)-z2+.1; Z_=[z2+D2*k/9.99 for k in range(1,10)]
for i,(t_,p) in enumerate(zip(A_,'F5 E5 D5 C5 Bb4 A4 G4 F4 E4'.split())): n('piano',t_,p,.16,50-i*1.4); n('cel',t_,P(p)+12,.15,42-2.2*i)
ch('flaeche',q+.05,'F3 A3 C4',A_[4]-q-.08,34); ch('flaeche',A_[4],'G3 Bb3 D4',61.62-A_[4],34); n('cello',q+.05,'F2',A_[4]-q-.08,40); n('cello',A_[4],'G2',61.62-A_[4],40); line('box',61.02,.3,'D4 1,C4 1',30,1.)
for i,(t_,p) in enumerate(zip(Z_,'C4 D4 E4 F4 G4 A4 Bb4 C5 E5'.split())): n('piano',t_,p,.18 if i<8 else .6,48+2.6*i); n('ens',t_,p,E1(z2,z2+D2,9)*1.02,44+3*i); n('harfe',t_,P(p)+12,.17 if i<8 else .5,36+2*i)
ch('flaeche',61.66,'G3 Bb3 C4 E4',S['13b']-61.66-.02,36); n('cello',61.66,'C2',S['13b']-61.66-.02,44)
# 13b: der beste Tausch
z=S['13b']+.02; e=E1(z,67.50,6); warm(z,e,'F5 2,E5 .5,D5 .5,C5 1,A4 .5,G4 .5,F4 1',[(2,F_),(1,B_),(1,F_),(1,C_),(1,F_)],60,42,1,1); line('ens',z,e,'F5 2,E5 .5,D5 .5,C5 1,A4 .5,G4 .5,F4 1',50,.99); gl('harfe',z,.05,'F4 A4 C5 F5 A5 C6',36,2,.6)
# --- 14  der Wunsch: nur noch die Spieldose, sie hoert mitten in der Melodie auf ---
z=67.66; e=E1(z,EN('14')+.02,5); line('box',z,e,'A4 1,C5 .5,F5 1.5,E5 1,D5 .8',46,1.); ch('flaeche',z,'F3 A3 C4',4*e,26)
q=S['14b']; [n('cel',q+.10+.17*i,p,.6,34-2*i) for i,p in enumerate(('C6','A5','G5','F5','D5','C5'))]
# --- 15  leer ---
z=71.22; n('piano',z,'D3',1.7,34); n('piano',z+.02,'A3',1.7,28); q=EN('15')+.10; line('box',q,.34,'A4 1,C5 .7',30,1.)
z=S['15b']; wirbel(z+.30,'C2',22,.058,24,2.6); ch('trem',z+.35,'C3 G3',S['16']-z-.30,34); n('bass',z+.35,'C1',S['16']-z-.30,40)
# --- 16  der neue Berg: dasselbe Lied, so gross wie es nur geht ---
z=S['16']; h_=W('16',7)+.18; ost(z+.02,h_-.02,14,'C4 G4 C5 G4 D4 G4 D5 G4 E4 G4 E5 G4 F4 Bb4',52,3.0,'C2'); wirbel(h_-.62,'C2',11,.055,48,6); lauf('floete',h_-.36,.06,'G5 A5 Bb5 C6 D6 E6',50,4)
gross(h_,1.42,'F1','F3 A3 C4 F4',104); [n('tuba',h_,p,1.4,96-8*i) for i,p in enumerate(('F1','C2'))]; dr(h_,49,92); dr(h_,KICK,104); e=E1(h_,78.30,4); line('brass',h_,e,'A4 1,C5 .5,F5 2.4',100,.98); line('ens',h_,e,'A5 1,C6 .5,F6 2.4',72,.98); gl('harfe',h_+.05,.04,'F4 A4 C5 F5 A5 C6 F6 A6',50,2,.8); rahm(h_,66,'F6')
# --- 17  "Schneller!" vom Berg: Opas Marsch in der Tuba ---
z=S['17']+.34; e=E1(z,80.10,5); line('tuba',z,e,'A2 1,C3 .5,F3 1.5,E3 1,D3 .9',96,.85,-12); line('fag',z,e,'A2 1,C3 .5,F3 1.5,E3 1,D3 .9',74,.85); [(n('pauke',z+i*e,('F2','C2')[i%2],.3,70),ch('pizz',z+(i+.5)*e,'A3 C4 F4',.12,56),dr(z+i*e,WBL,40)) for i in range(5)]
z=S['17.3']; lauf('floete',z+.02,.052,'C5 D5 E5 F5 G5 A5 Bb5 C6 D6 E6 F6 G6',48,2); lauf('harfe',z+.02,.052,'C4 E4 G4 Bb4 C5 E5 G5 Bb5 C6 E6 G6 Bb6',48,2,.5); ch('trem',z+.05,'E4 G4 Bb4 C5',1.05,54); wirbel(z,'C2',18,.058,40,1.5); n('bass',z,'C2',1.1,56)
q=EN('17')-.05; e=E1(q,82.82,4); warm(q,e,'F5 1.5,E5 .5,D5 1,C5 .9',[(2,B_),(2,F_)],56,40,1,0)
# --- 18  da gehen sie alle hin: jeder Berg winkt mit einem eigenen Akkord ---
q=S['18']
for i,(z_,lo,c,p,d) in enumerate(((.12,'F2','F3 A3 C4 F4','A5',.55),(.67,'D2','F3 A3 D4 F4','C6',.55),(1.22,'Bb1','F3 Bb3 D4 F4','D6',.45),(1.67,'C2','E3 G3 C4 E4','C6',.62))): ch('chor',q+z_,c,d*1.0,62+5*i); ch('ens',q+z_,c,d*1.0,60+5*i); ch('brass',q+z_,c,d*.92,52+6*i); n('cello',q+z_,P(lo)+(12 if P(lo)<36 else 0),d,60); n('bass',q+z_,lo,d,58); n('glock',q+z_,p,.6,50+3*i); n('cel',q+z_,p,.6,44); n('pauke',q+z_,lo,.5,54+4*i)
line('ens',q+.12,E1(.12,2.29,4),'A5 1,C6 .5,D6 1.5,E6 .9',56,.98)
# --- 19  Hast du gegessen? ---
z=S['19']; [(n('pizz',z+.30+.2*i,p,.14,58),n('fag',z+.30+.2*i,p,.14,54)) for i,p in enumerate(('C3','E3','G3','Bb3'))]; q=EN('19')+.04; n('glock',q,'E6',.4,44)
z=S['19b']; h_=z+.36; lauf('xyl',z+.02,.036,'C7 A6 G6 F6 E6 C6 A5 G5 F5',50,2); treffer(h_,'F1','F3 A3 C4 F4',104,.3); dr(h_,49,72); n('tuba',h_,'F1',.4,92); e=E1(h_,87.92,4); line('brass',h_,e,'F4 1,A4 .5,C5 .5,F5 1.8',88,.85); trab(h_,e,4,'F2','C3',84,40,0); [dr(h_+i*e,CLAP,54) for i in (1,3)]
# --- 20  er hat mich getragen, dann ich ihn, und jetzt? ---
z=S['20']; m_=S['20.3']; b_=S['20.7']; warm(z,E1(z,m_,3),'A4 1,C5 .5,F5 1.4',[(3,F_)],58,42,1,1); warm(m_,E1(m_,b_,3),'D5 1,C5 .5,Bb4 1.4',[(3,B_)],62,44,1,1)
p_=3.141592653589793/3.6; z0=103*p_; e=p_/2; ch('ens',b_,'E3 G3 Bb3 C4',z0-b_,58); wirbel(b_-.05,'C2',7,.058,46,5); lauf('harfe',b_-.02,.04,'C4 E4 G4 Bb4 C5 E5 G5 Bb5 C6',46,2,.4)
gross(z0,2*e*.97,'C2','E3 G3 Bb3 C4',84); line('brass',z0,e,'C5 .5,D5 .5,E5 .9',88,.95); dr(z0,49,60)
# --- 21  Finale: der ganze Marsch, im Takt der Riesenschritte ---
z=104*p_; mel=T1+','+T2+','+T4; bars=[(4,F_),(4,B_),(2,C_),(2,F_)]
line('brass',z,e,mel,86,.9); line('ens',z,e,mel,70,.95,12); line('pfeif',z,e,mel,60,.88); line('klar',z,e,mel,54,.85); line('xyl',z,e,mel,50,.45,12); polka(z,e,[(nb,)+c for nb,c in bars],1.2,40,0,0)
for i in range(12): dr(z+i*e,KICK if i%2==0 else SNARE,86 if i%2==0 else 58); dr(z+(i+.5)*e,HAT,34); (dr(z+i*e,CLAP,46) if i%2 else None); (n('tuba',z+i*e,('F1','C2','F1','C2','Bb1','F1','Bb1','F1','C2','G1','F1','C2')[i],.3,84),n('pauke',z+i*e,('F2','F2','Bb1','Bb1','C2','F2')[i//2],.4,64) if i%2==0 else None)
k=0
for nb,c in bars: ch('ens',z+k*e,c[2],nb*e*.96,48); ch('chor',z+k*e,c[2],nb*e*.96,46); k+=nb
dr(z,49,74); dr(z+4*e,49,52); q=z+12*e; gross(q,END-q-.02,'F1','F3 A3 C4 F4',104); n('brass',q,'F5',END-q-.02,96); n('tuba',q,'F1',.33,96); dr(q,49,80); dr(q,KICK,100); rahm(q,70,'F6'); gl('harfe',q-.22,.03,'C5 D5 E5 F5 G5 A5 Bb5 C6',44,2,.3)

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
