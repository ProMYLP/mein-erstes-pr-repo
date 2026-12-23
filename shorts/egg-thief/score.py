# Eigene Musik fuer den Eierdieb-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Lilys Melodie (F-Dur): A G F | C ... A   Bb A G | A      -> verspielt, dann traurig in d-Moll, am Ende voll zurueck
import os,struct,subprocess,random,json
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'st/'; os.makedirs(D,exist_ok=True); TPB=960; T_=json.load(open(H+'timing.json')); END=T_['end']; R=random.Random(7)
L={l['id']:l for l in T_['lines']}; w=lambda i,k=0: L[i]['words'][k][1]; S={s['id']:s['t'] for s in json.load(open(H+'shots.json'))}
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def P(s):
    k=NN[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
PR=dict(piano=0,fern=0,box=10,cel=8,glock=9,xyl=13,pizz=45,harfe=46,flaeche=49,ens=48,trem=44,chor=52,cello=42,bass=43,pauke=47,klar=71,fag=70,floete=73,brass=61,kit=0); ST={k:[] for k in PR}
def n(st,t,p,d,v=60,h=.005): ST[st].append((max(0,t+R.uniform(-h,h)),P(p) if isinstance(p,str) else p,d,max(8,min(122,v+R.uniform(-4,4)))))
def ch(st,t,ps,d,v=50,roll=0.,h=.004): [n(st,t+i*roll,p,d-i*roll,v,h) for i,p in enumerate(ps.split())]
def line(st,t0,e,mel,v=60,leg=.96,tr=0):
    t=t0
    for x in mel.split(','):
        p,k=x.split(); k=float(k)
        if p!='-': n(st,t,P(p)+tr,k*e*leg,v+(5 if abs((t-t0)/e%4)<.01 else 0))
        t+=k*e
def arp(st,t0,e,ps,v=50,d=2.2): [n(st,t0+i*e,p,e*d,v+(6 if i==0 else 0)) for i,p in enumerate(ps.split())]
KICK,STICK,SNARE,CLAP,HAT,OHAT,WBH,WBL,TRI,SHAK,TOM=36,37,38,39,42,46,76,77,81,82,45
def dr(t,k,v): n('kit',t,k,.12,v,.003)
def schleich(t0,B,lo,hi,cd,mel,v=60,g=1.,inst='klar',tick=True):       # ein Takt "auf Zehenspitzen"
    e=B/8; c=cd.split(); n('pizz',t0,lo,.4,66*g); ch('pizz',t0+2*e,cd,.28,46*g); n('pizz',t0+3*e,c[-1],.2,34*g); n('pizz',t0+4*e,hi,.4,58*g); ch('pizz',t0+6*e,cd,.28,48*g); n('pizz',t0+7*e,c[1],.2,36*g); n('bass',t0,lo,.5,40*g); n('bass',t0+4*e,hi,.5,34*g)
    if mel: line(inst,t0,e,mel,v,.6); line('fag',t0,e,mel,v*.62,.55,-12)
    if tick: [dr(t0+i*e,WBH if i%4==2 else WBL,(38 if i%2==0 else 24)*g) for i in range(8) if i%2==0 or i in(3,7)]; dr(t0+2*e,STICK,34*g); dr(t0+6*e,STICK,38*g)
# --- A  0-6.5  Die Regel: geheimnisvoll, verspielt (d-Moll) ---
e=.26
line('cel',0,e,'D5 1,F5 1,A5 1,D6 1,C#6 1,A5 1',58); line('box',0,e,'D5 1,F5 1,A5 1,D6 1,C#6 1,A5 1',40); n('pizz',.0,'D3',.4,70); ch('pizz',2*e,'F4 A4',.3,48); n('pizz',4*e,'A2',.4,60); ch('pizz',5*e,'E4 G4',.3,48); ch('flaeche',0,'D3 A3 F4',1.6,34); n('bass',0,'D2',.6,50)
t=S['1.8']; ch('trem',t,'D4 G#4',.55,40); [n('pizz',t+i*.14,p,.2,50+6*i) for i,p in enumerate('D4 F4 G#4 B4'.split())]; t=w('1',11)-.02; n('pizz',t,'D3',.4,78); n('fag',t+.02,'D3',.2,70); n('fag',t+.3,'C#3',.2,62); n('fag',t+.58,'C3',.45,62); n('klar',t+.3,'E4',.2,44); n('klar',t+.58,'Eb4',.45,44)
t=S['2']; n('pizz',t,'Bb2',.4,64); ch('pizz',t+.36,'D4 F4',.3,48); n('pizz',t+.72,'A2',.4,60); line('cel',t,.18,'Bb5 1,A5 1,F5 2,E5 2',48); ch('flaeche',t,'Bb3 D4 F4',.55,30); ch('flaeche',t+.6,'A3 C#4 G4',.5,32)
t=S['2b']; ch('trem',t,'D4 F4 A4',.44,44); n('cello',t,'D3',.44,46); h=w('2b',3)+.06; n('pauke',h,'D2',.8,72); ch('pizz',h,'D3 A3 F4',.4,72); n('glock',h+.04,'A5',.6,46); n('glock',h+.18,'D6',.6,46); t=S['2b.4']; line('fag',t,.21,'D3 1,F3 1,E3 1,Eb3 1,D3 1',60,.6); line('pizz',t,.21,'D3 1,F3 1,E3 1,Eb3 1,D3 1',62,.6); ch('flaeche',t,'D3 A3 F4',1.05,34)
# --- B  6.5-22.1  Milo klaut: Schleichmusik, sieben Takte ---
T0=S['3']; B=(S['12']-T0)/7
for b,(lo,hi,cd,m) in enumerate((('D3','A2','F4 A4 D5','D5 1,- 1,F5 1,E5 1,Eb5 1,D5 1,A4 2'),('G2','A2','D4 G4 Bb4','G4 1,- 1,Bb4 1,A4 1,G4 1,F4 1,E4 2'),('D3','A2','F4 A4 D5','D5 1,- 1,F5 1,E5 1,Eb5 1,D5 1,F5 2'),('F2','C3','F4 A4 C5','A5 1,G5 1,F5 1,A5 1,G5 1,E5 1,G5 2'),('D3','A2','F4 A4 D5','D5 1,- 1,F5 1,E5 1,Eb5 1,D5 1,A4 2'),('G2','D3','D4 G4 Bb4','Bb4 1,- 1,D5 1,C5 1,Bb4 1,A4 1,G4 2'),('Bb2','A2','D4 F4 Bb4','F5 1,- 1,E5 1,D5 1,C#5 1,D5 1,E5 2'))):
    schleich(T0+b*B,B,lo,hi,cd if b!=1 else 'D4 G4 Bb4',m,62 if b in(0,2,4) else 58,.92+.02*b)
    if b==3: ch('flaeche',T0+b*B,'F3 A3 C4',B/2,34); ch('flaeche',T0+(b+.5)*B,'E3 G3 C4',B/2,34)
t=w('6',7)-.05; [n('glock',t+i*.09,p,.5,50+4*i) for i,p in enumerate('C6 E6 G6 C7'.split())]; t=w('8',4); n('trem',t,'Ab4',.9,34); n('trem',t,'D4',.9,34); t=w('10',6); n('fag',t+.3,'Bb2',.6,52); ch('trem',S['12']-.62,'A3 C#4 E4 G4',.6,46); [dr(S['12']-.42+i*.1,SNARE,30+9*i) for i in range(4)]
# --- C  22.1-25.4  Reich: Blech, Klatschen, Bass ---
C=[(S['12'],S['12.4'],'F2','F4 A4 C5','F5 A5 C6'),(S['12.4'],S['12.6'],'Bb2','F4 Bb4 D5','D6 F6'),(S['12.6'],S['12.8'],'C3','G4 C5 E5','E6 G6'),(S['12.8'],S['13'],'F2','A4 C5 F5','F6 A6')]
for i,(a,b,lo,c,hi) in enumerate(C):
    ch('brass',a,c,.24,84); ch('ens',a,c,b-a,54); n('bass',a,lo,.3,88); ch('pizz',a,c,.3,64); [n('glock',a+j*.07,p,.6,58) for j,p in enumerate(hi.split())]; k=max(2,round((b-a)/.19)); q=(b-a)/k
    for j in range(k):
        dr(a+j*q,HAT,52 if j%2==0 else 36)
        if j%4==0: dr(a+j*q,KICK,96); n('bass',a+j*q,lo,.16,84)
        if j%4==2: dr(a+j*q,CLAP,84); dr(a+j*q,SNARE,52); ch('brass',a+j*q,c,.12,62)
        if j%4==3: n('bass',a+j*q,P(lo)+12,.12,64)
n('pauke',S['12.8'],'F2',1.,80); dr(S['12'],OHAT,60)
# --- D  25.4-30.4  Lily: Spieluhr, frech ---
T0=S['13']; B=(S['14']-T0)/2; e=B/8; LILY='A5 2,G5 1,F5 1,C6 3,A5 1,Bb5 2,A5 1,G5 1,A5 4'
line('box',T0,e,LILY,70); line('cel',T0,e,LILY,42,.96,-12); line('floete',T0+B,e,'Bb5 2,A5 1,G5 1,A5 4',34)
for b,(lo,c,l2,c2) in enumerate((('F2','F4 A4 C5','A2','E4 A4 C5'),('Bb2','D4 F4 Bb4','F2','F4 A4 C5'))):
    t=T0+b*B; n('pizz',t,lo,.4,64); ch('pizz',t+2*e,c,.25,46); n('pizz',t+4*e,l2,.4,58); ch('pizz',t+6*e,c2,.25,46); ch('flaeche',t,c,B/2,30); ch('flaeche',t+B/2,c2,B/2,30); [dr(t+i*e,SHAK,30 if i%2 else 20) for i in range(8)]
t=w('13b',6)-.05; n('xyl',t,'F5',.15,64); n('xyl',t+.1,'A5',.15,64); n('xyl',t+.2,'C6',.2,68)
# --- E  30.4-33.8  Lilys Warnung ---
T0=S['14']; e=(S['15']-T0)/8; line('box',T0,e,'F5 2,E5 1,D5 1,F5 2,E5 2',60); line('cello',T0,e,'D3 4,Bb2 2,A2 2',52); ch('flaeche',T0,'D3 A3 F4',4*e,36); ch('flaeche',T0+4*e,'Bb2 F3 D4',2*e,38); ch('flaeche',T0+6*e,'A2 E3 G3 C#4',2*e*.98,42); n('pauke',w('14',9),'A2',1.,46); n('trem',T0+6*e,'E5',2*e*.95,26)
# --- F  33.8-36.5  Er hoert nicht hin ---
T0=S['15']; e=(S['15b']-T0)/8; schleich(T0,8*e,'D3','A2','F4 A4 D5','D5 1,- 1,F5 1,E5 1,Eb5 1,D5 1,A4 2',56,.85); t=S['15.3']+.5; [n('harfe',t+i*.13,p,1.,38+3*i) for i,p in enumerate('A3 D4 E4 A4 D5 E5 A5 D6 E6 A6'.split())]; ch('trem',t,'E4 A4',S['15b']-t,34); ch('flaeche',t,'A3 D4 E4',S['15b']-t,38)
# --- G  36.5-41.8  Das goldene Ei ---
t=S['15b']; ch('chor',t,'D4 F#4 A4 D5',.62,64); ch('flaeche',t,'D3 A3 F#4',.62,56); [n('harfe',t+i*.045,p,.5-i*.045,56) for i,p in enumerate('D4 F#4 A4 D5 F#5 A5'.split())]; n('glock',t,'D6',1.,56); n('bass',t,'D2',.7,60); n('pauke',t,'D2',.9,58)
a,b=S['15b.3'],S['16']; m=(a+b)/2; ch('chor',a,'E4 G#4 B4 E5',m-a,62); ch('flaeche',a,'D3 B3 E4 G#4',m-a,54); ch('chor',m,'F#4 A4 D5 F#5',b-m,72); ch('flaeche',m,'D3 A3 D4 F#4',b-m,60); ch('ens',m,'D3 F#4 A4',b-m,56); n('bass',a,'D2',b-a,60); [n('harfe',a+i*(b-a)/14,p,min(.6,(7 if i<7 else 14)*(b-a)/14-i*(b-a)/14),44+2*i) for i,p in enumerate('D4 E4 G#4 B4 D5 E5 G#5 A4 D5 F#5 A5 D6 F#6 A6'.split())]; n('glock',m,'F#6',.75,50); n('glock',m+.12,'A6',.65,46)
a,b=S['16'],S['16.7']; ch('trem',a,'D4 F4 Bb4',(b-a)*.5,46); ch('trem',a+(b-a)*.5,'C#4 G4 Bb4',(b-a)*.5,50); n('cello',a,'Bb2',(b-a)*.5,56); n('cello',a+(b-a)*.5,'A2',(b-a)*.5,56); n('bass',a,'Bb1',(b-a)*.5,54); n('bass',a+(b-a)*.5,'A1',(b-a)*.5,54); [n('pauke',a+(b-a)*.55+i*.09,'A2',.12,28+4*i) for i in range(9)]
a,b=S['16.7'],S['16.10']; e=(b-a)/4; line('pizz',a,e,'A2 1,C#3 1,E3 1,G3 1',62,.5); line('klar',a,e,'A4 1,- 1,Bb4 1,- 1',46,.5); dr(a,WBL,30); dr(a+2*e,WBL,34)
t=S['16.10']+.22; b=S['17']; ch('chor',t,'D4 F#4 A4 E5',b-t,70); ch('flaeche',t,'D3 A3 F#4',b-t,60); n('bass',t,'D2',b-t,64); [n('harfe',t+i*.05,p,1.,58) for i,p in enumerate('D4 F#4 A4 C#5 E5 A5'.split())]; n('glock',t,'E6',1.,50)
# --- H  41.8-47.6  Warten ---
a=S['17']; ch('trem',a,'D3 A3',S['17.2']-a,32)
for (s0,s1,qi,ai,lo,c,q1,a1,x) in ((S['17.2'],S['17.6'],0,3,'D3','F4 A4','A4 D5','F5 A5','A5'),(S['17.6'],S['17.10'],6,8,'G2','G4 Bb4','Bb4 E5','F5 Bb5','Bb5'),(S['17.10'],S['18'],10,13,'A2','A4 C5','C5 F#5','G5 C6','C6')):
    n('cello',s0,lo,s1-s0,34); ch('flaeche',s0,c,(s1-s0)*.98,24); q,r=q1.split(); n('pizz',w('17',qi),q,.25,58); n('pizz',w('17',qi+1)+.05,r,.3,62); q,r=a1.split(); t=w('17',ai)-.02; n('xyl',t,q,.15,58); n('xyl',t+.13,r,.2,62); n('cel',t+.13,x,.32,44); k=int((s1-s0)/.25)
    for j in range(k): dr(s0+j*.25,WBL if j%2 else WBH,24)
a,b=S['18'],S['18.5']; ch('trem',a,'D4 F4 A4',(b-a)*.55,34); ch('trem',a+(b-a)*.55,'C#4 E4 G4 A4',(b-a)*.45,46); n('bass',a,'A1',b-a,48); line('cello',a,(b-a)/4,'D3 1,E3 1,F3 1,G3 1',44); [n('pauke',b-.5+i*.08,'A2',.1,30+6*i) for i in range(6)]
# --- I  47.6-48.7  "I won" ---
t=S['18.5']; ch('brass',t,'C5 F5 A5',.13,84); ch('brass',t+.17,'C5 F5 A5',.13,84); ch('brass',t+.34,'F5 A5 C6',.42,94); ch('ens',t,'F4 A4 C5',.75,66); n('bass',t,'F2',.7,82); n('pauke',t,'F2',.6,86); n('pauke',t+.34,'C2',.6,82); [n('glock',t+.34+i*.07,p,.34-i*.05,56) for i,p in enumerate('F6 A6 C7'.split())]; [dr(t+x,k,v) for x,k,v in ((0,KICK,92),(.17,SNARE,60),(.34,CLAP,84),(.34,KICK,92))]; n('cel',t+.74,'E6',.5,50); n('cel',t+.88,'B5',.8,50); ch('trem',t+.74,'B4 E5',.32,34)
# --- J  48.7-53.5  Ein ganz normaler Morgen ... ---
T0=S['19']; B=(S['20']-T0)/2; e=B/8; line('floete',T0,e,'C5 1,F5 1,A5 1,C6 1,A5 2,F5 2,G5 1,A5 1,Bb5 1,G5 1,E5 2,- 2',62,.8); line('glock',T0,e,'- 4,C6 1,A5 1,- 2,- 4,G5 1,Bb5 1',38)
for b,(lo,c,l2,c2) in enumerate((('F2','F4 A4 C5','D3','F4 A4 D5'),('G2','F4 Bb4 D5','C3','E4 G4 Bb4'))):
    t=T0+b*B; n('pizz',t,lo,.4,62); ch('pizz',t+2*e,c,.25,46); n('pizz',t+4*e,l2,.4,56); ch('pizz',t+6*e,c2,.25,46); ch('flaeche',t,c,B/2,28); ch('flaeche',t+B/2,c2,B/2*.9,28)
# --- K  53.5-60.2  Wer bist du? ---
a=S['20']; n('trem',a,'A5',S['21']-a,28); n('cel',a+.16,'E6',.8,38); n('cel',a+.36,'C6',.8,34); a=S['21']; ch('flaeche',a,'D3 A3 E4 F4',S['22']-a,34); n('fern',a+.05,'A5',1.8,38); n('fern',w('21',1),'E5',1.8,36); a=S['22']; b=S['23']; ch('flaeche',a,'Bb2 F3 A3 D4',(b-a)*.97,38); n('cello',a,'Bb2',(b-a)*.95,36); n('fern',w('22',2),'D5',2.2,42); n('fern',w('22',2),'Bb2',2.2,42); n('bass',S['23'],'D2',1.35,30); ch('fern',S['23.5b']+.02,'D4 F4 A4',1.6,36)
# --- L  60.2-69.1  Das Foto ---
a=S['24']; b=S['25']; e=(b-a)/8; line('piano',a,e,'F5 2,E5 1,D5 1,A5 3,F5 1',62,1.02); arp('piano',a,e,'D2 A2 F3 A3 D3 A3 F3 A3',42,1.1); ch('flaeche',a,'D3 A3 F4',b-a,32); n('cello',a,'D3',b-a,34)
a=S['25']; b=w('25',7); e=(b-a)/4; line('piano',a,e,'Bb5 2,A5 1,G5 1',58,1.02); arp('piano',a,e/2,'Bb2 F3 D4 F3 C3 G3 E4 G3',42); ch('flaeche',a,'Bb2 F3 D4',2*e,38); ch('flaeche',a+2*e,'C3 G3 E4',2*e,40)
a=b; b=S['26']; e=(b-a)/8; line('box',a,e,'A5 2,G5 1,F5 1,C6 4',72,1.1); line('cel',a,e,'A4 2,G4 1,F4 1,C5 4',36,1.1); ch('flaeche',a,'F3 A3 C4',(b-a)*.5,30); ch('flaeche',a+(b-a)*.5,'A2 E3 C4',(b-a)*.5,30); n('piano',a,'F2',1.6,38); n('piano',a+(b-a)/2,'A2',.88,36)
a=S['26']; b=S['26.5']; e=(b-a)/4; line('piano',a,e,'Bb4 2,A4 1,G4 1',58,1.02); arp('piano',a,e,'G2 D3 Bb3 D3',40); ch('flaeche',a,'G2 D3 Bb3',b-a,40); n('cello',a,'G3',b-a,46); a=b; b=S['27']; e=(b-a)/4; line('piano',a,e,'A4 1,F4 1,E4 2',58,1.02); arp('piano',a,e,'A2 F3 A2 C#3',40,.98); ch('flaeche',a,'A2 F3 A3 D4',2*e,42); ch('flaeche',a+2*e,'A2 E3 G3 C#4',2*e,42); line('cello',a,e,'F3 2,E3 2',48)
# --- M  69.1-77.4  Sie ist im Ei ---
a=S['27']; r=w('27',4); ch('trem',a,'D4 A4',r-a,44); n('cello',a,'D3',r-a,46); n('pauke',r,'D2',1.4,96); n('bass',r,'D1',1.3,80); ch('ens',r,'D3 A3 D4 F4',.5,76); ch('trem',r,'D4 F4',S['28']-r,36); n('piano',r,'D1',1.6,70)
a=S['28']; b=S['28.6']; ch('trem',a,'Bb3 D4 F4',(b-a)*.5,36); ch('trem',a+(b-a)*.5,'B3 D4 G#4',(b-a)*.5,42); n('cello',a,'Bb2',(b-a)*.5,46); n('cello',a+(b-a)*.5,'G#2',(b-a)*.5,48); n('cel',w('28',3),'F6',.8,40); n('cel',w('28',5),'E6',.9,40)
a=b; r=w('28',9)-.02; ch('trem',a,'A3 C#4 G4',r-a,48); n('box',a+.03,'A5',.5,56); n('box',a+.24,'G5',.6,50); n('pauke',r,'D2',1.5,100); n('piano',r,'D1',1.8,78); n('bass',r,'D1',1.2,84); ch('chor',r,'D4 F4 A4 D5',S['29']-r+.1,76); ch('ens',r,'D3 A3 F4',.8,78)
a=S['29']; b=S['30']; k=16; e=(b-a)/k; O=('D3 A3 F3 A3 D4 A3 F3 A3 '*1+'Bb2 F3 D3 F3 A2 E3 C#3 E3').split()
for i in range(k): v=44+2.6*i; n('pizz',a+i*e,O[i],.2,v+(10 if i%4==0 else 0)); n('ens',a+i*e,O[i],.16,v-10); (n('cello',a+i*e,O[i-i%4],.3,v-6) if i%4==0 else None)
ch('trem',a,'D4 F4',8*e,36); ch('trem',a+8*e,'D4 F4 Bb4',4*e,46); ch('trem',a+12*e,'C#4 E4 A4',4*e,58); [n('pauke',b-.72+i*.09,'A2',.1,34+7*i) for i in range(8)]
# --- N  77.4-81.7  Das Rennen ---
a=S['30']; b=S['31']; k=16; e=(b-a)/k
for i in range(k):
    o,r=(('A3 D4 F4 D4 A4 D4 F4 D4','D2') if i<8 else ('Bb3 D4 F4 D4 Bb4 D4 F4 D4','Bb1') if i<12 else ('C4 E4 G4 E4 C5 E4 G4 E4','C2')); v=70+1.4*i; p=o.split()[i%8]; n('ens',a+i*e,p,.13,v); n('pizz',a+i*e,p,.16,v); n('bass',a+i*e,r,.14,v+(10 if i%2==0 else -6)); n('cello',a+i*e,P(r)+12,.13,v-8); dr(a+i*e,HAT,46 if i%2==0 else 34)
    if i%4==0: n('pauke',a+i*e,'D2' if i<8 else 'Bb1' if i<12 else 'C2',.5,86); dr(a+i*e,KICK,92)
    if i%4==2: dr(a+i*e,SNARE,66)
ch('trem',a,'A4 D5',8*e,58); ch('trem',a+8*e,'Bb4 D5',4*e,62); ch('trem',a+12*e,'C5 E5',4*e,66); n('brass',a,'D4',4*e,66); n('brass',a+4*e,'F4',4*e,68); n('brass',a+8*e,'Bb4',4*e,72); n('brass',a+12*e,'C5',4*e,76)
c=[S['31'],S['31.2'],S['31.3'],S['32']]
for i,(x,y) in enumerate(zip(('D4 A4 D5 F5','D4 Bb4 D5 G5','C#4 A4 E5 G5'),('D2','G1','A1'))): t=c[i]+.02; ch('ens',t,x,.3,88+4*i); ch('brass',t,x,.2,74+4*i); n('pauke',t,'D2' if i==0 else 'G2' if i==1 else 'A2',.6,98); n('bass',t,y,.4,90); dr(t,KICK,96); dr(t,TOM,84); ch('trem',t+.05,x,c[i+1]-t-.08,58+8*i)
[n('pauke',c[2]+.24+i*.075,'A2',.1,50+8*i) for i in range(6)]
# --- O  81.7-85  Zurueckgelegt. Stille. ---
ch('flaeche',S['32']+.04,'D5 A5',.75,30); n('fern',w('32b')+.02,'A4',2.0,44); n('fern',w('32b',4),'F4',2.2,42); n('fern',w('32b',4)+.42,'D4',2.2,38)
# --- P  85-91.3  Die Erinnerungen kommen zurueck ---
a=S['33']; b=S['33.1']; [n('harfe',a+.04+i*.047,p,1.2,34+3*i) for i,p in enumerate('C4 F4 G4 A4 C5 F5 G5 A5 C6 F6 G6 A6 C7'.split())]; ch('flaeche',a+.1,'C4 F4 A4',b-a,34)
a=b; b=S['33c']; e=(b-a)/8; line('box',a,e,'A5 2,G5 1,F5 1,C6 3,A5 1',78,1.05); line('piano',a,e,'A4 2,G4 1,F4 1,C5 3,A4 1',54,1.02); arp('harfe',a,e,'F3 C4 F4 A4 A3 E4 A4 C5',44); ch('flaeche',a,'F3 C4 A4',4*e,42); ch('flaeche',a+4*e,'A3 E4 C5',4*e,46); n('bass',a,'F2',4*e,46); n('bass',a+4*e,'A2',4*e,46)
a=b; b=S['33c.7']; e=(b-a)/8; line('box',a,e,'Bb5 2,A5 1,G5 1,A5 4',78,1.05); line('piano',a,e,'Bb4 2,A4 1,G4 1,A4 4',58,1.02); arp('harfe',a,e,'Bb3 F4 Bb4 D5 F3 C4 F4 A4',46); ch('flaeche',a,'Bb2 F3 D4 Bb4',4*e,50); ch('flaeche',a+4*e,'F3 C4 F4 A4',4*e,52); n('bass',a,'Bb2',4*e,50); n('bass',a+4*e,'F2',4*e,50); ch('ens',a,'D4 Bb4',4*e,36); ch('ens',a+4*e,'C4 A4',4*e,38)
q=[S['33c.7'],S['33c.8'],S['33c.9'],S['33c.9b'],S['34']]
for i,(lo,c,m) in enumerate((('G2','Bb3 D4 G4','Bb5'),('A2','C4 F4 A4','C6'),('Bb2','D4 F4 Bb4','D6'),('C3','F4 G4 Bb4 C5','F6'))): d=q[i+1]-q[i]; ch('flaeche',q[i],c,d,58+6*i); ch('ens',q[i],c,d,46+8*i); n('bass',q[i],lo,d,56+5*i); n('box',q[i],m,.6,80); n('glock',q[i],m,.6,46+5*i); n('piano',q[i],P(m)-12,d,60+5*i); n('ens',q[i],P(m)-12,d,48+7*i); ch('harfe',q[i],c,min(.6,d*.95),52,.03)
[n('pauke',S['34']-.56+i*.08,'C2',.1,28+7*i) for i in range(7)]; [n('harfe',S['34']-.4+i*.045,p,.4-i*.045,46+3*i) for i,p in enumerate('C5 E5 G5 Bb5 C6 E6 G6 Bb6'.split())]
# --- Q  91.3-94.6  Lily ---
def voll(t,d,lo,pad,v,top): ch('piano',t,lo,d+.15,v,.012); ch('flaeche',t,pad,d*1.04,v-2); ch('ens',t,top,d*1.03,v-6); ch('chor',t,pad,d*1.03,v-14)
a=S['34']+.03; b=S['34b']; voll(a,b-a,'F2 C3 A3 F4','A3 C4 F4 A4',74,'F3 C5 A5'); n('pauke',a,'F2',1.3,80); n('bass',a,'F1',b-a,70); n('glock',a,'F6',1.2,58); n('glock',a+.09,'A6',1.2,52); line('ens',a,(b-a)/4,'A5 2,G5 1,F5 1',72,1.02); line('box',a,(b-a)/4,'A5 2,G5 1,F5 1',66,1.05)
a=b; b=S['34b.4']; e=(b-a)/4; ch('flaeche',a,'D3 A3 F4',2*e,42); ch('flaeche',a+2*e,'G3 Bb3 D4 F4',2*e,44); line('box',a,e,'C6 1.5,A5 .5,Bb5 1,G5 1',68); n('pizz',a,'D3',.4,60); ch('pizz',a+e,'F4 A4',.3,48); n('pizz',a+2*e,'G2',.4,60); ch('pizz',a+3*e,'F4 Bb4',.3,50)
a=b; b=S['35']; e=(b-a)/2; voll(a,e,'Bb2 F3 D4','Bb3 D4 F4 Bb4',70,'Bb3 D5 F5'); voll(a+e,e,'C3 G3 E4','Bb3 C4 E4 G4',74,'C4 E5 G5'); n('bass',a,'Bb1',e,66); n('bass',a+e,'C2',e,68); line('ens',a,e/2,'Bb5 2,A5 1,G5 1',70,1.02); [n('harfe',a+(.02+i*.085 if i<4 else e+.02+(i-4)*.07),p,(e-.04-i*.085) if i<4 else (e-.05-(i-4)*.07),48+2*i) for i,p in enumerate('Bb4 D5 F5 Bb5 C5 E5 G5 Bb5 C6'.split())]
# --- R  94.6-101.3  Ein Schatten fuer zwei: Schleichmusik, jetzt froh ---
a=S['35']; b=S['36']; schleich(a,b-a,'F2','C3','F4 A4 C5','F5 1,- 1,A5 1,G5 1,F#5 1,F5 1,C5 2',62,.95); ch('flaeche',a,'F3 A3 C4',(b-a)/2,34); ch('flaeche',a+(b-a)/2,'E3 Bb3 C4',(b-a)/2,34)
a=b; b=S['36.6']; e=(b-a)/8; line('box',a,e,'C6 2,D6 1,C6 1,A5 3,F5 1',76,1.05); line('klar',a,e,'C5 2,D5 1,C5 1,A4 3,F4 1',52,.95); ch('flaeche',a,'A3 C4 F4',4*e,44); ch('flaeche',a+4*e,'D3 A3 F4',4*e,46); n('pizz',a,'F2',.4,60); ch('pizz',a+2*e,'A4 C5',.3,48); n('pizz',a+4*e,'D3',.4,58); ch('pizz',a+6*e,'A4 D5',.3,50); n('bass',a,'F2',4*e,48); n('bass',a+4*e,'D2',4*e,48)
a=b; e=.29; ch('flaeche',a,'Bb2 F3 D4',2*e,54); ch('flaeche',a+2*e,'C3 G3 Bb3 E4',2*e,56); ch('ens',a,'D4 Bb4',2*e,48); ch('ens',a+2*e,'E4 Bb4',2*e,52); n('bass',a,'Bb1',2*e,56); n('bass',a+2*e,'C2',2*e,58); line('box',a,e,'Bb5 1,G5 1,A5 1,G5 1',78,1.05); line('piano',a,e,'Bb4 1,G4 1,A4 1,G4 1',60,1.02); line('ens',a,e,'Bb5 2,G5 2',46)
t=a+4*e+.05; ch('piano',t,'F2 C3 A3 C4 F4 A4',1.5,66,.02); ch('flaeche',t,'F3 C4 F4 A4',1.15,58); ch('ens',t,'F3 C5 F5',1.1,54); ch('chor',t,'A3 C4 F4',1.1,44); n('bass',t,'F1',1.3,64); n('pauke',t,'F2',1.2,62); [n('box',t+.02+i*.17,p,1.3,74-3*i) for i,p in enumerate('F5 A5 C6 F6'.split())]; n('glock',t+.55,'F6',1.2,46); n('pizz',t,'F2',.5,66)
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
