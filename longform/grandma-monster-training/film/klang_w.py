# Geraeusche nur fuer den Oma-Monster-Film (wird in mix.py nach SF und BD geladen)
LIED=[(76,2),(74,1),(71,2),(74,1),(69,2),(71,1),(67,3),(67,1),(69,1),(71,1),(74,2),(71,1),(69,3),(67,3)]      # das eine Lied, das sie kann (eigene Melodie; Achtel)
@_n
def blockfloete(noten,s8=.19,schief=1.,s=5):      # Kind auf der Blockfloete: fast richtig, mit Quietschern
    r=np.random.default_rng(s); o=[]
    for i,(m,d) in enumerate(noten):
        n=int(d*s8*SR); t=np.arange(n)/SR; c=r.uniform(-.38,.38)*schief; f=nt(m+c)*(1-.055*np.exp(-t/.030))*(1+.006*np.sin(2*np.pi*5.2*t)); q=schief>.3 and r.random()<.17
        if q: k=(t>d*s8*.35)&(t<d*s8*.35+.10); f=np.where(k,f*2.97,f)
        p=2*np.pi*np.cumsum(f)/SR; x=np.sin(p)+.22*np.sin(2*p)+.13*np.sin(3*p)+.05*np.sin(5*p); h=np.minimum(1,t/.022)*np.minimum(1,(t[-1]-t)/.028+.0)*(.86+.14*np.sin(np.pi*t/t[-1]))
        o.append((x+.20*filt(r.standard_normal(n),'band',[900,5200]))*h)
    return fade(np.concatenate(o),.01,.03)
@_n
def pfeiflied(noten,s8=.17):      # sie pfeift ihr Lied im Wald
    f=np.concatenate([np.full(int(d*s8*SR),nt(m+12)) for m,d in noten]); f=np.convolve(np.pad(f,600,'edge'),np.ones(1201)/1201,'valid')[:len(f)]; t=np.arange(len(f))/SR; h=np.concatenate([np.minimum(1,T(d*s8)/.02)*np.minimum(1,(d*s8-T(d*s8))/.05) for m,d in noten]); h=np.pad(h,(0,max(0,len(f)-len(h))))[:len(f)]
    return fade((swp(f*(1+.006*np.sin(2*np.pi*5.6*t)))+.05*swp(2*f)+.16*filt(noise(len(f)/SR+.01)[:len(f)],'band',[1300,4200]))*h,.01,.05)
@_n
def zupf(m,d=1.2,hell=.5):      # gezupfte Saite (Karplus-Strong)
    n=int(d*SR); L_=max(8,int(SR/nt(m))); b=rs.standard_normal(L_); b=np.convolve(np.r_[b,b],np.ones(3)/3,'valid')[:L_]; o=np.zeros(n); q=b.copy()
    for k in range(0,n,L_): z=min(L_,n-k); o[k:k+z]=q[:z]; q=.996*(hell*q+(1-hell)*np.roll(q,1))
    return fade(o,.001,.1)
@_n
def zip_(d=.55): t=T(d); u=t/d; f=60+90*u; return fade(filt(noise(d),'band',[1800,8800])*(np.abs(np.sin(np.pi*np.cumsum(f)/SR))**6)*(.6+.4*u),.004,.03)
@_n
def brumm_(d=8.): t=T(d); return fade((np.sin(2*np.pi*41*t)+.7*np.sin(2*np.pi*43.3*t+1)+.35*np.sin(2*np.pi*82.4*t))*(.75+.25*np.sin(2*np.pi*.33*t))+.9*filt(noise(d),'low',120),.4,.5)
@_n
def erbsen_(d,dicht=90.,s=3):      # trockene Erbsen auf Holz und Glas: viele kleine harte Klicks
    r=np.random.default_rng(s); o=np.zeros(int((d+.1)*SR)); K_=[]
    for f in (1500,1900,2350,2900,3600,1200): t=T(.03); K_.append((np.sin(2*np.pi*f*t)*np.exp(-t/.0035)+.6*filt(r.standard_normal(len(t)),'band',[1200,7000])*np.exp(-t/.0022)))
    for _ in range(int(d*dicht)): x=K_[r.integers(0,6)]*r.uniform(.15,1.)**1.6; k=int(r.random()*d*SR); o[k:k+len(x)]+=x[:len(o)-k]
    return fade(o,.04,.12)
