# Eigene Musik fuer den Undo-Short, selbst komponiert.  Klaenge: FluidR3_GM (MIT)
# Idee: ein Thema, das vorwaerts und rueckwaerts gleich ist (Palindrom).  Bei jedem Undo laeuft es zurueck.  Omas Fassung ist langsam und warm.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(24)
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


# Das Undo-Thema (F-Dur): V geht hinauf, R ist genau V rueckwaerts
V1='F4 .5,G4 .5,A4 .5,C5 .5,D5 1,C5 1'; R1='C5 1,D5 1,C5 .5,A4 .5,G4 .5,F4 .5'; V2='A4 .5,Bb4 .5,C5 .5,D5 .5,F5 1,E5 1'; R2='E5 1,F5 1,D5 .5,C5 .5,Bb4 .5,A4 .5'
F_,BB,C7,DM,GM,A7=('F2','C3','F3 A3 C4'),('Bb2','F2','F3 Bb3 D4'),('C3','G2','E3 G3 C4'),('D3','A2','F3 A3 D4'),('G2','D3','G3 Bb3 D4'),('A2','E3','E3 G3 C#4')
BV1=[(2,F_),(1,BB),(1,F_)]; BR1=[(1,F_),(1,BB),(1,C7),(1,F_)]; BV2=[(2,DM),(1,BB),(1,C7)]; BR2=[(1,C7),(1,BB),(1,C7),(1,F_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba') else .5,tr)
    polka(a,e,[(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
def tutti(a,e,mel,bars,v=1.,tr=12):
    line('brass',a,e,mel,84*v,.88); line('ens',a,e,mel,68*v,.94,tr); line('pfeif',a,e,mel,54*v,.86,tr); line('xyl',a,e,mel,48*v,.45,tr); trab(a,e,int(sum(nb for nb,c in bars)),'F2','C3',78*v,36,0); k=0
    for nb,(lo,l2,c) in bars: ch('ens',a+k*e,c,nb*e*.95,50*v); ch('chor',a+k*e,c,nb*e*.95,44*v); k+=nb
def rueck(a,d,v=1.):                         # das Thema ganz schnell rueckwaerts, jeder Ton schwillt an
    ps='A5 Bb5 C6 D6 F6 E6 F6 D6 C6 Bb5 A5 C6 D6 C6 A5 G5 F5'.split(); e=d/len(ps)
    for i,p in enumerate(ps): n('cel',a+i*e,p,e*.9,(34+1.6*i)*v); n('pizz',a+i*e,P(p)-12,e*.8,(36+1.6*i)*v); n('harfe',a+i*e,P(p)-12,e*.9,(34+1.6*i)*v)
    ch('trem',a,'F4 A4 C5',d*.96,40*v)
# --- 1  Alle bekommen einen Knopf.  Auch das Baby ---
z=.03; q=W('1',10)-.04; e=E1(z,q,12); pk(z,e,V1+','+R1+','+V2.replace('E5 1','E5 .8'),BV1+BR1+BV2,1.02,(('klar',60),('xyl',52),('uku',44)),0,30)
ch('trem',q+.04,'E4 G4 Bb4',max(.4,S['2']-q-.10),42); n('tuba',q+.04,'C2',.4,66)
# --- 2  das Sandwich: grosse Liebe.  faellt.  KLICK.  zurueck ---
z=S['2']+.04; lauf('harfe',z,.045,'F3 A3 C4 F4 A4 C5 F5 A5',40,2,.6); ch('flaeche',z,'F3 A3 C4',.80,40); ch('flaeche',z+.80,'F3 Bb3 D4',.72,40); line('ens',z+.10,.30,'A4 1,C5 1,F5 1,D5 1.7',52,.98); line('cel',z+.10,.30,'A5 1,C6 1,F6 1,D6 1.6',38,.9)
n('tuba',S['2a']+.68,'F1',.34,78); n('pizz',S['2a']+.68,'F2',.2,62)
rueck(S['2r']+.02,S['2s']-S['2r']-.02,1.1)
q=S['2s']+.01; line('brass',q,.075,'C5 1,F5 1.5',78,.9); ch('pizz',q+.075,'F2 C3 F3 A3',.18,74); rahm(q+.08,54,'C7')
q=wd2=W('2b',2)-.30; n('tuba',q+.62,'E1',.34,78); n('pizz',q+.62,'E2',.2,62)
z=S['2c']+.02; [(n('tuba',z+.22*i,p,.18,66),n('fag',z+.22*i,P(p)+12,.17,52)) for i,p in enumerate(('F2','E2','Eb2','D2'))]
# --- 3  alle sparen ihren ---
z=S['3']+.03; e=E1(z,S['3b']-.05,8); schleich(z,e/2,'F3 C3 F3 A3 F3 C3 D3 E3 F3 C3 F3 A3 Bb3 G3 C3 E3',48); line('klar',z,e,V1+','+R1.replace('F4 .5','F4 .45'),52,.82); line('uku',z,e,V1+','+R1,38,.6)
z=S['3b']+.04; q=EN('3b'); e=E1(z,q,9); walzer(z,e,[('F2','F3 A3 C4'),('C3','E3 Bb3 C4'),('F2','F3 A3 C4')],1.05,24); line('fag',z,e,'A3 1,C4 1,A3 1,G3 1,Bb3 1,G3 1,F3 1,A3 1,C4 .9',58,.8); line('floete',z,e,'C5 2,A4 1,Bb4 2,G4 1,A4 1,C5 1,F5 .9',46,.92); lauf('harfe',q+.04,.05,'F4 A4 C5 F5 A5 C6 F6',44,3,.4); rahm(q+.12,50,'C7')
z=S['3c']+.03; e=E1(z,S['3d']-.12,8); line('brass',z,e,'F4 1,F4 .5,F4 .5,C5 1,A4 1,Bb4 .5,A4 .5,G4 1,F4 1.7',66,.72); line('tuba',z,e,'F2 1,C2 1,F2 1,C2 1,G2 1,C2 1,F2 1.4',72,.7); [dr(z+i*e,SNARE,34) for i in range(8)]; [dr(z+(i+.5)*e,SNARE,20) for i in range(8)]; [ch('pizz',z+(i+.5)*e,'F3 A3 C4' if i<4 else 'E3 G3 C4',.1,40) for i in range(7)]
z=S['3d']+.05; ch('trem',z,'F3 Ab3',1.18,34); [(n('pizz',z+.40*i,p,.2,58),n('cello',z+.40*i,p,.22,46),n('bass',z+.40*i,P(p)-12,.24,52)) for i,p in enumerate(('F2','F2','Gb2'))]
z=S['3d.5']+.04; ch('trem',z,'E3 G3 Bb3',.48,38); q=S['3d.5']+.55; treffer(q,'C2','E3 G3 Bb3 C4',84,.30); ch('trem',q+.32,'E4 Bb4',max(.4,S['4']-q-.62),36); [n('pizz',q+.36+.18*i,p,.1,46) for i,p in enumerate(('C4','B3','Bb3','A3'))]
# --- 4  Omas Fassung: langsam, warm ---
z=S['4']+.05; q=S['4b']-.04; e=E1(z,q,8); warm(z,e,V1+','+R1,BV1+BR1,50,36,0,0)
z=S['4b']+.04; ch('flaeche',z,'F3 A3 D4',S['4c']-z-.05,30); line('klar',z+.10,.30,'A4 .5,Bb4 .5,D5 1,C5 1.6',42,.94)
z=S['4c']+.05; ch('flaeche',z,'F3 A3 C4',1.42,34); line('box',EN('4c')-.05,.20,'C5 .5,A4 .5,G4 .5,F4 2.4',46,1.); n('cello',z,'F2',1.4,38)
# --- 5  vorsichtig sein ---
z=S['5']+.04; q=S['5']+1.52; e=E1(z,q,8); schleich(z,e,'F3 E3 F3 G3 Ab3 G3 Ab3 B3',52,'C6 B5'); line('fag',z,e,'F3 1,Ab3 1,C4 1.5,B3 .5,C4 1,D4 1,Eb4 1.6',54,.7); treffer(q+.04,'G2','F3 Ab3 B3 D4',70,.18); z=q+.30; line('pizz',z,.13,'D4 1,B3 1,G3 1',44,.5)
z=S['5b']+.03; q=W('5b',4)+.04; e=E1(z,q,4); line('floete',z,e,'C5 .5,D5 .5,E5 .5,F5 .5,G5 1,E5 .8',52,.8); line('glock',z,e,'C5 1,E5 1,G5 1,E5 .8',38,.6); polka(z,e,[(4,)+C7],.8,0,0,20)
z=S['5b.5']+.06; line('fag',z,.24,'F3 1,E3 .5,Eb3 .5,D3 1,Db3 1,C3 2.2',56,.85); line('uku',z+.12,.48,'C5 .5,A4 .5,F4 .5,A4 .5,G4 .5,E4 .5',36,.8); ch('flaeche',z,'F3 A3 C4',.95,24); ch('flaeche',z+.96,'E3 G3 C4',.95,24)
# --- 6  aus Versehen auf den Abo-Knopf ---
z=S['6']+.04; a_=W('6',4)+.02; k=max(4,int(round((a_-.44-z)/.17))); e=E1(z,a_-.44,k); schleich(z,e,' '.join(('F3 G3 Ab3 Bb3 B3 C4 Db4 D4 Eb4 E4').split()[:k]),52); lauf('klar',a_-.40,.045,'C5 D5 E5 F5 G5 A5 Bb5 C6',50,3,.05)
treffer(a_,'F2','F3 A3 C4 F4',96,.24); dr(a_,49,56); q=S['6.7']-.03; e=E1(a_+.02,q,4); tutti(a_+.02,e,V1,BV1,.82)
z=S['6.7']+.05; q=S['7']-.10; e=E1(z,q,4); warm(z,e,R1.replace('F4 .5','F4 .9'),BR1,46,34,0,0); rahm(EN('6')+.08,48,'C7')
# --- 7  der Ball.  Opas Tasse ---
z=S['7']+.03; q=S['7.4']-.04; e=E1(z,q,4); pk(z,e,'F5 .5,C5 .5,F5 .5,C5 .5,A5 1,F5 .8',[(2,F_),(1,BB),(1,C7)],.92,(('xyl',52),('pfeif',46)),0,24)
z=S['7.4']+.02; ch('trem',z,'E4 G4 Bb4',1.26,38); [n('pizz',z+.24*i,p,.14,50+3*i) for i,p in enumerate(('E4','Eb4','D4','Db4','C4'))]; z=S['7k']+.02; ost(z,z+.58,6,'C4 E4 G4 Bb4 C5 E5',46,5.,None,('ens',))
z=S['7b']+.12; e=E1(z,S['8']-.08,8); line('piano',z,e,'D4 .5,E4 .5,F4 .5,A4 .5,Bb4 1,A4 1,F4 1,G4 .5,E4 .5,D4 1.8',42,1.); [ch('flaeche',z+k*e,c,m*e,28) for k,c,m in ((0,'D3 F3 A3',2),(2,'D3 G3 Bb3',1),(3,'D3 F3 A3',1),(4,'D3 F3 Bb3',1),(5,'C#3 E3 G3',1),(6,'D3 F3 A3',1.9))]; line('cello',z,e,'D2 2,G2 1,D2 1,Bb2 1,A2 1,D2 1.9',40,1.)
# --- 8  er fragt alle: rennen, Abfuhr, rennen, Abfuhr ---
z=S['8']+.04; q=S['8b']-.06; e=E1(z,q,8); ost(z,q,8,'D4 F4 A4 F4 D4 F4 Bb4 A4',50,1.6,'D2'); trab(z,e,8,'D2','A2',52,26,1.)
z=S['8b']+.05; ch('flaeche',z,'D3 G3 Bb3',1.35,30); line('fag',z,.24,'D4 1,Bb3 1,G3 1,D3 2.2',56,.92)
q=S['8c']+.57; ost(S['8c']+.04,q-.03,4,'D4 E4 F4 G4',50,4.,'D2'); treffer(q,'A1','E3 G3 C#4',92,.24); line('tuba',q+.34,.17,'A1 1,A1 1,A1 1.4',66,.6)
z=S['8d']+.35; bossa(z,E1(z,S['8e']-.10,4),[(2,)+BB,(2,)+C7],1.05,26); line('mute',z,E1(z,S['8e']-.10,4),'D5 .5,F5 .5,D5 .5,Bb4 .5,C5 1,G4 .9',56,.8); rahm(z+.02,54,'F7')
z=S['8e']+.05; line('klar',z,.19,'A4 1,F4 1,D4 1.6',46,.9); q=S['8e']+.80; n('tuba',q,'D2',.24,70); n('pizz',q,'D3',.14,54); line('fag',q+.32,.22,'D3 1,C#3 1,D3 2.6',50,.86); ch('flaeche',q+.32,'D3 A3',1.6,24)
# --- 9  Oma.  Bitte.  Nimm deinen ---
z=S['9']+.06; e=E1(z,S['9b']-.05,8); warm(z,e,'D4 .5,E4 .5,F4 .5,A4 .5,Bb4 1,A4 1,G4 1,A4 1,F4 .5,E4 .5,D4 .9',[(2,DM),(2,GM),(2,BB),(1,A7),(1,DM)],46,34,0,0)
z=S['9b']+.05; ch('flaeche',z,'D3 F3 Bb3',S['9k']-z-.03,32); n('cello',z,'Bb1',S['9k']-z-.05,36); line('piano',z+.10,.36,'F4 1,D4 1,Bb3 1.2',38,1.)
z=S['9k']+.04; lauf('harfe',z,.10,'D3 A3 D4 F4 A4 D5 F5 A5',34,1.5,.6); ch('flaeche',z,'D3 A3 D4',S['10']-z-.04,30)
# --- 10  kein Knopf.  Ein Kronkorken ---
z=S['10']+.05; line('box',z,.23,'F4 .5,G4 .5,A4 .5,C5 .5,D5 1.2',42,1.); ch('flaeche',z,'F3 A3',.82,24); q=S['10.4']+.50; n('pizz',q,'Db3',.2,58); n('fag',q,'Db3',.4,48); ch('trem',q+.02,'F3 Ab3 Db4',max(.4,W('10',9)-q),30); q=W('10',9)+.30; n('piano',q,'C2',1.1,44); n('piano',q+.02,'G3',1.0,34); n('cello',q,'C2',.9,36)
# --- 11  an einem Dienstag: Omas Fassung, die Spieluhr, die Strasse ---
z=S['11']+.05; q=S['11.7']-.04; e=E1(z,q,6); warm(z,e,V1+',C5 1,D5 .95',[(2,F_),(1,BB),(1,F_),(1,C7),(1,BB)],46,34,0,0)
z=S['11.7']+.03; q=S['11b']-.03; e=E1(z,q,6); line('box',z,e,'F5 .5,G5 .5,A5 .5,C6 .5,D6 1,C6 1,C6 1,D6 .9',48,1.); line('uku',z,e,'F4 .5,C5 .5,A4 .5,C5 .5,Bb4 .5,D5 .5,F4 .5,C5 .5,E4 .5,G4 .5,Bb4 .5,D5 .4',38,.8); ch('flaeche',z,'F3 A3 C4',4*e,28); ch('flaeche',z+4*e,'E3 G3 C4',1.9*e,28)
z=S['11b']+.03; line('box',z,.26,'C6 .5,A5 .5,G5 .5,F5 1.3',44,1.); ch('flaeche',z,'D3 F3 A3',1.0,28); z=S['11b.3']+.03; q=S['11c']; ost(z,q-.02,8,'D3 A3 D4 F4 D3 A3 E4 G4',36,2.6,'D2',('pizz','ens')); ch('trem',z+.3,'F4 A4',max(.4,q-z-.34),32)
z=S['11c']+.02; q=S['11d']+.27; ost(z,q-.03,12,'D3 F3 Bb3 D4 E3 G3 C#4 E4 F3 A3 D4 F4',56,3.6,'D1',('ens','pizz')); wirbel(q-.66,'D2',11,.058,40,6); ch('brass',z+.02,'D3 A3',.40,56); ch('brass',z+.60,'E3 Bb3',.44,66)
gross(q,.26,'D1','F3 A3 D4 F4',104); dr(q,49,78); rueck(S['11r']+.02,S['11e']-S['11r']-.04,1.2)
z=S['11e']+.20; ch('ens',z,'F3 A3 D4 F4',.80,64); ch('trem',z,'A4 D5',.80,50); n('bass',z,'D2',.8,60); wirbel(z+.05,'D2',8,.085,46,3); q=S['11f']+.02; ch('flaeche',q,'F3 A3 C4 F4',S['12']-q-.02,44); ch('ens',q,'A3 C4 F4',S['12']-q-.02,44); n('cello',q,'F2',S['12']-q-.02,44); lauf('harfe',q,.05,'F4 A4 C5 F5 A5',38,2,.4)
# --- 12  warum hast du nichts gesagt?  Omas Fassung, ganz ---
z=S['12']+.05; q=S['12b']-.04; e=E1(z,q,4); warm(z,e,V1,BV1,48,36,0,0); z=S['12b']+.02; q=S['13']+.10; e=E1(z,q,8); warm(z,e,R1+','+V2.replace('E5 1','E5 .95'),BR1+BV2,50,38,1,0)
# --- 13  danke!  danke!  danke!  -  siehst du? ---
for i,(a_,b_,tr) in enumerate(((S['13']+.14,S['13b']-.12,0),(S['13b']+.02,S['13c']-.14,2),(S['13c']+.02,S['13d']-.03,4))):
    e=E1(a_,b_,4); pk(a_,e,'C5 .5,D5 .5,F5 .5,D5 .5,C5 1,A4 .8',[],1.,(('klar',56+3*i),('xyl',48+3*i),('ens',48+3*i)),0,0,tr); polka(a_,e,[(2,tp('F2',tr),tp('C3',tr),tp('F3 A3 C4',tr)),(1,tp('Bb2',tr),tp('F2',tr),tp('F3 Bb3 D4',tr)),(1,tp('C3',tr),tp('G2',tr),tp('E3 G3 C4',tr))],1.0,0,0,28)
q=EN('13d')+.10; ch('pizz',q,'C3 G3 C4',.2,60); n('tuba',q,'C2',.24,70); line('cel',q+.34,.12,'C6 1,A5 1,F5 2.4',38,.9)
# --- 14  die Tasse: sie ist undicht, sie ist perfekt ---
z=S['14']+.04; q=S['14.6']; e=E1(z,q-.02,6); pk(z,e,V1+',C5 1,D5 .8',[(2,F_),(1,BB),(1,F_),(1,C7),(1,BB)],.92,(('uku',52),('klar',48),('xyl',40)),24,24)
z=q+.03; line('pizz',z,.085,'C5 1,G4 1,E4 1,C4 1,Bb3 1',48,.5); z=S['14.8']+.04; q=S['15']-.12; e=E1(z,q,8); warm(z,e,V1+','+R1.replace('F4 .5','F4 .9'),BV1+BR1,58,44,1,1); [ch('chor',z+k*e,c,m*e,40) for k,c,m in ((0,'F3 A3 C4',2),(2,'F3 Bb3 D4',1),(3,'F3 A3 C4',2),(5,'F3 Bb3 D4',1),(6,'E3 G3 C4',1),(7,'F3 A3 C4',.95))]
# --- 15  und die Ente?  Es tickt.  Dann laeuft alles rueckwaerts bis zum Anfang ---
z=S['15']+.02; ch('ens',z,'F2 C3',.20,60); n('pauke',z,'F1',.6,62); ch('trem',z+.22,'F3 Ab3',max(.6,EN('15')-z-.2),32); TIP=END-1.92; DRK=END-1.62; z=EN('15')+.32; k=0
while z<TIP-.16: g=min(1,k/6); [(n('pizz',z,p,.18,50+16*g),n('cello',z,p,.2,40+14*g),n('bass',z,P(p)-12,.22,46+14*g)) for p in (('F2','F2','Gb2','F2')[k%4],)]; n('pizz',z+.31,('C3','C3','Db3','C3')[k%4],.12,38+12*g); z+=.62; k+=1
ch('trem',EN('15')+.34,'F3 Ab3 C4',TIP-EN('15')-.9,34); ch('trem',TIP-.54,'E3 G3 Bb3 Db4',.50,42); treffer(TIP+.03,'C2','E3 G3 Bb3 C4',82,.20)
q=DRK+.01; gross(q,.11,'F1','F3 A3 C4 F4',98); dr(q,49,70)
ps='A5 Bb5 C6 D6 F6 E6 F6 D6 C6 Bb5 A5 C6 D6 C6 A5 G5 F5 F5 G5 A5 C6 D6 C6 D6 C6 A5 G5 F5'.split(); z=DRK+.13; e=E1(z,END-.10,len(ps)); [(n('cel',z+i*e,p,e*.9,38+i),n('pizz',z+i*e,P(p)-12,e*.8,40+i),n('xyl',z+i*e,p,e*.7,34+i)) for i,p in enumerate(ps)]; ch('trem',z,'F4 A4 C5',END-z-.12,40)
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
