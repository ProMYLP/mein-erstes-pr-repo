# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch; gezeichnete Bilder behalten den Klang davor.
import mixlib as ML; ML.AMB=4.
@_n
def tiefton(d=8.): t=T(d); return fade(filt(noise(d),'low',150)+.25*np.sin(2*np.pi*47*t)*(.7+.3*np.sin(2*np.pi*.4*t)),.3,.3)
def unter(a,b,lv,**k):      # unter Wasser: dumpfes Rauschen, ab und zu Blasen
    x=tiefton(8.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]; t=a+.3
    while t<b-.6: V(410792,-34,t,.5,1.7,(rs.random()-.5)*.8,fo=.3,rate=.8+.3*rs.random()); t+=1.8+1.8*rs.random()
wellen=lambda a,b,lv,**k: bed(425074,a,b,lv,end=12.4,hp=90,lp=5200,fi=.6,fo=.6); wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4); viele=lambda a,b,lv,**k: bed(399070,a,b,lv,off=.1,end=11.7,lp=5000,fi=.3,fo=.5); feuer=lambda a,b,lv,**k: bed(418274,a,b,lv,hp=200,fi=.3,fo=.3); diesel=lambda a,b,lv,**k: bed(55025,a,b,lv,lp=900,fi=.4,fo=.4)
heim=lambda a,b,lv,**k: bed(395207,a,b,lv,hp=3000,lp=12000,fi=.6,fo=.6); regnen=lambda a,b,lv,**k: bed(387225,a,b,lv,hp=150,fi=.4,fo=.6)
def raum(a,b,lv,**k):      # stilles Zimmer
    x=tiefton(6.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]
NACHT=[('night',-50)]; GN=[('night',-50),('heim',-53)]; VOG=[('birds',-47)]; TIEF=[('unter',-39)]
ORT={'garten':VOG,'garten_mai':VOG,'garten_tomaten':VOG,'v_tomate':VOG,'haus':VOG,'garten_nacht':GN,'v_kerzen':GN+[('viele',-52)],'park':[('birds',-47),('crowd',-54)],'park_kirsch':[('birds',-46),('crowd',-55)],'v_bank':[('birds',-46),('crowd',-55)],'haus_winter':[('wind',-46)],
 'kueche':[('raum',-54)],'stube':[('raum',-54)],'flur':[('raum',-54)],'bad':[('raum',-54)],'arzt':[('raum',-52)],'stube_nacht':NACHT,'kueche_nacht':NACHT,'flur_nacht':NACHT,'zimmer':NACHT,'v_klopft':NACHT,'v_suppe2':NACHT,
 'dorf_meer':[('wellen',-45),('night',-52)],'strand':[('wellen',-44),('wind',-50)],'v_party':[('feuer',-45),('viele',-49)],'fest':[('feuer',-45),('viele',-49)],'huette':[('feuer',-47),('wellen',-54)],'v_hunger':[('feuer',-46)],'weg':[('birds',-49),('wind',-50)],'kyoto':[('crowd',-45),('birds',-53)],'bahnhof':[],'v_bahnhof':[],'strasse':[('birds',-50),('crowd',-55)],
 'wald':[('birds',-46)],'v_baer':[('birds',-46)],'amt':[('raum',-52),('crowd',-55)],'restaurant':[('crowd',-46)],'bus':[('diesel',-45)],'garten_meer':TIEF,'v_meer':TIEF,'v_essen':TIEF,'album':[]}
AB={'d5':[('regnen',-41)],'e3:13':GN,'j9:16':NACHT}
ART=dict(wellen=wellen,wind=wind,night=night,birds=birds,crowd=crowd,viele=viele,feuer=feuer,diesel=diesel,unter=unter,raum=raum,heim=heim,regnen=regnen)
_t=[x['t0'] for x in SL]+[END]; _run={}; _vor=[]
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    q_=AB.get(s_['at'],ORT.get(s_['bg'],[]) if s_.get('bg') else ([] if s_['t0']>at('l6>6') else _vor)); _vor=q_; w_=set(q_)
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