@_n
def sirenenlied(d,base=69):      # die Sirene: ohne Worte, hoch und weich (eigene Melodie in a-Moll)
    N_=[(0,1.1),(3,.6),(2,.6),(7,1.5),(5,.7),(3,.7),(2,1.3),(-2,.8),(0,1.8)]; f=[]; g=base; q=0; i=0
    while q<d: m,l=N_[i%9]; b=base+m; u=np.clip(T(l)/.16,0,1); f.append(nt(g+(b-g)*(u*u*(3-2*u)))); g=b; q+=l; i+=1
    f=np.concatenate(f)[:int(d*SR)]; t=np.arange(len(f))/SR; f=f*(1+.013*np.sin(2*np.pi*5.3*t)*np.clip(t/.5,0,1)); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*p)/k**1.5 for k in range(1,9)); x=filt(x,'band',[450,1300],1)+.35*filt(x,'band',[2300,3300],1); return fade(x*(.82+.18*np.sin(2*np.pi*.8*t))+.04*filt(noise(len(f)/SR+.01)[:len(f)],'band',[1500,6000]),.35,.6)
@_n
def yoohoo(k=1.): x=[]; [x.append(nt(m)*np.ones(int(d*SR))) for m,d in ((76,.20),(72,.42))]; f=np.concatenate(x)*k; f=np.convolve(np.pad(f,900,'edge'),np.ones(1801)/1801,'valid')[:len(f)]; t=np.arange(len(f))/SR; p=2*np.pi*np.cumsum(f*(1+.018*np.sin(2*np.pi*5.8*t)))/SR; y=sum(np.sin(j*p)/j**1.25 for j in range(1,12)); return fade(filt(y,'band',[330*k,980*k],1)+.4*filt(y,'band',[2000,3200],1),.03,.14)
@_n
def steinwerden(d=1.5): t=T(d); u=t/d; return fade(filt(noise(d),'band',[70,900])*(np.abs(np.sin(2*np.pi*(7+10*u)*t))**3)*(.4+.6*u)+.8*swp(60+30*np.exp(-t/.2))*np.exp(-((u-.9)/.12)**2),.02,.12)
GAL=((.60,2.08),(2.24,3.02),(3.28,3.64),(4.12,4.92),(5.30,5.74))
def huf_(a,b,lv,**k):      # Galopp: echte Aufnahme, in Stuecken aneinander
    t_,i=a,0
    while t_<b-.15: q=GAL[i%3]; l=min(q[1]-q[0],b-t_); V(175356,lv-(i%2),t_,q[0],q[0]+l,(-.12,.12)[i%2],.12,hp=70,fi=.01,fo=.05,**k); t_+=l+.10; i+=1
def riech_(t,lv,n):      # er zieht die Luft durch die lange Nase
    a,b=((2.92,3.86),(5.34,6.28),(7.80,8.72))[n%3]; V(369590,lv,t,a,b,(-.1,.1)[n%2],.28,rate=.86,hp=140,fi=.04,fo=.2); V(412854,lv-5,t+.05,.60,1.02,0,.2,rate=.62,hp=150,fi=.03,fo=.15)
