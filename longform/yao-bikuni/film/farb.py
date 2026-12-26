# Farbige Worte in den Untertiteln: Schluesselwoerter gelb, Zitate in der Farbe der Figur -> web/farben.js
import re,json; from script import S
Q="""
a1 key:eight hundred years old.|looks twenty.
a2 key:your sister.|your daughter.|seventy-nine.
a3 key:in your soup.|glowing. mom:eat.
a4 key:Don't eat it.
b1 key:two rules|the little box.
b2 key:behind the pickles.|seven hundred years.
b3 key:at the bottom of the door,|we're not home.
b4 key:At the bottom.
b5 key:your mom.
c1 key:a very strange party. dad:nobody eats this.
c2 key:twenty.|really hungry.
c3 mom:it tasted like chicken.
c4 key:a fin.
c5 key:a mermaid.
c6 key:Nothing.
c7 key:still twenty.|a pimple|still has it.
c8 key:a tree with red flowers.|Yao Bikuni.|The eight-hundred-year-old nun.
c9 key:buy a ticket.|two hundred|eight hundred.
c10 key:still angry
d1 key:the children.|nobody else wanted.
d2 key:one at a time. mom:a whole mom.
d3 key:fourteen|you.
d4 key:one shoe. mom:eat.
d5 key:that was that.
e1 mom:Rude man,|He still owes me money.
e2 key:just a phase.|the samurai.
e3 key:seven hundred candles|their own forks.
e4 key:fourteen trees mom:Your brothers and sisters,
e5 key:one empty spot. you:what's that for?
e6 mom:tomatoes.
e7 key:even like tomatoes.
f1 key:slapped a bear.|near the sea.
f2 key:somebody knocks.
f3 key:At the bottom
f4 key:who knocks down there?|have feet.
f5 key:the sea.|forty miles
f6 oma:give it back.
f7 key:against the door.|is shaking.
f8 key:a scale,|a dinner plate.
f9 key:every year.|the rules.
g1 key:You get older.
g2 key:twins.
g3 key:twelve twenty-six. mom:It really isn't.
g4 key:your daughter
g5 key:your grandpa mom:that's my son.
g6 key:every morning,|a lunch box|good luck.|park.|Wear a hat.
h1 key:seventy-nine.|four stairs.
h2 key:your granddaughter.
h3 key:have a granddaughter.
h4 key:moves the pickles.
h5 key:there's soup.
h6 you:what's that?|it's glowing. mom:soup.|it's good soup.
h7 key:The box.|The knocking.|the empty spot|never for tomatoes.
h8 key:never die.|forever.|this knee.
h9 mom:please.
h10 mom:fourteen trees,|do it again.
i1 key:inside of the lid.
i2 key:Fourteen of them.|this soup.
i3 key:no, thank you.|it smells funny.|Mom, stop it.|an X
i4 key:to number fifteen.
i5 key:all said no.|plant the trees.
i6 key:smarter than us.|some space.
i7 key:one name.
i8 key:somebody knocks.|At the bottom
j1 key:ever opened|Kill me?
j2 mom:no.|No, no, no. key:open the door.
j3 key:The sea
j4 key:a mermaid.|as a bus.|a hole.|one dinner.
j5 you:I'm sorry it's so late.|a little warm.
j6 you:She was twenty,|really hungry.
j7 key:puts it back.|your mom.
j8 key:in her socks,|cries. mom:I'm so sorry.
j9 key:your lunch box. mom:eat.
j10 key:Just one. oma:now we're even.
j11 key:takes the sea,
j12 key:Number fifteen|gave it back.
k1 key:your mom screams.|a while.
k2 key:The pimple.|a hair.|it's gray.
k3 key:that happy,
k4 key:one winter.|glasses.|her back.|a break
k5 key:Two old people,|a nice son
k6 key:got it right.
l1 key:a shovel.|the empty spot you:who it's for.
l2 mom:Tomatoes,
l3 key:They're terrible.|every single one.
l4 key:eight hundred and one|forks.
l5 key:there's soup.|just soup.
l6 mom:Eat,
"""
D={i:t.split() for i,_,t in S}; O={}
for z in Q.strip().split('\n'):
    i,r=z.split(' ',1); O[i]={}
    for m in re.finditer(r'(key|mom|yuki|oma|dad|you):(.*?)(?= (?:key|mom|yuki|oma|dad|you):|$)',r):
        for ph in m[2].split('|'):
            p=ph.split(); W=D[i]; k=[a for a in range(len(W)-len(p)+1) if W[a:a+len(p)]==p]; assert k,(i,ph,W)
            for a in (k if len(k)<3 else k[:1]): O[i].setdefault(m[1],[]).append([a,a+len(p)-1])
assert set(O)==set(D),set(D)-set(O); open('web/farben.js','w').write('export const FARB='+json.dumps(O,separators=(',',':')).replace('},"','},\n"')+';\n'); print(len(O),'Zeilen')
