# Eigene Musik fuer den NPC-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT) und selbst gerechnete 8-Bit-Stimmen
# Idee: Die drei Saetze des NPC sind die drei Zeilen des Dorf-Lieds. Die dritte endet als Frage; erst "Thank you for stopping." loest sie auf.
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,uku=24,pfeif=78,mute=59,honk=3,kit=0,p1=0,p2=0,p3=0,tri=0); ST={k:[] for k in PR}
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
# Die drei Saetze des NPC SIND die Melodie: jeder Satz eine Zeile, die dritte endet als offene Frage. Erst "Thank you for stopping." (Zeile 4) loest sie auf.
MEL={1:'E5 .5,G5 .5,A5 .5,G5 .5,C6 2',2:'D5 .5,F5 .5,A5 .5,G5 .5,E5 2',3:'C5 .5,D5 .5,E5 .5,G5 .5,A5 .5,B5 1.5',4:'C6 1,A5 .5,G5 .5,E5 1,C5 2'}
NOT={1:'E5 G5 A5 G5 C6',2:'D5 F5 A5 G5 E5',3:'C5 D5 E5 G5 A5 B5',4:'C6 A5 G5 E5 C5',5:'C5 D5 E5 G5 B5',6:'D5 E5 G5 A5 B5'}
cC,cD,cA,cF,cG=(2,'C2','G2','C4 E4 G4'),(2,'D2','A2','D4 F4 A4'),(2,'A2','E2','C4 E4 A4'),(2,'F2','C3','C4 F4 A4'),(2,'G2','D3','B3 D4 G4')
HAR={1:(cC,cC),2:(cD,cA),3:(cF,cG),4:(cF,(3,'C2','G2','C4 E4 G4'))}
def silben(i,art):
    z=[x[1] for x in L[i]['words']]; e=EN(i)
    if art==1: return [z[0],(z[0]+z[1])/2,z[1],z[2],z[3]]
    if art==2: return [z[0],z[1],(z[1]+z[2])/2,z[2],z[2]+.4*(e-z[2])]
    if art==3: return z[:5]+[z[4]+.45*(e-z[4])]
    if art==4: return z[:4]+[z[3]+.45*(e-z[3])]
    if art==5: return z[:5]
    if art==6: return z[:4]+[z[3]+.45*(e-z[3])]
def satz(i,art,ins=(('p1',56),('xyl',40)),tr=0,end=.45):          # die Melodie spricht im Rhythmus des Satzes mit
    z=silben(i,art); ps=NOT[art].split()
    for k,(q,p) in enumerate(zip(z,ps)): [n(s_,q,P(p)+tr,(z[k+1]-q)*.94 if k+1<len(z) else end,v+(6 if k==len(ps)-1 else 0),.002) for s_,v in ins]
def dorf(q,e,teile=(1,2,3),v=1.,tr=0,orch=1,arp_=1,trm=1,clap=0,stolz=0):       # das Dorf-Lied: 8-Bit-Stimme und kleines Orchester zusammen
    k=0
    for z in teile:
        line('p1',q+k*e,e,MEL[z],62*v,.80,tr); bars=tb(HAR[z],tr)
        if orch: line('xyl',q+k*e,e,MEL[z],44*v,.4,tr); line('pfeif',q+k*e,e,MEL[z],46*v,.86,tr); line('klar',q+k*e,e,MEL[z],54*v,.7,tr)
        if stolz: line('brass',q+k*e,e,MEL[z],70*v,.86,tr-12); line('ens',q+k*e,e,MEL[z],60*v,.9,tr)
        polka(q+k*e,e,bars,v,0,0,0)
        for nb,lo,l2,c in bars:
            g=c.split(); g=g+[g[1]]
            for j in range(nb*4): n('p2',q+(k+j/4)*e,P(g[j%4])+12,e*.22,30*v*arp_,.001) if arp_ else None
            for b in range(nb): n('tri',q+(k+b)*e,P(lo)+12,e*.44,60*v,.002); n('tri',q+(k+b+.5)*e,P(l2)+(12 if P(l2)<48 else 0),e*.40,50*v,.002)
            if trm:
                for b in range(nb): dr(q+(k+b)*e,KICK if b%2==0 else SNARE,(66 if b%2==0 else 50)*v*trm); dr(q+(k+b)*e,HAT,22*trm); dr(q+(k+b+.5)*e,HAT,30*trm); dr(q+(k+b+.75)*e,HAT,16*trm)
            if clap: [dr(q+(k+b)*e,CLAP,48) for b in range(1,nb,2)]
            k+=nb
