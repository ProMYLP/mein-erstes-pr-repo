# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('acht',0,at('u1>.12'),0,O+.4,.02,.10); music('zehn',at('a2')-.10,at('a4')-.10,0,O+.5,.03,.10); music('zehn',at('a5')-.12,at('a5>.18'),ph(126,32),O+.4,.05,.20)
music('dach4',at('d1')-.22,at('d1>.22'),0,O+.3,.04,.25); music('acht',at('u2')-.05,at('u2:3')+1.0,ph(120,16),O+.3,.03,.03)
music('woche',at('d6')-.12,at('d6:7')-.16,0,O+.3,.04,.10); music('morgen4',at('d6:7')-.12,at('d6:9')-.04,0,O+1.4,.10,.04); music('zehen4',at('d7')-.15,at('d7>.15'),0,O+.3,.05,.15); music('zehen4',at('d8')-.12,at('d8:30')-.04,ph(116,32),O+.3,.05,.05)
music('warten',at('u3')-.20,at('u3>.10') if False else at('u3:12')-.12,0,O+2.2,.25,.30); music('acht',at('u3:12')-.06,END,0,O+.6,.03,.9)
