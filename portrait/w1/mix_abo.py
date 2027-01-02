# Klaenge nur fuer Shorts: Abo-Knopf und Schluss-Karte
SF.update(
 klickabo=lambda t,v,n: (V(364922 if '364922' in ALL else 264154,-18+v,t-.01,*((0,.2) if '364922' in ALL else (.05,.36))),play(t,thud(.18,110),-16+v),play(t+.02,tick(1700),-16+v),play(t+.09,bell(passend(88,t),1.8),-17+v,0,.25),play(t+.21,bell(passend(93,t),1.8),-19+v,0,.25),play(t+.10,shimmer(.9,86),-24+v)),
 karte_ende=lambda t,v,n: (play(t-.05,whoosh(.4),-26+v),play(t+.10,thud(.3,70),-21+v),hit(t+.16,-23+v)),
 tippen=lambda t,v,n: (play(t-.02,whoosh(.25),-28+v),pp(t+.05,5,-22+v),play(t+.35,tick(1500),-21+v),play(t+.36,thud(.16,120),-23+v),play(t+.4,shimmer(1.2,86),-27+v)))

exec(open(P+'mix_neu.py').read())