def nurbis(sts,a,b,cut):                                          # Instrumente hoeren mittendrin auf
    for s_ in sts: ST[s_]=[(t,p,min(d,max(.03,cut-t)),v) if a<=t<cut else (t,p,d,v) for t,p,d,v in ST[s_] if not (cut-.02<=t<b)]
def blitz_(q,rate,k,v0=54,tr=0):                                  # SKIP gehaemmert: das Lied springt mit jedem Druck einen Halbton hoeher
    for i in range(k): n('p1',q+i/rate,72+tr+i,.045,v0+i,.001); n('p1',q+(i+.5)/rate,76+tr+i,.04,v0-6+i,.001); n('pizz',q+i/rate,60+tr+i,.08,v0+i,.002); n('tri',q+i/rate,48+tr+i,.06,v0,.001); dr(q+i/rate,HAT,26+i); dr(q+i/rate,SNARE if i%2 else KICK,34+2*i)
E1=lambda a,b,k: (b-a)/k
# --- 1  Dorfplatz: das ganze Lied, sofort ---
dorf(.015,E1(.015,2.885,12),(1,2,3),1.05); dr(.015,49,46); rahm(.02,60)
# --- 2  Welcome to our town! (Zeile 1 im Sprechrhythmus) ---
polka(2.90,.2065,((2,'C2','G2','C4 E4 G4'),(2,'C2','G2','C4 E4 G4'),(2,'F2','C3','C4 F4 A4'),(2,'G2','D3','B3 D4 F4')),.8,0,0,24); satz('2',1); lauf('xyl',4.12,.10,'G5 A5 B5 D6',44,1)
# --- 3  Nice weather today! mitten im Gewitter: das Orchester tobt, die Melodie bleibt froehlich ---
treffer(4.56,'D2','D3 A3 D4 F4',84,.34); ch('trem',4.56,'D4 F4 A4 D5',.52,58); ch('trem',5.10,'C#4 E4 G4 A4',.92,58); wirbel(4.70,'D2',9,.052,40,3); treffer(5.42,'A1','A2 E3 A3 C#4',80,.32); lauf('ens',4.62,.065,'D5 C#5 C5 B4 Bb4 A4 G#4',52,1); lauf('ens',5.50,.065,'A4 Bb4 B4 C5 C#5 D5 Eb5 E5',52,2); satz('3',2,(('p1',66),('glock',44)))
# --- 4  Have you seen my chicken? auf Zehenspitzen ---
schleich(6.09,.142,'F2 C3 F2 C3 G2 D3 G2 D3',56); satz('4',3,(('p1',56),('klar',50))); ch('pizz',7.22,'G3 B3 F4',.16,54); n('fag',7.22,'G2',.2,52); n('xyl',7.44,'B5',.1,44); n('xyl',7.55,'F6',.1,46)
# --- 5  Drache: Endgegner-Musik, bricht ab ---
treffer(7.77,'C2','C3 G3 C4 Eb4',96,.36); dr(7.77,49,66); ch('trem',7.80,'C4 Eb4 G4',.42,50); z=S['5.2']+.04; ost(z,9.80,12,'C4 G4 Eb4 G4 C4 Ab4 Eb4 F#4',62,1.4,'C2'); e=(9.80-z)/6; line('brass',z,e,'C4 1.5,G4 .5,F#4 1,G4 1,Ab4 1.9',84,.94); line('p1',z,e,'C5 1.5,G5 .5,F#5 1,G5 1,Ab5 1.9',52,.9); trab(z,e,6,'C2','G2',74,30,1.5)
# --- 5b nur er, das Feuer und der Marshmallow ---
satz('5b',2,(('p1',52),('uku',48))); ch('uku',10.98,'C4 E4 G4',.4,42,.02); n('tri',10.98,'C3',.25,46)
# --- 6  niemand hoert zu; jeder SKIP wirft das Lied an eine andere Stelle ---
e=.300; line('fag',11.55,e,'E3 .5,G3 .5,A3 .5,G3 .5,C4 1.9',58,.8); polka(11.55,e,(cC,cC),.75,0,0,0)
for q,p,d in ((12.79,'D5',.10),(12.91,'F5',.10),(13.05,'C5',.10),(13.17,'D5',.10),(13.34,'E5',.10),(13.46,'G5',.10),(13.58,'A5',.10),(13.70,'G5',.10),(13.82,'C6',.28)): n('p1',q,p,d,56,.001); n('xyl',q,p,.08,40)
for q,c,lo in ((12.79,'D4 F4 A4','D3'),(13.05,'C4 F4 A4','F2'),(13.34,'C4 E4 G4','C3'),(13.58,'C4 E4 G4','G2'),(13.82,'C4 E4 G4','C3')): ch('pizz',q,c,.12,46); n('tri',q,lo,.18,52)
blitz_(S['6b'],9.5,15)
# --- 7  sie springen auf meinen Kopf: vier Treffer, jeder hoeher ---
q=S['7']; H_=[q+h for h in (.60,.98,1.34,1.70)]; polka(q+.03,.19,((3,'C2','G2','C4 E4 G4'),),.9,0,0,26); line('klar',q+.03,.19,'E5 .5,G5 .5,A5 .5,G5 .5,E5 .9',56,.6)
for k,(h,c,lo,t_) in enumerate(zip(H_,('C4 E4 G4','C4 F4 A4','B3 D4 G4','C4 E4 G4 C5'),('C2','F2','G2','C2'),('C6','D6','E6','G6'))): ch('pizz',h,c,.16,72); ch('brass',h,c,.14,56); n('bass',h,lo,.16,66); n('tri',h,P(lo)+12,.14,60); n('xyl',h,t_,.1,62); n('p1',h,P(t_)-12,.12,56); dr(h,KICK,74); (lauf('xyl',h+.12,.055,('C5 D5 E5','F5 G5 A5','G5 A5 B5')[k],44,3) if k<3 else None)
line('fag',17.50,.115,'G3 1,E3 1,C3 1',58,.7)
# --- 8  die Hose: schleichen, dann Verfolgungsjagd ---
schleich(17.90,.118,'C3 G2 C3 F#2 C3 G2',54); dorf(S['8.4']+.01,E1(S['8.4']+.01,S['8b']-.02,8),(1,2),.95,0,1,0,1.1); lauf('xyl',19.72,.05,'C6 D6 E6 G6 C7',42,2)
satz('8b',1,(('p1',50),)); [n(s_,q,p,.16,v) for q,p in ((21.20,'G3'),(21.46,'C3')) for s_,v in (('fag',60),('pizz',52))]
# --- 9  Abo: mit Klatschen; dann der Zeigefinger ---
dorf(22.08,E1(22.08,24.46,8),(1,2),.95,0,1,1,1,1); wirbel(24.52,'G1',5,.050,40,6); treffer(S['9.7']+.33,'C2','C3 Eb3 G3 C4',90,.30); n('fag',S['9.7']+.33,'C2',.5,64); n('fag',25.42,'G2',.14,54); n('fag',25.60,'C2',.24,58); n('pizz',25.42,'G2',.12,50); n('pizz',25.60,'C2',.2,54)
# --- 10  alle rennen vorbei ... eine bleibt stehen ---
ost(26.0,27.0,10,'C4 E4 G4 E4 D4 F4 A4 F4 E4 G4',58,-1.2,'C2'); [dr(26.0+.1*i,HAT,max(10,34-2*i)) for i in range(10)]; lauf('xyl',26.02,.10,'E5 G5 A5 G5 C6 D5 F5 A5 G5 E5',46,-1.5); ch('flaeche',27.02,'F3 A3 D4',.62,36); gl('harfe',27.36,.040,'G3 B3 D4 G4 B4 D5 G5',40,2,.5)
q=S['10.5']+.03; e=.265; line('piano',q,e,MEL[1],64,1.0); line('box',q,e,MEL[1],56,1.0); line('floete',q,e,MEL[1],50,.98,12); ch('flaeche',q,'C4 E4 G4',1.12,44); ch('ens',q,'C4 E4 G4',1.12,42); n('cello',q,'C3',1.1,50); n('bass',q,'C2',1.1,44); rahm(q,56)
# --- 11  sie fragt nach dem Huhn (Zeile 3) ---
thB(28.76,.425,MEL[3],((2,'F2','A3 C4 F4'),(2,'G2','B3 D4 G4')),54,34); line('klar',28.76,.425,MEL[3],46,.96); q=EN('11')+.16; [n(s_,q+.07*i,p,.09 if i<3 else .5,v,.001) for i,p in enumerate(('G5','C6','E6','G6')) for s_,v in (('p1',60),('glock',52))]; ch('p2',q+.21,'C5 E5',.5,40,0,.001); n('tri',q+.21,'C3',.4,54); ch('pizz',q+.21,'C3 G3 C4 E4',.2,58)
# --- 12  jeden einzelnen Tag: Abenteuer ---
z=31.39; e=E1(z,33.75,12); dorf(z,e,(1,2,3),.92,0,1,0,1); ost(z,33.74,24,'E4 G4 C5 G4 E4 G4 C5 G4 D4 F4 A4 F4 C4 E4 A4 E4 C4 F4 A4 F4 B3 D4 G4 D4',48,.4); line('brass',z,e,MEL[1]+','+MEL[2]+','+MEL[3],62,.8,-12)
# --- 13  eine Ente ---
satz('13',6,(('klar',62),('pizz',52)),-12,.2); satz('13',6,(('xyl',42),),0,.2); [n(s_,q,p,.14,v) for q,p in ((33.84,'G2'),(34.30,'D3'),(34.95,'G2'),(35.05,'G2')) for s_,v in (('fag',56),('pizz',52))]
satz('13b',3,(('p1',54),('klar',40))); ch('pizz',35.24,'F2 C3',.16,48); ch('pizz',35.74,'G2 D3',.16,48); lauf('xyl',36.40,.055,'D6 B5 G5 F5 D5 B4',44,-1); n('fag',36.78,'G2',.2,54)
# --- 14  ein Drache ---
satz('14',6,(('fag',70),('brass',66),('cello',60)),-24,.3); treffer(37.31,'G1','G2 D3 G3',84,.24); wirbel(37.50,'G1',7,.05,36,4); ch('trem',37.50,'D4 F4 B4',.92,44); treffer(38.44,'G1','G2 D3 G3 B3',88,.26)
satz('14b',3,(('p1',54),('klar',40))); ch('pizz',39.07,'F2 C3',.16,48); ch('pizz',39.57,'G2 D3',.16,48); schleich(40.28,.115,'G2 D3 G2 D3 G2 D3 G2',50)
# --- 15  es gibt kein Huhn: das Lied bricht ab, dann ohne letzten Ton ---
line('klar',41.15,.138,'E5 1,D5 1,E5 1,F5 1,G5 .8',50,.7); line('pizz',41.15,.138,'C3 1,G2 1,C3 1,G2 1,G2 .8',56,.6)
q=W('15',5)-.02; ch('piano',q,'A1 E2 A2',1.3,50); n('cello',q,'A2',1.25,46); q=43.42; e=.62; line('p1',q,e,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .9',44,.92); line('box',q,e,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .9',46,1.0); n('tri',q,'F3',1.1,40); n('tri',q+1.24,'G3',.5,36)
# --- 16  und ich konnte es ihr nicht sagen: das Lied in Moll ---
M1m='C5 .5,E5 .5,F5 .5,E5 .5,A5 2'; M2m='B4 .5,D5 .5,F5 .5,E5 .5,C5 2'; thB(45.27,.443,M1m+','+M2m,((2,'A2','A3 C4 E4'),(2,'F2','A3 C4 F4'),(2,'D3','D4 F4 B4'),(2,'A2','A3 C4 E4')),54,34,0)
# --- 17  eines Tages stand das am Himmel ---
q=S['17.3']+.42; ch('trem',48.93,'A3 C4 E4',q-48.97,38); wirbel(q-.50,'F1',10,.048,34,5); gross(q,1.18,'F1','F3 Ab3 C4 F4',86); ch('chor',q+1.22,'G3 C4 D4 G4',1.14,56); ch('ens',q+1.22,'G3 C4 D4 G4',1.14,54); n('bass',q+1.22,'G1',1.1,60); n('cello',q+1.22,'G2',1.1,58); line('p1',q,.60,'C6 1,Ab5 .95,G5 1.9',48,.96); [n('pauke',q+.60*i,'F1' if i<2 else 'G1',.3,64) for i in range(4)]
# --- 18  alle gehen: mit jedem Spieler hoert ein Instrument auf ---
z=52.26; e=.318; dorf(z,e,(1,2),.95); H_=[S['18']+h for h in (.34,.72,1.08,1.44)]
nurbis(('kit',),z-.01,54.82,H_[0]); nurbis(('bass','tri','pizz'),z-.01,54.82,H_[1]); nurbis(('p2','klar'),z-.01,54.82,H_[2]); nurbis(('xyl','pfeif'),z-.01,54.82,H_[3])
# --- 18b Hose zurueck ---
line('fag',54.86,.37,'E3 .5,G3 .5,A3 .5,G3 .5,C4 2,G3 .5,E3 .5,C3 .9',56,.86); [n('pizz',54.86+.37*i,('C3','G2')[i%2],.14,44) for i in range(6)]
# --- 19  noch eine Minute: Spieluhr laeuft aus; dann kommt sie ---
[n(s_,57.98+.30*i,p,.5,v) for i,p in enumerate(('E6','G6','A6')) for s_,v in (('box',50),('cel',40))]; q=S['19.3']; [n('cello',q+.22*i,'A2',.16,44+4*i) for i in range(9)]; [n('bass',q+.44*i,'A1',.3,42+5*i) for i in range(5)]
line('ens',q+.30,.20,'A3 1,B3 1,C4 1,D4 1,E4 1,F4 1,G4 1,A4 1,B4 1.05',46,.98); [n('ens',q+.30+.2*i,p,.21,40+3*i) for i,p in enumerate(('E3','G3','A3','B3','C4','D4','E4','F4','G4'))]; line('piano',q+.30,.20,'A4 1,B4 1,C5 1,D5 1,E5 1,F5 1,G5 1,A5 1,B5 1',44,.9); gl('harfe',60.36,.040,'A3 C4 E4 G4 A4 C5 E5 G5',38,2,.4)
# --- 20  ich habe es nie gefunden ---
thB(60.73,.446,MEL[1]+','+MEL[2],((2,'A2','A3 C4 E4'),(2,'F2','A3 C4 F4'),(2,'D3','D4 F4 A4'),(2,'A2','A3 C4 E4')),58,38,1)
# --- 21  zwei gesperrte Worte: die Frage steigt und wird abgeschnitten ---
z=W('21',5)+.42; a=64.40; e=E1(a,z-.02,2.8); line('piano',a,e,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .8',58,1.0); line('ens',a,e,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .8',54,1.0); ch('ens',a,'F3 A3 C4',e*1.5,42); ch('ens',a+1.5*e,'G3 B3 D4',e*1.28,46); n('cello',a,'F2',1.5*e,50); n('cello',a+1.5*e,'G2',e*1.28,52)
z=W('21',11)+.44; a=66.12; e=E1(a,z-.02,2.8); line('piano',a,e,'D5 .5,E5 .5,F5 .5,A5 .5,B5 .8',62,1.0); line('ens',a,e,'D5 .5,E5 .5,F5 .5,A5 .5,B5 .8',60,1.0); ch('ens',a,'A3 D4 F4',e*1.5,48); ch('ens',a+1.5*e,'B3 D4 G4',e*1.28,54); n('cello',a,'D3',1.5*e,54); n('cello',a+1.5*e,'G2',e*1.28,58); wirbel(z-.40,'G1',8,.046,28,4)
# --- 22/23  Nice weather today, im Regen ---
satz('22',2,(('piano',56),),0,1.0); ch('flaeche',68.42,'D4 F4 A4',.66,32); ch('flaeche',69.08,'C4 E4 A4',1.1,32); n('cello',68.42,'D3',.64,40); n('cello',69.08,'A2',1.1,42)
thB(70.28,.62,'E5 .5,G5 .5,A5 .5,G5 .5,C6 2',((2,'F2','A3 C4 F4'),(2,'A2','C4 E4 A4')),56,38,2)
# --- 24  sie hat mir eins gemacht ---
thB(72.84,.30,MEL[2],((2,'D3','D4 F4 A4'),(2,'A2','C4 E4 A4')),52,34,1); BN=L['25']['t0']-1.42; z=74.06; e=E1(z,BN-.02,4); q=S['24.4']+.34; line('box',z,e,MEL[3],58,1.0); line('cel',z,e,MEL[3],48,1.0,12); line('piano',z,e,MEL[3],58,1.0); line('ens',z,e,MEL[3],56,1.0); ch('flaeche',z,'C4 F4 A4',2*e,44); ch('flaeche',z+2*e,'B3 D4 G4',2*e,52); n('cello',z,'F2',2*e,54); n('cello',z+2*e,'G2',2*e,60); n('bass',z,'F1',2*e,46); n('bass',z+2*e,'G1',2*e,54); gl('harfe',q,.045,'F4 A4 C5 F5 A5 C6',44,2,.5); wirbel(BN-.62,'G1',12,.050,34,5); ch('trem',BN-.70,'B3 D4 G4',.68,48); lauf('ens',BN-.36,.045,'G4 A4 B4 C5 D5 E5 F5 G5',50,4)
# --- 25  QUEST COMPLETE: alle Instrumente, das ganze Lied, breit ---
z=BN; e=.5; gross(z,2*e,'C2','C4 E4 G4 C5',92); gross(z+2*e,1.9*e,'C2','G3 C4 E4 G4',84); dr(z,49,80); rahm(z,68)
for a,m,v in ((z,MEL[1],0),(z+4*e,MEL[2],-10)): line('brass',a,e,m,88+v,.94,-12); line('ens',a,e,m,84+v,.97); line('p1',a,e,m,64+v,.86); line('floete',a,e,m,62+v,.95,12); line('piano',a,e,m,60+v,.98); line('glock',a,e,m,46+v,.9,12)
for k,(nb,lo,l2,c) in enumerate((cC,cC,cD,cA)):
    a=z+2*k*e; g=c.split(); [n('p2',a+j*e/4,P((g+[g[1]])[j%4])+12,e*.22,34-3*k,.001) for j in range(8)]; [n('tri',a+j*e/2,P(lo if j%2==0 else l2)+(12 if P(lo if j%2==0 else l2)<48 else 0),e*.42,60-3*k,.002) for j in range(4)]; lauf('harfe',a,e/3,' '.join(g+[x[:-1]+str(int(x[-1])+1) for x in g]),46-2*k,1,.5); [dr(a+j*e,KICK if j%2==0 else SNARE,64-6*k) for j in range(2)]; [dr(a+j*e/2,HAT,24) for j in range(4)]
    if k>1: ch('ens',a,c,2*e,52); ch('flaeche',a,c,2*e,48); n('bass',a,lo,2*e*.95,60); n('cello',a,P(lo)+(12 if P(lo)<45 else 0),2*e*.95,56)
