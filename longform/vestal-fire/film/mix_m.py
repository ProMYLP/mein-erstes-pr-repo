# ================= Musik je Szene (alles selbst komponiert) =================
O=-26.5; ph=lambda bpm,beats: beats*60/bpm
# h: Einstieg
music('rom',.1,s('h2:12')+.15,0,O-.5,.6,.25); music('nacht',s('h2:12')+.0,s('h3')+.15,ph(66,16),O+2,.3,.3); music('rom',s('h3')-.05,s('h5')+.2,ph(108,32),O,.04,.6)
music('nacht',s('h6')-.2,s('h9')+.15,0,O+3,.8,.4); music('jahre',s('h9')+.0,s('a1')-.1,ph(92,32),O,.05,.4)
# a: Gans und Losung
music('jahre',s('a1')-.3,s('a2')+.05,ph(92,64),O,.4,.06); music('pomp',s('a2')+.0,s('a2:8')+.05,0,O+3,.01,.12); music('rom',s('a2:8')+.1,s('a3:6')+.1,ph(108,96),O,.05,.3); music('nacht',s('a3:6')-.05,s('a3:34')+.02,ph(66,32),O+2.5,.2,.03)
music('pomp',w('a3',37)-.05,s('a4:16')+.1,ph(104,32),O+1.5,.02,.3); music('prozess',s('a4:16')+.0,s('a6')+.1,ph(100,96),O,.2,.5)
music('aufgabe',s('a6')-.05,s('a7:13')+.05,0,O,.05,.1); music('pomp',s('a7:13')-.02,s('a8')+.1,ph(104,64),O+1,.02,.3); music('prozess',s('a8')+.0,s('a9')+.3,ph(100,0),O+1,.05,.3)
music('rom',s('a10')-.02,s('a11')+.1,ph(108,64),O+1,.02,.4); music('wache1',s('a11')-.1,s('a13')+.1,0,O+2,.8,.5); music('aufgabe',s('a13')+.0,s('b1')+.0,ph(124,64),O,.03,.5)
# b: das neue Zuhause
music('rom',s('b1')-.2,s('b2:3')+.05,ph(108,96),O,.3,.12); music('aufgabe',s('b2:3')+.05,s('b3')+.05,ph(124,192),O,.03,.2); music('prozess',s('b3')-.05,s('b4')+.1,ph(100,32),O,.3,.4)
music('jahre',s('b4')-.05,s('b6')+.1,ph(92,0),O,.05,.4); music('prozess',s('b6')-.1,s('b7:13')+.05,ph(100,64),O+1,.4,.15); music('jahre',s('b7:13')+.0,w('b7',21)+.15,ph(92,96),O,.1,.08); music('nacht',s('b8')-.1,s('c1')+.0,ph(66,48),O+3,.5,.8)
# c: Aufgaben
music('aufgabe',s('c1')-.2,s('c8')+.1,ph(124,0),O,.2,.6); music('grab',s('c8')-.1,s('c10')+.1,0,O+2,.6,.4); music('aufgabe',s('c11')-.02,s('c12')+.05,ph(124,128),O,.03,.3); music('rom',s('c12')+.0,s('d1')-.1,ph(108,160),O,.05,.5)
# d: Vorteile
music('pomp',s('d1')-.2,s('d4:13')+.05,0,O+1,.2,.1); music('prozess',s('d4:19')-.02,s('d5:16')+.05,ph(100,16),O+.5,.05,.1); music('pomp',w('d5',24)-.05,s('d6')+.05,ph(104,64),O+1.5,.02,.15); music('rom',s('d6')+.0,s('d9')+.1,ph(108,32),O,.03,.4)
music('prozess',s('d9')+.0,s('d10:5')+.05,ph(100,96),O+1,.4,.12); music('aufgabe',s('d10:5')+.0,s('d11')+.05,ph(124,64),O,.03,.1); music('rom',s('d11')+.0,e('d11')+.35,ph(108,128),O,.02,.25)
# e: die Nacht
music('nacht',s('e1')-.3,s('e3')+.2,0,O+3,1.,.5); music('nacht',s('e4')-.05,s('e6')-.1,ph(66,32),O+3.5,.3,.5); music('grab',s('e6')+.1,s('e9')-.2,ph(56,12),O+3,1.,1.4)
music('wache2',s('e10:2')+.05,s('f1')-.1,ph(74,12),O+3.5,.02,2.2)
# f: Jahre, Caesar, die Tuer
music('jahre',s('f1')-.3,s('f3')+.1,ph(92,32),O,.6,.4); music('aufgabe',s('f3')-.02,s('f4')+.05,ph(124,64),O,.05,.1); music('prozess',s('f4')+.0,s('f5')+.05,ph(100,48),O,.04,.12); music('pomp',s('f5')-.02,s('f6')-.1,ph(104,0),O+1.5,.02,.6)
music('nacht',s('f6')+.2,w('f6',10)+.05,ph(66,16),O+2.5,.8,.06); music('grab',w('f6',10)+1.2,s('g2')+.1,ph(56,60),O+3,1.4,.8)
# g: die Regel, die Namen
music('prozess',s('g2')-.05,s('g2:11')+.05,ph(100,0),O+.5,.05,.3); music('grab',s('g2:11')+.1,s('g3:10')+.1,ph(56,24),O+2,.8,.5); music('prozess',s('g3:10')-.02,s('g5')+.1,ph(100,96),O+1,.05,.3)
music('tausend',s('g5')-.05,s('g5:22')+.3,ph(72,32),O+2,.1,.5); music('prozess',s('g5:22')+.1,s('g6')+.1,ph(100,192),O+.5,.3,.3); music('nacht',s('g6:16')-.05,s('g8')+.1,ph(66,64),O+3,.2,.6); music('still',s('g8')-.2,s('g10')+.1,0,O+3,.8,.8)
music('grab',s('g10')-.1,s('i1')-.6,ph(56,84),O+3.5,1.2,2.6)
# i: Licinia
music('nacht',s('i1')-.3,s('i2')+.1,ph(66,96),O+2.5,.5,.4); music('prozess',s('i2')-.05,s('i3')+.05,0,O+.5,.05,.2); music('jahre',s('i3')+.0,s('i3:12')+.05,ph(92,64),O+1,.05,.1); music('nacht',s('i3:12')+.0,s('i4')+.1,ph(66,16),O+3,.05,.4)
music('wache1',s('i4')-.1,s('i5')+.1,ph(74,12),O+2,.4,.4); music('aufgabe',s('i5')-.02,s('i7')+.1,ph(124,64),O,.05,.4); music('wache1',s('i7')-.1,s('i8')+.0,ph(74,60),O+2.5,.8,.8)
music('prozess',s('i8')-.1,w('i9',12)+.02,ph(100,32),O+1,.05,.06); music('rom',s('i10')-.05,s('i11')+.05,ph(108,32),O,.05,.15); music('prozess',s('i11')+.0,w('i12',17)-.05,ph(100,144),O+1,.05,.05)
music('pomp',s('i13')+.05,s('i14:3')+.05,ph(104,64),O+2.5,.02,.3); music('rom',s('i14:3')+.0,s('k1')-.6,ph(108,160),O,.05,.9)
# k: frei und die Tasche
music('wache1',s('k1')-.7,s('k3')+.1,0,O+2,1.2,.5); music('aufgabe',s('k3')-.02,s('k4')+.1,ph(124,128),O,.05,.4); music('still',s('k4')-.05,s('k6')+.15,ph(60,16),O+3,.4,.5); music('nacht',s('k6')+.0,s('k7')+.1,ph(66,32),O+3,.3,.4)
music('grab',s('k7')-.05,s('k9:10')+.2,ph(56,12),O+3,.4,.8); music('wache2',s('k9:10')-.1,s('k12')+.1,ph(74,60),O+2.5,.8,.6); music('wache3',s('k12')-.2,s('l1')-.1,ph(72,60),O+3.5,.6,2.)
# l: tausend Jahre
music('tausend',s('l1')-.3,s('l1:26')+.05,ph(72,16),O+3,.6,.3); music('aufgabe',s('l1:26')+.05,s('l2')+.1,ph(124,64),O-1,.1,.4); music('still',s('l2')-.05,w('l3',9)+.1,0,O+3,.4,.15); music('still',w('l3',9)+1.2,s('l6')+.1,ph(60,24),O+3,1.4,.5); music('tausend',s('l6')-.05,s('l6:15')+.1,ph(72,64),O+2.5,.2,.4)
music('grab',s('l6:15')+.1,s('l7')+.05,ph(56,12),O+1,.4,.3); music('wache1',s('l7')-.02,s('l9')+.05,ph(74,36),O+1.5,.3,.3); music('jahre',s('l9')+.0,s('l10')+.0,ph(92,64),O,.1,.5); music('wache3',s('l10')-.15,s('l11')+.1,ph(72,12),O+4,.2,1.2)
music('grab',s('l11')-.1,s('l13')+.1,0,O+2,.5,.4); music('schluss',w('l13',19)-.1,END,0,O+2,.02,1.2); music('aufgabe',s('l13')-.05,w('l13',19)-.08,ph(124,64),O,.1,.05)
