# Umgebung: je Ort feste Klaenge, einzelne Einstellungen abweichend. Gleiche Nachbarn laufen durch.
BG={s_['at']:s_.get('bg') for s_ in SL}
ORT={'temple':[('fire',-41)],'ash':[('night',-46)],'temple_out':[('birds',-43)],'home':[('birds',-42)],'forum':[('crowd',-43),('birds',-48)],'steps':[('crowd',-44),('birds',-48)],'street':[('crowd',-45),('birds',-49)],'arena':[('crowd',-33)],'court':[('crowd',-48)],'atrium':[('brunnen',-49),('birds',-49)],'tree':[('wind',-45),('birds',-47)],'corridor':[('night',-46)],'bedroom_v':[('night',-48)],
 'kitchen':[('fire',-46)],'spring':[('fluss',-40),('birds',-45)],'bridge':[('fluss',-41),('birds',-46)],'secret':[('night',-49)],'night':[('night',-44),('grille',-47)],'rock':[('wind',-43),('grille',-49)],'battle':[('wind',-42),('crowd',-42)],'storm':[('rain',-33),('storm',-39)],'field':[('wind',-41)],'room':[('fire',-49)],'room0':[('fire',-49)],'villa':[('birds',-42)],'gate':[('birds',-43)],'shelf':[('fire',-43)],'ruins':[('birds',-42),('wind',-48)],'sack':[('gross',-33),('crowd',-42)],'hospital':[('summ',-52)],'nursery':[('night',-52)],'steppe':[('wind',-42)]}
NACHT=[('night',-44),('grille',-48)]; REGEN=[('rainlp',-42)]
AB={k:NACHT for k in 'h6 h7 e1 e1:13 e2 e3 e3>.12 e4 e4:6 e5 e5:5 e5:9 e6 e6:8 e8 e8:11 e9 e10 f2:10 k9:10 k9:18 k10 k14 k13 b8 b8:14 g8'.split()}
AB.update({'h1':[('fire',-37)],'h4:1':[('fire',-40)],'h5':[('fire',-40),('grille',-49)],'h5:11':[('fire',-43),('grille',-49)],'h9':[],'h9:17':[],'a2':[],'a3:25':[('wind',-44),('grille',-46)],'a4':[('crowd',-39)],'a4:16':[('wind',-43)],'a10':[('crowd',-40)],'a11':[('birds',-47)],'a12':[('wind',-46)],'b3:14':[('wind',-41),('grille',-47)],'b3:22':[('wind',-46),('grille',-44)],'c2':[('fluss',-41),('birds',-46)],'d5':[('wind',-44),('crowd',-46)],
 'e10:2':[('fire',-33)],'e11':[('fire',-39)],'e11:22':[('fire',-40)],'e12':[('fire',-40)],'e13':[('fire',-40),('grille',-49)],'f6':[('rain',-37),('storm',-40)],'f7':REGEN,'f7:4':REGEN,'f8':REGEN,'g1':REGEN,'g2:11':REGEN,'g3':REGEN,'g2':[('wind',-46)],'g6:16':[('rain',-38)],'g13':[('wind',-40)],'g13:13':[('wind',-42)],'g14':[('wind',-44)],'g15':[('wind',-44)],'g9':[('crowd',-50)],
 'i5':[('grille',-46),('brunnen',-49)],'i5:5':[('grille',-46),('brunnen',-49)],'i7':[('night',-47)],'i8':[('crowd',-41)],'i11':[('gross',-33),('crowd',-45)],'i11:17':[('gross',-34),('crowd',-46)],'k1':[('birds',-43)],'k3':[('birds',-45)],'k4':[('grille',-45),('night',-46)],'k4:10':[('firelp',-50),('grille',-48)],'k5':[('firelp',-50),('grille',-48)],'k5:10':[('firelp',-50),('grille',-48)],'k6':[('firelp',-50),('grille',-48)],'k7':[('fire',-44)],'k12':[('fire',-40),('grille',-49)],
 'l1:19':[('wind',-45)],'l3':[],'l4':[('wind',-42)],'l5':[('wind',-40)],'l6:15':[('wind',-39)],'l9':[],'l10':[('night',-48),('grille',-50)],'l10:13':[('fire',-40),('grille',-49)]})
rainlp=lambda a,b,lv,**k: rain(a,b,lv,lp=900,**k); firelp=lambda a,b,lv,**k: fire(a,b,lv,lp=1800,**k); summ=lambda a,b,lv,**k: _play(a,hum(b-a),lv,0)
ART=dict(fire=fire,birds=birds,crowd=crowd,brunnen=brunnen,fluss=fluss,night=night,grille=grille,wind=wind,storm=storm,rain=rain,gross=gross,rainlp=rainlp,firelp=firelp,summ=summ)
_t=[x['t0'] for x in SL]+[END]; _run={}
def _aus(key,t1):
    a,lv=_run.pop(key); (t1-a>.25) and ART[key[0]](max(0,a-.08),min(END-.2,t1+.08),lv)
for i_,s_ in enumerate(SL):
    w_={(n,l) for n,l in AB.get(s_['at'],ORT.get(s_.get('bg'),[]))}
    for key in [k for k in _run if k not in w_]: _aus(key,_t[i_])
    for key in w_:
        if key not in _run: _run[key]=(_t[i_],key[1])
for key in list(_run): _aus(key,END-1.2)
fire(s('l3'),w('l3',9)+.35,-40,fo=.15); night(w('l3',9)+.2,s('l4'),-43,fi=.8); birds(w('k1',5)-.5,s('k2'),-44); fire(w('l8',6),s('l9'),-42,fi=1.)
