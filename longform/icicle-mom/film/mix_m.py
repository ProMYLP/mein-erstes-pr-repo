# ================= Musik je Szene (alles selbst komponiert, music.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: Einstieg. Erst gruselig, dann frech; Zeitlupe ist still
music('fenster',.0,at('a2')-.05,ph(54,8),O+3.5,.02,.12); music('limo',at('a2')-.05,at('a4>')+.15,0,O+.5,.02,.35); music('spann',at('a5')-.5,at('a5>.95'),ph(90,24),O+3,.3,.02); music('limo',at('a6')-.05,at('a6>.05'),ph(126,16),O+1,.02,.12)
# b: Regeln
music('regeln',at('b1')-.15,at('b4:4'),0,O,.04,.12); music('spann',at('b4:4')-.02,at('b5')-.1,ph(90,28),O+2.5,.05,.25); music('regeln',at('b5')-.08,at('b5>.7'),ph(112,64),O,.04,1.1)
# c: Papa und der Eiszapfen
music('einsam',at('c1')-.2,at('c2')-.05,0,O+.5,.4,.1); music('einsam',at('c2')-.1,at('c4>.1'),ph(104,48),O+1,.05,.5); music('geist',at('c5>.9'),at('c6>.1'),0,O+2.5,.5,.5); music('thema1',at('c6>.15'),at('c8')-.05,ph(70,16),O+2,.05,.6)
music('koto',at('c8')+1.0,at('c9:28'),0,O+1,.05,.6); music('geist',at('c9:28')-.05,at('c9>.35'),ph(58,16),O+2.5,.4,.4); music('limo',at('c10')-.05,at('c11:9')-.05,ph(126,48),O,.05,.12); music('jagd',at('c12:6')-.2,at('c12:16')+.05,ph(168,32),O+.5,.05,.12)
music('thema1',at('c13')-.2,at('c13:18'),0,O+1.5,.5,.35); music('thema2',at('c13>.35'),at('c14>.85'),ph(70,16),O+2.5,.1,.9)
# d: der beste Winter, dann zehn Sekunden
music('winter',at('d1')-.25,at('d4')-.02,ph(148,20),O+.5,.05,.12); music('limo',at('d4')-.05,at('d5')-.2,ph(126,64),O,.04,.5); music('wiege',at('d5')-.15,at('d6>1.1'),0,O+3,.3,1.1)
# e: die Frau am Fenster
music('fenster',at('e1')-.4,at('e3:4')-.02,0,O+3.5,.8,.03); music('fenster',at('e3>.9'),at('e7>.75'),ph(54,28),O+3,.8,.8); music('fenster',at('e8')-.2,at('e8>1.0'),ph(54,64),O+3,.4,1.)
# f: Fruehling
music('fruehling',at('f1')-.35,at('f6:15')+.05,0,O+1.5,.5,.35)
# g: Juli, Stromausfall, Rennen
music('hitze',at('g1')-.3,at('g2:20'),0,O+.5,.5,.02); music('spann',at('g4')+.35,at('g5:9')-.05,ph(90,24),O+2.5,.1,.05); music('jagd',at('g5:9')-.08,at('g6:7')+.02,ph(168,28),O+1,.02,.04)
music('limo',at('g6:10')-.05,at('g6:26')+.1,ph(126,16),O+.5,.05,.2); music('jagd',at('g7')-.1,at('g7:9')-.02,ph(168,96),O+1,.03,.05); music('jagd',at('g8')-.1,at('g8:4')-.03,ph(168,160),O+1,.03,.03); music('hitze',at('g8:4')+.05,at('g8>.5'),ph(86,16),O+1.5,.05,.4)
music('spann',at('g9')-.1,at('g9>.6'),0,O+2.5,.3,.5); music('limo',at('g12')-.05,at('g12:18')-.03,ph(126,64),O+.5,.05,.05); music('flucht',at('g13')-.12,at('g14:7')+.1,0,O+1,.02,.5); music('berg',at('g14:7')-.2,at('h1:2')+.05,0,O+2.5,.7,.1)
# h: der Berg
music('berg',at('h1:8')-.1,at('h1>.6'),ph(84,32),O+2.5,.1,.6); music('yuki',at('h2')-.2,at('h7>.7'),0,O+2.5,.8,1.1); music('opfer',at('h8>.25'),at('i1')-.25,0,O+4,.05,1.6)
# i: Winter ohne Mama
music('leer',at('i1')+.2,at('i5')-.35,0,O+2.5,.6,.7); music('sturm',at('i5')-.25,at('i6:6'),0,O+2,.7,.12); music('wiege',at('i7')+.25,at('i9>.3'),0,O+3.5,.6,.25); music('opfer',at('i10>.15'),at('j1')-.15,ph(56,16),O+4.5,.3,1.9)
# j: der Morgen
music('still',at('j1')-.1,at('j5:11'),0,O+3,.6,.8); music('hoffnung',at('j5>.35'),at('j8:9'),ph(100,24),O+1.5,.1,.5); music('thema2',at('j10')-.12,at('j12')-.05,ph(70,16),O+2.5,.15,.15); music('thema3',at('j12')-.2,at('k1')-.25,ph(68,16),O+4,.15,1.3)
# k: neue Familie, neuer Sommer, keine Eiswuerfel
music('schluss',at('k1')-.15,at('k3')-.05,ph(116,32),O+1,.03,.15); music('limo',at('k3')-.08,at('k4')-.45,ph(126,16),O+1,.03,.06); music('ende',at('k4>.55'),END,0,O+3.5,.01,1.)
