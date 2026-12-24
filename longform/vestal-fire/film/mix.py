# Tonmischung Rom-Film: Geraeusche, Umgebung, Musik je Szene.  python3 mix.py [-stems] -> audio/mix_final.wav
import sys,subprocess; from mixlib import *
# Glocken und Klingeltoene liegen immer in der Tonart der Musik, die gerade laeuft
DO={2,4,5,7,9,11,0}; DM={2,4,5,7,9,10,0}; FD={5,7,9,10,0,2,4}
SC={'rom':DO,'schluss':DO,'aufgabe':{9,0,2,4,7},'pomp':{7,9,11,0,2,4,5},'nacht':{2,3,5,7,9,10,0},'wache1':FD,'wache2':FD,'wache3':FD,'grab':DM,'prozess':{4,6,7,9,11,0,3},'jahre':{7,9,11,0,2,4,6},'tausend':DM,'still':DM}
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
STEIN=[(.14,.4),(.88,1.14)]; HOLZ=[(.02,.12),(.50,.60)]; MUD=[(.92,1.3),(1.94,2.36),(3.12,3.36),(3.82,4.3)]
stein=lambda a,b,dt=.5,lv=-31,pan=0,wet=.25,**k: steps(422856,STEIN,a,b,dt,lv,pan,wet,**k); holz=lambda a,b,dt=.4,lv=-31,pan=0,wet=0: steps(422756,HOLZ,a,b,dt,lv,pan,wet); gras=lambda a,b,dt=.5,lv=-32,pan=0: steps(30934,MUD,a,b,dt,lv,pan)
tapp=lambda a,b,dt=.24,lv=-33,pan=0: steps(148995,[(.18,.32)],a,b,dt,lv,pan,0,rate=.75,lp=3500)      # Gaensefuesse
flip=lambda t,lv=-22: (V(406274,lv,t,0,.3,fo=.1),V(264154,lv-6,t+.1,.05,.36))
hit=lambda t,lv=-19: (play(t,impact(1.5,42,.12),lv),play(t,ting(84),lv-12))
stamp=lambda t,lv=-17: (play(t,thud(.3,78),lv),V(406274,lv-5,t,0,.3,fo=.1))
wrong=lambda t,lv=-26: play(t,buzz(),lv)
bless=lambda t,lv=-26,b=84: play(t,shimmer(1.0,b),lv)
ws=lambda t,lv=-28,d=.32: play(t,whoosh(d),lv)                      # Szenenwechsel
HK=[(.60,1.2),(3.26,3.72),(6.32,6.96),(8.52,9.0),(13.3,13.74)]
honk=lambda t,lv=-18,pan=0,k=0,rate=.92,wet=.12: V(389607,lv,t,*HK[k%5],pan,wet,rate=rate,hp=180,fo=.08)      # Gans, sauber aufgenommen
hupe=lambda t,lv=-14,pan=0,wet=.2: (V(405500,lv,t,0,.9,pan,wet,rate=.86,hp=150),honk(t+.03,lv-5,-pan,2,.8,wet))      # grosses Schnattern
fauch=lambda t,lv=-26,pan=0: V(393652,lv,t,.36,.84,pan,hp=700)
flatter=lambda t,lv=-28,pan=0,d=.9: V(146328,lv,t,.3,.3+d,pan)
wuff=lambda t,lv=-22,pan=0: V(317538,lv,t,2.76,2.98,pan)
wins=lambda t,lv=-24,pan=0,k=0: V(118967,lv,t,*((5.42,5.78),(6.78,7.14),(7.46,7.94))[k%3],pan,.1)
muenz=lambda t,lv=-22,pan=0,k=0: V(391951,lv,t,*((.22,.82),(1.48,2.18),(2.8,3.4),(3.98,4.32))[k%4],pan)
beutel=lambda t,lv=-20,pan=0: V(395824,lv,t,.32,1.1,pan)
schnipp=lambda t,lv=-22,pan=0,k=0: V(389269,lv,t,*((1.14,1.32),(2.24,2.4),(3.6,3.76),(6.3,6.5))[k%4],pan)
reiss=lambda t,lv=-17,pan=0: (V(10423,lv,t,.2,1.25,pan,fo=.1),V(10394,lv-5,t+.05,.2,1.1,pan))
keuch=lambda t,lv=-22,pan=0,k=0: V(188209,lv,t,*((.26,.52),(14.62,15.0),(18.1,18.7))[k%3],pan,.1)
schreck=lambda t,lv=-22: V(333397,lv,t,.12,1.5,0,.2,fo=.4)              # Publikum erschrickt
jubel=lambda t,lv=-22,d=2.6,pan=0: V(403057,lv,t,.26,.26+d,pan,.1,fo=.6)
klatsch=lambda t,lv=-26,d=3.: V(108511,lv,t,.7,.7+d,0,fi=.1,fo=.8)
donner=lambda t,lv=-17,d=6.: V(243757,lv,t,4.4,4.4+d,0,hp=28,fi=.01,fo=d*.45)
grollen=lambda t,lv=-24: V(240791,lv,t,.78,4.0,0,hp=28,fi=.02,fo=1.6)
knarr=lambda t,lv=-26,a=.2,b=2.2,pan=0,rate=1.: V(125956,lv,t,a,b,pan,.35,rate=rate,fi=.08,fo=.25)
bums=lambda t,lv=-17,pan=0: (play(t,thud(.4,58),lv),V(133851,lv-3,t,1.46,1.68,pan,.4))
schnarch=lambda t,lv=-30,pan=0,rate=1.: V(432996,lv,t,.4,1.8,pan,lp=2500,rate=rate,fi=.1,fo=.3)
seufz=lambda t,lv=-28,pan=0,rate=1.4: V(240139,lv,t,1.63,2.4,pan,rate=rate,fi=.03,fo=.14)
kratz=lambda t,lv=-26,d=.2,pan=0: play(t,scrib(d),lv,pan)
harfe=lambda t,ms,lv=-27,dt=.07: [play(t+i*dt,bell(m,1.8),lv,(-1)**i*.3,wet=.35) for i,m in enumerate(ms)]
FA,DMO=(65,69,72,77,81),(62,65,69,74,77)
# ================= Umgebung =================
import mixlib as ML; ML.AMB=4.
wind=lambda a,b,lv=-43,**k: bed(407010,a,b,lv,**{'fi':.6,'fo':.6,**k}); storm=lambda a,b,lv=-32,**k: bed(407013,a,b,lv,**{'fi':.4,'fo':.4,**k}); fire=lambda a,b,lv=-40,**k: bed(418274,a,b,lv,**{'hp':200,'fi':.3,'fo':.3,**k}); rain=lambda a,b,lv=-36,**k: bed(387225,a,b,lv,**{'fi':.3,'fo':.3,**k})
birds=lambda a,b,lv=-41,**k: bed(427085,a,b,lv,**{'hp':900,'off':.8,**k}); night=lambda a,b,lv=-45,**k: bed(407010,a,b,lv,**{'lp':700,**k}); grille=lambda a,b,lv=-44,**k: bed(429181,a,b,lv,**{'hp':1200,'fi':.4,'fo':.4,**k}); crowd=lambda a,b,lv=-39,**k: bed(421168,a,b,lv,**{'off':.1,'end':8.2,'fi':.3,'fo':.4,'lp':4200,**k}); brunnen=lambda a,b,lv=-46,**k: bed(276279,a,b,lv,**{'hp':500,'fi':.3,'fo':.3,**k}); fluss=lambda a,b,lv=-44,**k: bed(387955,a,b,lv,**{'off':.4,'end':28,'fi':.3,'fo':.3,**k}); gross=lambda a,b,lv=-34,**k: bed(394754,a,b,lv,**{'fi':.2,'fo':.3,**k})
exec(open(P+'mix_amb.py').read())
# ================= Schilder, Schriften, Sprechblasen: springen mit kleinem Ton auf =================
EB=json.load(open(P+'einblend.json')); HAND=set(); LEISE={}; exec(open(P+'mix_hand.py').read())
cnt={}; last=-9
for t,a,tx,sc,wo in EB:
    if sc in HAND or wo=='?' or (a=='txt' and not tx): continue
    if t-last<.05: continue
    last=t; k=cnt[sc]=cnt.get(sc,-1)+1; g=LEISE.get(sc,0)
    if a=='tag': pp(t+.02,[0,3,5,7,10][k%5],-26+g,(-.25,.25)[k%2])
    elif a=='txt': pp(t+.02,-5+3*(k%3),-24+g); play(t+.02,thud(.16,95),-27+g)
    elif a=='marmor': play(t+.03,thud(.22,64),-21+g); V(406274,-25+g,t+.03,0,.3,fo=.1)
    elif a=='gauge': pp(t+.02,-9,-25+g)
    elif a=='stamp': stamp(t+.06,-16+g)
    elif a=='cross': wrong(t+.05,-26+g)
    elif a=='tick': play(t+.02,ting(96,.4),-31+g)
    elif a in('bubble','talk','think','latein'): pp(t+.02,6 if a!='think' else -7,-27+g)
    elif a=='arrow': play(t,whoosh(.28),-30+g)
for n_ in ('a','b','c','d'): exec(open(P+f'mix_{n_}.py').read())
exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
