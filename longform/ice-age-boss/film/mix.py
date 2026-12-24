# Tonmischung Eiszeit-Film: Geraeusche, Umgebung, Musik je Szene.  python3 mix.py [-stems] -> audio/mix_final.wav
import sys,subprocess; from mixlib import *
# Glocken und Klingeltoene liegen immer in der Tonart der Musik, die gerade laeuft
SC={'boss':{2,5,7,9,0},'jagd':{4,7,9,11,2},'feuer':{9,0,2,4,7},'perlen':{2,4,5,7,9,10,0},'lauer':{2,3,0,8,9,7,5},'mammut':{2,4,5,7,9,11,0,10},'hunger':{4,6,7,9,11,0,2},'sturm':{2,4,5,7,9,10,0},'warm':{5,7,9,10,0,2,4},'hoehle':{2,4,5,7,9,10,0},'echt':{0,2,4,5,7,9,11},'ahnen':{2,4,6,7,9,11,1},'schluss':{2,4,6,7,9,11,1},'mode':{2,5,7,9,0},'essen':{7,9,10,0,2,4,5}}
SEG=[]; _m=music; music=lambda n,t0,t1,off,lu,fi=.05,fo=.6: SEG.append((t0,t1,n)); exec(open(P+'mix_m.py').read()); music=_m
def passend(m,t):
    for a,b,n in SEG:
        if a<t<b-.1 and m%12 not in SC[n]: return min((x for x in range(m-4,m+5) if x%12 in SC[n]),key=lambda x:(abs(x-m),x))
    return m
class Ton:
    def __init__(o,f,m,d): o.f,o.m,o.d=f,m,d
_ting,_bell,_play,_shim=ting,bell,play,shimmer; ting=lambda m=93,d=.9: Ton(_ting,m,d); bell=lambda m,d=2.4: Ton(_bell,m,d); shimmer=lambda d=1.4,base=84: Ton(None,base,d)
def glanz(m,t):      # Glitzern: Grundton so, dass alle Toene (Dur-Pentatonik) in die Tonart passen
    for a,b,n in SEG:
        if a<t<b-.1: return min(range(m-6,m+7),key=lambda x:(-sum((x+i)%12 in SC[n] for i in (0,2,4,7,9)),abs(x-m),x))
    return m
def play(t,x,lv,pan=0.,wet=0.,**k): _play(t,(x.f(passend(x.m,t),x.d) if x.f else _shim(x.d,glanz(x.m,t))) if isinstance(x,Ton) else x,lv,pan,wet,**k)
V=lambda i,lv,t,a,b,pan=0,wet=0,**k: play(t,R(i,a,b,**k),lv,pan,wet)      # echte Aufnahme
def pp(t,st=0,lv=-27,pan=0): play(t,pop(st),lv,pan)
def steps(rec,cuts,t0,t1,dt,lv,pan=0,wet=0,**k):      # Schritte aus einer Aufnahme reihum
    t,i=t0,0
    while t<t1-.05: a,b=cuts[i%len(cuts)]; V(rec,lv-rs.random()*2.5,t+rs.random()*.02,a,b,pan+(rs.random()-.5)*.2,wet,**k); t+=dt; i+=1
