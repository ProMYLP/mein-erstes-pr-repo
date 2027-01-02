# ================= Musik je Szene (alles selbst komponiert, musik7.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: auf Zehenspitzen durch den Wald; "And she never told you." ohne Musik; der Mann mit dem Sack: vier tiefe Toene
music('wald7',.0,at('a4:16')-.10,ph(108,0),O+1.4,.02,.06); music('sack7',at('a5')-.35,at('a5>.12'),0,O+2.6,.5,.10)
# b: Omas Regeln: jedes "Because I said so" ist still; "one song" = nur ihre Floete; der Hubschrauber; "Not yet."
music('regel7',at('b1')-.12,at('b4')-.18,0,O+1.2,.03,.06); music('regel7',at('b4>.12'),at('b8')-.20,ph(150,3),O+1.0,.03,.06); music('regelb7',at('b8')-.15,at('b9')-.35,0,O+.8,.03,.25); music('regelb7',at('b10')-.20,at('b10:12')-.10,0,O+.8,.04,.10); music('regelb7',at('b12')-.20,at('b13:14')-.10,ph(158,15),O+.8,.04,.04)
music('nacht7',at('b14:10')+.30,at('b16>.10'),0,O+3.6,.3,.5)
# c: Oma liegt auf dem Boden; der rote Mantel; zum ersten Mal hoerst du nicht auf sie
music('sorge7',at('c1:7')-.10,at('c3')-.40,0,O+3.6,.3,.5); music('mantel7',at('c3')-.35,at('d1')-.65,0,O+2.0,.2,.9)
# d: der gruene Herr; das Wasser laeuft aus (still); die Gurke
music('kappa7',at('d1:3')-.15,at('d5')-.25,0,O+2.0,.3,.12); music('kappa7',at('d7')-.25,at('e1')-.75,ph(104,32),O+2.0,.05,.9)
# e: huepf. huepf.; Luft anhalten (still); der gelbe Zettel
music('huepf7',at('e1:3')-.10,at('e3')-.20,0,O+1.8,.05,.06); music('huepf7',at('e5')-.20,at('e7')-.10,ph(96,16),O+1.4,.05,.05); music('huepf7',at('e8')-.30,at('f1')-.70,ph(96,40),O+.8,.03,.5)
# f: der Reiter kommt; "a deep breath"; der Knopf (still); ein Pferd geht rueckwaerts
music('reiter7',at('f1:2')-.10,at('f3:12')-.10,0,O+2.6,.15,.05); music('zurueck7',at('f5')-.05,at('g1')-.80,0,O+2.2,.02,.6)
# g: sie singt; ihre Floete; Orpheus; zweite Strophe; im Boot spielt dasselbe Lied
music('sirene7',at('g1:3')-.20,at('g3:3')-.05,0,O+1.6,.5,.25); music('orph7',at('g5')-.30,at('g6')-.10,0,O+3.2,.1,.35); music('boot7',at('g10')-.20,at('h1')-.70,0,O+2.6,.2,.8)
# h: die Huette auf Huehnerbeinen; sie mischt sie; elf Minuten; "Rose."; die Huette rennt weg
music('yaga7',at('h1:3')-.10,at('h3:14')-.10,0,O+1.6,.05,.10); music('misch7',at('h3:14')-.05,at('h4')-.30,0,O+4.0,.2,.3); music('sortier7',at('h4>.10'),at('h6')-.45,0,O+1.4,.03,.25); music('misch7',at('h6')-.30,at('h7')-.15,ph(54,4),O+4.0,.3,.10); music('sortier7',at('h8')-.10,at('i1')-.60,ph(176,48),O+1.8,.03,.5)
# i: der Troll; jedes "Why?" allein; Augen im Dunkeln; "Sit."; er weiss nicht, warum
music('troll7',at('i1')-.25,at('i3')-.12,0,O+3.0,.05,.10); music('troll7',at('i4')-.10,at('i5')-.12,ph(58,8),O+3.0,.03,.08); music('troll7',at('i6')-.10,at('i7')-.12,ph(58,16),O+2.6,.03,.08); music('troll7',at('i8:5')-.20,at('i9')-.35,ph(58,24),O+.6,.3,.4); music('wolf7',at('i9:5')-.10,at('i10')-.15,0,O+3.0,.03,.03); music('sitz7',at('i11')-.15,at('j1')-.75,0,O+1.8,.03,.5)
# j: ein sehr hoeflicher Arzt; der Wald ist still; er fragt immer
music('doktor7',at('j1')-.45,at('j2')-.45,0,O+2.2,.2,.35); music('wald7',at('j2')-.25,at('j2:8')-.10,ph(108,64),O-1.2,.2,.3); music('doktor7',at('j3')-.35,at('k1')-.80,ph(138,24),O+1.8,.1,.7)
# k: warm; einundsechzig Magnete; das Buch
music('sofa7',at('k1')-.45,at('k3')-.25,0,O+2.2,.3,.4); music('magnet7',at('k3')-.15,at('k5')-.20,0,O+4.4,.4,.7); music('magnet7',at('k6')-.20,at('k7')-.10,ph(66,32),O+3.8,.3,.4); music('buch7',at('k7')-.05,at('l1')-.70,0,O+4.4,.15,1.0)
# l: Theo: das Lied kommt aus einer Spieluhr; Schritte auf der Treppe; das leere Bett; sie ist nie weggezogen; der Mann mit dem Sack; die anderen Omas
music('theo7',at('l1')-.60,at('l2:4')-.10,0,O+3.2,.3,.6); music('sack7',at('l2:4')-.05,at('l2:23')-.10,0,O+2.8,.6,.15); music('leer7',at('l3')-.40,at('l4')-.35,0,O+4.6,.5,.6); music('warten7',at('l4')-.25,at('l5')-.35,0,O+3.8,.3,.5); music('sack7',at('l5')-.25,at('l6')-.35,ph(56,8),O+2.4,.3,.5); music('reise7',at('l7')-.12,at('l8:23')-.10,0,O+1.8,.03,.08); music('warten7',at('l9')-.30,at('m1')-.70,ph(60,8),O+3.6,.4,.9)
# m: die Frage; die Tasse bleibt stehen; die Treppe knarrt (still); jetzt hast du Angst
music('frage7',at('m1')-.40,at('m4')-1.70,0,O+3.6,.5,.12); music('sack7',at('m5')-.30,at('n1')-.60,ph(56,16),O+3.0,.5,.7)
# n: der Mann mit dem Sack; alles richtig gemacht; er sieht dich nicht an (still); es war immer sie
music('mann7',at('n1')-.40,at('n3')-.30,0,O+3.2,.4,.12); music('mann7',at('n4')-.25,at('n6')-.35,ph(56,24),O+3.0,.2,.12); music('warten7',at('n7')-.35,at('n10')-.40,0,O+4.0,.5,.6); music('mann7',at('n10')-.20,at('o1')-.90,ph(56,32),O+3.0,.3,1.0)
# o: zwei kleine Schuhe; "and you do it anyway"; der dunkelste Ort der Welt; Haende; das Seil; ein Oma-Knoten
music('leer7',at('o1')-.40,at('o2:9')-.30,0,O+4.4,.5,.6); music('mut7',at('o2:9')-.20,at('o5')-1.15,0,O+4.2,.3,.6); music('dunkel7',at('o5')-.60,at('o7')-.25,0,O+3.6,.8,.8); music('haende7',at('o7')-.20,at('o8')-.20,0,O+4.6,.3,.7); music('knotenq7',at('o8')-.15,at('o9')-.30,0,O+3.6,.4,.15); music('knoten7',at('o10>.05'),at('p1')-.05,0,O+3.8,.01,.15)
# p: dreihundertelf Kinder; er riecht nichts; vier Fuss zehn; "In." (still); er weiss nicht, warum; der Knoten
music('raus7',at('p1')-.05,at('p3')-.35,0,O+3.0,.05,.45); music('mann7',at('p3')-.20,at('p3:15')-.10,ph(56,24),O+1.2,.2,.10); music('steht7',at('p4')-.20,at('p5')-.40,0,O+3.6,.2,.08); music('sitz7',at('p6')-.10,at('p7')-.15,0,O+1.8,.03,.15); music('knoten7',at('p7')-.10,at('q1')-.95,ph(104,16),O+3.0,.03,.9)
# q: ein kleiner Junge sucht jemanden; die Decke, wie immer bei Sturm
music('bruder7',at('q1')-.60,at('q3')-.20,0,O+4.4,.6,.8); music('bruder7',at('q3:7')-.20,at('q4')-.25,ph(58,12),O+3.8,.5,.5); music('decke7',at('q4')-.15,at('r1')-1.10,0,O+4.8,.4,1.2)
# r: niemand wartet auf sie; einundsechzig Briefe; neun Busse voller Omas; jedes Kind hat eine Oma
music('leer7',at('r1')-.70,at('r2')-.30,0,O+4.2,.6,.5); music('brief7',at('r2')-.20,at('r3')-.15,0,O+3.2,.2,.15); music('busse7',at('r3')-.10,at('r5')-.35,0,O+2.2,.04,.6); music('theos7',at('r5')-.25,at('s1')-.90,0,O+3.6,.3,1.0)
# s: was aus allen wurde; zwei Woerter streichen, eins schreiben; Schuhe neben das Bett; "Why?" (still); Schluss
music('rund7',at('s1')-.60,at('s4')-.40,0,O+1.4,.2,.45); music('bereit7',at('s4')-.25,at('s6')-.35,0,O+4.4,.4,.7); music('theos7',at('s6')-.25,at('s9')-.30,0,O+3.6,.4,.4); music('ende7',at('s11>.18'),END-.10,0,O+3.0,.02,.8)
