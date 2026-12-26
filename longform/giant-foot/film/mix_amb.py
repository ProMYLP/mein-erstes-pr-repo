# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch; gezeichnete Bilder behalten den Klang davor.
import mixlib as ML; ML.AMB=4.
@_n
def tiefton(d=8.): t=T(d); return fade(filt(noise(d),'low',150)+.25*np.sin(2*np.pi*47*t)*(.7+.3*np.sin(2*np.pi*.4*t)),.3,.3)
def raum(a,b,lv,**k):      # stilles Zimmer
    x=tiefton(6.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]
wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); hoch=lambda a,b,lv,**k: bed(407013,a,b,lv,hp=200,lp=3800,fi=.6,fo=.8); wellen=lambda a,b,lv,**k: bed(425074,a,b,lv,end=12.4,hp=90,lp=5200,fi=.6,fo=.6)
birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4); viele=lambda a,b,lv,**k: bed(399070,a,b,lv,off=.1,end=11.7,lp=5000,fi=.3,fo=.4); heim=lambda a,b,lv,**k: bed(395207,a,b,lv,hp=3000,lp=12000,fi=.6,fo=.6)
KN=[('raum',-54),('heim',-60)]; NACHT=[('night',-50)]; GN=[('night',-50),('heim',-54)]; VOG=[('birds',-49)]; BERG=[('wind',-44)]; STADT=[('birds',-52),('crowd',-54)]
# in der Kueche ist abends ein Loch im Dach: man hoert die Nacht;  ohne Fuss (h3 bis i5) ist es dort ganz still
ORT={'kueche_ab':KN,'kueche_tag':[('raum',-54),('birds',-57)],'zimmer_ab':KN,'edo_zimmer':KN,'edo_tor':GN,'gasse_nacht':GN,'stadt_nacht':GN,'gasse':[('birds',-50),('crowd',-57)],'dach':VOG,'fluss':[('birds',-51),('wellen',-54)],'stadt_tag':STADT,'klasse':[('raum',-54)],'zirkus':[('crowd',-50)],
 'sportplatz':[('birds',-52)],'strasse_land':[('birds',-50),('wind',-54)],'strand_schwarz':[('wellen',-45),('wind',-50)],'wald_rot':[('birds',-49),('wind',-52)],'see_ufer':[('birds',-51),('wellen',-55)],'luft':[('wind',-48),('birds',-56)],'berg_nebel':BERG,'berg_schnee':BERG,'berg_abend':BERG,'wolken':[('hoch',-48)],'park':[('birds',-48),('crowd',-55)],
 'v_kracht':KN,'v_samurai':KN,'v_blumen':KN,'v_baby':KN,'v_rennen':[('birds',-52),('viele',-52)],'v_socke':BERG,'v_liegt':BERG,'v_dorn':BERG,'v_ziehen':BERG,'v_gesicht':[('hoch',-49)],'v_zwei':KN}
ART=dict(wind=wind,night=night,hoch=hoch,birds=birds,crowd=crowd,viele=viele,raum=raum,heim=heim,wellen=wellen)
LEISE=[(at('h2>.1'),at('h4')-.2),(at('i1>.3'),at('i3')-.4),(at('j6>.1'),at('k1')-.5),(at('l5>.6'),at('l6:9')-.3)]      # hier haelt die Welt die Luft an
_t=[x['t0'] for x in SL]+[END]; _run={}; _vor=[]
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    q_=ORT.get(s_['bg'],[]) if s_.get('bg') else ([] if s_['t0']>at('n9>1') or s_['at']=='a7>.75' else _vor); _vor=q_; w_=set(q_)
    if any(a_<=s_['t0']+.05<b_ for a_,b_ in LEISE): w_=set()
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
