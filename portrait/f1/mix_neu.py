# Klaenge, die nur dieser Short braucht (nach mix_abo.py)
SF.update(
 ding=lambda t,v,n: (tt(t,86,-26+v,1.1,0,.2),tt(t+.09,91,-27+v,1.4,0,.2)), fail=lambda t,v,n: mw('x_fail',-20+v,t), traurig=lambda t,v,n: mw('x_seufz',-23+v,t), geige=lambda t,v,n: mw('../../eis/mus/x_geige',-18+v,t),
 fanfare=lambda t,v,n: mw('../../eis/mus/x_held',-19+v,t), glitzer=lambda t,v,n: glanz(t,-29+v,.8,86), mama=lambda t,v,n: oben(t,-20+v), scherben=lambda t,v,n: fenster_(t,-17+v),
 holzkrach=lambda t,v,n: (play(t,impact(1.6,55,.2),-12+v,0,.2,2.),V(125956,-21+v,t+.05,.2,1.0,0,.2),[play(t+.05+i*.075,holzklopf((300,420,260,520,350)[i]),-20+v-i,(-1)**i*.4,.2) for i in range(5)]),
 klingel=lambda t,v,n: (play(t,bell(83,1.7),-21+v,.2,.3),play(t+.40,bell(79,2.4),-21+v,.2,.3)), finger=lambda t,v,n: play(t,reib(.50),-27+v,(-.1,.1)[n%2],.06), finger_kurz=lambda t,v,n: play(t,reib(.28),-27+v,0,.06),
 brett=lambda t,v,n: (play(t,holzklopf(240),-17+v,0,.2),play(t,thud(.35,80),-18+v),play(t+.10,holzklopf(300),-24+v,.1,.2)), grummeln=lambda t,v,n: (play(t,erde(2.2),-18+v,0,.2),play(t+.2,boe(1.8),-26+v,0,.3)),
 knarren=lambda t,v,n: V(125956,-23+v,t,.2,1.7,0,.3,rate=.8,hp=60,fi=.05,fo=.3), lachen_eins=lambda t,v,n: V(395197,-21+v,t,4.70,5.50,.2,.1,fo=.1),
 lachen_alle=lambda t,v,n: (V(416703,-22+v,t,.02,3.0,-.25,.1,fo=.7),V(399089,-24+v,t+.15,.02,2.6,.35,.1,fo=.6),V(395197,-27+v,t+.3,4.70,5.50,.1,.1,fo=.1)))
BD.update(hammern=BD['haemmern'], mama_tief=lambda a,b,v: oben(a,-24+v), nacht_leise=still_, uhr_tick=BD['uhrticken'], menge=lambda a,b,v: bed(399070,a,b,-45+v,off=.1,end=11.7,lp=5000,fi=.3,fo=.4), lachen_leise=lambda a,b,v: (V(416703,-31+v,a,.02,.02+min(b-a,3.2),-.3,.2,fo=.8),V(399089,-33+v,a+.5,.02,.02+min(max(.5,b-a-.4),2.4),.4,.2,fo=.6)))
_creak=lambda t,v: (knarr(t,-29+v,.2,.95,1.25),play(t+.04,thud(.25,95),-25+v))
SF['knarz_zeh']=lambda t,v,n: {3:lambda: zehe(t,84,-21+v),4:lambda: (zehe(t,84,-21+v),zehe(t+.34,79,-21+v)),5:lambda: None,6:lambda: zehe(t,84,-21+v),7:lambda: zehe(t,84,-21+v)}.get(n,lambda: _creak(t,v))()
[zehe(at('d8:30+.05')+i*.11,(79,81,84,86,91)[i],-21) for i in range(5)]
