# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
music('mama8',0,at('s2')-.05,0,O+1.4,.02,.06); music('warte8',at('s2')-.03,at('s2:12')-.05,0,O+3.4,.05,.03)
music('mama8',at('b1')-.10,at('b3:21')-.06,ph(138,16),O+1.0,.03,.06); music('salon8',at('b5')-.10,at('b5:11')-.04,0,O+1.6,.10,.04)
music('mama8',at('s3')-.10,at('s3:9')-.08,ph(138,64),O+1.1,.03,.05); music('held8',at('b6')-.10,at('b6:31')-.05,0,O+1.2,.03,.05); music('schal8',at('b7')-.15,at('s4')-.15,0,O+3.6,.2,.3)
music('papa8',at('s4')-.08,at('s4:14')-.10,0,O+1.2,.03,.10); music('raetsel8',at('e3')-.15,at('s5')-.10,0,O+1.8,.05,.15); music('find8',at('s5')-.05,at('s5:6')-.08,0,O+2.6,.03,.05)
music('mama8',at('s5:6')-.05,END,ph(138,96),O+1.1,.03,.9)