q=W('25',13)-.02; a=z+8*e; ee=E1(a,q,2.5); line('ens',a,ee,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .5',60,.98); line('piano',a,ee,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .5',58,.98); line('p1',a,ee,'C5 .5,D5 .5,E5 .5,G5 .5,A5 .5',46,.86); ch('flaeche',a,'C4 F4 A4',2*ee,46); n('cello',a,'F2',2*ee,54); n('bass',a,'F1',2*ee,46)
f_=82.52-q; ch('flaeche',a+2*ee,'B3 D4 G4',.5*ee+f_,48); [n(s_,q,p,f_,v) for s_,p,v in (('ens','B5',62),('piano','B5',56),('ens','G4',50),('ens','D4',50),('cello','G2',58),('bass','G1',50),('floete','D6',44))]; gl('harfe',q+.03,.05,'G4 B4 D5 G5 B5 D6 G6',44,2,.6); rahm(q,58)
# --- 26  Thank you for stopping: die vierte Zeile, endlich zu Ende ---
satz('26',4,(('piano',60),('box',58),('cel',46)),0,.95); ch('flaeche',82.65,'C4 F4 A4',.40,38); ch('flaeche',83.07,'C4 E4 G4',1.3,40); n('cello',82.65,'F2',.40,46); n('cello',83.07,'C3',1.3,48); n('bass',83.07,'C2',1.25,42); gl('harfe',83.60,.055,'C4 E4 G4 C5 E5 G5 C6',36,1,.6)
C3=EN('26')+.92; CRT=C3+2.62; e=.86; m='E5 .5,G5 .5,A5 .5,G5 .5,C6 1.0'; line('ens',C3,e,m,60,1.0); line('box',C3,e,m,52,1.0); line('piano',C3,e,m,52,1.0)
for i,(lo,c) in enumerate((('A2','A3 C4 E4'),('F2','A3 C4 F4'),('F2','F3 A3 C4 E4'))): d=e*1.02 if i<2 else CRT-C3-2*e; ch('flaeche',C3+i*e,c,d,40+3*i); ch('ens',C3+i*e,c,d,40+4*i); n('cello',C3+i*e,lo,d,50+4*i); n('bass',C3+i*e,P(lo)-12 if P(lo)>41 else lo,d,42+4*i)
# --- 29/30  Mia heute ---
z=89.02; e=E1(z,93.95,12); mm=MEL[1]+','+MEL[2]+','+MEL[3]; line('klar',z,e,mm,58,.94); line('piano',z,e,mm,50,.98); line('floete',z+4*e,e,MEL[2]+','+MEL[3],44,.96,12); k=0
for nb,lo,l2,c in (cC,cC,cD,cA,cF,cG): q=z+k*e; ch('flaeche',q,c,nb*e*1.02,34); n('bass',q,lo,.9*e,54); n('bass',q+e,l2,.8*e,46); [ch('uku',q+(b+.5)*e,c,.3*e,44,.012) for b in range(nb)]; [n('uku',q+b*e,P(c.split()[0])-12+(12 if b%2 else 0),.3*e,46) for b in range(nb)]; [(dr(q+b*e,SHAK,26),dr(q+(b+.5)*e,SHAK,18)) for b in range(nb)]; k+=nb
q=S['30b']; ch('trem',93.99,'B3 D4 F4 G4',q-94.01,40); wirbel(q-.66,'G1',13,.049,34,4); n('bass',93.99,'G1',q-94.0,50); line('p1',95.03,.085,'G5 1,A5 1,B5 1,C6 1,D6 1,E6 1,F6 1,F#6 .8',44,.8); line('klar',94.03,.30,'G5 .5,F5 .5,G5 1,B4 1.2',46,.9)
# --- 30b  auf dem Mond ---
ch('chor',q,'F3 C4 G4 A4',1.44,54); ch('fern',q,'F4 A4 C5 G5',1.4,46); n('bass',q,'F1',1.4,54); satz('30b',1,(('p3',60),('cel',56),('glock',40)),5,.7); lauf('cel',q+.72,.09,'C6 E6 F6 A6 C7',36,1); rahm(q,54,'F6')
# --- 30c  auf dem Friedhof ---
q=S['30c']; [n(s_,t_,P(p),.12 if k<4 else .5,v) for k,(t_,p) in enumerate(zip(silben('30c',5),('A4','B4','C5','E5','G#5'))) for s_,v in (('p3',60),('fag',56),('xyl',46))]; ch('trem',q+.02,'A3 C4 E4',.56,46); ch('trem',q+.60,'G#3 B3 D4 E4',.98,48); schleich(q+.04,.142,'A2 E2 A2 E2 E2 B2 E2 B2 E2 G#2 B2',58)
# --- 31/32  jetzt darf er alles sagen ---
z=98.83; dorf(z,E1(z,100.865,8),(1,2),1.1,0,1,1,1.05,1,1); dr(z,49,70); rahm(z,60)
z=100.89; dorf(z,E1(z,102.33,8),(1,3),.95,0,1,1,1.05)
z=S['32.8']+.01; e=E1(z,S['32b']-.01,8); trab(z,e,8,'C2','G2',80,34,1); ost(z,z+8*e,16,'C4 E4 G4 E4 C4 E4 A4 E4 D4 F4 B4 F4 D4 G4 B4 G4',60,.8); line('brass',z,e,'E4 .5,G4 .5,A4 .5,G4 .5,C5 2,D4 .5,F4 .5,A4 .5,G4 .5,B4 1.9',82,.88); line('p1',z,e,'E5 .5,G5 .5,A5 .5,G5 .5,C6 2,D5 .5,F5 .5,A5 .5,G5 .5,B5 1.9',60,.84)
blitz_(S['32b'],8,10,58)
# --- Schluss = Anfang ---
z=S['end']+.02; dorf(z,E1(z,END-.02,12),(1,2,3),1.05,0,1,1,1,1); dr(z,49,50); rahm(z,58)

