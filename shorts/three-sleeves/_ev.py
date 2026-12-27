wd=lambda i,k: L[i]['words'][k][1]; te=lambda i: L[i]['t1']; ts=lambda i: L[i]['t0']
# ---------- Echte Aufnahmen (CC0) ----------
import glob
def rec(n,a,b,k=1.,lo=None,hi=None,pk=.5,r=.04):
    sr,x=wf.read(glob.glob(f'../snd/raw/{n}.wav')[0]); x=x.astype(np.float64)/(32768 if x.dtype==np.int16 else 2147483648 if x.dtype==np.int32 else 1); x=x.mean(1) if x.ndim>1 else x
    x=x[int(a*sr):int(b*sr)]; m=int(len(x)/sr/k*SR); x=np.interp(np.linspace(0,len(x)-1,m),np.arange(len(x)),x)
    if lo: x=filt(x,'high',lo)
    if hi: x=filt(x,'low',hi)
    return fade(x/(abs(x).max()+1e-9)*pk,.004,r)
def loop(n,d,a=0.,b=None,k=1.,lo=None,hi=None,pk=.5,x_=.35):          # Aufnahme beliebig lang, weich aneinandergehaengt
    sr,x=wf.read(glob.glob(f'../snd/raw/{n}.wav')[0]); b=b or len(x)/sr; y=rec(n,a,b,k,lo,hi,pk,.02); o=np.zeros(int((d+1)*SR)); i=0; xf=int(x_*SR); y[:xf]*=np.linspace(0,1,xf)**.5; y[-xf:]*=np.linspace(1,0,xf)**.5
    while i<len(o): m=min(len(y),len(o)-i); o[i:i+m]+=y[:m]; i+=len(y)-xf
    return fade(o[:int(d*SR)],.08,.18)
# ---------- Klaenge fuer diesen Short ----------
def nadel(a,b,rate,g,pan=0.):                                                    # Stricknadeln klicken
    q=a; i=0
    while q<b: X.add(q,tick((2700,3300,2900,3600)[i%4]*(.97+.06*rs.random()))+0,g*(1.,.7,.85,.6)[i%4],pan+.12*(-1)**i); q+=1/rate*(.94+.12*rs.random()); i+=1
def stapf(a,b,rate,g,pan=(0,0)):                                                 # Schritte im Schnee
    q=a
    while q<b: u=(q-a)/max(.01,b-a); X.add(q,schnee(.15),g*(.85+.3*rs.random()),pan[0]+(pan[1]-pan[0])*u); X.add(q+.01,thud(.12,92),g*.45,pan[0]+(pan[1]-pan[0])*u); q+=1/rate
def quack(q,g=.4,pan=0,k=1.): X.add(q,rec('ente_240015',0.,.62,k,lo=180,pk=.6,r=.08),g,pan)
def walruf(d=1.3,f=150): t=T(d); u=t/d; g=f*(1+.75*np.sin(np.pi*u**1.4)-.30*u)*(1+.012*np.sin(2*np.pi*5.2*t)); y=swp(g)+.45*swp(g*2.01)+.22*swp(g*3.02)*np.sin(np.pi*u); return fade(np.tanh(1.3*y)*np.sin(np.pi*u)**.55*.5,.08,.25)
def handsch(q,g=.4,pan=0): X.add(q,klatsch(),g,pan); X.add(q,thud(.2,96),g*.9,pan)
def bums(q,g=.6,pan=0): X.add(q,metall(480,.55),g*.55,pan); X.add(q,thud(.3,84),g,pan); D.add(q,metall(480,.8),g*.25,pan)
def sm_(x): return x*x*(3-2*x)
def auf(i):                                                                      # wann der i-te Aermel herausspringt
    lo,hi=0.,1.
    for _ in range(40): m=(lo+hi)/2; lo,hi=(m,hi) if 9*sm_(m)<1.02+i*.74 else (lo,m)
    return wd('31',2)-.10+1.52*hi