SNOW=[(.02,.36),(1.0,1.36),(1.66,2.02),(2.38,2.72)]; MUD=[(.92,1.3),(1.94,2.36),(3.12,3.36),(3.82,4.3)]; WOOD=[(.5,.72),(1.12,1.32),(1.7,1.92),(2.26,2.46),(2.8,2.98)]; STEIN=[(.14,.4),(.88,1.14)]
snow=lambda a,b,dt=.42,lv=-31,pan=0: steps(262699,SNOW,a,b,dt,lv,pan); mud=lambda a,b,dt=.5,lv=-27,pan=0: steps(30934,MUD,a,b,dt,lv,pan); stein=lambda a,b,dt=.5,lv=-29,pan=0,wet=.5: steps(422856,STEIN,a,b,dt,lv,pan,wet)
flip=lambda t,lv=-22: (V(406274,lv,t,0,.3,fo=.1),V(264154,lv-6,t+.1,.05,.36))
hit=lambda t,lv=-19: (play(t,impact(1.5,42,.12),lv),play(t,ting(84),lv-12))
stamp=lambda t,lv=-17: (play(t,thud(.3,78),lv),V(406274,lv-5,t,0,.3,fo=.1))
wrong=lambda t,lv=-26: play(t,buzz(),lv)
sigh=lambda t,lv=-26,pan=0,rate=1.12: V(252239,lv,t,1.5,2.34,pan,rate=rate,fi=.04,fo=.16)      # Kind seufzt (Ausatmen am Ende eines Gaehnens)
seufz=lambda t,lv=-28,pan=0,rate=1.02,wet=0: V(240139,lv,t,1.63,2.4,pan,wet=wet,rate=rate,fi=.03,fo=.14)      # Mann atmet auf
roar=lambda t,lv,pan=0,b=1.5,fo=.4: (V(53760,lv,t,.18,b,pan,wet=.25,fi=.01,fo=fo),play(t,rumble(1.6),lv-9))
grr=lambda t,lv,pan=0,a=1.46,b=4.58,**k: V(410343,lv,t,a,b,pan,**{'fi':.12,'fo':.6,'hp':40,**k})
schaf=lambda t,lv,pan=0,**k: V(262699,lv,t,1.0,1.4,pan,**k)      # Schnee-Klatsch
howl=lambda t,lv,pan=0: V(398430,lv,t,1.0,7.2,pan,wet=.7,fi=.2,fo=.8,lp=2600)
bless=lambda t,lv=-26,b=84: play(t,shimmer(1.0,b),lv)
def lesson(k,lv=-20): play(s(k)-.12,page(),-24); hit(s(k)+.06,lv)
def tally(t): play(t,scrib(.16),-22); play(t+.03,thud(.14,120),-26)      # Strich auf dem Stein
def gallop(t0,t1,dt,lv,pan=0):
    t,i=t0,0
    while t<t1: play(t,thud(.13,95+25*(i%2)),lv-2*rs.random(),pan+(rs.random()-.5)*.5); t+=dt*(.55 if i%3 else .9); i+=1
