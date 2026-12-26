# Farbige Worte in den Untertiteln: Schluesselwoerter gelb, Zitate in der Farbe der Figur -> web/farben.js
import re,json; from script import S
Q="""
a1 key:eight o'clock.
a2 key:your mom.
a3 key:her face.|her left foot.
a4 mom:Wash it.
a5 key:ten minutes.|the roof.
a6 key:something better to do.
a7 key:so wrong
b1 key:really tell this story.|a giant foot|hairy.|very, very dirty. mom:wash my foot.
b2 key:the house was flat.
b3 key:never came back.
b4 key:cold water.
b5 key:really cheap.|lots of light.
b6 key:eight o'clock.
b7 mom:Wash it.
b8 key:a very polite man.|the big toe.
b9 dad:Is the water too hot?
b10 key:nobody had ever asked her
b11 key:flowers.
b12 key:the tree.
c1 key:one night in May,|opened her toes.
c2 key:a baby.
c3 dad:is that ours?
c4 mom:Wash it.
c5 key:you.|a noodle bowl. you:roof.
c6 key:a toe.
d1 key:Mister Sato|three thousand times.|a boat.
d2 key:the insurance|cause of damage?
d3 dad:My wife,
d4 key:your wife
d5 dad:She came home.
d6 key:two words. mom:good morning,
d7 key:One toe means yes.|Two toes mean no.
d8 you:did you have a good day?|do I have to go to bed?|do I have to eat the broccoli? mom:All five.
d9 key:on the news.
e1 key:between the toes.|sand.|snow.|a bus stop.
e2 key:still waiting.
e3 key:a cow.|with you now.
e4 key:takes your lunch|flat.
e5 key:The car.
e6 key:a sock.|its tent.
e7 key:every day.
e8 key:it rains.|on your street.
e9 dad:Just bad luck,
f1 key:your dad.|the cow.|a foot.
f2 key:where's the rest of your mom?
f3 key:really good question.
f4 dad:Up,
f5 key:to look for her.|a jar.|Black sand,|Red leaves.|Snow,|a red dot
f6 key:three hundred and sixty-five dots.|a circle.|a house.
f7 key:yours.
f8 key:in circles around you.
g1 key:a pilot.
g2 you:tomorrow is the race with the moms.
g3 key:already felt.
g4 key:the three-legged race.|a rope.
g5 key:dark.
g6 key:three.
g7 key:one step.
g8 key:a gym.
g9 key:the best day of your life.|a foot,|a big, smelly foot.
h1 key:four words.
h2 you:Please don't come back.
h3 key:no toe.
h4 key:four minutes.
i1 key:eight o'clock.
i2 key:nothing
i3 key:a perfect roof.|cries.
i4 dad:Just in case, key:until it's cold.
i5 key:what you wrote.
i6 dad:get your jars. key:a nice ceiling.
j1 key:look for your mom.|the cause of damage.|the cow.
j2 key:The black sand.|The red leaves.|a lake.
j3 key:a giant,|has toes.
j4 key:all left feet.
j5 key:the right one?
j6 key:a little hole. dad:She's limping,
k1 key:stripes.
k2 key:Red.|white.
k3 key:wearing a sock.|You made that sock.
k4 key:a whole valley.|her other foot.
k5 key:a thorn.|has windows.|a temple tower.
k6 key:stand on this one.
k7 key:Every night.
k8 key:all she could stand.
k9 key:tracks.|every night,
k10 you:Please don't come back. key:tried to come anyway.
l1 key:one phone call.
l2 key:Every roofer in the city.|Two hundred and twelve|a boat.
l3 dad:One. Two.
l4 key:the biggest bottle
l5 key:a gift shop now.
l6 you:is the water too hot?
l7 mom:Two toes.
m1 key:the mountain stands up.
m2 key:both feet.|a hand|a forest.
m3 key:Up, through the clouds.
m4 key:your nose.
m5 key:never seen you before.|two little hands, and a sponge.
m6 mom:There you are.
m7 key:a tear|a bathtub.|on one single street.
m8 key:never rain.
n1 key:eight o'clock.
n2 key:she
n3 key:there she is.
n4 mom:Wash them.
n5 you:We need a bigger bucket.
n6 key:until you're asleep.
n7 key:the sun is shining.
n8 key:disqualified
n9 key:four legs.
"""
D={i:t.split() for i,_,t in S}; O={}
for z in Q.strip().split('\n'):
    i,r=z.split(' ',1); O[i]={}
    for m in re.finditer(r'(key|mom|yuki|oma|dad|you):(.*?)(?= (?:key|mom|yuki|oma|dad|you):|$)',r):
        for ph in m[2].split('|'):
            p=ph.split(); W=D[i]; k=[a for a in range(len(W)-len(p)+1) if W[a:a+len(p)]==p]; assert k,(i,ph,W)
            for a in (k if len(k)<3 else k[:1]): O[i].setdefault(m[1],[]).append([a,a+len(p)-1])
assert set(O)==set(D),set(D)-set(O); open('web/farben.js','w').write('export const FARB='+json.dumps(O,separators=(',',':')).replace('},"','},\n"')+';\n'); print(len(O),'Zeilen')
