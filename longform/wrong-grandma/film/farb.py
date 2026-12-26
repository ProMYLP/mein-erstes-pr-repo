# Farbige Worte in den Untertiteln: Schluesselwoerter gelb, Zitate in der Farbe der Figur -> web/farben.js
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,json; from script import S
R='key|oma|you|ona|rot|mary|tramp|hana|llo|ban|tod|mon'
Q="""
a1 key:slit mouth ona:am I pretty?
a2 key:a long time.
a3 oma:You're too thin,|Sit down.
a4 key:eight monsters|In slippers.
a5 key:number nine|afraid.
b1 key:eighty-three.|a very long road.|three rules.
b2 key:Shoes off.
b3 key:Nobody leaves hungry.
b4 key:you stay upstairs.|to play cards.
b5 key:three knocks.|an empty bowl,|very, very long.
b6 key:think like a monster.
b7 key:a snack bar.
c1 key:Number one|in groups, ona:Am I pretty?
c2 key:her scissors. ona:Even now? 
c3 key:found one.
c4 key:two spoons.
c5 key:her scissors.
c6 oma:Oh, good,|The hedge.
c7 key:a swan.
d1 key:no paper. rot:red paper?|Or blue paper?
d2 key:number two.|very bad.|ninety years.
d3 oma:is it soft?
d4 key:very quiet,
d5 oma:Two ply,|or three ply? rot:I'd have to check.
d6 key:With samples.
e1 key:Number three|a doll.|closer. mary:I'm right behind you.
e2 key:the phone rings.
e3 mary:This is Mary. I'm at the train station.
e4 oma:Good,|There's a store next to it. We need milk.
e5 mary:This is Mary. I'm at the store.
e6 oma:Low fat,
e7 mary:This is Mary. I'm in front of your house.
e8 oma:It's open,|Shoes off.
e9 mary:This is Mary. I'm right behind you.
e10 key:one foot tall.
e11 oma:That's whole milk,
e12 key:The phone rings.
e13 mary:This is Mary. I'm at the store.
f1 oma:Mary! Mary! Mary!
f2 key:all the lights go out.
f3 key:Wrong Mary.
f4 key:three times,|covered in blood.
f5 oma:Hold still, key:the glass cleaner.
f6 key:just a girl.|freckles.
f7 key:nobody ever held one up for her.
g1 key:a concert|The triangle.|Grandma is driving.
g2 key:number five.|the back seat is empty.
g3 key:She doesn't believe in brakes.
g4 key:nothing happens.
g5 oma:Child lock,
g6 key:arrives somewhere.|claps the loudest.
h1 key:Third floor. Third door.|Three times.
h2 key:Hanako.|Through the pipes.
h3 oma:when did you last wash this?
h4 key:two Happy Birthdays.
h5 key:maybe eight. oma:It's nine o'clock at night,|Who's picking you up?
h6 hana:Nobody,
h7 oma:How long have you been waiting?
h8 hana:Since nineteen fifty.
h9 key:her jacket,
i1 key:somebody is crying
i2 key:The weeping woman.|her children|you run.
i3 key:she can.
i4 oma:where did you see them last?
i5 key:nobody ever helped her look.
i6 key:until midnight.|you don't find them.
i7 key:one seat|nobody ever picked up.
i8 key:a little hand takes a big one.
i9 key:slowly.
j1 key:nobody came back.
j2 mon:there's an old woman.|She doesn't run.|She doesn't scream.|she takes your shoes.
j3 mon:and then?
j4 mon:you have to eat.
k1 key:Number eight|a banshee,|going to die.
k2 key:she screams.
k3 oma:Do you know what time it is?
k4 ban:I'm so sorry,|It's somebody in this house.
k5 oma:When,
k6 ban:Thursday,
k7 key:for three hours.
k8 oma:you're all wet. Come in.
k9 key:eighty-three.
l1 key:Three ply.|the car keys.|every ten minutes,
l2 mary:This is Mary. I'm in the living room. Are you still breathing?
l3 key:hold on to her apron.
l4 key:too much salt
l5 oma:it's Thursday. Upstairs.
l6 you:Please,|Not tonight.
l7 oma:Especially tonight,
m1 key:three knocks.
m2 key:her last night,
m3 key:rule number three.
m4 key:black slippers.|right through his ribs.
m5 key:a scythe
m6 key:a long time.
m7 tod:Nine years. You got tall.
m8 key:He never came for her.
m9 key:He came for you.
n1 key:very sick.|his list.|one name
n2 key:her spoon.
n3 oma:You're too thin,|Sit down.
n4 oma:One game,|If I win, the baby stays. One more week.
n5 key:Death never says no to a game.|he plays chess.
n6 key:She won.|she won again.
n7 key:four hundred and sixty-eight Thursdays
n8 key:never sick|likes cards.
n9 key:Death every Thursday,|just a woman with scissors.
o1 key:one second.
o2 key:the wrong card.
o3 tod:Rose. That's a four.
o4 oma:I know,
o5 tod:Then I win.
o6 key:happy
o7 key:his scythe|a spoon.
o8 oma:Over my dead body,
o9 tod:No. That's a different Thursday.
p1 key:eight of them.|In slippers.|heard everything.
p2 ona:Excuse me,|Am I pretty?
p3 key:He knows everything.
p4 tod:Yes?
p5 ona:Even now?
p6 rot:Red paper,|Or blue paper?
p7 key:his phone rings.
p8 mary:This is Mary. I'm right behind you.
p9 key:he loses an arm.
p10 key:She shakes her head.
p11 tramp:Child lock,
p12 key:a very clean hand.
p13 llo:This one stays,
p14 key:a very deep breath.
p15 ban:Thursday.
p16 key:afraid of him.|with one arm.|nobody is.
p17 key:he sits down again.
p18 tod:Best of three?
q1 key:the second game.|the third one,|nobody sends you to bed.
q2 oma:you had a king. The whole time.
q3 key:turn around.
q4 tod:I've had a king for nine years, Rose.
q5 key:he has to play.|good at it.
q6 oma:And tonight,
q7 tod:You played a four. What was I supposed to do? I tried to lose. I really tried.
q8 tod:I've knocked on every door in the world. You're the only one, who ever said, sit down.
r1 key:you open the door.|two rules now.
r2 ona:do you like it? key:the best hairdresser|yes.
r3 key:only sells one thing.|very, very soft.
r4 key:in delivery.|exactly where she is.
r5 key:in your teeth.|the school bus.|Everybody arrives.
r6 key:the church choir.|to stand outside.|Somebody did die
r7 key:the car.
r8 key:three o'clock,|somebody is there.|Every single day.
s1 key:a hundred and four
s2 key:play cards.|Just in case.
s3 key:as big as the house.|too many teeth.|it's shaking. mon:Is this number thirteen,|there's an old woman. And she takes your shoes.
s4 key:a long time.
s5 you:You're too thin,|Sit down.
"""
D={}
for x in S:
    t=[y for y in x[1:] if isinstance(y,str)]; D[x[0]]=t[-1].split()
def nrm(w): return w.lower()
O={}
for z in Q.strip().split('\n'):
    i,r=z.strip().split(' ',1); O[i]={}
    for m in re.finditer(r'('+R+r'):(.*?)(?= (?:'+R+r'):|$)',r):
        for ph in m[2].split('|'):
            p=[nrm(w) for w in ph.split()]; W=[nrm(w) for w in D[i]]
            if not p: continue
            k=[a for a in range(len(W)-len(p)+1) if W[a:a+len(p)]==p]; assert k,(i,ph,D[i])
            for a in (k if len(k)<3 else k[:1]): O[i].setdefault(m[1],[]).append([a,a+len(p)-1])
assert set(O)==set(D),(set(D)-set(O),set(O)-set(D))
open(ROOT+'/film/web/farben.js','w').write('export const FARB='+json.dumps(O,separators=(',',':')).replace('},"','},\n"')+';\n'); print(len(O),'Zeilen')
