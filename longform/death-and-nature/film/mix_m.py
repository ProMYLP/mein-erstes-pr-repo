# ================= Musik je Szene (alles selbst komponiert, musik6.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
TITEL_=at('a5>.22')
# a: Fruehstueck; "Never clap." = Stille; die Gefahr
music('fruh6',.0,at('a4:16')-.12,ph(124,4),O+1.6,.02,.05); music('gefahr6',at('a5')-.15,at('a5>.12'),ph(60,14),O+1.0,.4,.12)
# b: Papa (Fagott, geht nach unten), Mama (Floete, geht nach oben); die Muecke bringt alles zum Schweigen; das Fliessband
music('papa6',at('b1')-.12,at('b3')-.28,0,O+1.0,.05,.22); music('mama6',at('b3')-.24,at('b3:16')-.05,ph(104,4),O+1.4,.04,.04); music('zwei6',at('b4')-.25,at('b5')-.45,0,O+.6,.05,.4)
_q=at('b5:17')-.05; music('qualle6',at('b5')-.35,_q,0,O+3.0,.3,.06); music('qualle6',_q+.12,at('b5:23')-.10,0,O+3.0,.02,.10)
# c: das erste Gruen; der Mann im Mantel; "I'm the next part."; derselbe Strauss; ein Baby, die Uhr bleibt stehen; Urlaub
music('mama6',at('c1')-.35,at('c1:24')-.06,ph(104,36),O+1.0,.1,.05); music('hand6',at('c1:24')+.05,at('c3')-.35,0,O+1.4,.05,.12); music('zwei6',at('c4')-.25,at('c6')-.55,ph(104,32),O+.8,.05,.5)
music('wiege6',at('c6')-.50,at('c6:25')+.12,0,O+3.4,.3,.03); music('ferien6',at('c7:4')-.10,at('d1')-.40,ph(126,4),O+1.0,.03,.35)
# d: alles waechst; nur in deinem Zimmer regnet es (keine Musik)
music('garten6',at('d1')-.35,at('d3')-.15,0,O+.6,.04,.25)
# e: um sechs; der Kater; "Five."; er haelt nie deine Hand
music('sechs6',at('e1')-.35,at('e3')-.35,0,O+1.0,.05,.3); music('katze6',at('e3')-.15,at('e4>.02'),0,O+1.0,.04,.03); music('katze6',at('e5')-.10,at('e6')-.10,ph(104,12),O+1.0,.03,.03); music('kalt6',at('e7')-.30,at('f1')-.45,0,O+4.6,.5,1.1)
# f: Kuchen fuer alle; der schwarze Handschuh; das Klatschlied, dann hinter der Tuer
music('kuchen6',at('f1')-.25,at('f1:24')-.08,0,O+.6,.04,.05); music('hand6',at('f1:24')-.02,at('f2')-.15,ph(92,16),O+1.4,.03,.2); music('kinder6',at('f2:13')-.12,at('f2:24')-.10,0,O-.6,.05,.05); music('kinder6_d',at('f2:24')-.08,at('f2>.55'),ph(120,int((at('f2:24')-at('f2:13'))*2)),O-1.0,.03,.5)
# g: Karteikarten; Stille im Klassenzimmer; die Hunde (ihr Walzer); der Hamster
music('beruf6',at('g1')-.35,at('g3')-.30,0,O+1.4,.06,.10); music('hunde6',at('g8')-.15,at('g9>.02'),0,O+1.6,.04,.04); music('hand6',at('g10')-.10,at('g10:19')+.02,ph(92,32),O+1.6,.05,.03); music('hamster6',at('g10:19')+.90,at('g11')-.10,0,O+3.4,.10,.20)
music('garten6',at('g11')+.05,at('g12')-.42,ph(136,64),O+.8,.03,.05); music('kuchen6',at('g12')-.10,at('g13')-.35,ph(150,36),O+.4,.02,.25); music('leer6',at('g13')-.20,at('h1:6')-.10,0,O+4.2,.4,.25)
# h: der Wunsch ist still; die Sense haengt neben dem Schlitten; gelbe Gummihandschuhe
music('kalt6',at('h3')-.25,at('h4')-.35,0,O+4.4,.4,.5); music('sechs6',at('h4>.35'),at('h5>.10'),ph(100,4),O+1.0,.03,.05); music('leer6',at('h6')-.25,at('i1')-.45,ph(56,4),O+4.2,.4,.8)
# i: der beste Tag im Krankenhaus; der Bademeister; Milch
music('ferien6',at('i1')-.20,at('i3')-.35,0,O+.8,.04,.3); music('milch6',at('i3')-.25,at('j1')-.55,0,O+1.2,.05,.45)
# j: der laengste Sommer der Welt; die Muecken; nichts hoert auf (das Lied haengt fest); der Film
music('surf6',at('j1')-.35,at('j2:3')-.05,0,O+.8,.04,.04); music('zuviel6',at('j3')-.15,at('j5')-.12,0,O+.2,.05,.05); music('x_kino',at('j5')-.05,at('j5:18')-.10,0,O-1.6,.03,.06); music('zuviel6',at('j6')-.20,at('k1')-.60,ph(176,96),O+.2,.03,.35)
# k: sie kann nicht schlafen; ein Kern, der nie einen Winter hatte
music('muede6',at('k1')-.50,at('l1')-.60,0,O+4.2,.5,.9)
# l: Mrs. Pepper wartet: ein Walzer; der letzte Bus; du verstehst es
music('pfeffer6',at('l1')-.40,at('l3')-.45,0,O+3.6,.3,.6); music('bus6',at('l3')-.35,at('l5>1.30'),0,O+4.2,.4,1.4)
# m: neunzig Grad im November; er hebt ein Blatt auf; bei "hold hands" kommt ihr Lied dazu; die zwei Haende
music('muede6',at('m1')-.40,at('m2')-.50,ph(52,16),O+4.0,.4,.6); _s=at('m3:7')-ph(72,40); _a=at('m2')-.35; music('blatt6',max(_s,_a),at('m5')-.35,max(0.,_a-_s),O+3.4,.5,1.0); music('gefahr6',at('m5')-.25,at('m5>.45'),0,O+2.6,.6,.30)
# n: im Laden; die Gefahr waechst bis zum Klatscher; beide Lieder; "That's her red."; eine Hand
music('leer6',at('n1')-.55,at('n3')-.25,0,O+4.0,.5,.4); music('kalt6',at('n4')-.30,at('n5')-.10,0,O+4.4,.4,.4); _k=at('n5>.94'); music('gefahr6',at('n5')-.10,_k-.55,32-(_k-.55-(at('n5')-.10)),O+4.4,.5,.03)
music('gold6',at('n6')-.35,at('n9')-.55,0,O+4.4,.35,.9); music('seinrot6',at('n9')-.40,at('n11')-.45,0,O+4.4,.4,.9); music('kalt6',at('n11')-.30,at('n12>.05'),0,O+4.2,.4,.25); music('halt6',at('n14')-.30,at('o1')-.55,0,O+4.4,.4,1.1)
# o: der Pilz auf der Schulter; ihre Haende: die ganze Welt; ein Herbst in einer Nacht; Schnee
music('muede6',at('o1')-.40,at('o2>.05'),ph(52,16),O+3.8,.3,.3); _g=at('o2>.25')+1.17; _n6=at('o5:12')-.30; music('alles6',_g,_n6+.6,0,O+4.8,.01,1.2); music('nacht6',_n6,at('p1')-.40,0,O+4.4,.7,.9)
# p: zur Arbeit; die Veranda im Schnee; mit jedem Schritt juenger; das Licht; der Ball
music('arbeit6',at('p1')-.30,at('p2')-.45,0,O+3.2,.3,.6); music('schnee6',at('p2')-.40,at('p5')-.20,0,O+4.2,.4,.4); music('jung6',at('p5')-.10,at('p6')-.10,0,O+3.8,.05,.45); music('licht6',at('p6')-.40,at('p7:2')-.05,0,O+3.8,.5,.25)
music('ball6',at('p7:2')-.10,at('p9')-.75,0,O+4.6,.04,1.0); music('beide6',at('p9')-.40,at('q1')-.50,0,O+4.2,.4,.9)
# q: zwei Lieder als eins; zwei Dinge zusammen gemacht; ihr Name
music('ende6',at('q1')-.30,at('q3')-.35,0,O+1.0,.04,.3); music('name6',at('q3')-.30,at('q5')-.20,0,O+4.0,.3,.35); music('ende6',at('q5')-.10,END-.10,max(0.,ph(126,132)-(END-.10-(at('q5')-.10))),O+2.0,.03,.6)