def vlq(x):
    b=[x&127]; x>>=7
    while x: b.insert(0,(x&127)|128); x>>=7
    return bytes(b)
import numpy as np, scipy.io.wavfile as wf
CHIP=dict(p1=.25,p2=.5,p3=.125,tri=0)
def chip(st):                                     # 8-Bit-Stimmen selbst gerechnet: Rechteck (25/50/12,5 %) und Dreieck, ohne Spiegeltoene
    SR=48000; o=np.zeros(int((END+3)*SR))
    for t,p,d,v in ST[st]:
        f=440*2**((p-69)/12); m=int((d+.02)*SR); x_=np.arange(m)/SR; vib=1+.0045*np.sin(2*np.pi*5.8*x_)*np.clip((x_-.16)/.10,0,1); ph=2*np.pi*np.cumsum(f*vib)/SR; K=max(1,min(36,int(8500/f)))
        if st=='tri': x=sum((-1)**((k-1)//2)/(k*k)*np.sin(k*ph) for k in range(1,K+1,2))*.95; e=np.ones(m)
        else: u=CHIP[st]; x=sum(2/(k*np.pi)*np.sin(k*np.pi*u)*np.cos(k*ph) for k in range(1,K+1)); e=.52+.48*np.exp(-x_/.10)
        e=e*np.minimum(1,x_/.002)*np.clip((d+.018-x_)/.016,0,1); a=int(t*SR); m=min(m,len(o)-a); o[a:a+m]+=(x*e)[:m]*(v/127)*.30
    y=(np.clip(o,-1,1)*32000).astype(np.int16); wf.write(D+st+'.wav',SR,np.stack([y,y],1)); return st
def render(st):
    if st in CHIP: return chip(st)
    c=9 if st=='kit' else 0; ev=[(0,0,bytes([0xC0|c,PR[st]])),(0,0,bytes([0xB0|c,7,110])),(0,0,bytes([0xB0|c,91,0])),(0,0,bytes([0xB0|c,93,0]))]
    for t,p,d,v in ST[st]: a=int(t*TPB); b=max(a+40,int((t+d)*TPB)); ev+=[(a,2,bytes([0x90|c,p,int(v)])),(b,1,bytes([0x80|c,p,0]))]
    ev.sort(key=lambda x:(x[0],x[1])); o=b'\x00\xff\x51\x03'+struct.pack('>I',1000000)[1:]; last=0
    for a,_,m in ev: o+=vlq(a-last)+m; last=a
    o+=b'\x00\xff\x2f\x00'; open(D+st+'.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPB)+b'MTrk'+struct.pack('>I',len(o))+o)
    subprocess.run(['fluidsynth','-ni','-g','0.7','-r','48000','-R','0','-C','0','-F',D+st+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',D+st+'.mid'],check=True,capture_output=True); return st
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: list(ex.map(render,ST))
    json.dump(ST,open(D+'noten.json','w')); print(sum(len(x) for x in ST.values()),'Noten in',len(ST),'Stimmen'); print({k:len(v) for k,v in ST.items()})
