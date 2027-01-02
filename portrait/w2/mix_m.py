# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('sack7',0,at('y1:12')-.05,0,O+1.6,.03,.10); music('theo7',at('l2')-.15,at('l2:4')-.10,0,O+2.0,.2,.4); music('sack7',at('l2:4')-.05,at('l2:23')-.10,0,O+1.6,.5,.12); music('leer7',at('l3')-.20,at('l5')-.20,0,O+2.6,.3,.4)
music('sack7',at('l5')-.15,at('l5>.10'),ph(56,8),O+1.4,.2,.25); music('raus7',at('y2:3')-.05,at('y2>.08'),0,O+.8,.03,.12)
music('mann7',at('n1')-.25,at('n2')-.12,0,O+1.8,.3,.12); music('warten7',at('n2')-.05,at('n3')-.10,0,O+2.2,.2,.25); music('mann7',at('n4')-.15,at('y3:6')-.12,ph(56,24),O+1.8,.2,.12); music('sack7',at('y3:6')-.05,END,ph(56,8),O+1.2,.03,.9)
