# Eigene Musik fuer den Strick-Short: selbst komponierter Walzer.  Klaenge: FluidR3_GM (MIT)
# Idee: drei Aermel = Dreivierteltakt; das Thema faengt mit drei Toenen an (D G H). Schnee, Ente, Bus sind genau diese drei Toene. Am Ende elf Toene fuer elf Aermel.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,uku=24,pfeif=78,mute=59,honk=3,kit=0); ST={k:[] for k in PR}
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
# Der Strick-Walzer: Kopf = drei Toene (D G H), wie drei Aermel
M1='D5 1,G5 1,B5 1,B5 2,A5 1'; M2='C5 1,F#5 1,A5 1,A5 2,G5 1'; M3='B4 1,E5 1,G5 1,G5 1,F#5 1,E5 1'; M4='D5 1,F#5 1,A5 1,G5 3'
K1='B4 1,E5 1,G5 1,G5 2,F#5 1'; K2='A4 1,D#5 1,F#5 1,F#5 2,E5 1'
G_,D7,EM,AM,C_,B7=('G2','B3 D4 G4'),('D3','A3 C4 F#4'),('E2','B3 E4 G4'),('A2','A3 C4 E4'),('C3','C4 E4 G4'),('B2','A3 B3 D#4')
def kl(a,e,k,v=26): [dr(a+i*e/2,WBH if i%2 else WBL,v+(6 if i%6==0 else 0)-(i%3)*2) for i in range(k)]      # Stricknadeln
def wz(a,e,mel,bars,v=1.,ins=(('klar',56),('xyl',42)),pad=0,nad=22,tr=0):
    for s_,x in ins: line(s_,a,e,mel,x*v,.86 if s_ in('klar','floete','ens','brass','pfeif') else .5,tr)
    walzer(a,e,[(tp(lo,0),c) for lo,c in bars],v,pad); (kl(a,e,len(bars)*6,nad) if nad else None)
def drei(a,b,c,v=60,ins=('box','xyl','pizz')):                                      # eins, zwei, drei
    for i,(q,p) in enumerate(((a,'D5'),(b,'G5'),(c,'B5'))): [n(s_,q,p,.22 if i<2 else .5,v+5*i) for s_ in ins]; ch('pizz',q,('G2 B3','B2 D4','D3 G3 B3 D4')[i],.16,56+5*i); dr(q,WBL,34+4*i)
