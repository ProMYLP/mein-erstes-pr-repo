# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('amt4',0,at('v1:11')-.06,0,O+.5,.02,.04); music('acht',at('v1:13')+.20,at('g4')-.12,0,O+.4,.03,.15)
music('marschleer',at('g4')-.10,at('g5')-.10,0,O+.5,.05,.20); music('dunkel4',at('g5')-.05,at('g6')-.35,0,O+1.6,.10,.20); music('marschvoll',at('g6')+.05,at('g6>.08'),0,O+.3,.05,.08); music('sieg4',at('g7')-.06,at('g8')-.10,0,O+.6,.02,.20)
music('besterTag',at('v2')-.05,at('v2:3')+.12,0,O+.2,.04,.04); music('besterTag',at('v2:7')-.05,at('g9:11')-.06,ph(120,8),O+.3,.10,.06); music('haeme',at('g9:15')-.05,at('g9>.35'),0,O+2.4,.12,.5)
music('vier',at('h1')-.25,at('h2')-.10,ph(62,1),O+2.6,.25,.30); music('leer4',at('h4')-.20,at('v3:13')-.12,0,O+2.6,.3,.35); music('marschvoll',at('v3:13')-.05,END,0,O+.6,.03,.9)
