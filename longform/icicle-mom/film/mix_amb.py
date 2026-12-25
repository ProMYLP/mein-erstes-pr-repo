# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch.
import mixlib as ML; ML.AMB=4.
kuehl=lambda a,b,lv,**k: bed(413566,a,b,lv,hp=70,lp=2200,fi=.3,fo=.3); wind=lambda a,b,lv,**k: bed(407010,a,b,lv,fi=.6,fo=.6); night=lambda a,b,lv,**k: bed(407010,a,b,lv,lp=700,fi=.6,fo=.6); birds=lambda a,b,lv,**k: bed(427085,a,b,lv,hp=900,off=.8,fi=.5,fo=.5); crowd=lambda a,b,lv,**k: bed(421168,a,b,lv,off=.1,end=8.2,lp=4200,fi=.3,fo=.4); zik=lambda a,b,lv,**k: bed(243044,a,b,lv,hp=700,fi=.4,fo=.4); kinderf=lambda a,b,lv,**k: bed(190894,a,b,lv,hp=300,lp=3500,off=3.4,end=19.5,fi=.4,fo=.5); feuer=lambda a,b,lv,**k: bed(418274,a,b,lv,hp=200,fi=.3,fo=.3)
ORT={'kitchen':[('kuehl',-52)],'kitchen_eve':[('kuehl',-52),('night',-52)],'house_snow':[('wind',-44)],'house_day':[('wind',-46)],'house_spring':[('birds',-42)],'living':[('night',-50)],'living_spring':[('birds',-46)],'bedroom':[('night',-46)],'bedroom_storm':[],'bedroom_day':[('birds',-53)],'mountain':[],'market':[('crowd',-44)],'rink':[('crowd',-44)],'rink_melt':[('crowd',-43)],'fish':[('crowd',-46)],'fish_melt':[('crowd',-47)],'school':[('kinderf',-46)],'classroom':[('crowd',-52)],'road':[('wind',-46)],'street':[('kinderf',-45)],'window':[('wind',-46)],'entrance':[('wind',-42)],'eaves':[('wind',-44)],'yard':[('wind',-42)],'snowline':[],'freezer':[('kuehl',-45)],'park':[('zik',-45),('birds',-51)],'garden':[],'table':[('kuehl',-53)],'bedtop':[('night',-50)],'bedtop_day':[('birds',-54)],'bath':[]}
AB={'a2':[('kuehl',-50)],'g1':[],'g1:11':[],'g2':[],'g2:12':[],'g2:17':[],'g3':[],'g3:6':[],'g5':[('zik',-48)],'g5:9':[],'g9':[('zik',-47)],'g10':[('zik',-48)],'g10>.7':[('zik',-48)],'g6':[('crowd',-40)],'k1':[('birds',-46)],'k2':[]}
ART=dict(kuehl=kuehl,wind=wind,night=night,birds=birds,crowd=crowd,zik=zik,kinderf=kinderf,feuer=feuer)
_t=[x['t0'] for x in SL]+[END]; _run={}
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    w_={(n,l) for n,l in AB.get(s_['at'],ORT.get(s_.get('bg'),[]))}
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