# ================= Umgebung =================
import mixlib as ML; ML.AMB=4.
wind=lambda a,b,lv=-43,**k: bed(407010,a,b,lv,**{'fi':.6,'fo':.6,**k}); storm=lambda a,b,lv=-32,**k: bed(407013,a,b,lv,**{'fi':.4,'fo':.4,**k}); fire=lambda a,b,lv=-41,**k: bed(418274,a,b,lv,**{'hp':200,'fi':.35,'fo':.35,**k}); rain=lambda a,b,lv=-37,**k: bed(387225,a,b,lv,**k)
birds=lambda a,b,lv=-38,**k: bed(427085,a,b,lv,**{'hp':900,'off':.8,**k}); night=lambda a,b,lv=-45,**k: bed(407010,a,b,lv,**{'lp':700,**k}); drip=lambda a,b,lv=-42,**k: bed(392668,a,b,lv,**{'fi':.4,'fo':.5,**k}); grille=lambda a,b,lv=-43,**k: bed(429181,a,b,lv,**{'hp':1200,'fi':.4,'fo':.4,**k}); crowd=lambda a,b,lv=-36,**k: bed(421168,a,b,lv,**{'off':.1,'end':8.2,'fi':.35,'fo':.5,'lp':5200,**k}); sea=lambda a,b,lv=-36,**k: bed(245683,a,b,lv,**k)
wind(0,s('h4:12')+.1,-41,fi=.05); wind(s('h4:12'),s('h7:7'),-47,lp=600,fi=.1,fo=.1); wind(s('h8')-.1,s('a1'),-42); wind(s('a1')-.3,s('a1:10')+.8,-41); wind(s('a2:26')-.1,s('a5'),-41); drip(s('a5'),s('a6'),-38,fi=.1,fo=.05); wind(s('a6'),s('a6:20'),-45,fi=.05); birds(s('a6')+.1,s('a6:20')-.1,-44,fi=.5,fo=.1); rain(s('a6:20'),s('a7'),-35,fi=.08,fo=.1); drip(s('a6:20'),s('a7'),-40,fi=.05,fo=.1)
fire(s('a7'),s('a7:5'),-42); fire(s('a7:13'),s('a8'),-42); fire(s('a9'),s('a11:13'),-43); fire(s('a12'),s('b1'),-43)
wind(s('b1')-.3,s('b2:11'),-36); storm(s('b2'),s('b2:11'),-39); wind(s('b2:11'),s('b3'),-42); fire(s('b3'),s('b4'),-42); fire(s('b5'),s('b5:8'),-42); wind(s('b5:17'),s('b6'),-41); drip(s('b6'),s('b6:8'),-41,fi=.05,fo=.1); wind(s('b6:8'),s('b7')-.05,-45,lp=1500); crowd(s('b7'),s('b8')+.05,-30,fi=.02,fo=.05); wind(s('b8'),s('c1')-.1,-41)
wind(s('c1')-.2,s('c2'),-41); wind(s('c3'),s('c4>.12'),-44,fo=.05); wind(s('c4>.82'),s('c6:8'),-42); wind(s('c6:16'),s('c8')+.1,-42); wind(s('c8'),s('c8:12'),-43); fire(s('c8:12'),s('c10:5'),-42); grille(s('c10:5'),s('c11'),-44); fire(s('c11'),s('c11:15'),-43); crowd(s('c11:15')+.2,s('c12'),-40,fo=.1); fire(s('c12'),s('c12:14'),-40); fire(s('c12:26'),s('c14:11'),-41); fire(s('c15'),s('d4'),-42)
fire(s('d4:22'),s('d5:5'),-43); fire(s('d7'),s('d8')+2.6,-44,fo=1.4)
wind(s('e1')-.4,s('e1:6'),-43); night(s('e1:6'),s('e4'),-46); fire(s('e4')-.05,s('e4:10'),-35,fi=.15); fire(s('e4:10'),s('e5'),-43); fire(s('e5'),s('e5:10'),-36); fire(s('e5:10'),s('e6'),-40); grille(s('e5:10')-.1,s('e6')+.1,-42); fire(s('e6'),s('e6:5'),-37); sea(s('e6:5')-.1,s('e7')+.05,-33,fi=.4,fo=.15); fire(s('e7'),s('e8'),-37); fire(s('e8'),s('e8:16'),-44); fire(s('e9'),s('e11'),-44); fire(s('e11:15'),s('f1'),-40)
fire(s('f1'),s('f2:9'),-45); fire(s('f3'),s('f3:5'),-45); grille(s('f3:5')-.1,s('f4'),-41); fire(s('f4:4'),s('f4:17'),-41); night(s('f5')-.2,s('f7:13'),-40); storm(s('f5'),s('f5:6'),-44,lp=1200); fire(s('f7:13'),s('f7:20'),-39); night(s('f7:20'),s('f8'),-42); night(s('f8:7'),s('g1')+.3,-41); fire(s('f11-.75')+.3,s('g1')-.2,-34,fi=.5,fo=.8)
wind(s('g1')-.1,s('g3'),-44); birds(s('g1')+1.4,s('g3')-.1,-45); wind(s('g3')-.1,s('g4')+.1,-40); wind(s('g4'),s('g5'),-44); fire(s('g5'),s('g5:24'),-42); night(s('g7')-.3,s('i1')-.2,-42,lp=1100)
wind(s('i1')-.6,s('i2'),-38,fi=1.); fire(s('i2'),s('i2:8'),-46); wind(s('i2:8'),s('i2:18'),-37); fire(s('i2:18'),s('i3'),-47); wind(s('i2:18'),s('i3'),-46,lp=700); wind(s('i3')-.2,s('i4'),-39); wind(s('i4')-.3,s('i5'),-35); storm(s('i4')+.6,s('i5'),-38,fi=1.6,fo=.05)
storm(s('i5')-.05,s('i8'),-30.5,fi=.06,fo=.12); wind(s('i5'),s('i8'),-36,fi=.1,fo=.1); storm(s('i8'),s('i9'),-40,lp=500,fi=.05,fo=.05); storm(s('i9')-.05,s('i10:7'),-31,fi=.1,fo=.3); wind(s('i9'),s('i10:7'),-37,fi=.1,fo=.3); storm(s('i11')-.1,w('i11',8)+.5,-31,fi=.2,fo=1.1)
storm(w('i11',8)+.4,s('i13>.35')+.2,-41,lp=420,fi=.6,fo=.8); storm(s('i13>.35')-.2,s('i14'),-42,lp=900,fi=.6,fo=.3); storm(s('i14')-.1,s('i15'),-37,fi=.3,fo=.3); wind(s('i15')-.1,s('i16'),-39); wind(s('i16')-.2,s('i18:8'),-45,lp=1500)
birds(s('j1')-.5,s('j1:8')+2.6,-34,fi=.9,fo=2.); bed(386440,s('j1')+.2,s('j1:8')+1.5,-50,fi=.8,fo=1.,hp=300); drip(s('j1:8')+2.6,s('j7')+3.6,-39,fi=1.6,fo=1.4)
birds(s('k1')-.2,s('k2'),-39,fi=1.2,fo=.15,off=2.); drip(s('k3')-.1,s('k4'),-41); drip(s('k4:5')-.1,s('k6'),-40); fire(s('k5'),s('k5:22')+1.3,-43,fo=.8); drip(s('k6'),s('l1')-.3,-41,fo=2.)
grille(s('l1')-.2,s('l2')+.1,-46,lp=6000); wind(s('l2'),s('l3:9'),-46); birds(s('l4')+.2,s('l5'),-44); birds(s('l6:17'),s('l6:20'),-39,fi=.05,fo=.05); birds(s('l8')-.1,s('l9')+.1,-38,fi=.3); crowd(s('l8')+.1,s('l9')+.1,-38); wind(s('l9')-.1,s('l9:11'),-44); bed(140776,s('l9:11'),s('l9>.55')+.3,-42,hp=700,fi=.1,fo=.4); night(s('l9>.55')-.2,END-.6,-47,fo=2.)
# ================= Schilder, Schriften, Sprechblasen: springen mit kleinem Ton auf =================
EB=json.load(open(P+'einblend.json')); HAND=set('h1:9 h2 h2:3 h6:5 h7 h7:7 h9 a2:26 a3 a3:6 a3:10 a4 a5:14 a7 a7:5 a7:18 a9 a11 a11:8 a11:13 a12 a13:9 b6 b7 b7:4 b8 c1:3 c1:8 c2 c3:6 c4>.12 c10 c11 c11:15 c12:14 c12:26 c14 d3 d4 d4:15 d5 d6 e2:8 e3 e4:10 e6:5 e6:18 e7 e8:16 e10:10 e12 f4 f4:4 f4:9 f5:6 f8 f11:7 g2 g2:11 g5 g5:16 g5:24 i6 i10:7 i14 i16 i17 j4 k2 k3 k6 l1 l2 l3 l4 l6:20 l8 l9>.55'.split()); LEISE={'k4:5':-7,'k5':-6,'k7':-6,'k4':-5,'d5:5':-2,'l5':-3}
cnt={}; last=-9
for t,a,tx,sc,wo in EB:
    if sc in HAND or wo=='?' or (a=='txt' and not tx): continue
    if t-last<.05: continue
    last=t; k=cnt[sc]=cnt.get(sc,-1)+1; g=LEISE.get(sc,0)
    if a=='tag': pp(t+.02,[0,3,5,7,10][k%5],-26+g,(-.25,.25)[k%2])
    elif a=='txt': pp(t+.02,-5+3*(k%3),-24+g); play(t+.02,thud(.16,95),-27+g)
    elif a=='stamp': stamp(t+.06,-16+g)
    elif a=='cross': wrong(t+.05,-26+g)
    elif a in('bubble','talk','think'): pp(t+.02,6 if a!='think' else -7,-27+g)
    elif a=='arrow': play(t,whoosh(.28),-30+g)
exec(open(P+'mix_a.py').read()); exec(open(P+'mix_b.py').read()); exec(open(P+'mix_c.py').read()); exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
