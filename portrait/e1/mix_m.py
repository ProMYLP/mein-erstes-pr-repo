# Musik je Szene (Stuecke aus dem Film, selbst komponiert): music(Stueck, von, bis, Einsprung, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('fenster',0,at('a2')-.03,ph(54,8),O+2.5,.01,.1); music('limo',at('a2')-.05,at('a4>')+.12,0,O+.5,.02,.3); music('spann',at('a5')-.4,at('a5>.06'),ph(90,24),O+2.5,.2,.02); music('limo',at('a5>1.04'),at('n1')-.05,ph(126,16),O+.5,.02,.12)
music('limo',at('n1')-.03,at('n1:9')+.1,ph(126,48),O+.5,.02,.12)
music('regeln',at('b1')-.12,at('b4:4'),0,O,.03,.12); music('spann',at('b4:4')-.02,at('b5')-.1,ph(90,28),O+2,.05,.25); music('regeln',at('b5')-.08,at('n3:5')+.02,ph(112,64),O,.04,.05)
music('jagd',at('g5:9')-.08,at('n2')+.0,ph(168,28),O+1,.02,.06); music('spann',at('n2')-.02,at('n2:4')-.0,ph(90,24),O+2,.05,.08); music('limo',at('n2:4')-.03,END,ph(126,64),O+1,.02,1.1)