# --- Umgebung: Sturm (echter Wind), Kamin, Wintertag ---
sk=[(S('13')+.25,S('13.4'),.55),(S('13.4'),S('14.5'),1.),(S('15'),S('16'),.85),(S('16'),S('18'),1.),(S('18'),S('19'),.95),(S('19'),S('20'),.72),(S('20'),S('22'),.60),(S('22'),S('23'),.48),(S('23'),S('23b'),.20),(S('23b'),S('24'),.26),(S('24'),S('24b'),.26),(S('24b'),S('27.5'),.15),(S('27b'),S('28'),.13)]
W1=np.zeros(N); a_=S('13'); d_=S('28')-a_+.2; w1=loop('wind_400992',d_,.6,10.0,1.,lo=90,pk=.5,x_=1.2); w2=loop('wind_407010',d_,1.,13.5,1.07,lo=140,pk=.5,x_=1.2)
for y_,p_ in ((w1,-.45),(w2,.45)): z=np.zeros(len(t)); i_=int(a_*SR); m_=min(len(y_),len(t)-i_); z[i_:i_+m_]=y_[:m_]; z*=an(*sk)*(.80+.20*np.sin(2*np.pi*.37*t+p_*3)); A.b[:,0]+=z*(.62 if p_<0 else .30); A.b[:,1]+=z*(.62 if p_>0 else .30)
A.b+=st(420,1600)*(an(*sk)*(.45+.55*np.sin(2*np.pi*.43*t)*np.sin(2*np.pi*.29*t+1))*.050)[:,None]
A.b+=st(160,800)*(an((S('2'),S('4b'),.5),(S('4c'),S('5.4'),.45),(S('10'),S('11'),.45),(S('28'),S('29c'),.5),(S('32'),END,.5))*.014)[:,None]
for i_,g_ in (('1',.30),('7',.26),('9',.34),('9b',.34),('11',.24),('11.6',.24),('12',.26),('14.5',.42),('27.5',.32),('30',.30),('31c',.24)):
    e_=[v for v in SH.values() if v>S(i_)+.01]; d=(min(e_) if e_ else END)-S(i_); A.add(S(i_),feuer(max(.4,d)),g_,-.1)
