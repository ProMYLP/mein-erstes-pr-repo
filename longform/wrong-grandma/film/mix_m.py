# ================= Musik je Szene (alles selbst komponiert, musik5.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: Mitternacht; "Sit down." = in der Kueche geht das Radio an; vor der Tuer steht ein Tango
music('gasse5',.0,at('a1:14')+.35,0,O+2.0,.1,.5); music('radio5',at('a3:5')-.12,at('a4>.30'),0,O+.2,.02,.30); music('tango5_d',at('a5:8')-.2,at('a5>.12'),ph(112,8),O+3.0,.5,.4)
# b: drei Regeln; wie ein Monster denkt; Snackbar
music('haus5',at('b1')-.35,at('b3>.55'),0,O+.3,.04,.40); music('tango5_d',at('b4:7')-.3,at('b5>.35'),ph(112,8),O+2.6,.9,.6); music('feuer5',at('b6')-.25,at('b7:2')-.12,0,O+2.0,.15,.05)
# c: Nummer eins; zwei Loeffel; die Hecke
music('schere5',at('c1')-.30,at('c2>.12'),0,O+.6,.04,.25); music('radio5',at('c4')-.15,at('c5:7')-.10,ph(138,8),O+.2,.05,.04); music('x_schwan',at('c7')-.55,at('d1')-.35,0,O+3.0,.05,.6)
# d: drei Uhr nachts, kein Papier; das Verkaufsgespraech
music('papier5',at('d1:10')-.15,at('d3')-.25,0,O+1.0,.05,.30); music('verkauf5',at('d5:4')-.12,at('d6:5')-.10,0,O+.6,.05,.08)
# e: Mary. Musik nur, wenn sie spricht; wenn Oma spricht, ist es still
music('puppe5_1',at('e1')-.30,at('e1>.35'),0,O+1.4,.08,.35); music('puppe5_2',at('e3')-.08,at('e4')-.03,0,O+1.2,.02,.03); music('puppe5_2',at('e5')-.08,at('e6')-.03,ph(100,16),O+1.2,.02,.03); music('puppe5_3',at('e7')-.08,at('e8')-.03,0,O+1.2,.02,.03)
music('puppe5_4',at('e9')-.10,at('e10:3')-.05,0,O+1.6,.02,.04); music('puppe5_1',at('e10:7')-.15,at('e11')-.10,ph(100,16),O+1.8,.10,.06); music('puppe5_2',at('e13')-.08,at('e13>.30'),0,O+1.0,.02,.25)
# f: die falsche Mary; der Spiegel steht erst richtig herum, wenn Oma ihn hinhaelt
music('radio5',at('f1')-.30,at('f2:11')+.18,ph(138,40),O+.2,.05,.02); music('spiegel5',at('f4')-.25,at('f4:17')-.10,0,O+2.4,.3,.05)
_s=at('f7:8')-ph(70,16); music('spiegelwarm5',max(_s,at('f6')-.35),at('f7>1.75'),max(0.,at('f6')-.35-_s),O+3.4,.4,1.2)
# g: Triangel; Oma faehrt; der leere Ruecksitz; das Konzert
music('konzert5',at('g1')-.35,at('g1:13')-.06,0,O+1.4,.05,.04); music('auto5',at('g1:13')-.04,at('g2')-.25,0,O+.4,.01,.20); music('anhalterin5',at('g2')-.10,at('g2:33')-.05,0,O+2.0,.3,.04); music('auto5',at('g3')-.30,at('g3>.10'),ph(188,32),O+.4,.05,.02)
music('anhalterin5',at('g4')+.25,at('g4:17')-.10,ph(66,16),O+2.0,.3,.20); music('anhalterin5',at('g6')-.45,at('g6:10')-.05,ph(66,8),O+2.8,.3,.35); music('konzert5',at('g6:10')-.02,at('g6:21')-.12,ph(100,16),O+1.2,.05,.03)
# h: die dritte Tuer; Haende waschen; seit neunzehnhundertfuenfzig
music('dritte5',at('h1')-.45,at('h1>.02'),0,O+1.4,.06,.10); music('dritte5',at('h2')-.20,at('h3:9')-.05,ph(88,16),O+1.4,.05,.04); music('seife5',at('h4')-.20,at('h5')-.15,0,O+.6,.04,.30)
music('wartet5',at('h5:9')-.30,at('h8>.75'),0,O+4.0,.5,.8); music('jacke5',at('h9')-.55,at('i1')-.45,0,O+4.4,.4,1.0)
# i: am Fluss; suchen; ein Platz ist frei; Oma faehrt langsam
music('fluss5',at('i1')-.60,at('i3')-.52,0,O+2.0,.25,.02); music('suche5',at('i5')-.45,at('i7')-.55,0,O+3.0,.4,.9); music('zwei5',at('i7')-.40,at('i9')-.35,0,O+4.4,.5,.9); music('heim5',at('i9')-.35,at('j1')-.75,0,O+3.2,.3,.9)
# j: am Lagerfeuer
music('feuer5',at('j1')-.60,at('j4>.10'),0,O+2.4,.2,.03)
# k: die Banshee; Donnerstag; sie ist dreiundachtzig
music('banshee5',at('k1')-.70,at('k2:11')-.05,0,O+2.4,.3,.35); music('donner5',at('k4:5')-.20,at('k7>.65'),0,O+4.2,.4,.7); music('regen5',at('k8')-.45,at('k9>1.35'),0,O+4.4,.4,1.0)
# l: heute darf sie gar nichts; die Schuerze; "Especially tonight."
music('vorsicht5',at('l1')-.35,at('l2>.45'),0,O+.6,.05,.45); music('schuerze5',at('l3')-.40,at('l4>.50'),0,O+4.0,.4,.8); music('oben5',at('l5')-.35,at('l7>1.45'),0,O+4.8,.4,1.2)
# m: im Dunkeln; die Treppe; da sitzt er; "He came for you."  (Schlag auf der 8. Sekunde)
music('tango5_d',at('m2')-1.05,at('m3')-.12,0,O+3.4,.5,.25); music('treppe5',at('m3')-.12,at('m4')+.02,ph(84,4),O+3.4,.10,.06); music('tango5',at('m4:4')-.10,at('m6:4')-.05,ph(112,8),O+1.4,.35,.05)
_s=at('m9')+.02-8.0; music('enthuellt5',max(_s,at('m7>.45')),at('n1')-.55,max(0.,at('m7>.45')-_s),O+4.8,.4,.9)
# n: neun Jahre vorher; der erste Tango; die Kirche; 468 Donnerstage; du verstehst es
music('krank5',at('n1')-.65,at('n1>.30'),0,O+4.4,.4,.5); music('tango5',at('n4')-.30,at('n5:7')-.12,0,O+1.2,.05,.10); music('kirche5',at('n5:7')-.08,at('n5>.10'),0,O+2.4,.05,.12)
_s=at('n7')-ph(132,64); _a=at('n6')-.25; music('viele5',max(_s,_a),at('n8')-.45,max(0.,_a-_s),O+1.0,.05,.7); music('verstehen5',at('n8')-.45,at('o1')-.55,0,O+4.2,.5,.9)
# o: eine Sekunde. Die falsche Karte. Ein Loeffel
music('karte5',at('o1')-.30,at('o2:3')-.02,0,O+3.6,.3,.06); music('loeffel5',at('o7:9')-.15,at('o8>.08'),0,O+2.0,.10,.10)
# p: acht in Hausschuhen, einer nach dem anderen; Donnerstag; keiner hat Angst
music('acht5',at('p1')-.35,at('p2')-.12,0,O+.2,.03,.05); _p0=at('p2')-.10; music('parade5',_p0,at('p13')-.15,0,O+1.0,.04,.5); _q=lambda t: _p0+round((t-_p0)/(60/126))*60/126      # jeder bekommt seinen kleinen Einwurf, im Takt
[mw(n,g,_q(at(t))) for n,g,t in (('x_ona',-24,'p2>.05'),('x_rot',-24,'p6-.30'),('x_mary',-25,'p7>.02'),('x_mira',-25,'p10'),('x_tramp',-25,'p11:6-.40'),('x_hana',-24,'p12-.45'))]; mw('x_llo',-20,at('p13')+.05); mw('x_ban',-22,at('p14')+.05); music('keiner5',at('p16')-.55,at('p18')-.15,0,O+4.4,.5,.5)
# q: das zweite Spiel; ein Koenig, neun Jahre lang
music('radio5',at('q1')-.62,at('q1>.45'),0,O+.2,.04,.40); music('koenig5',at('q2')-.45,at('r1')-.90,0,O+3.6,.5,1.2)
# r: was aus allen wurde; der Kirchenchor; das Auto; drei Uhr
music('montage5',at('r1:7')-.10,at('r6')-.20,0,O+.2,.04,.15); music('x_chor6',at('r6')-.18,at('r6:13')-.10,0,O+2.0,.05,.30); music('montage5',at('r6:13')-.12,at('r7')-.12,ph(152,40),O+.2,.05,.04); mw('x_fail',-21,at('r7>.06')); music('abgeholt5',at('r8')-.35,at('s1')-.55,0,O+3.0,.2,.9)
# s: hundertvier; das groesste Monster; "Sit down."; Schuhe!
music('alt5',at('s1')-.40,at('s3')-.35,0,O+1.2,.05,.5); music('riese5',at('s3')-.30,at('s4')-.15,0,O+2.0,.2,.5); music('schluss5',at('s4:3')-.20,at('s5>.35'),0,O+4.4,.6,.35); music('tusch5',at('s5>1.02'),END-.15,0,O+1.6,.02,1.6)
