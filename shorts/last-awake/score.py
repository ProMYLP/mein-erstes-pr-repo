# Eigene Musik fuer das Weihnachts-Short: selbst komponiert, Zeiten kommen aus der Stimme.  Klaenge: FluidR3_GM (MIT)
# Eine Melodie, zwei Gesichter: e-Moll (G F# E | D# B) = das Raetsel, G-Dur (B A G | F# D | E G B | A) = Papa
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
KICK,STICK,SNARE,CLAP,HAT,OHAT,WBH,WBL,TRI,SHAK,TOM,JING=36,37,38,39,42,46,76,77,81,82,45,83
def dr(t,k,v): n('kit',t,k,.12,v,.003)
mA='G5 1,F#5 1,E5 1,D#5 2,B4 1,C5 1,E5 1,G5 1,F#5 3'; MA='B5 1,A5 1,G5 1,F#5 2,D5 1,E5 1,G5 1,B5 1,A5 3'; MB='B5 1,A5 1,G5 1,D6 2,B5 1,C6 1,A5 1,F#5 1,G5 3'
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
# --- A  0-3.9  In dieser Stadt: geheimnisvoller Spieluhr-Walzer (e-Moll) ---
e=S['2']/12; line('box',0,e,mA,66); line('cel',0,e,mA,42,.96,-12); walzer(0,e,(('E3','G4 B4'),('D#3','F#4 A4'),('C3','G4 C5'),('B2','F#4 A4')),.95,30,34); ch('trem',9*e,'A4 D#5',2.6*e,42); n('pauke',9*e,'B2',.8,74)
# --- B  3.9-7.4  Genau ein Jahr. Der Baecker. Der Postbote. ---
t=S['2']; gl('pizz',t,.172,'E4 F#4 G4 A4 B4 C5 D5 D#5',46,4,.2); gl('cel',t+.086,.172,'E5 F#5 G5 A5 B5 C6 D6 D#6',34,3,.2); ch('trem',t,'A4 C5',1.36,34); n('bass',t,'B2',1.3,40)
for t,lo,c,g,f in ((5.46,'E3','B3 E4 G4','B5 E6','E3 1,G3 1,F#3 1,E3 1'),(6.32,'C3','G3 E4 G4','G5 C6','C3 1,E3 1,D3 1,C3 1')): ch('pizz',t,lo+' '+c,.3,70); n('pauke',t,lo,.5,62); [n('glock',t+.05+i*.1,p,.5,50) for i,p in enumerate(g.split())]; line('fag',t,.2,f,62,.6); ch('flaeche',t,c,.8,34)
# --- C  7.4-10  Wo waren sie? ---
t=S['3b']; ch('trem',t,'F#4 A4 C5',1.0,36); n('cello',t,'B2',1.0,40); [(n('klar',q,p,.16,58),n('pizz',q,p,.2,52)) for q,p in ((7.67,'E5'),(7.92,'F#5'),(8.17,'A5'))]; t=S['3b.5']; n('trem',t+.12,'D#5',1.2,26); n('cello',t+.12,'B2',1.2,34); line('fag',9.3,.21,'F#3 1,D#3 1,B2 1',50,.6)
# --- D  10-13.4  Alle marschieren ins Bett ---
t=S['4']+.02; e=.286
for i in range(6): n('pizz',t+i*e,('E3','B2')[i%2],.2,66); n('bass',t+i*e,('E2','B1')[i%2],.2,58); ch('pizz',t+(i+.5)*e,('G4 B4','G4 B4','F#4 A4','F#4 A4','G4 B4','G4 B4')[i],.14,44); dr(t+i*e,STICK,44); dr(t+(i+.5)*e,SNARE,24)
line('fag',t,e/2,'E3 1,F#3 1,G3 2,F#3 1,E3 1,D#3 2,E3 1,G3 1,B3 2',64,.6); line('klar',t,e/2,'E4 1,F#4 1,G4 2,F#4 1,E4 1,D#4 2,E4 1,G4 1,B4 2',46,.6)
t=S['4.7']; ch('flaeche',t,'E3 B3 G4',1.6,34); line('box',t+.3,.36,'B5 1,G5 1,E5 1.4',46); n('fag',t+.08,'E2',.8,48); n('fag',t+1.22,'E2',.45,40)
# --- E  13.4-18.4  Vor drei Jahren: Papa (G-Dur, dieselbe Melodie) ---
a=S['5']; b=18.07; e=(b-a)/12; line('piano',a,e,MA,62,1.02,-12); line('box',a,e,MA,54,1.05); [arp('harfe',a+3*i*e,e/2,x,42,2.6) for i,x in enumerate(('G2 D3 G3 B3 D4 B3','F#2 D3 A3 D4 A3 D3','C3 G3 C4 E4 C4 G3','D3 A3 C4 F#4 C4 A3'))]
for i,(lo,c) in enumerate((('G2','D4 G4 B4'),('F#2','D4 A4'),('C3','C4 E4 G4'),('D3','C4 F#4 A4'))): ch('flaeche',a+3*i*e,c,3*e*.99,38); n('cello',a+3*i*e,lo,3*e*.97,40)
ch('trem',b+.02,'D#4 A4 C5',.3,56); n('pauke',b+.02,'D#2',.4,78)
# --- F/G  18.4-23.8  Der Schlitten ist fertig, Papa ist weg ---
t=S['6']; line('floete',t,.197,'G5 1,B5 1,D6 1,B5 1,E6 1,D6 3',56,.85); n('pizz',t,'G2',.4,60); ch('pizz',t+.4,'B4 D5',.2,46); n('pizz',t+.79,'C3',.4,58); ch('pizz',t+1.18,'E4 G4',.2,46); ch('flaeche',t,'D4 G4 B4',.78,34); ch('flaeche',t+.79,'E4 G4 C5',.76,34); n('glock',19.46,'G6',.5,46)
t=S['6.7']; ch('flaeche',t,'E3 B3 E4 G4',1.46,34); n('fern',20.62,'E4',2.,46); n('fern',20.62,'B2',2.,42); n('piano',20.62,'E2',1.2,44)
a=S['7']; e=(S['8']-a)/6; line('piano',a,e,'G5 1,F#5 1,E5 1,D#5 2,B4 1',56,1.03); ch('flaeche',a,'E3 G3 B3',3*e,38); ch('flaeche',a+3*e,'D#3 F#3 A3 B3',3*e*.96,38); n('cello',a,'E3',3*e,44); n('cello',a+3*e,'D#3',3*e*.95,44)
# --- H/I  23.8-28.9  Das Seltsame. Bis heute Nacht. ---
a=S['8']; e=.31; walzer(a,e,(('E3','G4 B4'),('B2','F#4 A4')),.9,0,0,34); line('klar',a,e,'G4 1,F#4 1,E4 1,D#4 2,B3 1',54,.55); a+=6*e; walzer(a,e,(('C3','E4 G4'),),.95,30,36); line('xyl',a,e,'E5 .5,G5 .5,C6 1,B5 1',58,.5); a+=3*e; n('pizz',a,'G2',.4,66); ch('pizz',a+e,'B4 D5',.2,46); ch('flaeche',a,'B3 D4 G4',.5,32); [n('glock',q,p,.4,50) for q,p in ((25.78,'G5'),(26.36,'D6'))]
ch('trem',26.98,'E4 A#4',.82,44); wirbel(27.26,'E2',7,.08,30,6); t=27.86; n('pauke',t,'E2',1.2,92); n('bass',t,'E1',.9,76); ch('ens',t,'E3 B3 E4 G4',.4,70); n('cel',28.12,'A#5',.8,42); n('cel',28.3,'E6',.7,36); n('trem',t+.1,'E4',.8,30)
# --- J  28.9-35.3  Milch, Buch, Schafe: flotte Polka ---
a=S['10']; e=.29; line('box',a,e,'B5 1,A5 1,G5 1,F#5 2,D5 1',62); ch('flaeche',a,'B3 D4 G4',3*e,28); ch('flaeche',a+3*e,'A3 D4 F#4',3*e*.95,28); n('pizz',a,'G2',.4,52); n('pizz',a+3*e,'F#2',.4,50)
a=S['11']; e=(S['12']-a)/16; C=(('G2','B4 D5'),('D3','A4 C5'),('E3','G4 B4'),('B2','A4 D#5'),('C3','G4 C5'),('G2','G4 B4'),('D3','F#4 A4'),('D3','F#4 C5'))
for i,(lo,c) in enumerate(C): t=a+2*i*e; n('pizz',t,lo,.25,68); n('bass',t,lo,.25,52); ch('pizz',t+e*.5,c,.12,40); ch('pizz',t+e,c,.14,48); ch('pizz',t+1.5*e,c,.12,38); dr(t,WBL,40); dr(t+e,STICK,44); dr(t+e*.5,SHAK,26); dr(t+e*1.5,SHAK,26)
m='B5 .5,A5 .5,G5 1,F#5 .5,A5 .5,D5 1,E5 .5,F#5 .5,G5 1,D#5 .5,F#5 .5,B4 1,E5 .5,G5 .5,C6 1,B5 .5,A5 .5,G5 1,F#5 .5,G5 .5,A5 1,D5 .5,E5 .5,F#5 1'; line('klar',a,e,m,64,.6); line('xyl',a,e,m,46,.4); line('fag',a+8*e,e,'C3 .5,E3 .5,G3 1,G3 .5,F#3 .5,G3 1,D3 .5,E3 .5,F#3 1,D3 1',46,.6)
# --- K  35.3-37.7  Sie schnarcht endlich ---
t=S['12']; n('pizz',t+.03,'D4',.2,48); n('pizz',t+.4,'D4',.2,44); a=S['12.3']; e=(S['13']-a)/5; line('box',a,e,'C6 1,A5 1,F#5 1,G5 2',60,1.1); ch('flaeche',a,'C4 E4 A4',2*e,30); ch('flaeche',a+2*e,'C4 D4 A4',e,30); ch('flaeche',a+3*e,'B3 D4 G4',2*e*.95,30); n('cello',a,'A2',2*e,34); n('cello',a+2*e,'D3',e,34); n('cello',a+3*e,'G2',2*e*.95,34)
# --- L/M  37.7-43.8  Alle Fenster dunkel. Und ich? ---
t=S['13']; line('klar',t,.31,'E4 1,D#4 1,E4 2',44,.9); n('cello',t,'E3',1.2,36); t=S['13.4']; ch('trem',t,'E4 G4',.78,32); ch('trem',t+.78,'D#4 F#4',.76,34); [n('cel',39.0+i*.135,p,.4,46) for i,p in enumerate('G6 F#6 E6 D#6 C6 B5 A5 F#5'.split())]; n('cello',t,'E3',.78,36); n('cello',t+.78,'B2',.76,36)
ch('trem',40.5,'C4 F#4 A4',.68,48); wirbel(40.62,'B1',7,.08,28,5); t=41.2; ch('ens',t,'E3 B3 G4',.55,66); n('pauke',t,'E2',.8,80); n('glock',t,'B5',.8,48); ch('trem',t+.1,'E4 G4',.68,32); n('bass',t,'E2',.7,54)
[n('pizz',42.06+i*.21,p,.2,58+3*i) for i,p in enumerate('E4 D#4 D4 C#4 C4'.split())]; t=43.12; n('pauke',t,'B1',.8,88); ch('pizz',t,'B2 F#3 A3 D#4',.4,76); ch('trem',t,'A3 D#4 F#4',.68,48); n('bass',t,'B1',.6,64)
# --- N  43.8-45.95  Schlaf! Schlaf! Schlaf! (hoert ploetzlich auf) ---
a=S['15']; e=(45.93-a)/16
for i,p in enumerate('E4 B3 E4 B3 F#4 B3 F#4 B3 G4 C4 G4 C4 A4 D#4 A#4 D#4'.split()): v=40+4*i; n('pizz',a+i*e,p,.11,v); n('ens',a+i*e,p,.1,v-4); (n('cello',a+i*e,('E3','F#3','E3','D#3')[i//4],.12,v) if i%2==0 else None); dr(a+i*e,HAT,18+2.4*i)
wirbel(45.2,'B1',9,.08,40,6)
# --- O  47.1-51.5  Stiefel. Mantel. Bart. ---
sl(47.12,.31,6,36); line('cello',47.54,.46,'G3 1,F#3 1,E3 1',58); line('fag',47.54,.46,'G2 1,F#2 1,E2 1',56); line('bass',47.54,.46,'G2 1,F#2 1,E2 1',50); ch('trem',47.54,'E4 B4',1.4,30)
for i,(t,d,c,p,b) in enumerate(((49.07,.72,'E3 G3 B3 E4','E2','E1'),(49.86,.68,'F3 A3 C4 F4','F2','F1'),(50.6,.85,'F#3 A3 C4 F#4','F#2','F#1'))): ch('brass',t,c,.3,76+5*i); ch('ens',t,c,.45,64+5*i); n('pauke',t,p,.8,92); n('bass',t,b,.6,78); ch('trem',t+.08,c,d-.1,42+7*i); dr(t,TOM,70); dr(t,JING,64)
# --- P  51.5-54.2  Und er fing an zu weinen ---
n('trem',S['18'],'B5',.86,24); a=52.42; e=.46; line('piano',a,e,'G5 1,F#5 1,E5 1,B4 1',52,1.1); ch('flaeche',a,'C3 G3 C4 E4',2*e,30); ch('flaeche',a+2*e,'A2 E3 A3 C4',2*e*.95,30)
# --- Q  54.2-58.4  "You got so tall." ... Dad? (ganz leise, die Melodie von Papa) ---
a=54.32; e=.555; line('fern',a,e,'B5 1,A5 1,G5 1,F#5 2,D5 1',50,1.04); line('piano',a,e,'B4 1,A4 1,G4 1,F#4 2,D4 1',34,1.1); ch('flaeche',S['19'],'C3 G3 B3 E4',55.98-S['19'],34); ch('flaeche',55.98,'D3 F#3 A3 D4',1.35,32); n('cello',S['19'],'C3',1.7,30)
t=57.36; gl('harfe',t,.045,'G3 B3 D4 G4 B4 D5',36,3); t=57.62; ch('flaeche',t,'G3 D4 G4 B4',.8,52); ch('piano',t,'G2 D3 G3 B3',.75,48,.015); n('cello',t,'G2',.75,46); n('fern',t,'B5',1.6,46)
# --- R  58.4-62.7  Die Regel vom Mantel ---
a=S['21']; e=(S['22']-a)/12; line('cel',a,e,mA,50,1.0); [arp('harfe',a+3*i*e,e/2,x,36,2.4) for i,x in enumerate(('E3 B3 E4 G4 E4 B3','D#3 B3 D#4 F#4 D#4 B3','C3 G3 C4 E4 C4 G3','B2 F#3 A3 D#4 A3 F#3'))]
for i,c in enumerate(('E3 B3 G4','D#3 A3 F#4','C3 G3 E4','B2 F#3 A3 D#4')): ch('flaeche',a+3*i*e,c,3*e*.98,36)
[(ch('pizz',q,c,.25,58),n('glock',q+.03,g,.3,46)) for q,c,g in ((59.16,'E3 B3 G4','G5'),(59.57,'D#3 B3 F#4','F#5'),(60.11,'D#3 B3 F#4','B5'))]
# --- S  62.7-68.4  Er haette nach Hause gekonnt ---
a=S['22']; e=(S['23']-a)/12; m='G5 1,F#5 1,E5 1,D5 2,B4 1,C5 1,E5 1,G5 1,F#5 3'; line('piano',a,e,m,60,1.03); line('ens',a,e,m,44,1.02,-12); [arp('piano',a+3*i*e,e/2,x,38,1.3) for i,x in enumerate(('E2 B2 G3 B3 G3 B2','D2 B2 F#3 B3 F#3 B2','C2 G2 E3 G3 E3 G2','D2 A2 D3 F#3 D3 A2'))]
for i,(lo,c) in enumerate((('E3','G3 B3 E4'),('D3','B3 D4'),('C3','G3 C4 E4'),('D3','A3 D4 F#4'))): ch('flaeche',a+3*i*e,lo+' '+c,3*e*.99,40+2*i); n('cello',a+3*i*e,lo,3*e*.97,46)
# --- T  68.4-72.3  Er deckte sie zu: Schlaflied ---
a=S['23']; e=(S['24']-a)/9; line('box',a,e,'B5 1,A5 1,G5 1,D6 2,B5 1,C6 1,A5 1,F#5 1',72,1.1); line('cel',a,e,'B4 1,A4 1,G4 1,D5 2,B4 1,C5 1,A4 1,F#4 1',38,1.1); [arp('harfe',a+3*i*e,e/2,x,38,2.4) for i,x in enumerate(('G2 D3 G3 B3 D4 B3','B2 G3 B3 D4 G4 D4','A2 E3 C4 D3 A3 C4'))]
ch('flaeche',a,'G3 B3 D4',3*e,34); ch('flaeche',a+3*e,'G3 B3 D4',3*e,34); ch('flaeche',a+6*e,'A3 C4 E4',1.5*e,34); ch('flaeche',a+7.5*e,'A3 C4 D4',1.5*e,34); n('cello',a,'G2',3*e,36); n('cello',a+3*e,'B2',3*e,36); n('cello',a+6*e,'A2',1.5*e,36); n('cello',a+7.5*e,'D3',1.5*e,36)
# --- U  72.3-75.8  "One more year." ---
q=(S['24'],73.2,74.0,74.94,75.8)
for i,(c,f) in enumerate((('D3 B3 D4 G4','G5'),('Eb3 G3 C4 Eb4','Eb5'),('D3 G3 B3 D4','D5'),('D3 F#3 A3 C4','C5'))): ch('flaeche',q[i],c,(q[i+1]-q[i])*.99,38); n('fern',q[i]+.04,f,(q[i+1]-q[i])*.98,48); n('cello',q[i],c.split()[0],(q[i+1]-q[i])*.97,36); n('piano',q[i]+.04,P(f)-12,.8,34)
# --- W  76.6-81.6  Eine Minute vor Mitternacht ---
a=S['26']+.03; e=.22725
for i,p in enumerate('E3 B3 E3 C4 E3 B3 E3 A#3 E3 B3 E3 C4'.split()): v=46+2.4*i; n('pizz',a+i*e,p,.18,v+8*(i%2==0)); n('ens',a+i*e,p,.15,v-8); (n('bass',a+i*e,'E2',.3,v) if i%4==0 else None)
ch('trem',a,'E4 G4',5.5*e,34); ch('trem',a+5.5*e,'E4 A4',6.3*e,40); n('trem',79.42,'D4',.5,34); n('cello',79.42,'D3',.5,40); [n('cel',79.97+i*.09,p,.7,52) for i,p in enumerate('D6 A6'.split())]
a=80.15; b=81.58; e=(b-a)/8; [(n('ens',a+i*e,p,.17,50+6*i),n('pizz',a+i*e,p,.17,54+5*i)) for i,p in enumerate('D4 E4 F#4 G4 A4 B4 C5 D5'.split())]; ch('trem',a,'A3 C4 F#4',b-a-.03,46); wirbel(80.86,'D2',9,.08,36,7); n('bass',a,'D2',b-a-.05,58)
# --- X  81.6-84.6  Los! ---
a=S['27']; b=84.74; k=16; e=(b-a)/k
for i in range(k):
    o,r=(('B3 E4 G4 E4 B4 E4 G4 E4','E2') if i<4 else ('C4 E4 G4 E4 C5 E4 G4 E4','C2') if i<8 else ('A3 D4 F#4 D4 A4 D4 F#4 D4','D2')); v=68+1.6*i; p=o.split()[i%8]; n('ens',a+i*e,p,.13,v); n('pizz',a+i*e,p,.16,v); n('bass',a+i*e,r,.14,v+(10 if i%2==0 else -6)); n('cello',a+i*e,P(r)+12,.13,v-8); dr(a+i*e,JING,56 if i%2==0 else 40)
    if i%4==0: n('pauke',a+i*e,r,.5,86); dr(a+i*e,KICK,92)
    if i%4==2: dr(a+i*e,SNARE,66)
ch('trem',a,'B4 E5',4*e,56); ch('trem',a+4*e,'C5 E5',4*e,58); ch('trem',a+8*e,'A4 D5',4*e,62); ch('trem',a+12*e,'C5 F#5',4*e*.97,66); line('brass',a,e,'E4 4,G4 4,A4 4,C5 4',70,.95); wirbel(b-.66,'D2',8,.08,40,7)
# --- Y  84.8-88.1  Die Glocke: die Melodie ganz gross ---
def gross(t,d,lo,c,v): ch('brass',t,c,d*.96,v-8); ch('ens',t,c,d,v-8); ch('chor',t,c,d,v-12); ch('flaeche',t,c,d,v-10); n('bass',t,lo,d*.96,v+2); n('cello',t,P(lo)+12,d*.96,v-8); n('pauke',t,lo,min(.8,d*.85),v+12); dr(t,KICK,92)
a=84.77; e=(87.5-a)/9; line('ens',a,e,MA[:-4]+'A5 2',86,1.02); line('trem',a,e,MA[:-4]+'A5 2',52,1.02); line('glock',a,e,MA[:-4]+'A5 2',50); line('klar',a,e,MA[:-4]+'A5 2',60,1.,-12)
for i,(d,lo,c) in enumerate(((3*e,'G2','D4 G4 B4'),(3*e,'F#2','D4 F#4 A4'),(3*e,'C2','C4 E4 G4'),(.62,'D2','D4 F#4 A4'))): gross(a+3*i*e,d,lo,c,82+2*i); [dr(a+3*i*e+j*e/2,JING,48 if j%2==0 else 34) for j in range(6 if i<3 else 4)]
# --- Z  88.1-90.6  Ein Fenster. Zehn. Alle. ---
n('cel',88.17,'D6',.8,54); n('pizz',88.17,'D4',.3,50); ch('flaeche',88.17,'A3 D4',.62,28); [n('cel',88.8+i*.05,p,.4,46) for i,p in enumerate('E5 G5 A5 C6 E6'.split())]; ch('pizz',88.8,'A3 E4 A4',.3,58); gl('harfe',89.08,.052,'D4 E4 F#4 A4 C5 D5 E5 F#5 A5 C6 D6 E6 F#6 A6 C7 D7',44,2.4,1.1); ch('trem',89.08,'C4 F#4 A4 D5',1.02,56); ch('ens',89.08,'A3 D4 F#4',1.0,52); wirbel(89.36,'D2',10,.078,34,6)
t=90.27; n('pauke',t,'D2',1.2,94); ch('flaeche',90.14,'D3 A3 D4 A4',.52,54); n('bass',t,'D2',.4,66)
# --- AA  90.65-93.5  Jubel ---
a=S['30.1']; e=(S['31']-a)/9; m=MB[:-5]; line('ens',a,e,m,88,1.0); line('brass',a,e,m,72,.9,-12); line('glock',a,e,m,54); line('floete',a,e,m,54,.95)
for i,(d,lo,c) in enumerate(((3*e,'G2','D4 G4 B4'),(3*e,'B2','D4 G4 B4'),(1.5*e,'A2','E4 G4 C5'),(1.5*e,'D2','D4 F#4 A4'))): gross(a+(0,3,6,7.5)[i]*e,d,lo,c,84+2*i)
for j in range(18): dr(a+j*e/2,JING,60 if j%2==0 else 42); (dr(a+j*e/2,CLAP,74) if j%6 in(2,4) else None); (dr(a+j*e/2,SNARE,46) if j%6 in(2,4) else None)
# --- BB  93.5-96.4  Der Mantel faellt ab ---
a=S['31']; ch('chor',a,'Eb4 G4 Bb4',.86,66); ch('flaeche',a,'Eb3 Bb3 Eb4 G4',.86,58); n('bass',a,'Eb2',.84,60); gl('harfe',a+.02,.05,'Eb4 G4 Bb4 C5 Eb5 G5 Bb5 C6 Eb6 G6',44,2,.84); gl('harfe',94.44,.045,'D6 C6 A5 G5 E5 D5 C5 A4 G4 E4',52,-2,.5); ch('flaeche',94.42,'C4 E4 G4',.52,48); t=94.95; ch('flaeche',t,'D3 A3 D4 G4',.62,44); ch('flaeche',t+.62,'D3 A3 D4 F#4',.8,38); n('fern',t+.05,'D5',1.4,44); n('fern',t+.62,'A5',1.2,42); n('cello',t,'D3',1.38,38)
# --- CC  97.2-101.7  Daddy! (Umarmung, dann Schlittenfahrt) ---
gl('harfe',97.2,.042,'D4 F#4 A4 C5 D5 F#5 A5 C6 D6',38,4,.42); ch('flaeche',97.18,'D3 A3 C4 F#4',.44,44); a=97.62; e=(S['33']-a)/3; line('ens',a,e,'B5 1,A5 1,G5 1',84,1.04); line('piano',a,e,'B5 1,A5 1,G5 1',70,1.04); line('box',a,e,'B5 1,A5 1,G5 1',70,1.05); voll(a,3*e,'G2 D3 B3 G4','B3 D4 G4 B4',78,'D4 G4'); n('bass',a,'G1',3*e,70); n('pauke',a,'G2',1.2,80); n('glock',a,'G6',1.1,54); n('glock',a+.1,'D7',1.,48); arp('harfe',a,e/2,'G3 B3 D4 G4 B4 D5',50,2.2)
a=S['33']; e=(S['34']-a)/9; m='F#5 2,D5 1,E5 1,G5 1,B5 1,A5 3'; line('floete',a,e,m,66,.95); line('ens',a,e,m,64,1.0); line('box',a,e,m,58); walzer(a,e,(('F#2','A4 D5'),('C3','G4 C5'),('D3','F#4 C5')),1.05,40,46); line('fag',a,e,'F#3 1,A3 1,D4 1,C3 1,E3 1,G3 1,D3 1,F#3 1,A3 1',44,.6)
# --- DD  101.7-105.2  Alle zusammen ---
a=S['34']; e=(S['35']-a)/12; line('ens',a,e,MB,76,1.0); line('floete',a,e,MB,58,.95); line('glock',a,e,MB,48); line('brass',a,e,MB,54,.9,-12); walzer(a,e,(('G2','B4 D5'),('B2','B4 D5'),('A2','E4 C5'),('G2','B4 D5')),1.1,46,52); n('bass',a+7.5*e,'D2',1.4*e,60)
t=a+9*e; ch('brass',t,'D4 G4 B4',.5,70); ch('chor',t,'D4 G4 B4',.85,56); n('pauke',t,'G2',.9,78); [n('glock',t+.3+i*.09,p,.5,46) for i,p in enumerate('B5 D6 G6'.split())]; dr(t,CLAP,60)
# --- EE  105.2-112  Und du? Spieluhr, sanfter Schluss ---
a=S['35']; e=(108.92-a)/9; line('box',a,e,MA[:-5],72,1.1); line('piano',a,e,MA[:-5],44,1.05,-12); [arp('harfe',a+3*i*e,e/2,x,38,2.4) for i,x in enumerate(('G2 D3 G3 B3 D4 B3','F#2 D3 A3 D4 A3 D3','C3 G3 C4 E4 C4 G3'))]
for i,(lo,c) in enumerate((('G2','G3 B3 D4'),('F#2','A3 D4'),('C3','G3 C4 E4'))): ch('flaeche',a+3*i*e,c,3*e*.99,38+3*i); n('cello',a+3*i*e,lo,3*e*.97,38)
sl(S['35.8']+.02,e/2,6,26); t=108.94; ch('flaeche',t,'D3 A3 C4 F#4',.66,50); ch('harfe',t,'D3 A3 C4 F#4 A4',.6,46,.05); n('box',t,'A5',.6,74); n('piano',t,'A4',.6,48); n('cello',t,'D3',.62,42)
t=109.62; ch('piano',t,'G2 D3 B3 D4 G4',2.0,60,.022); ch('flaeche',t,'G3 B3 D4 G4',1.7,52); ch('ens',t,'G3 D5 G5',1.6,40); ch('chor',t,'B3 D4 G4',1.6,40); n('bass',t,'G1',1.7,56); [n('box',t+.02+i*.2,p,1.5,76-4*i) for i,p in enumerate('G5 B5 D6 G6'.split())]; n('glock',t+.82,'D7',1.1,42); n('cello',t,'G2',1.6,42); dr(t,JING,44)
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
