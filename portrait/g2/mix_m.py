# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('beruf6',0,at('g3')-.20,0,O+.8,.02,.12); music('wiege6',at('g6:14')-.20,at('g8')-.25,0,O+2.0,.4,.3); music('hunde6',at('g8')-.12,at('x2>.12'),0,O+.9,.04,.15)
music('zwei6',at('g9')-.15,at('g9:15')-.10,ph(104,32),O+.8,.08,.06); music('hand6',at('g10')-.10,at('g10:19')+.02,ph(92,32),O+.9,.05,.03); music('mama6',at('x4')-.08,at('x4>.05'),ph(104,4),O+.8,.04,.06)
music('kuchen6',at('g12')-.08,at('g12>.20'),ph(150,36),O+.5,.02,.20); music('muede6',at('x5')-.15,at('x5:8')-.12,0,O+2.0,.2,.15); music('beruf6',at('x5:8')-.05,END,0,O+.8,.03,.9)
