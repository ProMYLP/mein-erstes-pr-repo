# ================= Musik je Szene (alles selbst komponiert) =================
O=-26.5; ph=lambda bpm,beats: beats*60/bpm
# h: aufwachen, Loewe, Boss
music('boss',s('h1:6')+.05,s('h3')+.25,0,O,.02,.2); music('lauer',s('h3')+.15,s('h4:12')+.5,0,O+1.5,.3,.5)
music('boss',s('h5')-.05,s('h6:5')+.02,ph(104,16),O,.05,.08); music('boss',s('h7')+.02,s('h8')+.1,ph(104,32),O,.03,.25); music('lauer',s('h8')-.05,s('h9')+.25,ph(80,32),O+.5,.4,.6)
# a: Willkommen, die Familie
music('boss',s('h9')+.0,s('a5')+.15,ph(104,48),O,.03,.35); music('lauer',s('a5')-.1,s('a5:14')+.0,ph(80,8),O+1,.3,.05); music('boss',s('a6')+.02,w('a11',2)+.1,ph(104,96),O,.03,.7)
# b: Kleidung
music('boss',s('a13:9')+.35,s('b7')-.0,ph(104,64),O,.03,.12); music('mode',s('b7')+.0,s('b8')+.02,0,O+5,.01,.06); music('boss',s('b8')+.1,s('c1')+.1,ph(104,192),O,.05,.3)
# c: Jagd, Beleidigungen, Brei
music('jagd',s('c1')+.05,s('c4>.12'),0,O+.5,.02,.03); music('jagd',s('c6')+.02,s('c7:16')+.2,ph(132,64),O+.5,.03,.25)
music('essen',s('c8:12')-.05,s('c11:15')+.02,0,O+1,.03,.06); music('feuer',s('c12')-.1,s('c13')+.2,ph(72,16),O+1.5,.4,.4)
music('essen',s('c13')+.05,[x for x in L['d6']['w'] if x[0].startswith('But')][0][1]-.05,ph(92,64),O+.5,.05,1.1); music('perlen',s('d7')-.3,s('e1')-.1,0,O+2.5,.4,1.6)
# e: Nacht, Geschichten, die Scheibe
music('feuer',s('e1')+.2,s('e6:18')-.03,ph(72,48),O+1.5,1.,.12); music('boss',s('e8')+.0,s('e9')+.2,ph(104,80),O,.03,.4); music('feuer',s('e9')-.2,s('f1')-.1,ph(72,112),O+1.5,.5,.6)
# f: Schlaf, Wolf, Loewe
music('feuer',s('f1')+.05,s('f3')+.2,ph(72,144),O+1,.1,.5); music('essen',s('f3')+.02,s('f5')+.05,ph(92,16),O,.05,.12)
music('lauer',s('f5')-.05,s('f7')+.03,0,O+2,.3,.05); music('warm',s('f7:4')+.1,s('f9')+.15,0,O+1.5,.4,.25); music('lauer',s('f9')-.05,s('f10-.72'),ph(80,16),O+2.5,.15,.03); music('boss',s('f11-.75')+.3,s('g1')-.3,ph(104,16),O,.05,.5)
# g: es geht aufwaerts, Mama, Mammut
music('boss',s('g1')-.05,s('g3:11')-.02,ph(104,112),O,.03,.05); music('boss',s('g4')+.0,s('g5:16')-.1,ph(104,144),O,.03,.2); music('warm',s('g5:16')-.15,s('g7')+.1,ph(66,16),O+2,.3,.8); music('mammut',s('g8')-.9,s('i1')-.05,ph(60,6),O+4,1.2,1.8)
# i: Hunger, Sturm, die Hand
music('hunger',s('i1')+.1,s('i4')+.3,0,O+2.5,1.,1.2); music('sturm',s('i4')+.4,w('i9',20)+.75,ph(100,48),O+2.5,1.5,.8); music('sturm',s('i11')-.3,w('i11',8)+.02,ph(100,128),O+1.5,.8,.04)
music('warm',s('i13>.35')+.35,s('i16')+.1,ph(66,32),O+3.5,.5,1.2); music('perlen',s('i18')+.0,s('j1')+.3,ph(58,16),O+3,.4,1.2)
# j: die Hoehle
music('warm',s('j1')-.2,s('j2')+.4,ph(66,64),O+1.5,1.,1.5); music('hoehle',s('j2')-.1,s('k1')+.2,ph(60,32),O+4,1.5,2.2)
# k: was wirklich war
music('boss',s('k1:9')-.05,w('k2',1)-.05,0,O+.5,.3,.02); music('echt',s('k3')-.05,s('l2')+.1,ph(72,16),O+2.5,.3,1.6)
# l: die ganze Familie; der Takt sitzt auf "You are the end of the longest winning streak"
T4=s('l4')+.32; o=lambda t: ph(104,32)+t-T4; TS=T4+ph(104,56)
for a,b,g,fi,fo in ((s('l2')+.3,T4-.02,O-.5,.5,.1),(T4-.02,s('l5')+.2,O+3,.02,.5),(s('l5')-.1,s('l8')+.1,O,.4,.3),(s('l8')-.1,TS+.05,O+2,.3,.08)): music('ahnen',a,b,o(a),g,fi,fo)
music('schluss',TS,END,0,O+1.5,.02,.8)