# --- 1  der Pullover: der Walzer faengt sofort an; eins, zwei, drei ---
wz(.02,.27,'D5 1,G5 1,B5 .9',[G_],1.05,(('klar',62),('xyl',50),('box',50))); rahm(.02,56); a=W('1',7); drei(a-.58,a-.30,a,64)
q=W('1',8)+.42; [(n('fag',q+.17*i,p,.13,58),n('pizz',q+.17*i,p,.12,54)) for i,p in enumerate(('G3','F3','E3'))]; n('fag',q+.55,'C#3',.34,62); n('pizz',q+.55,'C#3',.2,58)
# --- 2  Omas stricken im Akkord; Banane ---
z=3.05; h_=W('2',5)+.40; e=E1(z,h_,9); wz(z,e,M1+',C5 1,F#5 1,A5 .9',[G_,G_,D7],1.05,(('klar',60),('xyl',48),('pfeif',44)),0,34); lauf('xyl',h_+.02,.045,'A5 G5 F#5 E5 D5 C5 B4 A4',56,1); treffer(h_+.40,'G1','G2 B3 D4 F4',78,.24); [n('fag',h_+.66+.13*i,p,.11,56) for i,p in enumerate(('D3','B2','G2'))]
# --- 3  der Brieftraeger: stolzer Marsch, dann rennt er ---
z=6.05; r_=W('3',4); e=E1(z,r_-.02,5); line('fag',z,e,'G3 1,D3 1,G3 1,B3 1,D4 .9',62,.7); line('brass',z,e,'G4 1,D4 1,G4 1,B4 1,D5 .9',56,.7); [dr(z+i*e,KICK if i%2==0 else SNARE,54) for i in range(5)]
e=E1(r_,8.74,10); trab(r_,e,10,'E2','B2',78,34,1); ost(r_,8.72,20,'E4 G4 B4 G4 E4 G4 C5 G4 D#4 F#4 B4 F#4',58,.8); line('brass',r_,e,'E5 1,G5 1,B5 1,B5 1,A5 1,G5 1,F#5 1,A5 1,B5 1.8',74,.85); dr(r_,49,58)
# --- 4  Krone: suesser Walzer, Koenigsfanfare, Zahnarzt ---
z=8.80; e=E1(z,W('4',5)-.03,5); line('box',z,e,'D5 1,G5 1,B5 1,D6 1.9',58,1.); line('cel',z,e,'D5 1,G5 1,B5 1,D6 1.9',50,1.); walzer(z,e,[('G2','B3 D4 G4')],.8,30); gl('harfe',z+3*e,.035,'G4 B4 D5 G5 B5 D6',42,2,.4)
z=W('4',5)-.02; e=.145; line('brass',z,e,'D5 1,D5 .5,D5 .5,G5 2,B5 1.5,G5 .5,D6 4.6',84,.86); line('ens',z+2*e,e,'G4 2,B4 2,D5 4.6',62,.95); gross(z+2*e,1.40,'G2','G3 B3 D4 G4',72); wirbel(z,'G2',4,.07,40,6); gl('harfe',z+.80,.04,'G4 B4 D5 G5 B5 D6 G6 B6',46,2,.6); dr(z+2*e,49,56)
z=EN('4')+.50; treffer(z,'C#2','C#3 G3 Bb3 E4',92,.34); ch('trem',z+.02,'C#4 E4 G4 Bb4',.42,54); q=W('4b',3)+.10; rahm(q,72,'G6'); ch('pizz',q,'G3 B3 D4 G4',.2,56); [n('cel',q+.10+.07*i,p,.3,46-3*i) for i,p in enumerate(('B6','D7','G7'))]; [(n('pizz',q+.62+.16*i,p,.12,54),n('fag',q+.62+.16*i,p,.12,50)) for i,p in enumerate(('D3','G2'))]
# --- 4c  sie haben immer recht ... nur anders ---
z=13.46; e=E1(z,W('4c',3)-.03,6); wz(z,e,'D4 1,G4 1,B4 1,B4 2,A4 .9',[G_,G_],.8,(('fag',60),('klar',44)),0,20); q=W('4c',7)+.10; lauf('cel',q-.62,.062,'D7 B6 A6 G6 F#6 E6 D6 B5 A5 G5',36,3); lauf('xyl',q-.62,.062,'D6 B5 A5 G5 F#5 E5 D5 B4 A4 G4',34,3); treffer(q,'G1','G2 D3 G3 B3',88,.24); [n('cel',q+.16+.11*i,('B5','C6')[i%2],.12,44-2*i) for i in range(10)]; ch('trem',q+.14,'G4 B4 D#5',1.05,38)
# --- 5  Tommy und der Fallschirm ---
q=W('5',3); schleich(16.80,.155,'E3 B2 E3',52); treffer(q,'E2','E3 G3 Bb3 C#4',76,.24); ch('trem',q+.02,'G4 Bb4 C#5 E5',.66,44); [n('bass',q+.16+.16*i,'E2',.1,52) for i in range(4)]
z=W('5',4); e=E1(z,20.15,9); wz(z,e,'E3 1,G3 1,B3 1,B3 2,A#3 1,F#3 1,A3 1,E3 .8',[EM,EM,('B2','A3 D#4 F#4')],.75,(('fag',62),),0,16)
# --- 6  jeden Morgen nachzaehlen ---
z=20.25; e=E1(z,W('6',5)-.02,6); wz(z,e,M1,[G_,('B2','B3 D4 G4')],.85,(('floete',54),('uku',46)),0,24); q=W('6',5); [(n('pizz',q+.17*i,p,.14,56+3*i),n('xyl',q+.17*i,P(p)+24,.1,40+3*i)) for i,p in enumerate(('C3','D3','E3','F#3'))]
a,b=W('7',0),W('7',1); [(n(s_,q,p,.3,v)) for q,p in ((a,'D5'),(b,'G5')) for s_,v in (('box',62),('xyl',52),('pizz',54))]; ch('pizz',a,'G2 B3',.16,56); ch('pizz',b,'B2 D4',.16,56); q=EN('7')+.10; [n('mute',q+.20*i,p,.18 if i<2 else .42,62-4*i) for i,p in enumerate(('B4','Bb4','A4'))]
# --- 8  der Trainer: Boxhymne ---
BX='G4 1,G4 .5,G4 .5,D5 2,Bb4 1,D5 1'; z=24.08; e=E1(z,W('8',6)-.03,6); trab(z,e,6,'G2','D2',72,30,1); line('brass',z,e,BX,80,.86); line('ens',z,e,BX,56,.9); [n('pauke',z+i*e,'G2',.2,58) for i in (0,2,4)]
q=W('8',6)-.02; ch('chor',q,'G3 B3 D4 G4 B4',1.05,64); ch('ens',q,'G4 B4 D5 G5',1.05,56); ch('trem',q,'B4 D5 G5',1.05,40); gl('harfe',q,.04,'G3 B3 D4 G4 B4 D5 G5 B5 D6 G6',46,2,.7); n('bass',q,'G1',1.,52); rahm(q+.10,58,'B6')
q=EN('8b')+.02; line('brass',26.40,.17,'G4 1,G4 .5,G4 .5,D5 2.6',58,.8); lauf('klar',q+.02,.075,'D5 C#5 C5 B4 Bb4 A4 G#4',52,-1); n('fag',q+.60,'G2',.3,66); n('pizz',q+.60,'G2',.2,62); n('pauke',q+.60,'G2',.3,50)
# --- 9  Oma schweigt ---
z=28.10; e=E1(z,29.95,6); line('box',z,e,'D5 1,G5 1,B5 1,B5 2,A5 1',54,1.0); ch('flaeche',z,'E3 B3 G4',3*e,34); ch('flaeche',z+3*e,'C3 A3 F#4',3*e,36); [n('pizz',z+i*e,p,.14,46) for i,p in enumerate(('E3','B3','G4','A2','F#3','C4'))]; kl(z,e,12,20)
q=W('9b',1); gl('harfe',q-.05,.045,'D4 F#4 A4 C5 E5 F#5 A5 C6',42,2,.7); ch('trem',q,'F#4 A4 C5 E5',.78,34); rahm(EN('9b')+.02,60,'F#6')
# --- 10  Abo ---
z=31.38; e=E1(z,W('10',9)-.03,12); wz(z,e,M1+','+M2,[G_,G_,D7,G_],1.,(('klar',58),('xyl',46),('pfeif',46)),0,28); [dr(z+(3*i+j)*e,CLAP,40) for i in range(4) for j in (1,2)]
q=W('10',11)-.02; treffer(q,'G1','G3 B3 D4 G4',84,.30); n('glock',q,'D6',.5,50); line('fag',W('10',9),.17,'D3 .5,E3 .5,F#3 .9',56,.8); lauf('klar',EN('10')+.02,.07,'G5 F5 D5 B4 G4',48,-1)
# --- 11/12  Handschuh, Kekse, Ente ---
z=35.46; e=E1(z,38.45,21); schleich(z,e,'G2 D3 G3 D3 G2 D3 E2 B2 E3 B2 E2 B2 A2 E3 A3 E3 A2 E3 D3 A2 D3',54); line('klar',z,e,'D4 1,G4 1,B4 1,B4 2,A4 1,B3 1,E4 1,G4 1,G4 2,F#4 1',44,.7); q=W('11',10)-.03; [n('xyl',q+.15*i,p,.09,42+2*i) for i,p in enumerate(('D5','E5','F#5','G5','A5','B5'))]
q=W('12',2)-.02; ch('pizz',q,'G3 B3 D4 G4',.18,70); rahm(q,62,'G6'); lauf('xyl',q-.16,.05,'D5 F#5 A5',44,4); [(n('klar',40.42+.10*i,p,.08 if i<2 else .24,56),n('xyl',40.42+.10*i,p,.08,44)) for i,p in enumerate(('D5','G5','B5'))]; ch('pizz',40.62,'G2 D3 B3',.16,54)
# --- 13  der Sturm ---
z=40.98; ost(z,43.98,24,'E3 B3 E4 B3 G3 B3 E4 B3 C3 G3 E4 G3 D#3 B3 F#4 B3',56,1.3,'E2'); q=W('13',3); gross(q,.50,'E2','E3 B3 E4 G4',90); dr(q,49,76); e=E1(q,43.95,9); line('brass',q,e,'B3 1,E4 1,G4 1,G4 2,F#4 1,A4 1,G4 1,F#4 .9',86,.92); line('ens',q,e,'B4 1,E5 1,G5 1,G5 2,F#5 1,A5 1,G5 1,F#5 .9',66,.95); wirbel(41.0,'E2',8,.052,36,5); wirbel(43.30,'B1',12,.052,38,3); trab(q,e,9,'E2','B1',66,24,1)
# --- 14  und Oma war da draussen ---
z=44.05; e=E1(z,W('14',5)-.05,3); line('cello',z,e,'B3 1,E4 1,G4 .95',66,.98); line('floete',z,e,'B4 1,E5 1,G5 .95',48,.98); ch('flaeche',z,'E3 B3 E4',3*e,38); ch('trem',z,'E4 G4 B4',3*e,30); q=W('14',5)-.05; ch('piano',q,'A2 E3 A3 C4 E4',1.8,54,.02); n('cello',q,'A2',1.8,50); line('piano',q+.02,.42,'E5 1,D5 1,C5 1,B4 1.2',54,1.); line('box',q+.02,.42,'E5 1,D5 1,C5 1,B4 1.2',44,1.); ch('flaeche',q,'A3 C4 E4',1.8,34)
# --- 15  niemand geht raus ---
treffer(47.58,'E2','E3 G3 B3 E4',86,.32); ch('trem',47.62,'E4 G4 B4',1.95,46); ost(47.62,49.58,14,'E3 G3 B3 G3 E3 G3 C4 G3 D#3 F#3 B3 F#3',50,.8,'E2'); q=W('15',4); treffer(q,'B1','B2 F#3 B3 D#4',90,.36); lauf('floete',q+.10,.05,'D#5 E5 F#5 G5 A5 B5 C6 D6 D#6 E6 F#6',54,-1); lauf('xyl',q+.10,.05,'D#5 E5 F#5 G5 A5 B5 C6 D6 D#6 E6 F#6',40,-1); ch('trem',q+.06,'D#4 F#4 A4 B4',1.15,42)
# --- 16/17  ich bin rausgegangen; Tommy ---
z=51.0; f_=W('17',0)-.42; e=E1(z,f_,6); trab(z,e,6,'E2','B1',80,30,1); line('brass',z,e,'B4 1,E5 1,G5 1,G5 2,F#5 .9',86,.92,-12); line('ens',z,e,'B4 1,E5 1,G5 1,G5 2,F#5 .9',74,.96); ost(z,f_,12,'E4 G4 B4 G4 E4 G4 C5 G4 D#4 F#4 B4 F#4',50,.8); dr(z,49,60)
z=f_; e=E1(z,z+1.60,9); wz(z,e,M1+',A5 1,G5 1,D5 .8',[G_,G_,G_],1.05,(('pfeif',62),('xyl',50),('klar',50)),0,0); gl('harfe',z,.05,'G4 B4 D5 G5 B5 D6',40,2,.4)
# --- 18  Rufen ins Nichts ---
z=54.32; ch('chor',z,'E3 B3 F#4',2.25,46); n('cello',z,'E2',2.25,48); n('bass',z,'E1',2.2,42); ch('trem',z,'B3 E4',2.2,26); q=EN('18')+.05; line('floete',q,.36,'B5 1,E6 1.6',44,.98); n('cel',q+.02,'B5',.5,30); n('cel',q+.38,'E6',.7,30)
# --- 19  die Haltestelle ---
z=56.68; q=W('19',5); ch('ens',z,'E3 G3 B3 E4',q-z,40); n('cello',z,'E2',q-z,48); line('ens',z,E1(z,q,3),'B4 1,E5 1,G5 1',50,.99); ch('ens',q,'C4 E4 G4 D5',1.35,52); ch('chor',q,'C4 E4 G4',1.35,50); n('cello',q,'C2',1.35,54); n('bass',q,'C2',1.3,46); line('piano',q,.34,'G5 2,F#5 1,D5 1.2',52,1.); gl('harfe',q+.03,.06,'C4 E4 G4 B4 D5 G5',38,2,.7)
# --- 20-22  Oma: das Thema langsam in Moll ---
z=59.14; e=E1(z,66.86,15); thB(z,e,'B4 1,E5 1,G5 1,G5 2,F#5 1,A4 1,C5 1,E5 1,E5 2,D5 1,C5 1,B4 1,A4 1.0',((3,'E2','G3 B3 E4'),(3,'C3','G3 C4 E4'),(3,'A2','A3 C4 E4'),(3,'B2','G3 B3 D4'),(3,'D3','F#3 A3 C4')),56,34,0); line('box',z+9*e,e,'E5 2,D5 1,C5 1,B4 1,A4 1',34,1.)
# --- 23  der Groschen faellt: Herzschlag, dann Schnee (D), Ente (G), Bus (H) ---
z=66.92; a,b,c=W('23b',0)-.02,W('23b',2)-.02,W('23b',4)-.02; [(n('bass',z+.42*i,'D2',.14,52+4*i),n('pauke',z+.42*i,'D2',.18,38+5*i),n('bass',z+.42*i+.14,'D2',.10,42+4*i)) for i in range(5)]; ch('trem',z,'C4 F#4 A4',a-z-.10,34); q=W('23',4); ch('ens',q,'C4 F#4 A4',a-q-.10,46); wirbel(a-.62,'D2',11,.050,26,5)
for q,p,lo,cc,d,v in ((a,'D5','G2','G3 B3 D4',b-a,74),(b,'G5','E2','G3 B3 E4',c-b,80),(c,'B5','C2','G3 C4 E4 G4',max(.3,70.49-c),88)): [n(s_,q,p,d*.98,v-x) for s_,x in (('piano',8),('ens',6),('brass',16),('glock',18),('cel',22),('floete',24))]; ch('ens',q,cc,d*.98,v-20); ch('brass',q,cc,min(d*.9,.5),v-14); ch('chor',q,cc,d*.98,v-22); n('bass',q,lo,d*.95,v-12); n('cello',q,P(lo)+12,d*.95,v-18); n('pauke',q,P(lo) if P(lo)>38 else P(lo)+12,.6,v); dr(q,KICK,84)
dr(c,49,62); gl('harfe',c+.10,.055,'C4 E4 G4 B4 D5 E5 G5 B5 D6 G6 B6',42,2,.7); wirbel(70.62,'D2',12,.052,30,5); ch('ens',70.52,'D4 F#4 A4 C5',.72,58); n('bass',70.52,'D2',.72,56)
# --- 24  zwei Koepfe, ein Kragen; dann der ganze Walzer, warm ---
z=71.30; p1,p2,p3=W('24',4)-.02,W('24',4)+.12,W('24',6)-.02; lauf('pizz',z,E1(z,p1,12),'D3 F#3 A3 D3 F#3 A3 C4 A3 F#3 A3 C4 D4',50,1.4); lauf('klar',z,E1(z,p1,12),'D4 E4 F#4 G4 F#4 G4 A4 B4 A4 B4 C5 C#5',44,1.4); kl(z,.15,12,26)
ch('pizz',p1,'G3 B3 D4',.16,72); rahm(p1,60,'D6'); ch('pizz',p2,'B3 D4 G4',.16,74); rahm(p2,62,'G6'); gross(p3,.78,'G1','G3 B3 D4 G4 B4',94); rahm(p3,70,'B6'); dr(p3,49,74); gl('harfe',p3+.02,.04,'G4 B4 D5 G5 B5 D6 G6 B6',48,2,.6)
z=EN('24')+.42; e=E1(z,79.12,18); HB=[G_,('E2','B3 E4 G4'),('C3','C4 E4 G4'),('G2','B3 D4 G4'),('A2','A3 C4 E4'),('D3','A3 C4 D4')]
mel=M1+','+'C5 1,E5 1,G5 1,G5 2,D5 1,'+M3; a6=6*e
line('ens',z,e,M1,78,.98); line('brass',z,e,M1,64,.95,-12); line('floete',z,e,M1,56,.97,12); line('piano',z,e,mel,58,1.); line('ens',z+a6,e,'C5 1,E5 1,G5 1,G5 2,D5 1,'+M3,50,.98); line('klar',z+a6,e,'C5 1,E5 1,G5 1,G5 2,D5 1,'+M3,46,.92)
for b_,(lo,c_) in enumerate(HB):
    t_=z+3*b_*e; k_=1. if b_<2 else .72; n('cello',t_,lo,3*e*.97,60*k_); n('bass',t_,lo,2.6*e,54*k_); ch('ens',t_,c_,3*e*.98,50*k_); ch('flaeche',t_,c_,3*e*1.0,44*k_); ch('harfe',t_+e,c_,.4,46*k_,.012); ch('harfe',t_+2*e,c_,.4,42*k_,.012); (ch('chor',t_,c_,3*e*.98,50),n('pauke',t_,lo,.5,56)) if b_<2 else None