def erb_(a,b,v,dicht,lv): d=max(.4,b-a); play(a,erbsen_(d,dicht,int(a)%97),lv+v,-.1,.06); play(a,erbsen_(d,dicht*.7,int(a)%89+7),lv-3+v,.25,.06)
def tast_(lv,t,i): V(387927,lv,t,(.52,.95,1.2,.7)[i%4],(.92,1.18,1.58,1.0)[i%4],.1,.05,fo=.05)
SF.update(
 ding=lambda t,v,n: (tt(t,86,-26+v,1.1,0,.2),tt(t+.09,91,-27+v,1.4,0,.2)), kleb=lambda t,v,n: (play(t,tick(1700),-24+v),play(t+.02,klonk(300),-28+v),play(t+.075,page(.09),-28+v)),
 pfeifen=lambda t,v,n: play(t,pfeiflied(LIED[:7] if n else LIED[:5],(.15,.17)[n%2]),-29+v,.2,.45,2.), reissv=lambda t,v,n: play(t,zip_(.5),-25+v,.1,.05), zaehl=lambda t,v,n: [play(t+.9*(i/26)**.8,tick(1500+45*i),-29+v,(-1)**i*.2) for i in range(26)],
 seil=lambda t,v,n: (V(330247,-25+v,t,.42,1.38,(-.1,.1)[n%2],.10,rate=(.72,.9,.8)[n%3],hp=110,fi=.03,fo=.15),play(t+.04,rustle(.5,.55),-28+v)), schnarch_kind=lambda t,v,n: V(432996,-34+v,t,.2,1.9,-.2,.12,rate=1.55,fi=.2,fo=.4),
 huepf=lambda t,v,n: (play(t,thud(.24,88),-17+v,(-.15,.15)[n%2],.12),play(t,holzklopf(210),-25+v,0,.2),play(t+.02,rustle(.3,.9),-28+v)), gong_klein=lambda t,v,n: V(411370,(-26,-27,-25)[n%3]+v,t,0.,3.2,.1,.35,rate=(1.12,1.26,1.12)[n%3],fo=1.2), gong_gross=lambda t,v,n: (V(421829,-20+v,t,0.,5.5,0,.4,rate=.92,fo=2.2),play(t,impact(2.2,40,.04),-22+v)),
 wieher=lambda t,v,n: V(347036,(-19,-23,-18)[n%3]+v,t,1.26,(3.18,2.4,3.18)[n%3],(.1,0,-.35)[n%3],.35,hp=180,fi=.02,fo=.2), bremse_huf=lambda t,v,n: (huf_(t-.35,t+.02,-20+v),play(t,filt(noise(.7),'band',[300,3800])*np.exp(-T(.7)/.18),-24+v,0,.15),V(397236,-28+v,t+.55,.40,.90,.1,.2,fo=.1)), schrei_mann=lambda t,v,n: V(391362,-20+v,t,2.66,3.7,-.3,.45,rate=1.12,hp=200,fo=.3), ruf_kind=lambda t,v,n: pp(t,9,-28+v),
 harfe=lambda t,v,n: [play(t+i*(.11,.085)[n%2],zupf(m,1.8,.5),-24+v-i*.6,-.3+i*.09,.25) for i,m in enumerate(((57,64,69,71,72,76,81),(81,76,72,71,69,64,57,69))[n%2])], hahn=lambda t,v,n: V((391313,233160)[n%2],-27+v,t,(.02,.30)[n%2],(1.94,1.9)[n%2],(.4,-.4)[n%2],.45,hp=250,lp=5200,fo=.2), huhn=lambda t,v,n: V(155145,(-24,-20)[n%2]+v,t,(8.14,2.12)[n%2],(8.66,2.78)[n%2],.1,.2,rate=(.62,.58)[n%2],hp=110,fo=.08),
 metall=lambda t,v,n: (play(t,stahl(1.4),-27+v,.1,.3,2.),play(t,klonk(1240),-27+v,.1,.2)) if n%3==0 else [(play(t+q,klonk(f),-20+v-i*2-(6 if n%3==2 else 0),(-1)**i*.25,.2),play(t+q,stahl(.5),-31+v-i,(-1)**i*.25,.2)) for i,(q,f) in enumerate(((0,430),(.13,640),(.22,520),(.36,820),(.52,700),(.74,960)))],
 troll_brumm=lambda t,v,n: (V(410343,-25+v,t-.05,(1.46,2.,1.7)[n%3],(3.2,3.6,3.6)[n%3],0,.35,rate=.52,lp=700,hp=35,fi=.15,fo=.6),play(t,erde_(1.6),-29+v)), diele_tief=lambda t,v,n: (V(125956,-20+v,t,.2,1.7,0,.4,rate=.62,hp=45,fi=.05,fo=.4),play(t+.05,thud(.4,52),-22+v,0,.3)) if n else (play(t,erde_(2.2),-19+v),V(125956,-23+v,t+.1,.2,1.7,0,.4,rate=.5,hp=40,fi=.1,fo=.4)),
 hm_tief=lambda t,v,n: V(275808,-24+v,t,.04,.98,0,.3,rate=(.52,.68)[n%2],hp=50,fi=.03,fo=.15), bruell=lambda t,v,n: (V(427871,-15+v,t,4.02,5.46,-.1,.3,rate=.72,hp=60,fo=.3),V(410343,-16+v,t+.05,1.46,3.8,.15,.3,rate=.95,hp=50,fo=.6),play(t,impact(1.6,46,.08),-19+v)), winsel=lambda t,v,n: V(118969,-27+v,t,.24,2.3,.15,.15,rate=.82,hp=200,fo=.2),
 riechen=lambda t,v,n: riech_(t,-20+v,n), ukulele=lambda t,v,n: [[play(t+j*.42+i*.028,zupf(m,1.1,.5),-25+v-j,-.1+i*.07,.1) for i,m in enumerate(c_)] for j,c_ in enumerate(((67,60,64,72),(69,62,65,69)[::-1],(67,60,64,72)))], regen_klein=lambda t,v,n: (bed(387225,t-.2,t+3.4,-37+v,hp=110,lp=2400,fi=.5,fo=1.2),V(240791,-25+v,t+.25,.78,3.4,0,hp=28,lp=600,fi=.05,fo=1.4)),
 platsch=lambda t,v,n: (V((212143,361030,360942,361030,212143)[n%5],(-18,-22,-23,-22,-20)[n%5]+v,t,0.,(1.36,.6,.6,.6,1.36)[n%5],(-.1,.1,.2,-.2,0)[n%5],.2,rate=(1.,.9,.8,.95,1.1)[n%5],fo=.2),play(t+.12,blasen(),-31+v,.1,.1)), stein=lambda t,v,n: (play(t-.1,steinwerden(1.5),-20+v,0,.25),[play(t+.1+i*.13,knirsch(360+60*(i%3)),-26+v,(-1)**i*.25,.2) for i in range(8)],play(t+1.25,thud(.6,48),-16+v,0,.3)),
 kicher_kind=lambda t,v,n: (V((343991,351170)[n%2],-23+v,t,(.18,.08)[n%2],(.8,.54)[n%2],(-.1,.25)[n%2],.15,hp=200,fo=.05),V((351170,343991)[n%2],-26+v,t+.62,(.08,.18)[n%2],(.54,.8)[n%2],(.2,-.2)[n%2],.15,hp=200,fo=.05)), omas_ruf=lambda t,v,n: [play(t+q,yoohoo(k),-25+v-i*1.3,p,.35,1.8) for i,(q,k,p) in enumerate(((0,1.,0),(.34,.89,-.5),(.52,1.12,.5),(.80,.94,.2),(1.0,1.06,-.3)))],
 spieluhr_kurz=lambda t,v,n: [pp(t+i*.16,(4,7,9)[i],-32+v) for i in range(3)])
