# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('wald7',0,at('z1>.10'),ph(108,0),O+.8,.02,.12); music('regel7',at('b5')-.10,at('b7>.18'),0,O+.6,.03,.15); music('regelb7',at('z2')-.05,at('z2:6')-.12,0,O+.6,.03,.05)
music('wald7',at('z3')-.10,at('d1')-.10,ph(108,16),O+.8,.06,.12); music('kappa7',at('d1')-.05,at('d5')-.10,0,O+1.0,.06,.10); music('kappa7',at('d9')-.12,at('e1')-.10,ph(104,32),O+1.0,.05,.20)
music('huepf7',at('e1')-.05,at('e1:20')-.08,0,O+1.0,.05,.10); music('huepf7',at('e6')-.15,at('e6:4')-.05,ph(96,16),O+.9,.05,.03); music('huepf7',at('e7:2')-.10,at('e8')-.05,ph(96,40),O+.7,.03,.12); music('regel7',at('e8:4')-.10,at('z4')-.12,ph(150,3),O+1.2,.15,.15)
music('wald7',at('z4')-.08,at('z4:5')-.10,ph(108,64),O+.8,.05,.06); music('regel7',at('z4:5')-.05,END,ph(150,3),O+.7,.03,.9)
