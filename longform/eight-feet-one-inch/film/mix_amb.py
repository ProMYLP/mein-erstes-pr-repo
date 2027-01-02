# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch; gezeichnete Bilder behalten den Klang davor.
import mixlib as ML; ML.AMB=9.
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
IN=[('raum',-54)]; NACHT=[('heim',-52),('night',-51),('eule_',-35)]; TAG=[('raum',-54),('birds',-58)]; DRAU=[('birds',-49)]; ABD=[('raum',-54),('heim',-57)]
ORT={'eingang':IN,'v_hand':IN,'kueche':TAG,'wohn':TAG,'wohn_nacht':[('raum',-54),('heim',-55)],'wohn_gold':ABD,'gasse':NACHT,'fenster':NACHT,'v_1776':[('raum',-53)],'v_schale':[('birds',-50),('wasser',-50)],'v_motte':NACHT,'schulweg':[('birds',-49),('kinder',-56)],'gefrier':[('wind',-51),('raum',-53)],
 'zimmer':TAG,'puppe':[('raum',-54)],'bauch':[('tropf_',-33),('raum',-50)],'tuer':[('night',-49),('heim',-53)]}
ART=dict(wind=wind,night=night,birds=birds,crowd=crowd,raum=raum,heim=heim,wasser=wasser,regen_=regen_,kinder=kinder,feuer_=feuer_,eule_=eule_,tropf_=tropf_,meer_=meer_)
ABEND=[(at('f1')-.3,at('f4')-.25),(at('g5')-.2,at('i1')-.25)]      # abends Grillen statt Voegel
LEISE=[(at('a1:22')-.05,at('a2')+1.),(at('a3')-.1,at('a4')-.3),(at('d2:14')-.05,at('d3')-.1),(at('f6')-.1,at('f7')-.15),(at('h3:14')-.05,at('h6')-.1),(at('h6:13'),at('h7:3')),(at('j1:7')+1.2,at('j2')-.1),(at('k3')-.1,at('k4')-.1),(at('l3')-.1,at('l5')-.3),(at('l9')-.15,at('l10')-.1),(at('m4:12')-.05,at('m5')-.1)]      # hier haelt die Welt die Luft an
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
