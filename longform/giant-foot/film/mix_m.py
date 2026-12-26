# ================= Musik je Szene (alles selbst komponiert, musik4.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: acht Uhr, der Fuss, zehn Minuten
music('acht',.0,at('a1>.18'),0,O+.5,.02,.12); music('zehn',at('a2')-.10,at('a4')-.10,0,O+.6,.03,.10); music('zehn',at('a5')-.22,at('a5>.35'),ph(126,32),O+.4,.05,.35)
music('warten',at('a6')-.30,at('a7>.70'),0,O+4.2,.3,.5)
# b: die alte Geschichte, das billige Haus, die erste Waesche
music('edo4',at('b1')-.60,at('b1:43')-.15,0,O+.5,.05,.12); music('edo4',at('b2')-.12,at('b2:15')-.03,ph(116,32),O+.5,.05,.03); music('edo4',at('b3')-.15,at('b3>.45'),ph(116,64),O+.4,.08,.5)
music('licht',at('b5')-.35,at('b5:29')-.08,0,O+.2,.05,.06); music('acht',at('b6')-.20,at('b6>.12'),0,O+.4,.05,.10)
music('waschen',at('b8:5')-.12,at('b9')-.12,ph(112,2),O+.8,.05,.30); music('nochmal',at('b10')-.35,at('b10>.75'),ph(58,2),O+4.6,.2,.7)
music('waschen',at('b11')-.25,at('b12')-.04,ph(112,26),O+.8,.10,.05)
# c: Mai, ein Baby, die Nudelschuessel
music('spalt4',at('c1')-.35,at('c2')-.10,0,O+3.2,.4,.12); music('findel',at('c2')-.10,at('c3>.35'),0,O+2.6,.10,.40)
music('nudel',at('c5')-.18,at('c5:16')-.06,ph(152,2),O+.6,.04,.05); music('nudel',at('c6')-.15,at('c6>.45'),ph(152,26),O+.6,.05,.45)
# d: Mister Sato, die Versicherung, guten Morgen, die Zehensprache
music('dach4',at('d1')-.42,at('d1>.40'),0,O+.4,.04,.40); music('amt4',at('d2')-.20,at('d2>.12'),0,O+.8,.05,.08); music('amt4',at('d4')-.15,at('d4>.12'),ph(108,16),O+.8,.05,.08)
music('morgen4',at('d6:7')-.12,at('d6:9')-.04,0,O+2.4,.10,.04); music('zehen4',at('d7')-.20,at('d7>.28'),0,O+.4,.05,.25); music('zehen4',at('d8')-.15,at('d8:28')-.06,ph(116,32),O+.4,.05,.06)
# e: was zwischen den Zehen steckt
music('woche',at('e1')-.32,at('e1:27')-.05,0,O+.2,.04,.05); music('woche',at('e3')-.15,at('e3>.42'),ph(144,64),O+.2,.05,.40); music('rache',at('e4')-.20,at('e5')-.12,0,O+1.2,.06,.10)
music('strick',at('e6')-.18,at('e6:18')-.04,ph(156,2),O+.5,.04,.04); music('zirkus4',at('e6:18')-.05,at('e7')-.22,0,O+.2,.02,.20); music('strick',at('e7')-.12,at('e7>.30'),ph(156,14),O+.4,.05,.30)
music('dauerregen',at('e8')-.28,at('e9>.95'),ph(88,1),O+3.4,.3,.9)
# f: Male deine Familie; die Suche; der Kreis
music('schule',at('f1')-.38,at('f1>.22'),0,O+.4,.05,.20); music('schule',at('f2')-.12,at('f2:12')-.06,ph(126,32),O-.2,.05,.06); music('warten',at('f4')-.25,at('f4>.55'),ph(66,11),O+4.0,.25,.6)
music('suche4',at('f5')-.25,at('f7')-.30,0,O+1.2,.10,.12); music('kreis',at('f8')-.28,at('f8>.75'),0,O+3.2,.2,.8)
# g: Sporttag
music('marsch4',at('g1')-.36,at('g1:21')-.08,0,O+.2,.04,.08); music('wisch',at('g2')-.32,at('g3>.80'),ph(80,1),O+4.0,.3,.9); music('marschleer',at('g4')-.36,at('g5')-.22,0,O+.6,.05,.20)
music('dunkel4',at('g5')-.10,at('g6')-.50,0,O+2.6,.10,.20); music('marschvoll',at('g6')+.05,at('g6>.10'),0,O+.4,.05,.08); music('sieg4',at('g7')-.10,at('g8')-.18,0,O+.8,.02,.30)
music('besterTag',at('g9')-.25,at('g9:11')-.06,0,O+.2,.05,.06); music('haeme',at('g9:15')-.10,at('g9>.95'),0,O+3.8,.15,.9)
# h: vier Worte
music('vier',at('h1')-.32,at('h2')-.22,ph(62,1),O+4.4,.3,.5); music('leer4',at('h4')-.28,at('h4>.95'),0,O+4.6,.3,.9)
# i: es ist acht Uhr und nichts passiert
music('acht',at('i1')-.36,at('i1>.18'),0,O+.4,.05,.12); music('dachleer',at('i3')-.30,at('i3>.70'),0,O+3.0,.2,.7); music('warten',at('i4')-.30,at('i5>.50'),0,O+4.4,.3,.8); music('vater',at('i6')-.28,at('i6>.30'),ph(72,1),O+3.6,.3,.35)
# j: alle in einem Lastwagen; der See; der Riese; das Loch
music('fahrt4',at('j1')-.45,at('j1>.42'),0,O+.2,.04,.40); music('spur4',at('j2')-.20,at('j2>.55'),max(0.,ph(104,20)-(at('j2:17')-at('j2')+.20)),O+2.2,.10,.7); music('riese4',at('j3')-.28,at('j3>.45'),0,O+2.6,.2,.6)
music('punkte',at('j4')-.20,at('j5')-.12,0,O+1.4,.08,.12); music('hinkt',at('j6')-.35,at('j6>1.25'),ph(60,2),O+4.4,.3,1.1)
# k: der Berg mit der Socke
music('berg4',at('k1')-.42,at('k3')-.14,0,O+4.0,.4,.14); music('socke4',at('k3')-.06,at('k4>.45'),0,O+3.6,.01,.8); music('tempel4',at('k5')-.12,at('k5>.42'),0,O+3.6,.2,.5)
music('wahrheit4',at('k6')-.30,at('k8>1.05'),ph(60,1),O+4.2,.3,1.); music('spuren',at('k9')-.55,at('k10>1.10'),0,O+2.6,.4,1.1)
# l: 212 Dachdecker, der Korken, zwei Zehen
music('dachleer',at('l1')-.30,at('l1>.25'),ph(66,16),O+2.6,.2,.3); _b=min(132,max(96,48*60/((at('l4')-.85)-(at('l2')-.25)))); _s=at('l4')-.85-ph(_b,48); music('alle212',max(_s,at('l2')-.25),at('l4')-.84,max(0.,at('l2')-.25-_s),O+1.6,.05,.01)
music('korken',at('l5')-.10,at('l5:7')+.25,0,O+.4,.03,.05); music('andenken',at('l5:16')-.10,at('l5>.45'),0,O+.4,.04,.40); music('nochmal',at('l6:9')-.35,at('l6>.42'),ph(58,2),O+5.0,.3,.5)
# m: der Berg steht auf, hinauf, das Gesicht
music('aufsteh',at('m1')-.25,at('m2:16')-.12,0,O+3.6,.1,.7); music('findel',at('m2:16')-.15,at('m2>.42'),ph(92,26),O+3.4,.4,.5); music('hinauf4',at('m3')-.28,at('m3:14')+.02,max(0.,ph(104,16)-(at('m3:14')-at('m3')+.28)),O+3.6,.2,.25)
_b=min(84,max(58,24*60/(at('m6')-at('m3:14')))); _s=at('m6')-ph(_b,24); music('gesicht',max(_s,at('m3:14')-.05),at('m7>.9'),max(0.,at('m3:14')-.05-_s),O+4.0,.3,1.4)
music('dauerregen',at('m8')-.20,at('m8:9')+.40,ph(88,26),O+3.6,.4,.6)
# n: zwei Fuesse
music('achtfroh',at('n1')-.38,at('n1>.18'),0,O+.6,.05,.12); music('froh',at('n5')-.12,at('n5>.55'),ph(184,2),O+.2,.04,.45); music('schlaf',at('n6')-.30,at('n6>.80'),0,O+3.4,.3,.8); music('froh',at('n7')-.15,at('n7>.45'),ph(184,26),O+.2,.05,.40)
music('marschvoll',at('n8')-.20,at('n8>.35'),ph(132,32),O+.3,.05,.30); music('tusch4',at('n9>.98'),at('n9>11.1'),ph(192,24)-.02,O+1.4,.03,.6)
