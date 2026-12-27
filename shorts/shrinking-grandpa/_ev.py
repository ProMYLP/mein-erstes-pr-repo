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
# ---------- Klaenge fuer diesen Short ----------
def amb(n_,a,b,g,pan=0.,lo=None,hi=None,k=1.,von=0.,bis=None): A.add(a,loop(n_,max(.4,b-a),von,bis,k,lo,hi,.5,.35),g,pan)
def schritt(a,b,rate,g,pan=(0,0),f=112):
    q=a; i=0
    while q<b: u=(q-a)/max(.01,b-a); X.add(q,step(f*(1,.9)[i%2]),g*(.85+.3*rs.random()),pan[0]+(pan[1]-pan[0])*u); q+=1/rate; i+=1
def riesenschritt(a,b,g,ph=0.):                                                  # Riesen-Fuesse: genau wenn die Figur aufsetzt
    p=np.pi/3.6; z=np.ceil((a-ph)/p)*p+ph; i=0
    while z<b-.12: X.add(z,rumms(1.1,36),g,(-.25,.25)[i%2]); X.add(z+.02,stroh(.24),g*.32,(-.4,.4)[i%2]); D.add(z,thud(.3,60),g*.35,0); z+=p; i+=1
def tiefhaha(q,g=.3,f=92,k=5): x=haha(f,k,4.3); X.add(q,filt(x,'low',900)*1.3,g,0); D.add(q+.03,filt(x,'low',700),g*.8,0)
def klopf_(a,b,g,ph,pan=0.,f=1.):
    z=a+ph/13
    while z<b-.05: X.add(z,stock_(),g,pan); X.add(z,tick(900*f),g*.5,pan); z+=2*np.pi/13
# --- Umgebung ---
A.b+=st(160,800)*(an((0,S('1c'),.5),(S('2'),S('3'),.55),(S('6b'),S('7'),.5),(S('16'),END,.6))*.013)[:,None]
for a_,b_,g_ in ((0,S('1c'),.13),(S('2'),S('3'),.13),(S('6b'),S('7'),.17),(S('16')+.1,S('17'),.12),(S('18'),S('19b'),.15),(S('20'),END,.13)): amb('voegel_427085',a_,b_,g_,.2,lo=900)
for a_,b_,g_ in ((S('3c'),S('4'),.05),(S('5.9')+1.25,S('6'),.12),(S('11'),S('13'),.075),(S('13b'),S('15b')+.4,.075)): amb('grille_429181',a_,b_,g_,-.3,lo=2200)
for a_,b_,g_ in ((S('4'),S('4b.3')+.05,.11),(S('5'),S('5.9'),.09)): amb('klasse_341509',a_,b_,g_,0,lo=250,hi=4200)
for a_,b_ in ((S('9')+.25,S('10')-.1),(S('11')+.3,S('12')),(S('13b')+.2,S('14')+.2)):
    q=a_; i=0
    while q<b_: X.add(q,filt(clock(),'low',3000),.11*(1,.75)[i%2],.45); q+=.78; i+=1
