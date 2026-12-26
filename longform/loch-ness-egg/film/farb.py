# Farbige Worte in den Untertiteln: Schluesselwoerter gelb, Zitate in der Farbe der Figur -> web/farben.js
import re,json; from script import S
Q="""
a1 key:an egg
a2 key:rain barrel.|no rain barrel.
a3 key:Agnes.|Nessie.
a4 key:cameras.|sonar.|harpoon.
a5 key:hid her.|your grandma.
a6 key:she waited.
b1 key:the bagpipes.
b2 key:forty-two to one.|the one.
b3 key:nobody there.
b4 key:a cow,
b5 key:cracks.
b6 key:small green head|nobody has ever done
b7 mom:sings along.
b8 key:terrible too.
c1 oma:that is not coming into my house.
c2 key:horse trough.
c3 key:move out.
c4 key:a scarf.|eleven feet long.
c5 key:one place left,
c6 key:seven hundred feet deep.|black as coffee.|the best lake
c7 key:one problem.|play.
c8 key:brings it back.|Mister MacLeod.
c9 key:nine o'clock,|For ten years.
c10 key:an echo.
d1 key:a road.
d2 key:nice view.
d3 key:big as a whale,
d4 key:her boat.
d5 key:Monster.
d6 key:ten years old.|a toy.
e1 key:they're all here.|sandwiches
e2 key:twenty thousand pounds,|your whole village.
e3 key:famous hunter. dad:give me four days.
e4 key:you don't play.|eleven cameras
e5 key:her song.
f1 dad:We should welcome them,|With music.
f2 key:bagpipes.
f3 key:forty bagpipes.
f4 key:You run.|too late.
f5 mom:finally.|He's been practicing.
f6 key:a hump.|turn around.
f7 key:the bravest thing, oma:tell nobody what I'm wearing under this.
f8 key:Monster seen,|grey bun.
f9 oma:it's not her best side.
g1 key:he'll find her.
g2 key:the umbrella stand.|hippo foot.
g3 key:footprints.|dancing
g4 key:big museum
g5 key:it's a hippo.|umbrella stand.
g6 key:laughs.|it's quiet.
g7 key:the buses
h1 key:a joke.
h2 key:the hunter's door.
h3 you:I need your help.|The whole world wants a monster.|So let's build them one.
h4 dad:we'll give them their monster.
h5 key:toy submarine.|steps on it
h6 key:most famous monster picture|a ruler.
h7 key:a toy.
h8 key:never stop looking.|one thing,
h9 key:Your song.
i1 key:leave the bagpipes at home.
i2 key:can't come up anymore?
i3 you:Keep it,
i4 key:brings it back.
i5 you:Please, key:the game.
i6 key:one last time.|Wood on wood.
i7 key:don't turn around.
i8 key:eleven nights,|it's gone.
i9 key:nail it shut.|three days.
j1 key:a joke.|gift shop.
j2 key:Monster mugs.|Monster socks.|shot a sock.
j3 dad:There is something in this lake,|And there are two people from London,|with a harpoon gun. key:a real letter.
j4 key:a fake Nessie,|she sinks.|a friend now.
j5 key:sonar.|Twenty boats,
j6 key:a sock.
j7 key:beeps.|With a neck.
j8 dad:It's the one from the movie.
j9 key:two heads.
j10 key:a green dot.
k1 key:the truth. dad:that picture was a toy.
k2 key:no monster.
k3 key:nobody at the lake.
k4 key:Just you.
k5 key:a mouse you:I'm sorry.
k6 key:nine o'clock.
k7 key:still terrible.
k8 key:nothing happens.
k9 key:sixty years
k10 key:you go.
k11 key:little knock.
k12 key:turn around.
k13 key:a little bigger.|a little smaller.
k14 key:the boat.
l1 mom:sings along.
l2 key:all the lights go on. you:not again!
l3 key:left something|very old scarf.
l4 key:much too old
l5 key:the bagpipes.
"""
D={i:t.split() for i,_,t in S}; O={}
for z in Q.strip().split('\n'):
    i,r=z.split(' ',1); O[i]={}
    for m in re.finditer(r'(key|mom|yuki|oma|dad|you):(.*?)(?= (?:key|mom|yuki|oma|dad|you):|$)',r):
        for ph in m[2].split('|'):
            p=ph.split(); W=D[i]; k=[a for a in range(len(W)-len(p)+1) if W[a:a+len(p)]==p]; assert k,(i,ph,W)
            for a in (k if len(k)<3 else k[:1]): O[i].setdefault(m[1],[]).append([a,a+len(p)-1])
assert set(O)==set(D),set(D)-set(O); open('web/farben.js','w').write('export const FARB='+json.dumps(O,separators=(',',':')).replace('},"','},\n"')+';\n'); print(len(O),'Zeilen')
