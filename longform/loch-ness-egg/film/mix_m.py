# ================= Musik je Szene (alles selbst komponiert, music.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: Einstieg. Harfe und Floete, dann Gefahr, dann Schleichen, dann ganz leise
music('l_harfe',.0,at('a4')-.12,0,O+3.5,.02,.35); music('gross',at('a4')-.1,at('a4:12')+.55,ph(80,12),O+3.5,.08,.10); music('schleich',at('a5')-.15,at('a5>.25'),ph(104,16),O+2,.04,.5); music('l_klavier',at('a6')-.35,at('a6>.95'),ph(140,6),O+4,.1,.4)
# b: das Dorf, die Kuh, das Ei
music('dorf',at('b1')-.35,at('b1:14'),ph(236,24),O+.5,.05,.15); music('dorf',at('b2')-.12,at('b3:19'),ph(236,96),O,.04,.9)
music('d_kind',at('b4')-.25,at('b4:7')-.05,ph(205,1.2),O+3,.02,.04); music('d_kind',at('b4>.12'),at('b5:5')+.12,ph(205,1.2),O+4,.02,.03)
music('l_uhr',at('b6')-.1,at('b6>.35'),0,O+3.5,.05,.5); music('d_kurz',at('b7:1')-.1,at('b7>.25'),ph(215,1.2),O+4,.02,.05); music('d_kurz',at('b7>1.15'),at('b8')-.12,ph(215,3.),O+4,.02,.1); music('wachs',at('b8')+.55,at('c1')-.45,ph(290,48),O+1.5,.2,.5)
# c: Grosswerden
music('dorf',at('c1')-.25,at('c1:6')+.2,ph(236,48),O,.05,.15); music('wachs',at('c2')-.15,at('c3>.3'),ph(290,48),O+.5,.05,.35); music('l_klavier',at('c4:4')-.25,at('c4>.25'),ph(140,54),O+3.5,.3,.45)
music('see',at('c5')-.15,at('c6>.5'),0,O+2.5,.4,.6); music('jig',at('c7:9')-.1,at('c8>.4'),ph(330,48),O,.04,.5); music('l_abend',at('c9')-.35,at('c10')-.1,ph(160,6),O+3,.3,.35)
# d: die Strasse
music('strasse',at('d1')-.15,at('d3:15'),0,O+.3,.04,.35); music('gross',at('d3:16')-.15,at('d4')-.45,ph(80,8),O+3,.2,.2); music('jig',at('d4')-.08,at('d4>.45'),ph(330,96),O+.5,.02,.3)
music('gross',at('d5:7')-.1,at('d5>.5'),ph(80,20),O+3,.2,.4); music('l_uhr',at('d6')-.2,at('d6>.8'),0,O+4,.1,.7)
# e: Reporter, Geld, der Jaeger, und niemand spielt
music('zirkus',at('e1')-.12,at('e2:4'),0,O-.3,.03,.10); music('zirkus',at('e2:8')-.1,at('e2>.35'),ph(230,64),O-.3,.04,.3); music('jaeger',at('e3:6')-.1,at('e3>.3'),0,O+.5,.06,.4); music('nachtw',at('e4')-.35,at('e5>.7'),0,O+3.5,.4,.8)
# f: vierzig Dudelsaecke, die Buckel, Oma springt
music('buerger',at('f1')-.15,at('f1:15')+.1,0,O+.3,.04,.2); music('oma',at('f4')-.08,at('f4:7')-.1,ph(140,32),O+.5,.02,.12); music('d_vierzig',at('f4:7')-.12,at('f5')-.12,ph(200,14),O+1.,.1,.10)
music('gross',at('f6')-.2,at('f6:19')-.03,ph(80,8),O+3.5,.3,.03); music('oma',at('f7')-.25,at('f7>.05'),0,O+1,.08,.06); music('dorf',at('f8:8')-.1,at('f9>.5'),ph(236,96),O,.05,.5)
# g: der Schirmstaender
music('jaeger',at('g1')-.12,at('g1>.3'),ph(104,32),O+.5,.05,.4); music('schleich',at('g2')-.15,at('g3>.35'),ph(104,16),O+1.5,.04,.4); music('museum',at('g4')-.1,at('g5:5')-.05,0,O+1.5,.05,.05)
music('zirkus',at('g6')-.08,at('g6:4')-.1,ph(230,128),O-.3,.03,.15); music('bus',at('g7')-.1,at('g7>.75'),ph(132,16),O+.5,.04,.6)
# h: der Plan und das Foto
music('plan',at('h1')-.2,at('h1>.35'),0,O+2,.15,.4); music('zug',at('h2')-.12,at('h2:7')-.1,ph(176,32),O+.5,.05,.25); music('plan',at('h3')-.2,at('h4:12'),ph(92,16),O+2,.1,.5); music('bau',at('h5')-.15,at('h5:31'),ph(144,16),O+.3,.04,.05)
music('museum',at('h6:9')-.1,at('h6:20')-.1,ph(76,32),O+1.5,.1,.06); music('zirkus',at('h7')-.1,at('h7>.45'),ph(230,64),O-.2,.03,.5); music('nachtw',at('h8')-.3,at('h8>.75'),ph(56,16),O+3.5,.5,.7)
# i: das letzte Mal
music('l_traurig',at('i1')-.45,at('i5>.6'),0,O+3.5,.4,.7); music('l_abschied',at('i6')-.25,at('i6:14')+.35,ph(132,60),O+4,.25,.6); music('l_warten',at('i8')-.55,at('i8>.45'),0,O+4,.4,.7); music('jig',at('i9:11')-.1,at('i9>.75'),ph(330,144),O+.5,.05,.5)
# j: sechzig Jahre Witz
music('laden',at('j1')-.15,at('j2>.4'),0,O-.2,.04,.4); music('brief',at('j3')-.1,at('j3>.2'),0,O+.3,.04,.3); music('film',at('j4')-.1,at('j4:17')+.35,0,O+1.5,.05,.12); music('l_uhr',at('j4:25')-.2,at('j4>.45'),ph(150,6),O+4,.2,.5)
music('sonar',at('j5')-.15,at('j7:5')-.25,ph(104,16),O+1,.05,.05); music('gross',at('j7:5')-.1,at('j8:1')+.2,ph(80,24),O+3.5,.1,.4); music('buerger',at('j8:11')-.1,at('j8>.3'),ph(100,32),O,.08,.35); music('l_klavier',at('j9')-.2,at('j10>.75'),0,O+4,.3,.8)
# k: niemand schaut mehr hin
music('news',at('k1')-.1,at('k1>.3'),0,O+.3,.03,.35); music('leerl',at('k3')-.35,at('k5>.35'),ph(72,8),O+3.5,.4,.8); music('d_alt',at('k6:14')+.1,at('k7')-.1,ph(168,.6),O+4,.03,.10); music('d_alt',at('k7')-.1,at('k7>.35'),ph(168,9.2),O+2.5,.05,.25)
music('d_alt2',at('k9')-.1,at('k9:12'),ph(150,.6),O+3.5,.05,1.2); music('l_warten',at('k9:12')-.2,at('k10>.2'),0,O+4,.8,1.)
# Wiedersehen
music('l_gross',at('k13')-1.25,at('l1')-.12,0,O+4.5,.35,.25); music('d_gross',at('l1')-.15,at('l2:16')-.05,0,O+3.5,.05,.04)
# l: der Morgen, noch ein Ei
music('l_harfe',at('l3')-.4,at('l4>.3'),0,O+3.5,.4,.8); music('tusch',at('l5>1.95'),at('l5>8.45'),ph(340,48),O+1.5,.03,.12)