# --- Uebergaenge ---
no=('1','1b','3b.5','4b.3','5.9','6b','6b.9','7.8','8.9','9','11','12','13','13b','14','14b','14c','15','15b','16','17','17.3','18','19b','20','20.3','20.7','21','21.2')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Opa schrumpft in vier Plopps
q0=[wd('1',k) for k in (4,5,6)]; q0.append(q0[2]+.32); D.add(.05,loop('jubel_397434',1.6,3.,9.,1.,lo=300,hi=5200,pk=.5),.06)
for i,z in enumerate(q0): pp(z,8-4*i,.40,-.1); X.add(z-.02,runter(.17,1500-230*i,760-130*i),.24,-.1); X.add(z+.01,ting(101-3*i,.6),.09,.1); X.add(z+.02,poof(.3),.13); X.add(z+.04,hoch(.13,430+90*i,800+130*i),.11,.55)
q=S('1b'); X.add(q-.02,whoosh(.22,True,500,5200),.22,.3); X.add(q+.02,hoch(.28,420,1500),.18,.3); hopp(q+.38,.42,.3,150); X.add(q+.40,quietsch(.09,1250),.16,.3); [X.add(q+.62+.28*k,tuch(.14),.12,.4) for k in range(4)]
q=S('1c'); X.add(q+.03,page(.3),.20,.2); z=wd('1c',4); X.add(z,ting(96,1.),.20); D.add(z+.02,ting(103,1.),.14); X.add(z+.16,honk(520,.16),.13,-.4); X.add(z+.34,honk(620,.24),.13,-.4)
# 2: schneller!
q=S('2'); klopf_(q,S('2.2'),.46,.848,.2); schritt(q+.05,S('2.2')-.05,3.4,.26)
q=S('2.2'); schritt(q,S('3')-.05,8.8,.34,(-.35,.15),104); X.add(q,aaah(1.2,640),.15,-.1); [X.add(q+.1+.23*k,flapp(.1),.13,.3) for k in range(8)]; klopf_(q+.1,S('3')-.1,.20,.4,.3)
# 3: Teetasse, Auto, Schnarchen
q=S('3'); amb('giessen_419738',q,S('3b'),.44,.2,lo=300,von=2.); amb('brunnen_387955',q,S('3b'),.16,-.2,lo=500,von=3.); [X.add(q+.12+.21*k,kratz(.2),.17,.15) for k in range(8)]; [X.add(q+.2+.31*k,blub(300+60*(k%3)),.14,-.2) for k in range(5)]; X.add(q+.86,ente_(),.24,-.35)
q=S('3b'); d_=S('3b.5')-q; X.add(q,loop('motor_95056',d_,.5,5.5,1.75,lo=150,hi=5200,pk=.5),.40); X.add(q,raeder(d_),.12); X.add(q+.12,honk(560,.14),.26,-.4); X.add(q+.32,honk(560,.22),.26,-.3); X.add(q+d_-.30,bremse(.34),.30,.3)
q=S('3b.5'); X.add(q-.01,rec('krach_420356',0.,1.3,1.35,lo=120,pk=.6,r=.4),.60,.3); X.add(q,impact(.8,52,.5),.40,.3); X.add(q+.05,scheppern(.8,620),.22,.4); [X.add(q+.30+.13*k,ting((98,101,105,101,98,105)[k],.35),.09,(-.4,.4)[k%2]) for k in range(6)]; X.add(q+.2,raeder(1.0,520),.20,0); X.add(q+.75,zisch(.6),.13,.4)
q=S('3c'); p_=1/.95
for k in range(2):
    z=q+k*p_
    if z<S('4')-.4: X.add(z+.01,ein(.46,50),.42); X.add(z+.47,rec('laster_401550',1.0,1.9,1.1,lo=60,hi=2600,pk=.6,r=.2)[:int(.62*SR)],.30); X.add(z+.48,hupe(.50),.95 if k else .70); X.add(z+.48,grollen(.52),.44); X.add(z+.50,klirr(100),.05,.5)
