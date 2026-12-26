# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch.
import mixlib as ML; ML.AMB=4.
@_n
def tiefton(d=8.): t=T(d); return fade(filt(noise(d),'low',150)+.25*np.sin(2*np.pi*47*t)*(.7+.3*np.sin(2*np.pi*.4*t)),.3,.3)
def unter(a,b,lv,**k):      # unter Wasser: dumpfes Rauschen, ab und zu Blasen
    x=tiefton(8.); n=int((b-a)*SR); y=np.tile(x,int(np.ceil(n/len(x))))[:n]; y=fade(y/np.sqrt((y**2).mean()),.25,.25); i=int(a*SR); m=min(n,len(A.b)-i); A.b[i:i+m]+=(y[:m]*db(lv+4)).astype(F)[:,None]; t=a+.3
    while t<b-.6: V(410792,-34,t,.5,1.7,(rs.random()-.5)*.8,fo=.3,rate=.8+.3*rs.random()); t+=1.8+1.8*rs.random()
wellen=lambda a,b,lv,**k: bed(425074,a,b,lv,end=12.4,hp=90,lp=5200,fi=.6,fo=.6); see_=lambda a,b,lv,**k: bed(425072,a,b,lv,end=13.7,hp=120,lp=2600,fi=.6,fo=.6); wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4); viele=lambda a,b,lv,**k: bed(399070,a,b,lv,off=.1,end=11.7,lp=5000,fi=.3,fo=.5); feuer=lambda a,b,lv,**k: bed(418274,a,b,lv,hp=200,fi=.3,fo=.3); diesel=lambda a,b,lv,**k: bed(55025,a,b,lv,lp=900,fi=.4,fo=.4)
UFER=[('see_',-46)]; NACHT=[('see_',-46),('night',-50)]
ORT={'strand':[('wellen',-45),('wind',-50)],'v_ei':[('wellen',-45),('wind',-50)],'strand_nacht':[('wellen',-46),('night',-50)],'strand_morgen':[('wellen',-45),('birds',-52)],'v_ei2':[('wellen',-45),('birds',-52)],'hof':[('birds',-46)],'v_tonne':[('birds',-46)],'stube':[('feuer',-46)],'see':UFER,'see_oben':UFER,'lager':[('wind',-46),('viele',-46)],'v_alle':[('wind',-46),('viele',-44)],'steg_tag':[('see_',-45),('birds',-52)],'v_oma':[('see_',-45),('viele',-46)],'werkbank':[('night',-54)],'tief':[('unter',-40)],'v_warten':NACHT,'v_schieb':NACHT,'v_singen':NACHT,'v_singen2':NACHT,'steg_seite':NACHT,'steg_alt':NACHT,'steg_licht':NACHT,'steg_winter':[('wind',-45)],'dorf':[('birds',-47),('crowd',-51)],'dorf_nacht':[('night',-46)],'saal':[('crowd',-44)],'strasse':[('birds',-49),('wind',-51)],'teich':[('birds',-45)],'hotel':[('crowd',-47)],'jaeger':[('night',-50)],'museum':[('crowd',-49)],'dachboden':[('night',-47)],'laden_aussen':[('birds',-49)],'laden':[('crowd',-47)],'boot':[('diesel',-46),('see_',-50)],'album':[]}
AB={}
ART=dict(wellen=wellen,see_=see_,wind=wind,night=night,birds=birds,crowd=crowd,viele=viele,feuer=feuer,diesel=diesel,unter=unter)
_t=[x['t0'] for x in SL]+[END]; _run={}
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    w_={(n,l) for n,l in AB.get(s_['at'],ORT.get(s_.get('bg'),[]))}
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