q=W('25',7)-.03; rahm(q,58,'D6'); ch('pizz',q,'G3 B3 D4',.16,60)
# --- 26  You knew? ---
q=EN('26')+.05; [(n('pizz',q+.17*i,p,.14,56),n('fag',q+.17*i,p,.14,52)) for i,p in enumerate(('G3','F#3','D3'))]
# --- 27  der Mantel blieb am Haken ---
z=80.28; k=W('27',5)-.05; e=E1(z,k,3); thB(z,e,'G4 1,B4 1,D5 .98',((3,'C3','G3 C4 E4'),),52,34); e2=E1(k,83.18,3); thB(k,e2,'E5 1,D5 1,C5 .98',((3,'A2','A3 C4 E4'),),54,36); line('box',k,e2,'E5 1,D5 1,C5 .98',46,1.)
z=EN('27')+.12; e=.26; line('box',z,e,'D5 1,G5 1,B5 2.6',58,1.); line('cel',z,e,'D5 1,G5 1,B5 2.6',46,1.); line('piano',z,e,'D5 1,G5 1,B5 2.6',54,1.); ch('flaeche',z,'G3 B3 D4',1.25,42); ch('ens',z+2*e,'G3 B3 D4 G4',.74,46); n('cello',z,'G2',1.25,48); gl('harfe',z+2*e,.05,'G4 B4 D5 G5 B5 D6',36,2,.5)
# --- 28  nach Hause: gepfiffener Walzer, Laterne ---
z=84.46; h_=W('28',4)-.05+.92; e=E1(z,h_,9); wz(z,e,M1+',C5 1,F#5 1,A5 .8',[G_,G_,D7],.95,(('pfeif',56),('klar',48),('uku',44)),0,0); [dr(z+i*e,SHAK,24) for i in range(9)]; treffer(h_,'G1','G2 D3 F3 B3',82,.22); [n('cel',h_+.15+.10*i,('B5','C6','A5')[i%3],.12,42-3*i) for i in range(6)]
# --- 29  drei Arme! zwei Koepfe! ---
z=EN('28')+.64; ch('trem',z,'G3 Bb3 D4 G4',.36,50); wirbel(z,'G2',6,.05,36,6); z=W('29',0)-.02; q=W('29',3)-.02; line('brass',z,E1(z,q,3),'G4 1,G4 .5,G4 .5,G4 .9',78,.8); gross(q,.72,'G1','G3 B3 D4 G4',96); dr(q,49,78); line('brass',q,.155,'D5 2,B4 1,D5 1',90,.9); rahm(q,60)
z=W('29b',0)-.02; q=W('29b',2)-.02; ch('trem',z,'C#4 E4 G4 Bb4',q-z,50); treffer(q,'C#2','C#3 G3 Bb3 E4',90,.40); n('honk',q+.46,'C#3',.14,56) if 0 else None
z=EN('29b')+.20; e=E1(z,91.04,7); line('brass',z,e,'G4 1,G4 .5,G4 .5,D5 2,B4 1,G5 1.9',90,.88); line('ens',z,e,'G5 1,G5 .5,G5 .5,D6 2,B5 1,G6 1.9',62,.9); trab(z,e,7,'G2','D2',84,36,0); [ch('ens',z+k_*e,c_,w_*e*.96,60) for k_,w_,c_ in ((0,2,'G3 B3 D4'),(2,2,'B3 D4 G4'),(4,1,'C4 E4 G4'),(5,2,'B3 D4 G4 B4'))]; dr(z,49,72); gl('harfe',z+5*e,.03,'G4 B4 D5 G5 B5 D6',46,2,.4)
# --- 30/31  ein Jahr spaeter: elf Aermel = elf Toene ---
z=91.14; e=E1(z,93.20,9); wz(z,e,M1+','+'B4 1,E5 1,G5 .9',[G_,G_,EM],.85,(('box',56),('floete',46)),0,30)
T0=W('31',2)-.10; sm=lambda x: x*x*(3-2*x)
def auf(i):                                                                        # wann der i-te Aermel herausspringt (wie in lang())
    lo,hi=0.,1.
    for _ in range(40): m_=(lo+hi)/2; lo,hi=(m_,hi) if 9*sm(m_)<1.02+i*.74 else (lo,m_)
    return T0+1.52*hi