def atem_(a,b,lv,r=1.,p=0,s=0):      # ruhiges Atmen
    t_=a+.1+s
    while t_<b-.3: play(t_,hah(.62/r,1),lv,p,.12); play(t_+.95/r,hah(.8/r),lv-2,p,.12); t_+=2.3/r
def stapf_(a,b,dt,lv,pan=0.,rate=.78):      # sehr schwere, langsame Schritte auf Holz
    for i,t_ in enumerate(np.arange(a+.1,b-.15,dt)): V(405112,lv,t_,*HOLZ[i%7],pan,.25,rate=rate,hp=45,fo=.1); play(t_,thud(.42,54),lv-3,pan,.2); (i%2) and V(125956,lv-6,t_+.10,(.2,.9)[i%4//2],(.95,1.6)[i%4//2],pan,.3,rate=.8,fi=.05,fo=.25)
def schrei_kinder(a,b,v): d=b-a; V(361400,-24+v,a,.05,.05+min(d+.6,4.0),-.1,.2,hp=250,fi=.03,fo=.5); V(315828,-25+v,a+.10,.04,1.4,.35,.25,hp=350,fo=.2); V(421832,-26+v,a+.35,3.88,4.3,-.4,.25,hp=350,fo=.1)
def busse_(a,b,v): [V(138247,-23+v-i*2,a+i*1.1,1.2,1.2+min(b-a-i*1.1,5.),(-.4,.3,0)[i],.1,rate=(1.,.9,1.12)[i],fi=.25,fo=1.) for i in range(3) if b-a-i*1.1>1.]; V(410131,-29+v,a+.4,2.05,2.72,.2,.1)
def omas_(a,b,v):      # neun Busse voller Omas: Pantoffeln, Handtaschen, alle reden
    bed(421168,a,b,-35+v,off=.1,end=8.2,lp=4600,hp=250,fi=.15,fo=.4); takt(a,b,.105,lambda t,i: V(388518,-29+v-(i%3),t+rs.random()*.05,*SLIP[i%5],((i*3)%7-3)*.2,.08,hp=110)); takt(a+.3,b-.2,.83,lambda t,i: play(t,rustle(.35,(.9,1.3)[i%2]),-31+v,(-.5,.5)[i%2]))
def viele_(a,b,v):      # Kinder purzeln aus dem Sack
    r=np.random.default_rng(9)
    for i,t_ in enumerate(np.arange(a,b-.1,.12)): play(t_+r.random()*.06,thud(.16,(105,130,160,120)[i%4]),-24+v-r.random()*5,r.uniform(-.6,.6),.08); (i%4==1) and play(t_,rustle(.3,1.),-30+v,r.uniform(-.5,.5)); (i%7==3) and V((343991,351170)[i%2],-31+v,t_,(.18,.08)[i%2],(.8,.54)[i%2],r.uniform(-.6,.6),.15,hp=250,rate=r.uniform(.95,1.15),fo=.05)
BD.update(
 dunkelbrumm=lambda a,b,v: (lambda x,n: A.b.__setitem__(slice(int(a*SR),int(a*SR)+n),A.b[int(a*SR):int(a*SR)+n]+(fade(np.tile(x,int(np.ceil(n/len(x))))[:n],min(1.2,(b-a)/3),min(.8,(b-a)/3))*db(-31+v)).astype(F)[:,None]))(brumm_(8.),int((b-a)*SR)),
 floete_schief=lambda a,b,v: play(a+.05,blockfloete((LIED*4)[:max(4,next((k for k in range(1,56) if sum(d for _,d in (LIED*4)[:k])*.19>b-a-.1),14)-1)],.19,1.,int(a)%50),-27+v,.05,.14), erbsen=lambda a,b,v: (erb_(a,b,v,26 if at('b8')-.5<a<at('b8:13') else 60,-27) if a<at('b8:16') else erb_(a,b,v,190 if not a>at('h3:12') else 120,-25)),
 heli=lambda a,b,v: V(187681,-24+v,a,.1,.1+min(b-a+.2,6.),.1,.12,hp=45,fi=.25,fo=.35), kinder_schrei=schrei_kinder, tuten=lambda a,b,v: takt(a,b,.62,lambda t,i: play(t,fade(np.sin(2*np.pi*425*T(.34)),.006,.02),-34+v,.1)), giessen=lambda a,b,v: (V(411761,-25+v,a,2.26,min(3.7,2.26+b-a),0,.1,fi=.05,fo=.2),V(190914,-27+v,a+.1,1.14,1.14+min(1.6,b-a),0,.1,hp=180,fi=.05,fo=.3)),
 schritte_holz=lambda a,b,v: holz(a,b,.40,-25+v), zittern=lambda a,b,v: (play(a,chatter(max(.4,b-a)),-32+v,-.3,.12),play(a+.03,chatter(max(.4,b-a-.05)),-33+v,.35,.12)), atem_leise=lambda a,b,v: atem_(a,b,-33+v,1.15), atem_viele=lambda a,b,v: [atem_(a,b,-34+v-i,(1.,1.2,.9,1.1)[i],(-.6,.5,-.2,.3)[i],i*.43) for i in range(4)],
 fliegen=lambda a,b,v: (V(395593,-32+v,a,20.,20.+min(b-a,2.5),.3,.05,hp=160,fi=.1,fo=.2),play(a,filt(fly(b-a),'high',200),-35+v,-.4,.05)), huf=lambda a,b,v: huf_(a,b,-19+v), huf_fern=lambda a,b,v: huf_(a,b,-27+v,lp=900), schritte_wasser=lambda a,b,v: takt(a+.05,b,.46,lambda t,i: V((361030,360942)[i%2],-26+v,t,0.,.5,(-.15,.15)[i%2],.1,rate=(.72,.85,.78)[i%3],lp=3200,fo=.12)),
 sirene=lambda a,b,v: play(a,sirenenlied(b-a+.4),-26+v,.1,.75,2.6), see_ufer=lambda a,b,v: (bed(276279,a,b,-44+v,hp=120,lp=1800,fi=.6,fo=.8),bed(425074,a,b,-50+v,off=.2,end=12.3,hp=90,lp=2200,fi=.6,fo=.8)), see_boot=lambda a,b,v: (bed(276279,a,b,-42+v,hp=120,lp=2400,fi=.4,fo=.6),takt(a+.2,b-.4,1.15,lambda t,i: (V(316579,-26+v,t,0.,1.48,(-.25,.25)[i%2],.08,rate=(.95,1.05)[i%2],fo=.2),V(125956,-32+v,t+.35,.2,.6,0,.1,rate=1.3,fi=.05,fo=.1)))),
 huehnerlauf=lambda a,b,v: (takt(a+.05,b,.21,lambda t,i: (play(t,tramp(.7),-18+v-i*.5,-.1+.1*i,.12),V(405112,-26+v-i*.5,t,*HOLZ[i%7],0,.15,rate=.7,fo=.08))),V(155145,-26+v,a+.7,8.14,8.66,.3,.3,rate=.66,hp=110,fo=.08)), knurr_bett=lambda a,b,v: (V(427871,-24+v,a,13.0,13.+min(1.9,b-a),.1,.2,rate=.66,hp=50,fi=.15,fo=.3),b-a>3 and V(410343,-26+v,a+2.4,1.5,1.5+min(2.,b-a-2.4),-.1,.25,rate=.8,fi=.2,fo=.4)),
 fledermaus=lambda a,b,v: (takt(a+.1,b,.085,lambda t,i: play(t,flap(.10),-29+v-i*.25,.1+.02*i,.1)),takt(a+.3,b,.31,lambda t,i: play(t,slide(5200,6800,.05),-37+v,.3,.2))), magnete=lambda a,b,v: takt(a,b,.034,lambda t,i: (play(t,tick(1500+(i*37)%900),-30+v,((i*7)%11-5)*.1),(i%3==0) and play(t+.01,klonk(420+(i*53)%260),-33+v,((i*5)%9-4)*.1))), magnete_zittern=lambda a,b,v: takt(a,b,.052,lambda t,i: play(t+rs.random()*.02,tick(1900+(i*91)%800),-32+v-(i%4),((i*3)%5-2)*.12)),
 schritte_schwer=lambda a,b,v: stapf_(a,b,.64,-19+v), tassen=lambda a,b,v: takt(a,b,.068,lambda t,i: V((60470,389432,60470)[i%3],-27+v-(i*5%4)*1.5,t+rs.random()*.015,(0.,.28,0.)[i%3],(.14,.42,.14)[i%3],(-.2,.2)[i%2],.08,rate=(1.,1.12,1.18,.94)[i%4],hp=500,fo=.04)), sack_wind=lambda a,b,v: (bed(400992,a,b,-40+v,lp=1000,hp=70,fi=.8,fo=1.),bed(407010,a,b,-44+v,lp=420,fi=.8,fo=1.)),
 schritte_dumpf=lambda a,b,v: takt(a+.1,b,.52,lambda t,i: (play(t,thud(.2,74),-23+v,(-.1,.1)[i%2],.2),play(t+.02,rustle(.25,.5),-31+v))), kinder_schritte=lambda a,b,v: takt(a,b,.115,lambda t,i: play(t+rs.random()*.05,thud(.12,(110,135,95,125)[i%4]),-29+v-(i%3)*1.5,((i*5)%9-4)*.15,.15)), kinder_jubel=lambda a,b,v: (V(190894,-26+v,a,9.86,min(16.,9.86+b-a),0,.15,fi=.1,fo=.8,hp=250),bed(340962,a,b,-40+v,hp=250,lp=5200,fi=.3,fo=.8)),
 herz=lambda a,b,v: takt(a+.05,b-.2,(.92 if b-a>3 else .74),lambda t,i: play(t,heart(),-20+v+min(4,i*.7))),
 kinder_leise=lambda a,b,v: bed(341509,a,b,-46+v,hp=250,lp=2600,fi=.4,fo=.8), poltern_viele=viele_, trommel=lambda a,b,v: V(424927,-25+v,a,.06,.06+min(b-a,5.4),0,.12,fi=min(.8,(b-a)/2),fo=.015), busse=busse_, omas_marsch=omas_, zaehlen=lambda a,b,v: takt(a,b,.045,lambda t,i: play(t,tick(1300+min(26,i)*50),-31+v,(-1)**i*.2)), flugzeug=lambda a,b,v: V(403316,-27+v,a,2.2,2.2+min(b-a,8.),.1,.08,hp=70,fi=.4,fo=.5),
 stift_lauf=lambda a,b,v: takt(a,b,.40,lambda t,i: tast_(-28+v,t,i)), keller=lambda a,b,v: takt(a+.8,b,2.7,lambda t,i: V(418009,-28+v,t+rs.random()*.6,.27,.45,(-.4,.3)[i%2],.7,hp=200)))

SF['fuss_tapp']=lambda t,v,n: SF['huepf'](t,v-7,n)
