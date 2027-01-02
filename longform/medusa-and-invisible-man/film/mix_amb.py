# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch; gezeichnete Bilder behalten den Klang davor.
import mixlib as ML; ML.AMB=4.
@_n
def tiefton(d=8.): t=T(d); return fade(filt(noise(d),'low',150)+.25*np.sin(2*np.pi*47*t)*(.7+.3*np.sin(2*np.pi*.4*t)),.3,.3)
def raum(a,b,lv,**k):      # stilles Zimmer
    x=tiefton(6.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]
wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4)
heim=lambda a,b,lv,**k: bed(395207,a,b,lv,hp=3000,lp=12000,fi=.6,fo=.6); wasser=lambda a,b,lv,**k: bed(276279,a,b,lv,hp=180,lp=3600,fi=.6,fo=.6); regen_=lambda a,b,lv,**k: bed(387225,a,b,lv,hp=110,lp=1300,fi=.6,fo=.6); kinder=lambda a,b,lv,**k: bed(340962,a,b,lv,hp=250,lp=5200,fi=.4,fo=.6); feuer_=lambda a,b,lv,**k: bed(394754,a,b,lv,hp=70,lp=5200,fi=.4,fo=.5)
def eule_(a,b,lv,**k):      # ab und zu eine Eule, weit weg
    for i,t_ in enumerate(np.arange(a+3.5,b-3.5,11.)): V(398734,lv,t_+rs.random()*3,.38,3.7,(.5,-.5)[i%2],.5,hp=180,lp=2600,fi=.1,fo=.5)
def tropf_(a,b,lv,**k):
    for i,t_ in enumerate(np.arange(a+1.2,b-.6,3.4)): V(418009,lv,t_+rs.random()*1.2,.27,.45,(-.4,.3)[i%2],.7,hp=200)
meer_=lambda a,b,lv,**k: bed(425074,a,b,lv,off=.2,end=12.3,hp=90,lp=4200,fi=.6,fo=.8)
IN=[('raum',-54)]; NACHT=[('heim',-52),('night',-51),('eule_',-35)]; TAG=[('raum',-54),('birds',-58)]; DRAU=[('birds',-49)]
ORT={'garten':DRAU,'kueche':TAG,'wohn':TAG,'insel_haus':[('meer_',-47),('raum',-54)],'insel':[('meer_',-42),('wind',-50)],'flur':IN,'klasse':[('raum',-53)],'zimmer':IN,'garten_nacht':NACHT,'salon':[('raum',-53)],'v_tuer':[('wind',-51),('birds',-55)],'haus':DRAU,'bad':[('raum',-52)],'wohn_dunkel':[('raum',-53),('heim',-56)],
 'schulflur':[('raum',-53),('kinder',-56)],'bus':DRAU,'v_perseus':[('night',-49)],'garten_winter':[('wind',-47)],'v_sturm':[('meer_',-42),('wind',-43)],'schulhof':[('birds',-50),('kinder',-53)]}
ART=dict(wind=wind,night=night,birds=birds,crowd=crowd,raum=raum,heim=heim,wasser=wasser,regen_=regen_,kinder=kinder,feuer_=feuer_,eule_=eule_,tropf_=tropf_,meer_=meer_)
ABEND=[(at('a6:23')-.1,at('a6>.3')),(at('d7:22')-.1,at('f1')-.2),(at('f7')-.8,at('g1')-.2),(at('i4:5')-.1,at('i4:16')-.2),(at('j1')-.1,at('p1')-.2)]      # abends Grillen statt Voegel
LEISE=[(at('a3:6')-.05,at('a4')-.1),(at('a5')-.15,at('a5>.6')),(at('d4:13')-.1,at('d5:10')-.1),(at('g3>.25'),at('g4:16')-.1),(at('g8')-.1,at('h1')-.1),(at('l3')-.1,at('l3>1.2')),(at('m1:19')-.1,at('m3')-.1),(at('m8')-.1,at('m9')),(at('n2')-.1,at('n3')-.1),(at('n4:11')-.1,at('n6')-.1),(at('n9')-.1,at('n9>.8')),(at('p1:16')-.1,at('p2')-.1),(at('q3>.9'),at('q4')-.1),(at('q8:6')-.1,at('q9>.9'))]      # hier haelt die Welt die Luft an
_t=[x['t0'] for x in SL]+[END]; _run={}; _vor=[]
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    q_=ORT[s_['bg']] if s_.get('bg') else ([] if s_['at'].startswith('a6>') else _vor); _vor=q_; w_=set(q_)
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in ABEND): w_={(('heim',-55) if k[0]=='birds' else k) for k in w_}
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in LEISE): w_=set()
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
