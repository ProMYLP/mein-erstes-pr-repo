# ================= Musik je Szene (alles selbst komponiert, musik9.py) =================
# music(Stueck, von, bis, Einsprung im Stueck, Lautheit in Sprechpausen, Einblenden, Ausblenden)
O=-25.2; ph=lambda bpm,beats: beats*60/bpm
def kette(t0,*teile):      # mehrere Fassungen desselben Lieds laufen Takt fuer Takt weiter
    for n,a,b,lu,fi,fo in teile: music(n,a,b,a-t0,lu,fi,fo)
# a: Mama (Fagott) und Papa (Celesta) im Takt der Saetze; "nobody can find your dad" stoppt alles; niemand bewegt sich; "Left shoe." (still); Freitag, Mitternacht
music('haus9',at('a1')-.04,at('a1:22')-.04,0,O+1.6,.01,.05); music('such9',at('a2')-.10,at('a3')-.14,0,O+1.8,.05,.05); music('haus9',at('a4')-.12,at('a5')-.30,ph(172,24),O+1.4,.02,.08)
music('mitter9',at('a5')-.12,at('a5>.35')-.03,ph(108,4),O+2.8,.10,.05)
# b: die Grosse Frau; "sorry" zu jeder Lampe; Issun-boshi; die Motte; du: genau in der Mitte; die falsche Groesse
music('taka9',at('b1')-.25,at('b2')-.25,0,O+2.0,.2,.5); music('mama9',at('b2')-.12,at('b3')-.25,0,O+1.2,.03,.15); music('samurai9',at('b3')-.12,at('b4')-.10,0,O+1.0,.03,.08); music('motte9',at('b4:6')-.05,at('b4:12')-.06,0,O+1.8,.03,.04)
music('du9',at('b5')-.12,at('b5:24')-.12,0,O+1.2,.03,.25); music('allein9',at('b5:24')-.08,at('c1')-.35,0,O+3.8,.15,.6)
# c: eine Tasse; nur eine Regel, "Butter!" (still); in ihrer Umarmung; mit beiden Armen; drei Striche an der Tuer; jeder Geburtstag
music('tasse9',at('c1')-.12,at('c2')-.20,0,O+1.4,.03,.15); music('such9',at('c2')-.12,at('c2:18')-.10,ph(104,4),O+1.6,.05,.05); music('herz9',at('c3')-.10,at('c3:26')-.20,0,O+3.6,.25,.5); music('papaw9',at('c3:26')-.05,at('c4')-.25,0,O+3.8,.05,.5)
music('du9',at('c4')-.12,at('c5')-.25,ph(132,24),O+1.0,.04,.3); music('geburt9',at('c5')-.15,at('d1')-.50,0,O+4.2,.2,.9)
# d: allein am Fenster; "halt" stoppt; eine kleine Stimme; erst seine Celesta, dann ihr Cello, dann beide
music('nacht9',at('d1')-.25,at('d2:14')-.05,0,O+2.4,.3,.05); music('winzig9',at('d3:11')-.12,at('d4')-.15,0,O+1.6,.03,.15)
kette(at('d4')-.12,('papaw9',at('d4')-.12,at('d5')-.10,O+3.8,.05,.15),('mamaw9',at('d5')-.20,at('d6')-.10,O+3.4,.15,.15),('beidew9',at('d6')-.20,at('e1')-.50,O+3.4,.15,1.0))
# e: der goldene Hammer; der Oger; noch ein Wunsch; in den Buechern; "The books are wrong." (still); fuer etwas Wichtiges
music('hammer9',at('e1')-.25,at('e2')-.20,0,O+3.4,.3,.35); music('oger9',at('e2')-.12,at('e2:37')-.10,0,O+.8,.03,.10); music('hammer9',at('e3')-.12,at('e4')-.20,ph(76,12),O+3.4,.1,.3); music('hof9',at('e4')-.12,at('e4:14')-.06,0,O+1.4,.03,.04); music('papaw9',at('e4:18')-.10,at('f1')-.50,0,O+3.8,.3,.8)
# f: sein Geheimnis (das Lied kommt erst mit dem Wunsch); das Schoenste, was du je gehoert hast; ein Schritt fuer sie, neun fuer dich; ihr Geheimnis; du rechnest (still); beide versprochen
music('warte9',at('f1')-.25,at('f2')-.08,ph(100,24)-(at('f2')-.12-at('f1')+.25),O+4.6,.4,.1); kette(at('f2')-.12,('papaw9',at('f2')-.12,at('f3')-.10,O+3.8,.05,.2),('beidew9',at('f3')-.25,at('f4')-.30,O+3.6,.2,.6))
music('gang9',at('f4')-.15,at('f4:9')-.08,0,O+1.2,.04,.06); music('gang9',at('f4:17')-.10,at('f4:32')-.12,ph(116,24),O+1.0,.05,.2); music('warte9',at('f4:36')-.15,at('f5')-.08,ph(100,24)-(at('f5')-at('f4:36')+.03),O+4.4,.2,.1)
music('mamaw9',at('f5')-.12,at('f6')-.15,0,O+3.4,.05,.35); music('mathe9',at('f7')-.12,at('f7:14')-.06,0,O+1.6,.03,.05)
# g: wo versteckt man einen Hammer; Schlittschuh hinter den Erbsen; "The middle." (still); es klappt; Freitagabend; "Have you seen the little hammer"; du kannst es nicht
kette(at('g1')-.12,('versteck9',at('g1')-.12,at('g1:23')-.10,O+1.2,.03,.08),('versteck9',at('g2')-.10,at('g3:40')-.10,O+1.0,.05,.05)); music('eis9',at('g1:23')-.06,at('g2')-.12,0,O+1.8,.03,.15); music('versteck9',at('g4')-.10,at('g5')-.30,ph(136,4*25),O+1.4,.03,.3)
music('vorfreude9',at('g5')-.15,at('g6')-.12,0,O+1.4,.05,.10); music('such9',at('g6')-.10,at('g7')-.20,ph(104,4),O+1.8,.05,.2); music('leer9',at('g7')-.15,at('h1')-.45,0,O+4.8,.1,.9)
# h: eine Minute vor zwoelf; beide greifen zu; ein sehr grosser Mann; "Where are you?" (still); der Hammer ist dunkel; ein winziges Gloeckchen
music('coup9',at('h1')-.20,at('h2')-.12,0,O+1.8,.3,.06); music('griff9',at('h2')-.12,at('h2>.28'),0,O+2.8,.05,.06); music('verkehrt9',at('h3')-.10,at('h3:14')-.08,0,O+1.2,.03,.05); music('dunkel9',at('h6')-.12,at('h6:13')+.18,0,O+3.4,.2,.08); music('lacht9',at('h7:13')-.15,at('i1')-.35,0,O+4.4,.15,.6)
# i: seine allererste Lampe; im Puppenhaus (beim "ersten Wohnzimmer" kommen die Streicher dazu); ein grosses Gesicht; das Grammofon spielt ihr Lied, und keiner kann tanzen
music('verkehrt9',at('i1')-.12,at('i2')-.20,ph(166,24),O+1.2,.03,.15); kette(at('i2')-.12,('puppe9',at('i2')-.12,at('i2:20')-.05,O+2.4,.05,.2),('puppes9',at('i2:20')-.20,at('i3:12')-.05,O+2.6,.3,.06)); music('platte9',446.45,466.02,0,O+1.6,.10,.02)
# j: der Oger; "I smell my hammer" (still); Papa zieht sein Schwert, BONK; einen Zoll gross mit einer Naehnadel; im Bauch (still); schoen hier drin; er ist kitzlig; in den Buechern
music('oger9',at('j2')-.12,at('j2:23')-.10,ph(92,16),O+1.0,.05,.08); music('held9',at('j3')-.12,489.06,0,O+1.8,.03,.02); music('drohn9',at('j4')-.10,at('j4>.05')-.03,0,O+3.2,.3,.06); music('bauch9',at('j6')-.10,at('j7')-.15,0,O+1.8,.05,.10)
music('kitzel9',at('j7:7')-.06,at('j7:19')-.10,0,O+1.4,.03,.06); music('hof9',at('j7:27')-.06,at('j7>.15'),0,O+1.6,.03,.15)
# k: du erzaehlst ihm alles; der Hammer ist nicht leer; alle schauen dich an (still); er passt
music('erzaehl9',at('k1:8')-.15,at('k1:24')-.12,0,O+1.2,.15,.25); music('hammer9',at('k1:24')-.10,at('k3')-.15,ph(76,6),O+3.6,.3,.35); music('passt9',at('k4:5')-.06,at('l1')-.40,0,O+2.8,.03,1.0)
# l: du koenntest alles sein; dann schaust du sie an; "One dance." (still); hoch und tief wandern aufeinander zu; genau deine Groesse; niemand muss hochschauen; "Halt." (still)
music('hammer9',at('l1')-.20,579.05,ph(76,24),O+3.6,.3,.06); music('leise9',at('l2')-.12,at('l3')-.20,0,O+4.8,.2,1.0); music('werden9',at('l5')-.25,at('l6')-.02,0,O+3.2,.1,.5); music('passt9',at('l6')-.12,at('l8')-.25,0,O+2.8,.05,.6); music('augen9',at('l8')-.15,at('l9')-.15,0,O+4.6,.3,.7)
# ein Tanz: erst das Grammofon; er tritt ihr auf den Fuss (still); "He's so happy": das ganze Orchester; "To you": die dritte Stimme
kette(at('l10')-.15,('platte9',at('l10')-.15,626.24,O+1.8,.05,.03),('tanz9',at('l10:18')-.12,at('m1')-.40,O+4.0,.20,1.0))
# m: alles wie immer; der Oger bleibt zum Fruehstueck; drei neue Striche, alle gleich hoch; Montag: "And she stops." (still); "One more?"; quer durch die Kueche; Abspann
music('haus9',at('m1')-.12,at('m2')-.15,ph(172,24),O+1.4,.03,.15); music('ogerl9',at('m2')-.12,at('m3')-.25,0,O+1.4,.03,.25); music('marken9',at('m3')-.15,at('m4')-.30,0,O+3.6,.1,.8); music('haus9',at('m4')-.10,at('m4:12')-.06,0,O+1.4,.02,.04); music('papaw9',at('m5')-.15,at('m6')-.08,0,O+4.2,.15,.12)
music('kueche9',at('m6')-.10,at('m7>.10'),0,O+2.4,.03,.40); music('ende9',at('m7>3.6')-.08,END-.06,0,O+2.6,.02,.5)
