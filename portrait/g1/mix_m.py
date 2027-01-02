# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('fruh6',0,at('a4:16')-.12,ph(124,4),O+.9,.02,.05); music('wiege6',at('c6')-.25,at('c6:25')+.04,0,O+2.0,.2,.03); music('ferien6',at('c7:4')-.08,at('w1>.12'),ph(126,4),O+.6,.03,.20)
music('katze6',at('e3')-.12,at('e4>.02'),0,O+.6,.04,.03); music('katze6',at('e5')-.10,at('e5>.15'),ph(104,12),O+.6,.03,.03)
music('hand6',at('f2')-.15,at('f2:13')-.15,ph(92,16),O+.9,.04,.06); music('kinder6',at('f2:13')-.12,at('f2:24')-.10,0,O-.4,.05,.05); music('kinder6_d',at('f2:24')-.08,at('a5')-.10,ph(120,int((at('f2:24')-at('f2:13'))*2)),O-.6,.03,.35)
music('gefahr6',at('a5')-.06,at('w2:5')-.10,ph(60,6),O+1.0,.35,.10); music('fruh6',at('w2:5')-.05,END,ph(124,4),O+.7,.03,.9)
