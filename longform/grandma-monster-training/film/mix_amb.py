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
IN=[('raum',-54)]; NACHT=[('heim',-54),('night',-50),('eule_',-35)]; KN=[('raum',-54),('heim',-61)]; TAG=[('raum',-54),('birds',-57)]; DRAU=[('birds',-49)]; TIEF=[('night',-49)]
ORT={'waldweg':NACHT,'waldrand':NACHT,'ufer':[('wasser',-46),('heim',-56)],'nebel':TIEF,'allee':[('wind',-49)],'see':[('night',-51),('heim',-60)],'lichtung':NACHT,'hexe':[('feuer_',-46),('raum',-55)],'huegel':[('wind',-50),('heim',-58)],'huegel_tag':[('birds',-49),('wind',-55)],'arzt':NACHT,'keller':[('raum',-51),('tropf_',-31)],
 'zimmer_zwei':IN,'zimmer54':[('regen_',-46),('raum',-52)],'sack':[('raum',-50)],'dorf_irland':[('wind',-47)],'dorf_russland':[('night',-49)],'haus_tag':DRAU,'haus_nacht':[('heim',-52),('night',-54)],'kueche':KN,'kueche_tag':TAG,'zimmer':IN,'flur':IN,'veranda':DRAU,'wald':DRAU,'schule':[('birds',-50),('kinder',-54)],'klasse':[('raum',-53)],
 'v_wald':NACHT,'v_sirene':[('night',-51)],'v_huette':NACHT,'v_troll':[('wind',-50)],'v_mann':[('raum',-50)],'v_decke':KN,'v_sack':[('raum',-50)],'v_schuhe':IN,'v_raus':KN,'v_omas':DRAU}
ART=dict(wind=wind,night=night,birds=birds,crowd=crowd,raum=raum,heim=heim,wasser=wasser,regen_=regen_,kinder=kinder,feuer_=feuer_,eule_=eule_,tropf_=tropf_)
ABEND=[(at('b10')-.3,at('b13')-.2),(at('r5')-.2,at('s1')-.2)]      # abends Grillen statt Voegel
LEISE=[(at('a4:16')-.15,at('b1')-.3),(at('b4')-.3,at('b4>.4')),(at('g4')-.1,at('g5')-.3),(at('j2:8')-.2,at('j3')-.3),(at('l2:23')-.1,at('l3')-.3),(at('m4')-1.8,at('m5')-.2),(at('n3')-.2,at('n4')-.2),(at('n6')-.2,at('n7')-.3),(at('p5')-.3,at('p6')-.3),(at('s9')-.3,at('s11>.2'))]      # hier haelt die Welt die Luft an
_t=[x['t0'] for x in SL]+[END]; _run={}; _vor=[]
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    q_=ORT[s_['bg']] if s_.get('bg') else ([] if s_['at'].startswith('a5>') else _vor); _vor=q_; w_=set(q_)
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in ABEND): w_={(('heim',-55) if k[0]=='birds' else k) for k in w_}
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in LEISE): w_=set()
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