# 4: Schule
q=S('4'); X.add(q+.05,rec('fluester_120666',.4,2.3,1.15,lo=700,hi=7000,pk=.5,r=.2),.13,-.2); [X.add(q+.1+.27*k,scrib(.18),.15,(-.5,.5,.2)[k%3]) for k in range(7)]
z=wd('4b',1); X.add(z,impact(.6,58,.3),.30); D.add(z,thud(.3,80),.3); q=S('4b.3'); X.add(q-.02,whoosh(.2,True,300,2600),.24); [X.add(q+.02+.05*k,creak(.24),.09,(-.6,.6,-.3,.4)[k]) for k in range(4)]; X.add(q+.18,rec('gasp_414213',0.,.8,1.2,lo=250,pk=.5),.14,.4); [X.add(q+.1+.385*k,pfote(170),.16,-.1) for k in range(3)]
q=S('4c'); X.add(q+.03,zettel_(.35),.20); [X.add(q+.16+.085*k,kreide(.09),.24,.35) for k in range(6)]; z=wd('4c',3)-.02; X.add(z,summer(.62),.55); X.add(z,stempel(),.26)
# 5: vier Stunden
q=S('5'); schritt(q+.03,q+.35,5,.18); X.add(q+.5,pop(520,900,.07),.10); q=S('5.7'); X.add(q-.03,whoosh(.2,True),.18); [X.add(q+.08+.17*k,whoosh(.16,k%2==0,500,3600),.13,(-.5,.5)[k%2]) for k in range(3)]
q=S('5.9'); e_=S('6'); z=q+.04; d=.21; k=0
while z<q+1.2: X.add(z,clock(),.34,(-.3,.3)[k%2]); z+=d; d=max(.045,d*.86); k+=1
X.add(q+.1,riser_(1.05,160,620),.14); X.add(q+.75,rec('gaehn_240139',0.,1.3,1.1,lo=180,pk=.5,r=.3),.16,.4); [X.add(q+1.2+.42*k,snore(.62,82+9*k,.4),.16,(-.5,.45,.1)[k]) for k in range(3)]; [X.add(q+.2+.24*k,whoosh(.15,k%2==0,500,3200),.09,(-.4,.4)[k%2]) for k in range(8)]
# 6: Regal
q=S('6'); X.add(q+.02,creak(.5),.16,-.3); [X.add(q+.25+.5*k,poof(.3),.06,(-.5,.2)[k%2]) for k in range(2)]; z=wd('6',6)-.05; X.add(z-.36,hol(.36),.30,.3); X.add(z,tschi(),.52,.3); X.add(z+.05,poof(.5),.20,.3); X.add(z+.18,klirr(98),.05,.4)
q=S('6b'); schritt(q+.05,S('6b.9')-.04,2.7,.26,(0,0),92); X.add(q+.35,rec('kicher_343991',0.,1.4,1.05,lo=300,pk=.5,r=.3),.12,.3); X.add(q-.05,shimmer(1.6,81),.10); [X.add(q+.5+.55*k,tuch(.24),.09,.4) for k in range(3)]
q=S('6b.9'); schritt(q+.05,S('7')-.4,2.7,.26); X.add(q+.02,ting(98,.7),.09); X.add(q+.45,haha(330,4,7.2),.09,.35); [X.add(q+.4+.5*k,tuch(.2),.08,.4) for k in range(3)]
# 7: der Knopf
q=S('7'); [(X.add(q+.16+.46*k,bump(),.62),X.add(q+.165+.46*k,quietsch(.10,900+90*k),.26),X.add(q+.17+.46*k,boing(),.15),X.add(q+.25+.46*k,whoosh(.2,True,600,3800),.09)) for k in range(3)]
q=S('7.4'); X.add(q+.02,creak(.6),.34,.2); X.add(q+.10,knurr(.5,150),.11,.35); [X.add(q+.06+.14*k,gleit(.12),.22,.3) for k in range(5)]
q=S('7.8'); plumps(q+.02,.36); X.add(q+.25,hechel(1.5,3.0,1200,1.),.26,-.1); X.add(q+.98,bett(.3),.05); X.add(wd('7',10)+.22,rec('seufz_344407',0.,1.2,1.1,lo=200,pk=.5,r=.3),.20,-.1)
# 8: Strich an der Tuer
z0=wd('8',3)-.15; z1=wd('8',5)+.12; X.add(z0,rec('schreiben_390826',2.,2.+(z1-z0),1.,lo=500,pk=.5,r=.05),.42,.1); X.add(z1+.02,tick(1700),.16); X.add(S('8')+.1,creak(.4),.09,.4)
z=wd('8',13)-.05; X.add(z,pop(300,620,.12),.32); D.add(z,ting(82,1.4),.18); X.add(z+.05,runter(.5,620,300),.12)
# 9: Omas Schaukelstuhl
q=S('9'); [X.add(q+.25+1.65*k,creak(.62),.13*(1-.12*k),.5) for k in range(3)]; amb('wind_407010',q,S('10'),.10,-.2,lo=200,hi=2400,von=1.); X.add(q+3.2,rec('seufz_324895',0.,1.2,1.,lo=200,pk=.4,r=.3),.09,-.3)
# 10: abgesagt
q=S('10'); X.add(q+.02,zettel_(.3),.18); z=wd('10',2)+.04; X.add(z-.12,whoosh(.16,True,300,2600),.24); X.add(z+.08,stempel(),.70); X.add(z+.08,impact(.6,58,.5),.32)
q=S('10b'); X.add(q+.02,zettel_(.3),.20,.2); plumps(q+.16,.34); X.add(q+.44,pfeif([88,91,89,93],.13),.12,-.1)
q=S('10b.4'); [X.add(q+.03+.17*k,clock(),.34,(-.2,.2)[k%2]) for k in range(int((wd('10b',7)-q)/.17))]; X.add(q+.12,creak(.6),.22,.3); z=wd('10b',7); X.add(z,metall(300,.7),.34); X.add(z,thud(.3,80),.44); X.add(z+.1,runter(.35,520,170),.14)
q=S('10b.8'); X.add(q+.03,munch_(3),.34); X.add(q+.38,rec('essen_412310',.5,1.3,1.1,lo=200,pk=.5,r=.1),.20); z=te('10b')+.02; X.add(z,rec('ruelps_389463',0.,1.2,.92,lo=60,pk=.7,r=.25),.62); D.add(z+.05,thud(.4,60),.4); X.add(z+.62,tick(1400),.14); X.add(z+.02,gurgel(.5),.2)
# 11-14: die Kerze
q=S('11'); X.add(q+.05,tuch(.3),.08); q=S('12'); X.add(q+.62,rec('schnuef_118965',0.,.8,1.15,lo=250,pk=.4,r=.1),.10,-.1); X.add(te('12')+.10,sniff(.18),.20,-.1)
q=S('13'); D1=wd('13',6)-q; [pp(q+.15+D1*k/9.99,14-2*k,.15,-.35) for k in range(1,10)]; [X.add(q+.15+D1*k/9.99,scrib(.10),.12,-.3) for k in range(1,10)]
z=wd('13',8); D2=wd('13',14)-z+.1; [pp(z+D2*k/9.99,-4+2*k,.17,.35) for k in range(1,10)]; [X.add(z+D2*k/9.99,scrib(.10),.12,.3) for k in range(1,10)]; X.add(z+D2+.02,ting(98,1.2),.14,.3)
q=S('13b'); X.add(q+.1,shimmer(1.8,79),.08); X.add(q+.12,tuch(.4),.09); [X.add(q+.35+.9*k,heart(),.16) for k in range(2)]
q=S('14'); X.add(q-.05,rec('zisch_405754',0.,.5,1.2,lo=700,pk=.5,r=.2) if len(glob.glob('../snd/raw/zisch_405754.wav')) else zisch(.4),.16,.3); amb('feuer_422850',q,te('14')+.2,.16,.3,lo=500); z=te('14')+.10; X.add(z-.40,hol(.38),.26,.05); X.add(z,rec('puste_347387',.4,1.2,1.,lo=300,pk=.5,r=.3),.34,.15); X.add(z+.02,whoosh(.36,False,500,4200),.22,.2); X.add(z+.17,zisch(.5),.16,.35)
q=S('14b'); D.add(q+.02,shimmer(1.5,91),.12); [D.add(q+.05+.14*k,ting((103,100,96,93,91,88)[k],.9),.07,(-.4,.4)[k%2]) for k in range(6)]; [X.add(q+.1+.3*k,tuch(.24),.07,(-.3,.3)[k%2]) for k in range(3)]; X.add(q+.95,flapp(.14),.26); X.add(q+.96,thud(.16,110),.16)
q=S('14c'); X.add(q+.08,tuch(.2),.10); q=S('15'); X.add(q+.62,sniff(.2),.16); X.add(q+1.55,rec('schnuef_118965',0.,.8,1.1,lo=250,pk=.4,r=.1),.12); X.add(q+1.95,tropf(760),.10); D.add(q+1.96,tropf(760),.12)
# 15b-17: der neue Berg
q=S('15b'); X.add(q+.30,grollen(S('16')-q-.2,.5,.2),.66); X.add(q+.45,rec('stein_164595',0.,1.0,.8,lo=60,hi=2600,pk=.5,r=.3),.24,-.2); [X.add(q+.45+.13*k,klirr(97+k%3),.05,(-.5,.5)[k%2]) for k in range(7)]
q=S('16'); w_=wd('16',7); schritt(q,q+.9,6.4,.30,(0,0),104); X.add(q,grollen(w_-q+.25,.2,.3),.62); X.add(q+.3,rec('stampede_350425',1.,1.+min(4.5,w_-q),.62,lo=30,hi=900,pk=.5,r=.4),.34); X.add(w_+.18,rumms(2.2,30),.95); X.add(w_+.18,impact(1.8,36,.6),.42); D.add(w_+.2,rec('donner_399326',1.,5.,1.,lo=40,hi=1800,pk=.5,r=1.5),.16); X.add(w_+.40,rec('gasp_397317',0.,1.1,1.,lo=250,pk=.5,r=.2),.30); [X.add(w_-.3+.18*k,rec('fluegel_120107',.1,.5,1.2+.1*k,lo=400,pk=.4),.12,(-.6,.6)[k%2]) for k in range(3)]
q=S('17'); X.add(q+.02,rec('stein_164595',.2,1.2,.62,lo=40,hi=2200,pk=.6,r=.3),.40); X.add(q+.34,thud(.5,48),.60); X.add(q+.34,mahlen(.4),.30); [X.add(q+.7+.36*k,mahlen(.24),.12,(-.2,.2)[k%2]) for k in range(3)]; D.add(q+.34,impact(1.6,34,.3),.34)
q=S('17.3'); e_=S('18'); amb('wind_400992',q,e_+.1,.62,-.3,lo=140,von=1.); amb('wind_407010',q,e_+.1,.50,.3,lo=200,k=1.1,von=2.); [X.add(q+.1+.15*k,flapp(.10),.15,(-.5,.5)[k%2]) for k in range(int((e_-q)/.15)-1)]; X.add(q+.2,stroh(.5),.16,.4); X.add(q+.9,stroh(.5),.13,-.4); X.add(te('17')+.30,rec('lachen_399762',0.,1.3,1.1,lo=250,pk=.5,r=.3),.14)
q=S('18'); [(X.add(q+.12+z,whoosh(.7,True,140,1500),.20,p),X.add(q+.16+z,mahlen(.4),.12,p),D.add(q+.3+z,ting(m,1.4),.10,p)) for z,m,p in ((0.,89,-.5),(.55,93,-.2),(1.10,96,.2),(1.55,101,.5))]; tiefhaha(q+1.35,.16,98,4)
# 19: Oma hat gekocht
q=S('19'); X.add(q-.02,whoosh(.4,True,200,2200),.20); X.add(q+.05,zisch(.8),.08); z=te('19')+.04; X.add(z,ting(100,.8),.12)
q=S('19b'); X.add(q+.0,runter(.36,1900,420),.30); z=q+.36; X.add(z,rumms(1.4,34),.80); X.add(z,matz(),.50); X.add(z+.03,poof(.6),.34); D.add(z+.02,impact(1.6,36,.3),.34); X.add(z+.05,rec('jubel_403057',.5,1.7,1.,lo=250,pk=.5,r=.3),.26); D.add(z+.05,loop('jubel_397434',S('20')-z-.1,3.,9.,1.,lo=300,hi=5200,pk=.5),.14); [X.add(z+.42+.02*k,pfote(120),.12,(-.6,.6)[k%2]) for k in range(6)]
# 20-21
q=S('20'); schritt(q+.02,S('20.3')-.04,2.7,.24,(0,0),92); X.add(q-.05,shimmer(1.1,81),.08); q=S('20.3'); schritt(q+.02,S('20.7')-.04,2.7,.24)
q=S('20.7'); X.add(q-.10,whoosh(.6,True,160,2400),.34); riesenschritt(q-.1,S('21'),.42); amb('wind_407010',q,END-.3,.12,.2,lo=300,hi=3000,von=2.); z=wd('20',8); X.add(z+.02,shimmer(1.2,88),.12); D.add(z+.02,ting(103,1.4),.12)
q=S('21'); klopf_(q,S('21.2'),.30,1.571,.2,1.5); riesenschritt(q,S('21.2'),.34)
q=S('21.2'); riesenschritt(q,END,.62); riesenschritt(q+.3,END-.4,.22,.55); tiefhaha(q+.60,.42,90,6); tiefhaha(q+2.3,.24,98,5); X.add(q+.5,rec('kicher_343991',0.,1.6,1.05,lo=300,pk=.5,r=.3),.12,.3); [X.add(q+.4+.44*k,stroh(.25),.07,(-.4,.4)[k%2]) for k in range(8)]; X.add(te('21')+.40,pop(420,1000,.09),.22); X.add(te('21')+.41,ting(100,.9),.10)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
