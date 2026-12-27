# Eigene Musik fuer den Silvester-Short, selbst komponiert.  Klaenge: FluidR3_GM (MIT)
# Idee: ein Freundschaftslied. Erst laut auf der Party, dann allein auf der Spieluhr, traurig in Moll, und bei der Umarmung mit allen.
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


# Das Freundschaftslied (G-Dur)
N1='D5 .5,B4 .5,G4 1,A4 .5,B4 .5,D5 1'; N2='E5 1,D5 .5,B4 .5,A4 2'; N3='D5 .5,B4 .5,G4 1,A4 .5,B4 .5,E5 1'; N4='D5 .5,B4 .5,A4 1,G4 2'
G_,EM,C_,D_,AM,H7=('G2','D3','G3 B3 D4'),('E2','B2','G3 B3 E4'),('C3','G2','G3 C4 E4'),('D3','A2','F#3 A3 D4'),('A2','E3','A3 C4 E4'),('B2','F#3','F#3 A3 B3')
B1=[(2,G_),(2,EM)]; B2=[(2,C_),(2,D_)]; B3=[(2,G_),(2,EM)]; B4=[(1,G_),(1,D_),(2,G_)]
def pk(a,e,mel,bars,v=1.,ins=(('klar',58),('xyl',46)),pad=0,tick=26,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif','tuba') else .5,tr)
    polka(a,e,[(nb,)+c for nb,c in bars],v,pad,0,tick)
def warm(a,e,mel,bars,v=52,pad=36,ens=0,fl=0): thB(a,e,mel,[(nb,c[0],c[2]) for nb,c in bars],v,pad,ens,fl)
def tutti(a,e,mel,bars,v=1.,tr=12):
    line('brass',a,e,mel,88*v,.88); line('ens',a,e,mel,68*v,.94,tr); line('pfeif',a,e,mel,54*v,.86,tr); line('xyl',a,e,mel,48*v,.45,tr); trab(a,e,int(sum(nb for nb,c in bars)),'G2','D3',80*v,38,0); k=0
    for nb,(lo,l2,c) in bars: ch('ens',a+k*e,c,nb*e*.95,50*v); ch('chor',a+k*e,c,nb*e*.95,44*v); k+=nb
# --- 1  Party.  Dann laeuft die Welle durch: das Lied zerfaellt ---
e=.195; pk(.02,e,N1+','+N2,B1+B2,1.05,(('pfeif',58),('klar',56),('xyl',50)),0,34); z=1.68; lauf('cel',z,.05,'D7 C7 B6 A6 G6 E6 D6 B5 A5 G5',46,-1); ch('trem',z+.04,'E4 A4',.62,34)
line('box',2.32,.21,'D5 1,B4 1,G4 1.6',46,.9); n('pizz',3.32,'E3',.2,56); n('piano',3.32,'E2',1.0,44); n('piano',3.34,'B3',.9,34)
# --- 2  Countdown ---
for q,c,v in ((S['2']+.02,'F#3 A3 D4',84),(S['2.1']+.02,'A3 D4 F#4',90),(S['2.2']+.02,'A3 C4 D4 F#4',98)): treffer(q,'D2',c,v,.30); dr(q,49,40)
z=S['2']+.38; ost(z,S['bong']-.06,16,'D3 A3 D4 A3',44,2.4,'D2',('ens',)); wirbel(S['2.2']+.24,'D2',10,.05,40,6)
q=S['bong']; gross(q,.70,'G1','G3 B3 D4 G4',104); dr(q,49,84); n('tuba',q,'G1',.6,86)
q=S['fw']; e=.19; tutti(q,e,N1,B1,1.02); dr(q,49,72); z=q+.80; lauf('harfe',z,.045,'E6 D6 B5 A5 G5 E5 D5 B4 A4 G4 E4',50,-1,.2); lauf('cel',z+.02,.05,'G6 E6 D6 B5 A5 G5 E5 D5',42,-1)
# --- 3  Wer bist du? ---
z=9.24; schleich(z,.19,'E3 B2 E3 G3 E3 B2',52); line('klar',z+.06,.19,'B4 1,E5 1,D#5 2.4',52,.9)
z=S['3b']+.04; schleich(z,.196,'E3 B2 E3 G3 A3 E3 F#3 B2',50); line('fag',z+.02,.196,'E3 1.5,G3 .5,F#3 1.5,A3 .5,G3 1,F#3 2.4',52,.9); q=EN('3b')-.02; n('cel',q,'B5',.5,44)
q=S['3c']+.03; line('brass',q,.10,'D4 1,G4 1,B4 1,D5 2.6',74,.85); ch('pizz',q+.30,'G2 D3 G3 B3',.2,72); rahm(q+.30,56,'D7')
# --- 4  der Baecker und seine Arme ---
z=S['4']+.03; schleich(z,.17,'E3 F3 F#3',54); q=S['4']+.76; lauf('fag',q-.24,.05,'E2 F2 G2 A2 B2',58,3,.05); treffer(q,'E2','G3 B3 E4',92,.28); e=E1(q+.36,15.60,6); z=q+.36
line('tuba',z,e,'E2 1,B1 1,G1 1,B1 1,E2 1,B1 .8',78,.75); line('brass',z,e,'G3 .5,B3 .5,E4 1,D4 .5,B3 .5,E4 1,G4 .5,E4 1.3',62,.8); [ch('pizz',z+(i+.5)*e,'G3 B3 E4',.1,42) for i in range(6)]
# --- 5  die Schule faengt neu an, zum sechsten Mal ---
z=S['5']+.04; e=E1(z,20.06,16); pk(z,e,N1+','+N2+','+N3+','+N4.replace('G4 2','G4 1.8'),B1+B2+B3+B4,.95,(('fag',60),('xyl',44)),0,26); line('klar',z,e,N1+','+N2+','+N3+','+N4.replace('G4 2','G4 1.8'),42,.8); q=W('5',10)-.03; n('pauke',q,'G2',.5,60); n('glock',q,'D7',.6,44)
# --- 6  Abo-Knopf ---
q=S['6']+.50; ch('pizz',S['6']+.03,'D3 A3 D4',.14,58); lauf('harfe',q-.30,.036,'A4 B4 D5 E5 G5 A5 B5',44,3,.3); treffer(q,'G2','G3 B3 D4 G4',94,.24); z=W('6',5)-.06; e=E1(q+.02,z-.02,4); tutti(q+.02,e,N1,B1,.86); lauf('klar',z+.10,.10,'B4 A4 G4 F#4 E4 D#4',54,0,.09); ch('trem',z+.10,'G3 B3 E4',max(.4,EN('6')-z+.05),40); n('pizz',EN('6')+.06,'E2',.3,60)
# --- 7  mein bester Freund: das Lied, warm.  Es bricht mitten im letzten Ton ab ---
z=S['7']+.03; q=S['7b']+.52; e=E1(z,q,7); warm(z,e,N1+',E5 1,D5 .5,B4 .5,A4 1',[(2,G_),(2,EM),(2,C_),(1,D_)],56,42,1,1)
q=S['7b']+1.16; n('piano',q,'E3',1.0,38); n('piano',q+.32,'B3',.8,30)
# --- 8  Kennen wir uns?  Spieluhr ---
z=S['8']+.06; line('box',z,.33,'D5 .5,B4 .5,G4 1.8',50,1.); line('box',z+1.10,.30,'A4 .5,B4 .5,D5 1.4',42,1.); ch('flaeche',z,'G3 B3',1.0,26); ch('flaeche',z+1.06,'F#3 A3',.82,26)
# --- 9  der Plan ---
q=S['9']+.12; treffer(q,'E2','G3 B3 E4',86,.24); z=q+.30; e=E1(z,34.40,12); ost(z,z+8*e,16,'E3 G3 B3 G3 E3 G3 B3 G3 C3 E3 G3 E3 C3 E3 G3 E3',46,.8,'E2'); ost(z+8*e,34.40,8,'D3 F#3 A3 D4 D3 F#3 A3 D4',60,2.,'D2'); line('mute',z,e,'E4 1,G4 1,B4 1.5,A4 .5,G4 1,E4 1,C5 1.9',60,.9); line('brass',z+8*e,e,'A4 1,B4 1,D5 1.8',70,.9); [dr(z+i*e,KICK if i%2==0 else SNARE,46+2*i) for i in range(12)]
# --- 10  Schritt eins: Pizza ---
q=S['10']+.02; ch('pizz',q,'G2 D3 G3 B3',.2,74); n('glock',q,'G6',.6,46); z=q+.28; e=E1(z,38.06,12); bossa(z,e,[(4,)+G_,(4,)+C_,(2,)+AM,(2,)+D_],1.1,28); line('floete',z,e,'B4 .5,D5 .5,G5 1,E5 .5,D5 .5,B4 1,C5 .5,E5 .5,G5 1,E5 1,C5 .9',50,.85); line('uku',z,e,'G4 .5,B4 .5,D5 .5,B4 .5,G4 .5,B4 .5,D5 .5,B4 .5,C4 .5,E4 .5,G4 .5,E4 .5,C4 .5,E4 .5,G4 .5,E4 .5',44,.8); line('fag',z+8*e,e,'A3 .5,G#3 .5,A3 1,F#3 .5,E3 .5,D3 .8',60,.7)
# --- 11  Schritt zwei: gewinnen lassen ---
q=S['11']+.02; ch('pizz',q,'A2 E3 A3 C4',.2,76); n('glock',q,'A6',.6,48); z=S['11.2']+.28; ost(q+.18,z-.03,8,'A3 C4 E4 C4 A3 D4 F#4 D4',50,2.,'A2',('pizz',)); treffer(z,'G2','G3 B3 D4 G4',90,.24); e=E1(z+.02,40.20,5); tutti(z+.02,e,N1+',D5 .8',[(2,G_),(2,EM),(1,G_)],.84)
# --- 12/13  Schritt drei: der Witz.  Der Bass wartet ---
q=S['12']+.02; ch('pizz',q,'B2 F#3 B3 D4',.2,78); n('glock',q,'B6',.6,50); schleich(q+.36,.19,'B2 C3 C#3 D3 D#3 E3',44); rahm(S['12']+.62,46,'E7')
z=S['13']+.03; e=E1(z,43.90,8)
for i in range(8): n('bass',z+i*e,('E2','G2','A2','B2','E2','G2','A2','B2')[i],e*.8,56); n('pizz',z+i*e,('E3','G3','A3','B3','E3','G3','A3','B3')[i],.12,40); dr(z+(i+.5)*e,37,26); [dr(z+(i+j/2)*e,SHAK,22-8*j) for j in range(2)]
n('pizz',S['13b']+.03,'B3',.2,54); n('pizz',S['13c']+.04,'E3',.2,50); q=EN('13c')+.06+.34; ch('pizz',q,'G2 D3 G3 B3',.2,64)
# --- 14  er lacht jedes Mal ---
z=S['14']+.02; e=E1(z,48.18,6); pk(z,e,'D5 .5,B4 .5,G4 1,A4 .5,B4 .5,D5 1,B4 .5,A4 .5,G4 .8',[(2,G_),(2,EM),(1,D_),(1,G_)],1.05,(('klar',62),('xyl',54),('pfeif',46)),0,32)
z=S['14.4']+.04; q=W('14',7)-.02; e=E1(z,q,3); warm(z,e,'D5 .5,B4 .5,G4 1,A4 .5,B4 .5',[(2,G_),(1,C_)],48,36,0,0); e=E1(q,50.86,3); warm(q,e,'G4 1,F#4 .5,G4 .5,E4 1',[(1,AM),(1,('B2','F#3','F#3 B3')),(1,EM)],46,34,0,0)
# --- 15  dieses Jahr bin ich muede: das Lied in Moll ---
z=S['15']+.10; e=E1(z,56.28,8); warm(z,e,'B4 .5,G4 .5,E4 1,F#4 .5,G4 .5,B4 1,C5 1,B4 .5,G4 .5,F#4 1.9',[(2,EM),(2,C_),(2,AM),(2,H7)],46,34,0,0)
# --- 16  ich bleibe zu Hause.  Dann klopft es: keine Musik ---
line('box',S['16']+.10,.44,'E5 1,B4 1,G4 1.8',38,1.); n('cello',S['16']+.10,'E2',1.5,34)
# --- Tuer: Licht ---
q=S['kl']+.40; lauf('harfe',q,.045,'G3 B3 D4 F#4 G4 B4 D5 F#5 G5 B5 D6',40,2,.6); ch('trem',q+.1,'G4 B4',.52,32); ch('flaeche',q+.1,'G3 D4',.55,34)
# --- 17/18  er weiss es noch ---
z=S['17']+.05; ch('flaeche',z,'G3 B3 D4',1.35,30); ch('flaeche',z+1.38,'E3 G3 C4',1.42,30); line('box',z,.36,'D5 .5,B4 .5,G4 2',44,1.); line('box',z+1.38,.36,'E5 .5,D5 .5,C5 2.4',42,1.)
z=S['18']+.05; ch('flaeche',z,'A3 C4 E4',.82,32); ch('trem',W('18',1),'F#3 A3 D4',.86,36); line('cel',W('18',1),.21,'A5 1,D6 1,F#6 1.8',42,1.)
# --- 19  jedes Jahr.  Das Lied waechst bis zur Umarmung ---
z=S['19']+.03; h_=S['hug']+.18; e=E1(z,h_,8); warm(z,e,N1+','+N2.replace('A4 2','A4 1,B4 .5,C5 .5'),[(2,G_),(2,EM),(2,C_),(2,D_)],56,42,1,0); ch('chor',z+4*e,'G3 C4 E4',2*e,38); ch('chor',z+6*e,'F#3 A3 D4',2*e,44); wirbel(h_-.42,'D2',7,.055,30,5)
e=E1(h_,71.16,4); warm(h_,e,'D5 .5,B4 .5,G4 1,A4 .5,B4 .5,E5 .95',[(2,G_),(2,('C3','G2','G3 C4 E4'))],66,52,2,1); ch('chor',h_,'G3 B3 D4',2*e,54); ch('chor',h_+2*e,'G3 C4 E4',1.95*e,52); ch('brass',h_,'G3 B3 D4',2*e,50); ch('brass',h_+2*e,'G3 C4 E4',1.95*e,48); n('pauke',h_,'G2',1.,72); n('bass',h_,'G1',2*e,60); n('bass',h_+2*e,'C2',1.9*e,58); dr(h_,49,44)
# --- 20  ein Fenster nach dem anderen ---
z=S['20']+.03; ch('pizz',z,'G3 B3 D4',.2,66); schleich(z+.20,.20,'G3 D3 E3 B2 C3 D3',46); line('klar',z+.20,.20,'D5 1,B4 1,G4 1,A4 1,B4 2.4',50,.85)
z=S['20b']+.02; ch('pizz',z,'A3 C4 E4',.2,68); schleich(z+.20,.205,'A2 E3 A2 C3 D3 A2 D3 F#3',46); line('fag',z+.20,.205,'E4 1,C4 1,A3 1,B3 1,C4 1,D4 2.6',54,.85)
z=S['20c']+.02; q=W('20c',5)-.03; e=E1(z,77.0,9); walzer(z,e,[('G2','G3 B3 D4'),('C3','G3 C4 E4'),('G2','G3 B3 D4')],1.05,24); line('floete',z,e,'D5 1,G5 1,D5 1,E5 2,C5 1,B4 1,D5 1,G4 .9',50,.9); n('glock',q,'D7',.5,44)
z=S['20d']+.04; line('uku',z,.16,'G4 1,B4 1,D5 1,G5 1,D5 1,B4 1,G4 1,B4 1,D5 1,G5 1,D5 1',46,.9); ch('flaeche',z,'G3 B3 D4',1.75,28); line('pfeif',z+.16,.16,'B4 2,D5 2,G5 4',38,.9); rahm(EN('20d')+.05,46,'D7')
# --- 21  alle wissen es noch: das Lied fuer alle ---
q=S['21']
for z,lo,c,v in ((.05,'G2','G3 B3 D4',70),(.35,'A2','A3 C4 E4',74),(.67,'B2','B3 D4 G4',80),(.97,'D3','A3 D4 F#4',86)): ch('pizz',q+z,lo+' '+c,.2,v); ch('ens',q+z,c,.26,v-14); n('glock',q+z,P(c.split()[-1])+24,.6,v-28)
z=q+1.28; ost(z,S['21.5']-.02,6,'D4 F#4 A4 D5 F#5 A5',56,4.,'D2'); z=S['21.5']+.02; e=E1(z,84.44,12); gross(z,.5,'G1','G3 B3 D4 G4',92); dr(z,49,70); tutti(z,e,N1+','+N2+','+N4.replace('G4 2','G4 1.7'),B1+B2+B4,.98); n('tuba',z,'G1',.4,80)
# --- 22/23  aber dann erinnern sich ja alle an ALLES ---
z=S['22']+.28; [(n('tuba',z+.36*i,p,.26,72),n('pizz',z+.36*i,P(p)+12,.14,50)) for i,p in enumerate(('E2','D#2','D2','C#2'))]; q=W('22',4)-.04; ch('trem',q,'G3 B3 E4',max(.5,EN('22')-q+.1),36); n('tuba',EN('22')+.16,'E1',.4,76)
z=S['23']+.26; [(n('fag',z+.30*i,p,.22,60),n('pizz',z+.30*i,p,.14,50)) for i,p in enumerate(('F#3','F3','E3','D#3'))]; ch('trem',z+1.24,'A3 C4 F#4',max(.5,EN('23')-z-1.2),38); n('tuba',EN('23')+.12,'F#1',.36,76)
# --- 24  Lauf!  Das Lied, viel zu schnell ---
z=S['end']+.02; q=94.30; e=E1(z,q,16); mel=N1+','+N2+','+N3+','+N4; line('klar',z,e,mel,68,.8); tutti(z,e,mel,B1+B2+B3+B4,1.0); polka(z,e,[(nb,)+c for nb,c in B1+B2+B3+B4],1.0,0,0,30); dr(z,49,62); gross(q,END-q-.03,'G1','G3 B3 D4 G4',100); dr(q,49,76); rahm(q+.02,62,'G7'); n('tuba',q,'G1',.36,90)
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
