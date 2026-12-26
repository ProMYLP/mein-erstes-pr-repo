# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch; gezeichnete Bilder behalten den Klang davor.
import mixlib as ML; ML.AMB=4.
@_n
def tiefton(d=8.): t=T(d); return fade(filt(noise(d),'low',150)+.25*np.sin(2*np.pi*47*t)*(.7+.3*np.sin(2*np.pi*.4*t)),.3,.3)
def raum(a,b,lv,**k):      # stilles Zimmer
    x=tiefton(6.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]
wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4)
heim=lambda a,b,lv,**k: bed(395207,a,b,lv,hp=3000,lp=12000,fi=.6,fo=.6); wasser=lambda a,b,lv,**k: bed(276279,a,b,lv,hp=180,lp=3600,fi=.6,fo=.6); regen_=lambda a,b,lv,**k: bed(387225,a,b,lv,hp=110,lp=1300,fi=.6,fo=.6); kinder=lambda a,b,lv,**k: bed(340962,a,b,lv,hp=250,lp=5200,fi=.4,fo=.6); kuehl=lambda a,b,lv,**k: bed(413566,a,b,lv,fi=.3,fo=.3)
IN=[('raum',-54)]; KN=[('raum',-54),('heim',-61)]; GN=[('night',-50),('heim',-54)]; TAG=[('raum',-54),('birds',-57)]; STADT=[('birds',-51),('crowd',-55)]
# nachts Grillen, tags Voegel; am Fluss das Wasser; waehrend die Banshee da ist (k) regnet es
ORT={'v_frau':GN,'strasse':GN,'veranda':GN,'haus_nacht':GN,'garten_nacht':GN,'v_schwan':GN,'kueche':KN,'flur_nacht':KN,'flur':KN,'zimmer':KN,'salon':[('raum',-54),('crowd',-58)],'papierladen':[('raum',-54),('birds',-58)],'kueche_tag':TAG,'wohnzimmer':TAG,'haus_tag':[('birds',-49)],'schule':[('birds',-51),('kinder',-55)],'bad':IN,'schulklo':IN,
 'bahnhof':[('night',-50)],'laden':[('raum',-52),('kuehl',-54)],'v_auto':[],'bruecke':[('night',-49)],'aula':[('raum',-52)],'v_fluss':[('heim',-55)],'fluss':[('wasser',-46),('heim',-55)],'wald':[('night',-49),('heim',-55)],'v_feuer':[('night',-49),('heim',-55)],'v_banshee':[],'v_tod':KN,'babyzimmer':KN,'v_tuer':GN,'v_schach':[],'strasse_tag':STADT,'kirche':[('raum',-50)],'v_ende':GN}
ART=dict(wind=wind,night=night,birds=birds,crowd=crowd,raum=raum,heim=heim,wasser=wasser,regen_=regen_,kinder=kinder,kuehl=kuehl)
REGEN=[(at('k8')-.2,at('k9>1.0')),(at('l1')-.3,at('l5')-.2)]      # drinnen, waehrend es draussen regnet
LEISE=[(at('d4')-.5,at('d5')-.2),(at('g5')-.4,at('g6')-.6),(at('k2>.4'),at('k3:2')),(at('m9')-.2,at('n1')-.6),(at('o2:3'),at('o7:9')-.3),(at('p15')-.2,at('p16')-.4)]      # hier haelt die Welt die Luft an
_t=[x['t0'] for x in SL]+[END]; _run={}; _vor=[]
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    q_=ORT[s_['bg']] if s_.get('bg') else ([] if s_['at'].startswith('a5>.5') else _vor); _vor=q_; w_=set(q_)
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in REGEN): w_=(w_-{k for k in w_ if k[0] in ('heim','birds')})|{('regen_',-50)}
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in LEISE): w_=set()
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
