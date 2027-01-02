# ================= Musik je Szene (alles selbst komponiert, musik8.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
# a: das Familienfoto; "you turn to stone" stoppt alles; "Dad?" ohne Musik; bis Donnerstag
music('foto8',.0,at('a3:6')-.04,0,O+1.2,.02,.05); music('papa8',at('a4')-.10,at('a5')-.35,0,O+1.0,.03,.15); music('find8',at('a6')-.15,at('a6>.35')-.03,0,O+2.6,.10,.05)
# b: Medusa; die Tuete; "you almost missed the bus" stoppt; zweitausend Gesichter; Friseur; Helden; Schals
music('mama8',at('b1')-.12,at('b2:10')-.05,0,O+1.0,.02,.05); music('mama8',at('b2:13')-.10,at('b3:21')-.06,ph(138,31.5),O+.7,.04,.06); music('tuete8',at('b4')-.35,at('b5')-.35,0,O+4.4,.3,.5)
music('salon8',at('b5')-.10,at('b5:11')-.04,0,O+1.6,.10,.04); music('held8',at('b6')-.10,at('b6:31')-.05,0,O+1.2,.03,.05); music('schal8',at('b7')-.20,at('c1')-.35,0,O+3.6,.2,.6)
# c: der Unsichtbare; "You don't ask."; "Dad?" (still); manchmal ein bisschen seltsam; "Tell me about it."
music('papa8',at('c1')-.12,at('c3:15')-.08,0,O+1.2,.03,.08); music('papa8',at('c4')-.12,at('c5')-.25,ph(124,68),O+1.0,.04,.10); music('raetsel8',at('c6')-.15,at('c7')-.25,0,O+1.6,.05,.6); music('sonntag8',at('c8')-.35,at('d1')-.55,0,O+4.2,.3,.8)
# d: die Insel; Sturm und Klopfen; sie wartet auf das Geraeusch; kein Knacken (still); "it smells wonderful in here": ihr Lied
music('insel8',at('d1')-.25,at('d2:7')-.15,0,O+2.8,.3,.5); music('warte8',at('d4')-.20,at('d4:10')-.05,0,O+3.6,.3,.05); music('bleibt8',at('d5:10')-.06,at('d7:22')-.10,0,O+2.0,.04,1.0)
# e: "like Sunday morning"; "Ask me something else."
music('sonntag8',at('e2:10')-.10,at('e3:7')+.2,0,O+4.2,.10,1.2)
# f: die Schule; "You have a closet." (still); die Ohren; eine Papiertuete und ein Hut; der Plan
music('schule8',at('f1')-.12,at('f3:13')-.08,0,O+.9,.03,.06); music('schule8',at('f4')-.05,at('f4:26')-.10,ph(146,84),O+.7,.03,.10); music('tuete8',at('f6')-.30,at('f7')-.85,ph(60,6),O+4.4,.3,.4); music('plan8',at('f7')-.20,at('g1:23')-.06,0,O+1.0,.05,.06)
# g: Dampf; Mehl (still); da steht dein Papa; er winkt nicht zurueck (still)
music('plan8',at('g2')-.15,at('g2:20')-.10,ph(126,68),O+1.0,.04,.10); music('plan8',at('g3')-.12,at('g3:18')-.05,ph(126,100),O+1.2,.04,.04); music('mehl8',at('g4:8')-.20,at('g8')-.12,0,O+4.2,.3,.25)
# h: er laechelt den Kuehlschrank an; "nothing happens" (still); das Licht im Auge; er ist blind (still); die Zeitung, das Licht, die Stufen
music('still8',at('h1')-.15,at('h2:14')-.10,0,O+4.8,.2,.3); music('auge8',at('h3:4')-.15,at('h4:6')-.10,0,O+2.4,.1,.15); music('versteh8',at('h5')-.15,at('h7')-.06,0,O+3.2,.1,.35)
# i: auf dem Kuechenboden; "What does she look like?" (still); wie sie klingt; sag es ihr nicht
music('boden8',at('i1')-.30,at('i3')-.20,0,O+4.2,.3,.7); music('sonntag8',at('i4:5')-.15,at('j1')-.55,0,O+4.4,.2,1.0)
# j: kein Spiegel im Haus; "Monster." (still); ein leeres Blatt
music('spiegel8',at('j1')-.25,at('j2:25')-.12,0,O+3.8,.3,.10); music('spiegel8',at('j3')-.25,at('k1')-.55,ph(66,24),O+3.8,.3,.9)
# k: das Gartentor; er hat das Buch gelesen; er hat geniest (still); rueckwaerts; alle schlafen; "Can I help you?" (still); niemand gewinnt gegen einen Unsichtbaren
music('drohn8',at('k1:5')-.20,at('k2')-.15,0,O+3.2,.2,.3); music('perseus8',at('k2')-.06,at('k2:33')-.06,0,O+1.2,.02,.06); music('perseus8',at('k3')-.12,at('k4')-.20,ph(106,36),O+1.0,.03,.4); music('schlaf8',at('k4')-.15,at('k5')-.20,0,O+4.4,.15,.3)
music('drohn8',at('k5')-.15,at('k5:17')-.10,ph(60,8),O+3.4,.2,.08); music('kampf8',at('k6:3')-.05,at('k6>1.45'),0,O+2.0,.02,.03)
# l: "and that's your fault"; auf der Treppe; Licht aus (still); einer ist das gewohnt; elf Sekunden nur Geraeusche
music('kampf8',at('l1:11')-.08,at('l2')-.15,ph(144,24),O+.6,.06,.3); music('find8',at('l2')-.10,at('l3')-.08,0,O+2.6,.05,.05); music('dunkel8',at('l4:5')-.10,at('l6')-.06,0,O+1.6,.03,.20)
# m: das Licht geht an; eine Frau im Schild; "Don't look!" stoppt; sie nimmt die Haende weg; "Is it bad?" (still); wie Sonntagmorgen
music('gesicht8',at('m2')-.75,at('m5')-.05,0,O+3.6,.25,.05); music('gesicht8',at('m6')-.30,at('m8')-.20,ph(72,27),O+4.2,.4,.7); music('sonntag8',at('m9')-.10,at('n1:16')-.15,0,O+4.2,.10,.7)
# n: der Kuehlschrank (still); "Not once."; sie schaut ihn lange an (still); sie wusste es; "You never looked. And you stayed."; "You wear a what?" (still)
music('boden8',at('n3:7')-.25,at('n4:11')-.15,ph(74,27),O+4.2,.3,.8); music('wusste8',at('n6')-.12,at('n7')-.25,0,O+1.4,.03,.35); music('bleibt8',at('n7')-.20,at('n8:7')-.08,ph(118,27),O+2.6,.2,.12)
# o: du erzaehlst es ihnen; ihre Zahnluecke pfeift dasselbe Lied; sie lacht; du weisst, was du malen musst
music('erzaehl8',at('o1')-.10,at('o2:14')-.04,0,O+1.8,.04,.10); music('erzaehl8',at('o2:21')-.05,at('o4:13')-.06,ph(132,59.5),O+1.6,.08,.10); music('erzaehl8',at('o5')-.05,at('p1')-.15,ph(132,87.5),O+2.0,.05,.5)
# p: "That's just you." (still); "That's my mom's chin.": du hast sie die ganze Zeit getragen
music('schule8',at('p1')-.05,at('p1:16')-.08,ph(146,28),O+.2,.04,.08); music('beide8',at('p2:3')-.12,at('q1')-.35,0,O+4.0,.10,.9)
# q: Suppe im Schirmstaender; der Waechter ueber der Tuer; im Spiegel ist alles rueckwaerts; "-STER!"; der Bus; der Friseur; der Fotograf; das neue Foto; "Ow." (still)
music('suppe8',at('q1')-.08,at('q1:26')-.15,0,O+1.2,.03,.30); music('waechter8',at('q1:26')-.20,at('q3')-.25,0,O+3.2,.2,.7); music('umkehr8',at('q3')-.15,at('q3>.35')-.02,0,O+3.4,.1,.05); music('bus8',at('q4')-.10,at('q4:31')-.15,0,O+1.0,.03,.20); music('salon8',at('q4:31')-.05,at('q5')-.12,ph(126,16),O+1.4,.04,.10)
music('foto8',at('q5')-.06,at('q5>.35'),ph(132,28),O+1.0,.03,.05); music('neu8',at('q6')-.65,at('q8')-.25,0,O+4.2,.15,.5); music('ende8',at('q9>1.1'),END-.06,ph(146,112),O+2.8,.02,.5)
