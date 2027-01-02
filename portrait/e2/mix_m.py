# Musik je Szene (Stuecke aus dem Film, selbst komponiert)
O=-19.6; ph=lambda bpm,beats: beats*60/bpm
music('fenster',0,at('e3:4')-.02,0,O+2.5,.01,.03); music('fenster',at('e3>.22'),at('m2')-.05,ph(54,28),O+2.5,.15,.12)
music('limo',at('m2')-.04,at('m2:8')-.05,0,O+.5,.02,.12); music('einsam',at('m2:8')-.08,at('m2:21')-.04,ph(104,48),O+1.5,.05,.08); music('thema1',at('m2>.25'),at('c7:6')-.05,ph(70,16),O+2,.05,.12)
music('koto',at('c7:6')-.05,at('d5:6')-.12,0,O+1.5,.03,.2); music('wiege',at('d5:6')-.12,at('m3')-.05,0,O+3,.1,.2); music('limo',at('m3')-.04,at('m3>.25'),ph(126,48),O+.5,.02,.3)
music('fenster',at('e5')-.15,at('e7>.55'),ph(54,28),O+2.5,.3,.5); music('fenster',at('e8')-.2,at('m5:5')-.02,ph(54,64),O+2.5,.4,.1); music('limo',at('m5:5')-.03,END,ph(126,64),O+1,.02,1.1)
