# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch; gezeichnete Bilder behalten den Klang davor.
import mixlib as ML; ML.AMB=4.
@_n
def tiefton(d=8.): t=T(d); return fade(filt(noise(d),'low',150)+.25*np.sin(2*np.pi*47*t)*(.7+.3*np.sin(2*np.pi*.4*t)),.3,.3)
def raum(a,b,lv,**k):      # stilles Zimmer
    x=tiefton(6.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]
wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4)
heim=lambda a,b,lv,**k: bed(395207,a,b,lv,hp=3000,lp=12000,fi=.6,fo=.6); wasser=lambda a,b,lv,**k: bed(276279,a,b,lv,hp=180,lp=3600,fi=.6,fo=.6); regen_=lambda a,b,lv,**k: bed(387225,a,b,lv,hp=110,lp=1300,fi=.6,fo=.6); kinder=lambda a,b,lv,**k: bed(340962,a,b,lv,hp=250,lp=5200,fi=.4,fo=.6); kuehl=lambda a,b,lv,**k: bed(413566,a,b,lv,fi=.3,fo=.3)
zikade=lambda a,b,lv,**k: bed(243044,a,b,lv,hp=1800,lp=11000,fi=.6,fo=.6); laub=lambda a,b,lv,**k: bed(405140,a,b,lv,hp=160,lp=5200,fi=.5,fo=.7)
IN=[('raum',-54)]; KN=[('raum',-54),('heim',-61)]; TAG=[('raum',-54),('birds',-57)]; DRAU=[('birds',-49)]; SOM=[('zikade',-50),('birds',-55)]; HER=[('laub',-46),('wind',-52)]; WIN=[('night',-50)]
ORT={'kueche':TAG,'wohnzimmer':TAG,'flur':IN,'zimmer':IN,'schlafzimmer':IN,'bad':IN,'keller':[('raum',-52)],'omakueche':KN,'haus':DRAU,'strasse':[('birds',-49),('crowd',-60)],'weg':DRAU,'huegel':[('birds',-49),('wind',-53)],'veranda':SOM,'haus_dschungel':SOM,'laden':[('raum',-52),('kuehl',-54)],'laden_dschungel':[('zikade',-52),('kuehl',-55)],
 'laden_gold':HER,'haus_gold':HER,'huegel_gold':HER,'strasse_gold':HER,'haus_schnee':WIN,'strasse_schnee':WIN,'veranda_schnee':WIN,'klasse':[('raum',-53)],'aula':[('raum',-52),('crowd',-58)],'schulhof':[('birds',-51),('kinder',-54)],'krankenhaus':[('raum',-52),('crowd',-57)],'strand':[('wind',-54)],'urwelt':[('wind',-48)],
 'v_weizen':[('wind',-47),('birds',-51)],'v_urzeit':[('wind',-48)],'v_hamster':IN,'v_sommer':SOM,'v_tanz':HER,'v_klatsch':HER,'v_welle':HER,'v_hund':WIN,'v_schluss':DRAU,'v_schach':[]}
ART=dict(wind=wind,night=night,birds=birds,crowd=crowd,raum=raum,heim=heim,wasser=wasser,regen_=regen_,kinder=kinder,kuehl=kuehl,zikade=zikade,laub=laub)
REGEN=[]      # drinnen, waehrend es draussen regnet
ABEND=[(at('h1')-.3,at('h4')-.2),(at('n1')-.3,at('n5')-.2),(at('o1')-.3,at('o3')-.1)]      # abends Grillen statt Voegel
LEISE=[(at('a4:16')-.15,at('a5')-.2),(at('h1>.05'),at('h3')-.2),(at('n5')-.2,at('n6')-.3),(at('n12>.05'),at('n14')-.3),(at('o2:3'),at('o2>1.40')),(at('p8')-.2,at('p8>.9'))]      # hier haelt die Welt die Luft an
_t=[x['t0'] for x in SL]+[END]; _run={}; _vor=[]
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    q_=ORT[s_['bg']] if s_.get('bg') else ([] if s_['at'].startswith('a5>') else _vor); _vor=q_; w_=set(q_)
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in REGEN): w_=(w_-{k for k in w_ if k[0] in ('heim','birds')})|{('regen_',-50)}
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in ABEND): w_={(('heim',-55) if k[0]=='birds' else k) for k in w_}
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in LEISE): w_=set()
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
