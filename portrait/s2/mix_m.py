# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
music('papa8',0,at('r4')-.05,0,O+1.4,.02,.06); music('foto8',at('r4')-.03,at('g1')-.10,0,O+1.3,.05,.06)
music('papa8',at('g1')-.08,at('g1>')-.05,0,O+1.2,.03,.04); music('mehl8',at('g3')-.10,at('g3>.25'),0,O+1.3,.03,.10)
music('still8',at('g4')-.30,at('g5')-.10,0,O+3.2,.4,.2); music('papa8',at('g5')-.08,at('r2')-.15,0,O+1.3,.05,.06)
music('foto8',at('r2')-.10,at('g7')-.12,0,O+1.3,.03,.10); music('raetsel8',at('g7')-.05,at('h1')-.10,0,O+1.8,.05,.15)
music('sonntag8',at('h1')-.05,at('r3')-.12,0,O+1.4,.05,.12); music('raetsel8',at('r3')-.05,at('r3:7')-.08,0,O+2.2,.05,.06)
music('papa8',at('r3:7')-.05,END,0,O+1.2,.03,.9)
