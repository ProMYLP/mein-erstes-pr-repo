# ================= Musik je Szene (alles selbst komponiert, music.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: Einstieg. Alltag mit Mama, dann die Suppe, dann Schluss mit lustig
music('mama',.0,at('a3')-.35,ph(184,8),O+.6,.02,.25); music('suppe',at('a3')-.15,at('a4')-.10,ph(104,8),O+1.4,.04,.05)
# b: zwei Regeln
music('suppe2',at('b1')-.35,at('b2>.35'),ph(84,8),O+2.2,.25,.5); music('angst',at('b3:4')-.25,at('b4>.45'),ph(60,8),O+3.2,.2,.4); music('biss',at('b5')-.25,at('b5>.45'),ph(84,4),O+3.2,.1,.5)
# c: die Meerjungfrau, nichts passiert, zu Fuss durch Japan, Kyoto
music('fest',at('c1')-.45,at('c2')-.10,0,O+1.8,.3,.35); music('hunger',at('c2')-.12,at('c4:21')-.12,ph(112,8),O+.4,.04,.04)
music('nichts',at('c6:7')-.05,at('c7>.35'),0,O+1.,.05,.5); music('wandern',at('c8')-.2,at('c8>.45'),ph(96,16),O+.8,.1,.7)
music('kyoto',at('c9')-.25,at('c9:49')-.10,ph(132,8),O+.3,.05,.06); music('kyoto',at('c10')-.10,at('c10>.55'),ph(132,40),O+.3,.03,.5)
# d: die Kinder, der Bahnhof
music('kinder',at('d1')-.45,at('d3:5')+.10,0,O+3.6,.3,.7); music('regen',at('d3:5')+.05,at('d5>.55'),0,O+3.8,.4,.9)
# e: Alltag, dann der Garten
music('witz',at('e1')-.12,at('e2:15')-.10,0,O-.2,.03,.06); music('witz',at('e3')-.12,at('e3>.45'),ph(176,64),O-.3,.03,.4)
music('baeume',at('e4')-.35,at('e6:12')-.06,ph(76,8),O+2.6,.3,.06); music('tomaten',at('e6>.25'),at('e7>.5'),0,O+.3,.02,.45)
# f: der Baer, das Meer, es klopft
music('baer',at('f1')-.10,at('f1:11')-.12,ph(132,0),O+.4,.02,.10); music('angst',at('f1:11')-.10,at('f1>.8'),0,O+3.2,.15,.6)
music('angst',at('f3')-.10,at('f6>.7'),ph(60,8),O+3.4,.2,.8); music('summen',at('f7:17')-.15,at('f8')-.20,0,O+6.2,.15,.9)
music('schuppe',at('f8')-.10,at('f9>.35'),ph(100,8),O+1.6,.15,.5)
# g: du wirst aelter, sie nicht
music('alter',at('g1')-.25,at('g3:16')-.08,0,O-.1,.1,.05); music('alter',at('g4')-.10,at('g4:9')-.05,ph(186,144),O-.1,.03,.05); music('alter',at('g5')-.12,at('g5:16')-.08,ph(186,96),O-.1,.03,.05); music('alter',at('g5:23')-.08,at('g5>.45'),ph(186,48),O-.1,.03,.4)
music('dose',at('g6')-.30,at('g6:28')-.10,0,O+2.2,.15,.12); music('dose',at('g6:36')-.12,at('g6>.6'),ph(112,36),O+2.2,.05,.7)
# h: der Arzt, die Suppe
music('treppe',at('h1')-.12,at('h1>.45'),0,O+.6,.03,.4); music('herz',at('h2')-.30,at('h3>.7'),0,O+4.2,.4,.8)
music('suppe2',at('h4:8')-.10,at('h5:2')-.10,ph(84,40),O+2.4,.2,.10); music('suppe',at('h5:2')-.08,at('h6>.35'),ph(104,8),O+.8,.02,.4)
music('angst',at('h7')-.10,at('h7:19')-.25,ph(60,24),O+2.6,.2,.6); music('wahrheit',at('h7:19')-.25,at('h10>.8'),0,O+4.,.3,.9)
# i: der Deckel
music('deckel',at('i1')-.45,at('i7>.55'),0,O+3.2,.4,.8)
# j: es klopft wieder.  Pauken bis zur Tuer, dann das Meer
music('angst',at('i8:5')+.10,at('j1:10')-.15,ph(60,8),O+3.4,.2,.4); music('tuer',at('j1:10')-.12,at('j1:24')-.10,ph(92,8),O+2.2,.1,.05); music('tuer',at('j2')-.10,at('j2:14')+.10,ph(92,32),O+3.2,.04,.05)
music('meer',at('j2:14')+.12,at('j4:28')-.10,0,O+5.0,.05,1.2)
music('leid',at('j6')-.30,at('j9')-.15,max(0.,68.-(at('j8')-(at('j6')-.30))),O+5.4,.5,.8); music('dose',at('j9:9')-.12,at('j9>.35'),ph(112,4),O+2.8,.08,.45)
music('biss',at('j10')-.05,at('j10:13')+.05,ph(84,4),O+3.2,.05,.35); music('heim',at('j11')-.25,at('j12>.9'),0,O+4.4,.2,1.)
# k: endlich alt
music('lauf',at('k1:6')-.10,at('k1>.35'),0,O+.6,.03,.3); music('herz',at('k2:7')-.35,at('k2:24')-.10,ph(56,16),O+4.4,.3,.10); music('jubel',at('k3')-.10,at('k3>.45'),0,O+.8,.02,.4)
music('winter',at('k4')-.15,at('k4>.45'),0,O-.2,.05,.5); music('kirsch',at('k5')-.45,at('k6>.9'),ph(96,24),O+3.2,.4,.9)
# l: Tomaten, Kerzen, Suppe
music('ernst',at('l1')-.35,at('l1>.75'),0,O+3.6,.3,.35); music('tomaten',at('l2>.10'),at('l3>.45'),0,O+.5,.02,.4); music('witz',at('l4')-.12,at('l4>.45'),ph(176,128),O-.2,.03,.4)
music('suppe2',at('l5')-.30,at('l5:15')-.12,ph(84,8),O+2.6,.2,.12); music('schluss',at('l6')-.30,at('l6>2.05'),ph(92,4),O+4.4,.2,.45)
music('tusch',at('l6>4.65'),at('l6>14.2'),ph(168,44),O+1.8,.03,.5)