for a,b,g in ((3.2,4.3,.018),(8.9,11.4,.022),(31.5,35.2,.024),(84.6,86.0,.026),(97.8,END-.5,.024)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.9+1.4*rs.random()
# --- Uebergaenge ---
no=('1','1.8','2.5','3.4','4b','5.4','8b','9b','10.9','11.6','12','13','13.4','14','14.5','16','17','18','18.1','19','20','21.4','22','23','23b','23b.2','23b.4','24','24b','25','25.5','26','27','27.5','27b','28.4','29a','29b','29c','31','31b','31c','32')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: drei Aermel
X.add(.0,tuch(.34),.40); X.add(.02,flapp(.16),.34); D.add(.0,ting(91,1.0),.16); [(pp(wd('1',7)-d,m,.36,p),X.add(wd('1',7)-d,tuch(.12),.22,p)) for d,m,p in ((.58,0,-.35),(.30,4,.1),(0.,7,.35))]; X.add(wd('1',7)+.01,boing(),.42,.2)
q=S('1.8'); X.add(q+.02,flapp(.14),.40,.3); X.add(q+.06,tuch(.3),.30,.3); X.add(q+.56,whoosh(.18,True,400,3000),.16); X.add(q+.78,tick(1500),.20); X.add(q+.98,gulp(),.24,.2)
# 2: Omas stricken; Banane
q=S('2'); nadel(q+.02,S('2.5')-.05,26,.17,-.35); nadel(q+.05,S('2.5')-.05,23,.17,.35); X.add(q,loop('naehm_72674',S('2.5')-q,2.,8.,1.35,lo=300,hi=6000,pk=.4),.16); X.add(q+.1,shimmer(1.2,86),.07,.5)
q=S('2.5'); stapf(q+.02,q+.36,8,.26,(-.5,-.1)); X.add(q+.41,quietsch(.12,900),.34); X.add(q+.42,hoch(.34,380,1700),.30); X.add(q+.46,aaah(.34,560),.20); plumps(q+.98,.62); X.add(q+.99,schnee(.25),.30); [X.add(q+1.10+.09*k,ting(96+(k%3)*2,.3),.07,(-.3,.3)[k%2]) for k in range(4)]
# 3: der Brieftraeger
q=S('3'); X.add(q+.02,ting(88,.6),.12); X.add(q+.43,whoosh(.16,True,300,2400),.12); X.add(q+.60,zettel_(.3),.10,.3)
q=S('3.4'); e_=S('4'); stapf(q,e_-.05,8.4,.30); [X.add(q+.08+.21*k,bell_(400+40*(k%3),1+(k%2),.13,.13),.26,(-.5,.45,-.1,.5)[k%4]) for k in range(7)]; pfoten(q,e_-.05,19,.15,(-.4,.4)); X.add(q+.04,aaah(1.1,600),.26); [X.add(q+.15+.33*k,zettel_(.3,15),.13,(-.5,.5)[k%2]) for k in range(4)]; X.add(q+.5,hechel(.9,6.),.10,.3)
# 4: Krone, Koenigin?, Zahnarzt
q=S('4'); [X.add(q+.02+.42*k,whoosh(.36,k%2==0,500,5200),.17,(-.4,.4)[k%2]) for k in range(2)]; X.add(q+.1,shimmer(.9,88),.10); [pp(q+.2+.2*k,k*3,.14,(-.3,.3)[k%2]) for k in range(3)]
q=S('4.5'); X.add(q,shimmer(1.5,84),.16); D.add(q+.05,loop('jubel_397434',1.6,3.,9.,1.,lo=300,hi=5200,pk=.5),.10); [X.add(q+.3+.17*k,ting((91,95,98,103)[k%4],.5),.07,(-.6,.6)[k%2]) for k in range(6)]; X.add(q+.35,tuch(.4),.12)
q=S('4b'); X.add(q-.02,impact(.7,46,.6),.40); X.add(q+.03,bohrer_(.52),.34,.4); X.add(q+.55,bohrer_aus(.5),.20,.4); z=wd('4b',3)+.10; X.add(z,ting(103,1.0),.42); X.add(z,ting(96,1.2),.26); D.add(z+.02,ting(103,1.0),.30)
q=S('4c'); X.add(q+.25,ting(103,.6),.12,-.3); X.add(q+.77,ting(103,.6),.10,-.3); q=S('4c.3'); z=wd('4c',7)+.10; X.add(z-.62,runter(.60,2100,520),.26); bums(z,.62); X.add(z+.01,ting(98,1.0),.24); [X.add(z+.25+.21*k,bird(),.13,(-.4,.4)[k%2]) for k in range(5)]; X.add(z+.44,schnee(.2),.30,.4); X.add(z+.44,thud(.2,90),.3,.4)
# 5: Tommy
q=S('5'); X.add(q+.60,rec('gasp_414213',0.,.9,1.25,lo=250,pk=.5),.26); [X.add(q+.70+.23*k,thud(.16,62),.34) for k in range(3)]
q=S('5.4'); X.add(q-.02,tueren()[:int(.5*SR)] if 0 else thud(.3,70),.36); X.add(q+.10,klapper(1.9,12,16),.22,-.05); X.add(q+.35,creak(.4),.08,.4); X.add(q+1.35,creak(.4),.08,.4); [X.add(q+.55+.60*k,whoosh(.14,True,300,2200),.10,(-.3,.3)[k%2]) for k in range(3)]; X.add(q+1.62,gulp(),.24)
# 6/7: nachzaehlen
q=S('6'); [X.add(q+.12+.5*k,clock(),.11,.5) for k in range(4)]; z=wd('6',2)-.05; pp(z+.16,0,.30,-.3); pp(z+.58,4,.30,.3); X.add(z+1.18,tuch(.2),.16,.2); X.add(z+1.26,flapp(.12),.20,.2)
pp(wd('7',0),0,.36,-.3); pp(wd('7',1),4,.36,.3); X.add(te('7')+.12,rec('seufz_344407',0.,.65,1.1,lo=200,pk=.5),.22); X.add(te('7')+.30,flapp(.12),.18,.2)
# 8: Boxring
q=S('8'); D.add(q,rec('glocke_55044',0.,1.2,2.2,lo=500,pk=.5),.10); [ (X.add(q+.08+.21*k,whoosh(.13,True,500,4200),.18,(-.3,.1)[k%2]),handsch(q+.14+.21*k,.18,(-.3,.1)[k%2])) for k in range(5)]; D.add(q,loop('jubel_397434',S('8.6')-q+.1,3.,9.,1.,lo=300,hi=4200,pk=.5),.08)
q=S('8.6'); X.add(q-.02,whoosh(.30,True),.16); X.add(q+.02,shimmer(1.2,86),.20); D.add(q+.02,glow(1.05,74),.20); X.add(q+.12,ting(98,.9),.12)
q=te('8b')-.05; [X.add(S('8b')+.05+.34*k,sniff(.18),.16,.35) for k in range(3)]; X.add(q,quietsch(.10,700),.20,.1); X.add(q+.05,runter(.44,900,300),.22,.1); plumps(q+.53,.44,.1); X.add(q+.74,thud(.12,120),.16,.15)
# 9: Oma strickt
q=S('9'); nadel(q+.05,S('9b')-.05,10,.17,-.4); X.add(q+.10,flapp(.12),.26,.2); X.add(q+.72,creak(.3),.05,-.5)
q=S('9b'); nadel(q+.05,te('9b')-.06,7,.19,-.05); X.add(te('9b')+.02,ting(100,.9),.26); X.add(te('9b')+.02,pop(700,1500,.05),.16)
# 10: Abo
q=S('10'); X.add(q+.02,thud(.18,110),.30,-.3); X.add(q+.03,ting(86,.6),.14,-.3); pp(wd('10',4)+.05,0,.36,-.1); pp(wd('10',4)+.23,4,.36,.3); X.add(wd('10',7),pop(300,520,.08),.18)
q=S('10.9'); X.add(q+.02,slide(300,900,.24),.20,.1); X.add(q+.06,tuch(.24),.30,.1); z=wd('10',11)-.02; X.add(z,handsch(z,.0) or whoosh(.16,True),.22); X.add(z,pop(300,900,.09),.40); X.add(z,thud(.2,86),.34); X.add(q+1.08,runter(.30,700,260),.22,.1); X.add(q+1.36,flapp(.12),.22,.1)
# 11: Handschuh, Kekse
q=S('11'); [X.add(q+.36+.13*k,quietsch(.10,620+120*k),.18,.1) for k in range(4)]; X.add(q+.40,tuch(.42),.32,.1); X.add(q+.90,pop(260,420,.07),.22,.1)
q=S('11.6'); z=q+wd('11',10)-wd('11',6)-.12; X.add(q+.10,karton(.3),.14,.3); [(X.add(z+.15*k,whoosh(.12,True,900,5200),.08,.2),X.add(z+.15*k+.29,karton(.07),.34,.1),X.add(z+.15*k+.29,tick(1300+90*k),.18,.1)) for k in range(6)]
# 12: Ente
q=S('12'); z=wd('12',2)-.02; [X.add(q+.02+.10*k,tuch(.12),.30,(-.1,.2)[k%2]) for k in range(max(1,int((z-q)/.10)))]; X.add(z,rec('kork_'+[f for f in glob.glob('../snd/raw/kork_*.wav')][0].split('kork_')[1][:-4],0.,.30,1.,lo=150,pk=.6),.44); X.add(z,pop(380,1100,.09),.40); X.add(z+.02,boing(),.20); quack(te('12')+.27,.50,.05)
# 13: Sturm kommt
q=S('13'); X.add(q-.05,riser_(1.0,90,420),.30); X.add(q,grollen(1.6),.36); X.add(q+.62,rec('gasp_397317',.2,1.2,1.1,lo=250,pk=.5),.14); X.add(wd('13',3),impact(1.4,38,.7),.36); X.add(q+.70,tief(190,.2),.14,.2)
q=S('13.4'); X.add(q,aaah(1.9,470),.18,.1); [X.add(q+.1+.42*k,creak(.36),.10,-.3) for k in range(5)]; [(X.add(q+a,whoosh(.55,True,260,3000),g,0),) for a,g in ((.05,.34),(.35,.16),(.62,.36),(.86,.22))]; X.add(q+.92,karton(.2),.18,.4); X.add(q+.95,wuff(520,.13),.30,-.2); X.add(q+1.22,wuff(540,.13),.30,.2); X.add(q+1.30,metall(520,.4),.14,.6); X.add(q+2.0,creak(.4),.12,-.3)
# 14: Oma im Sturm; der leere Haken
q=S('14'); stapf(q+.1,S('14.5')-.05,2.2,.22); X.add(q+.4,whoosh(.9,True,220,2400),.22,-.2); q=S('14.5'); X.add(q,thud(.3,60),.44); D.add(q,impact(1.6,40,.05),.30); X.add(q+.76,rec('gasp_414213',0.,.8,1.35,lo=300,pk=.5),.16); X.add(q+.02,tick(1500),.24)
# 15: Buergermeister
q=S('15'); X.add(q-.02,piep(),.16); X.add(q+.02,zisch(.16),.12); D.add(q+.05,whoosh(.8,True,240,2600),.20,.3); z=wd('15',4)+.05; X.add(z-.02,pop(300,900,.08),.36); X.add(z,whoosh(.6,True,320,5200),.36,.3); X.add(z+.04,hoch(.5,500,1900),.20,.4); [X.add(z+.1+.09*k,flapp(.08),.16*(1-.1*k),.3+.08*k) for k in range(6)]
# 16: raus
q=S('16'); X.add(q-.03,rec('tuer_'+sorted(glob.glob('../snd/raw/tuer_*.wav'))[0].split('tuer_')[1][:-4],0.,.5,1.,pk=.6),.0); X.add(q-.02,impact(.9,42,.5),.30); stapf(q+.05,S('17')-.05,3.1,.36); X.add(q+.2,whoosh(1.0,True,240,3000),.26,.2); [X.add(q+.1+.11*k,flapp(.09),.16,.35) for k in range(11)]; quack(q+.98,.18,.4,1.12)
# 17: Tommy fliegt
q=S('17'); X.add(q-.05,vorbei(1.7,.5,240),.34); [X.add(q+.05+.10*k,flapp(.10),.26*np.sin(np.pi*min(1,(k+1)/16)),-.6+.08*k) for k in range(15)]; X.add(q+.10,slide(420,1200,.5),.10,-.3); X.add(q+1.1,runter(.45,1100,420),.12,.5)
# 18: das Rufen hallt
q=S('18'); r_,vv=wf.read('voice.wav'); vv=vv.astype(np.float64)/(32768 if vv.dtype==np.int16 else 1); vv=vv if vv.ndim==1 else vv.mean(1); vv=np.interp(np.arange(0,len(vv)/r_,1/SR),np.arange(len(vv))/r_,vv) if r_!=SR else vv; ruf_=fade(filt(vv[int((ts('18')-.02)*SR):int((te('18')+.05)*SR)],'band',[450,2600]),.01,.05)
for d_,g_,p_ in ((.55,.22,-.6),(1.10,.12,.6),(1.65,.06,-.4)): D.add(ts('18')+d_,ruf_,g_,p_)
X.add(q+.1,whoosh(1.4,True,200,2000),.18,-.3)
# 19: Haltestelle
q=S('19'); stapf(q+.05,S('20')-.3,2.9,.30); X.add(q+.75,creak(.5),.12,-.5); X.add(q+1.55,creak(.5),.10,-.5); X.add(wd('19',5),ting(84,.8),.14,-.3); X.add(q+1.2,eis(.4,5),.06,.2)
# 20: gefroren
q=S('20'); X.add(q+.05,klapper(.42,13,16),.18); X.add(q+.12,knister(.6,20),.22); X.add(te('20')+.10,klapper(.8,13,16),.13); X.add(q+.30,tuch(.2),.18)
# 21: eiskalt
z=wd('21',3)+.05; X.add(S('21')+.1,tuch(.2),.14,.2); X.add(z,eis(.55,9),.34,.1); X.add(z,rec('eisglas_380273',0.,.7,1.1,lo=300,pk=.5),.24,.1); X.add(z+.12,hol(.4),.16,.3); q=S('21.4'); X.add(q+.05,klapper(1.2,13,17),.17); X.add(q+.2,whoosh(.9,True,240,2600),.22,-.3)
# 22/23: ein Pullover; der Groschen faellt
q=wd('22',4); X.add(q,tuch(.26),.28); X.add(q+.12,tuch(.2),.18)
for k in range(5): X.add(66.92+.42*k,heart(),.50)
X.add(wd('23',3),rever(.4),.10); X.add(S('23b')-.55,riser_(.55,200,900),.20)
for i_,m_,p_ in (('23b',98,0),('23b.2',101,.2),('23b.4',105,-.2)): q=S(i_); X.add(q,impact(.8,44,.7),.40); X.add(q+.01,whoosh(.18,False),.20); X.add(q+.06,scrib(.18),.26,p_); X.add(q+.14,scrib(.16),.20,p_); X.add(q+.02,ting(m_,.9),.20,p_)
quack(S('23b.2')+.14,.22,.3,1.05); q=S('23c'); X.add(q+.06,whoosh(.15,True,400,3200),.18,.2); X.add(q+.39,whoosh(.18,True,400,3600),.22,-.3)
# 24: Gewurschtel, zwei Koepfe, ein Faustschlag
q=S('24'); a,b,c=wd('24',4)-.02,wd('24',4)+.10,wd('24',6)-.02
k=0; z=q+.02
while z<a-.05: X.add(z,tuch(.16),.42,(-.3,.3)[k%2]); X.add(z+.05,thud(.1,120+20*(k%3)),.16,(-.2,.2)[k%2]); z+=.115; k+=1
X.add(q+.2,creak(.4),.12); X.add(q+.62,boing(),.12); X.add(a,pop(260,900,.11),.52,-.25); X.add(a+.01,poof(.3),.20,-.2); X.add(b,pop(330,1150,.11),.52,.25); X.add(c-.05,whoosh(.18,True),.36,.2); handsch(c+.03,.52,.2); D.add(c+.03,impact(1.2,42,.2),.40)
q=S('24b'); X.add(q+.93,rec('eisglas_406251',0.,1.2,1.1,lo=300,pk=.5),.28); X.add(q+.90,shimmer(1.6,86),.20); D.add(q+.9,ting(98,1.4),.20); [pp(q+1.05+.22*k,k*3,.10,(-.3,.3)[k%2]) for k in range(4)]; [X.add(q+1.1+.17*k,tropf(760+130*(k%3)),.12,(-.3,.4)[k%2]) for k in range(5)]
# 25/26: warm, Kekse
q=S('25'); X.add(q+.02,zisch(.5),.10); X.add(q+.9,tuch(.2),.14); z=wd('25',7)-.03; X.add(z,pop(420,1100,.08),.42); X.add(z+.02,ting(95,.7),.16); X.add(te('25')+.12,rec('essen_429111',0.,1.1,1.2,lo=200,pk=.5),.40); quack(te('25')+.36,.12,-.2,1.3)
z=te('26')+.05; X.add(z,tick(1500),.14); X.add(z+.34,gulp(),.20,.2)
# 27: der Mantel am Haken; der Hut
q=S('27.5'); X.add(q-.10,page(.3),.26); D.add(q,shimmer(.9,84),.06); X.add(q+.62,tuch(.16),.14); X.add(q+.93,ting(100,.9),.24); q=S('27b'); X.add(q-.05,page(.24),.14); X.add(q+.0,runter(.26,1300,520),.18,-.1); X.add(q+.26,poof(.36),.38,-.1); X.add(q+.26,thud(.18,120),.26,-.1); D.add(q+.28,ting(91,1.0),.14); quack(q+.62,.14,-.1,1.15)
# 28: im Gleichschritt; Laterne
q=S('28'); h=S('28.4')+.92; r=7*.92/np.pi; stapf(q+.05,h-.06,r,.34); stapf(q+.075,h-.06,r,.24,(.2,.2)); bums(h,.80); X.add(h+.02,quack(h+.05,.24,.1) or tuch(.2),.2); [(X.add(h+.36+.05*k,schnee(.12),.34,(-.4,.4)[k%2]),X.add(h+.36+.05*k,thud(.1,110),.22,(-.4,.4)[k%2])) for k in range(6)]
# 29: Fernglas; drei Arme; zwei Koepfe; Champion
q=S('29a'); X.add(q,shut(),.30); X.add(q+.02,whoosh(.4,True,200,1600),.14); q=wd('29',3)-.02; X.add(S('29')+.02,rec('gasp_414213',0.,.7,1.2,lo=300,pk=.5),.10); X.add(q,poof(.3),.18); [X.add(q+.02+.175*k,plumps(q+.17+.349*k,.24) or tuch(.1),.1) for k in range(2)]
q=S('29b'); X.add(q+.1,creak(.5),.13,.5); X.add(q+.62,ting(103,.6),.12,-.2); q=S('29c'); [X.add(q+.16*k,rec('glocke_55044',0.,.9,2.2,lo=500,pk=.6),.26) for k in range(3)]; D.add(q,loop('jubel_397434',1.35,3.,9.,1.,lo=250,hi=6000,pk=.55),.40); X.add(q+.04,impact(.9,46,.3),.30); [X.add(q+.05+.11*k,pop(300+60*k,900,.05),.12,(-.6,.6)[k%2]) for k in range(6)]
# 30/31: ein Jahr spaeter, elf Aermel
q=S('30'); pp(q+.02,0,.24); X.add(q+.0,page(.3),.12); X.add(q+1.45,creak(.5),.16,.2); X.add(q+1.50,thud(.2,76),.26); quack(q+1.05,.12,0,1.2)
AE=[auf(i) for i in range(11)]; q=AE[0]-.16; X.add(q,whoosh(.4,True,240,2600),.24); X.add(q,rolle(1.75),.16); X.add(q,grollen(1.75),.20)
for i,z in enumerate(AE): X.add(z,pop(300*2**(i/12),760*2**(i/12),.09),.36,(-.35,.35)[i%2] if i<10 else 0); X.add(z+.01,flapp(.12),.30,(-.35,.35)[i%2]); (X.add(z,boing(),.13) if i%3==0 else None)
X.add(AE[10]+.02,impact(1.1,44,.3),.36); [X.add(AE[10]+.12+.13*k,flapp(.10),.16,(-.4,.4)[k%2]) for k in range(6)]
q=wd('31b',2)-.03; X.add(S('31b')-.06,whoosh(.24,False),.20); X.add(q,walruf(1.35,150),.44); D.add(q+.04,walruf(1.35,150),.40); D.add(q,impact(1.4,36,.05),.24)
q=S('31c'); X.add(q+.23,patsch(),.44,.2); X.add(q+.23,quietsch(.09,820),.24,.2); [X.add(q+.42+.11*k,blub(230+50*(k%3)),.28,.2) for k in range(4)]; X.add(q+.62,tick(1400),.10,-.3)
# 32: Raupe und Wal
q=S('32'); p=np.pi/7; z=np.ceil(q/p)*p
while z<END-.12: [X.add(z+.079*i,schnee(.13),.17,(-.3,.3)[i%2]) for i in range(6)]; X.add(z,thud(.16,88),.34); z+=p
D.add(q,loop('jubel_397434',END-q-.1,3.,9.,1.,lo=300,hi=5200,pk=.5),.08); quack(q+1.55,.26,-.2); quack(q+3.35,.20,-.2,1.1)
z=END-2.35; X.add(z-.25,grollen(1.0),.40,.5); X.add(z+.05,impact(1.6,34,.6),.46,.5); X.add(z+.06,zisch(.9),.26,.5); X.add(z+.35,walruf(1.15,170),.34,0); D.add(z+.40,walruf(1.15,170),.30,-.1); X.add(z+.25,whoosh(1.1,True,160,1800),.26); X.add(z+1.44,impact(1.4,32,.7),.50,-.5); X.add(z+1.45,zisch(.6),.26,-.5); X.add(te('32')+.42,pop(420,1000,.09),.20)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
