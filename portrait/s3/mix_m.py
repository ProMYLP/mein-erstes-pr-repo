# Musik (alles selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
music('mitter9',0,at('a1:22')-.05,0,O+1.4,.02,.05); music('such9',at('a1:22')-.03,at('a3')-.10,0,O+1.4,.04,.06)
music('haus9',at('c2')-.12,at('c2>.15'),0,O+1.2,.04,.06); music('samurai9',at('t3')-.10,at('t3:8')-.08,0,O+1.3,.03,.05)
music('herz9',at('t3:8')-.05,at('t4')-.14,0,O+1.5,.05,.10); music('hammer9',at('t4')-.10,at('f1')-.14,0,O+1.3,.04,.10)
music('papaw9',at('f1')-.05,at('f4')-.14,0,O+1.3,.05,.12); music('mamaw9',at('f4')-.05,at('t5')-.14,0,O+1.3,.05,.12)
music('warte9',at('t5')-.08,at('t5:11')-.06,0,O+2.0,.04,.05); music('beidew9',at('t5:11')-.05,at('t5:17')-.08,0,O+1.6,.05,.05)
music('mitter9',at('t5:17')-.05,END,0,O+1.2,.03,.9)