AE=[auf(i) for i in range(11)]; TO='D4 E4 F#4 G4 A4 B4 C5 D5 E5 F#5 G5'.split()
for i,(q,p) in enumerate(zip(AE,TO)): v=54+3.2*i; [n(s_,q,P(p)+o_,(.13 if i<10 else .55),v-x) for s_,o_,x in (('xyl',12,6),('pizz',0,0),('brass',0,14),('klar',0,8),('glock',12,22))]; dr(q,WBL if i%2 else WBH,40+3*i); n('bass',q,'D2' if i<10 else 'G2',.12,50+3*i)
q=AE[10]; gross(q,.62,'G1','G3 B3 D4 G4',90); dr(q,49,66); ch('trem',AE[0],'A3 C4 F#4',q-AE[0],36)
# --- 31b  und ein Wal ---
q=W('31b',2)-.03; [n(s_,q,p,1.05,v) for s_,p,v in (('chor','G2',74),('chor','D3',70),('chor','A3',64),('cello','G2',64),('bass','G1',66),('ens','D3',44),('ens','A3',42))]; n('pauke',q,'G1',.8,70); line('box',95.70,.13,'D5 1,G5 .9',44,.9)
z=EN('31b')+.62; [(n('klar',z+.12*i,p,.10 if i<2 else .26,54),n('pizz',z+.12*i,P(p)-12,.10,50),n('xyl',z+.12*i,p,.1,40)) for i,p in enumerate(('D5','G5','Bb4'))]
# --- 32  die Pullover-Raupe: der ganze Walzer ---
z=97.70; e=E1(z,END-.06,18); mel=M1+','+M2+','+M4; bars=[G_,('B2','B3 D4 G4'),D7,G_,D7,G_]
wz(z,e,mel,bars,1.12,(('klar',66),('xyl',52),('pfeif',54)),36,30); line('brass',z,e,mel,72,.88,-12); line('ens',z,e,mel,64,.94); line('floete',z,e,mel,50,.9,12); dr(z,49,58)
for b_ in range(6): dr(z+3*b_*e,KICK,72); [dr(z+(3*b_+j)*e,SNARE,38) for j in (1,2)]; [dr(z+(3*b_+j)*e,CLAP,42) for j in (1,2)]; [dr(z+(3*b_+j/2)*e,JING,22) for j in range(6)]; ch('ens',z+3*b_*e,bars[b_][1],3*e*.96,46); n('bass',z+3*b_*e,bars[b_][0],1.4*e,64)
q=END-2.35; wirbel(q-.30,'D2',12,.052,30,4); ch('chor',q+.35,'G3 B3 D4',max(.1,z+12*e-q-.35),48); ch('chor',z+12*e,'A3 C4 F#4',.62,50); rahm(z+15*e,66); gl('harfe',z+15*e,.035,'G4 B4 D5 G5 B5 D6 G6',46,2,.5)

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
