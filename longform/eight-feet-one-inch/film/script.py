# Sprechertext Film 9 (28.12.).  Jede Zeile: (id, Pause davor in s, Text)
# Titel: What If Your MOM Was 8 FEET TALL and Your DAD Was 1 INCH TALL? | Japanese Legends      Bild: "8 FEET" / "1 INCH" / "LEFT SHOE!"
# Kern: Du (4 foot 2) haeltst dich fuer die falsche Groesse. Am Ende treffen sich beide genau bei DEINER Groesse: "You're where they meet."
# Rote Faeden: "Left shoe!" (erst sagt Papa, wo er ist, dann macht jemand einen Schritt) | Lampen + "sorry" | Striche am Tuerrahmen | "I don't fit in." / "Me neither." | Fenster im 2. Stock | "Halt!" | zwei Geheimnisse, ein Wunsch
# Echte Sagen: Taka-onna (Bild von 1776), Issun-boshi (Reisschale, Staebchen, Naehnadel, Oger, Glueckshammer)
TIEF={}; HOCH={}
S=[
# ---------- a Einstieg
('a1',.0,"Your mom is eight feet tall. Your dad is one inch tall. And this morning, your mom put on her left shoe. And now, nobody can find your dad."),
('a2',.8,"Nobody moves. Your mom stands in the hallway, on one leg. And you're lying on the floor, with your ear next to her foot. And very quietly, somebody says,"),
('a3',.6,"Left shoe."),
('a4',1.0,"That's a normal Monday in your house."),
('a5',.8,"But on Friday, at midnight, both of them are going to make the same mistake. You know exactly, what's going to happen. And you promised, not to say a word."),
# ---------- b Wer sie sind
('b1',2.2,"In Japan, they call your mom the Tall Woman. She's the one, who looks into your window at night. On the second floor. Without a ladder. There's a picture of her, from seventeen seventy-six."),
('b2',.8,"She's the nicest person in the world. She bumps into every lamp. And she says sorry, to every lamp."),
('b3',.9,"And your dad is Issun-boshi. That means, the one-inch boy. Every kid in Japan knows his story. He came to the big city all alone, in a rice bowl. He paddled with a chopstick. And he has a real samurai sword. It's a sewing needle."),
('b4',.8,"He's the bravest man you know. Last week, he fought a moth. It took all night."),
('b5',1.0,"And then, there's you. You're four foot two. You're much too small for your mom's world. And you're much too big for your dad's. You're the only one in your family, who's the wrong size."),
# ---------- c Zu Hause
('c1',1.1,"This is a cup. Your mom eats her egg out of it. You eat your cereal out of it. And from three to five, it's your dad's swimming pool."),
('c2',.8,"And there's only one rule in your house. Nobody takes a step, until Dad says, where he is. Butter, he shouts. Bookshelf. Cat."),
('c3',.9,"When your mom hugs you, you're just gone. It's dark in there, and it's warm. And you hear her heart, very slowly, like a big clock. When your dad hugs you, he takes your nose. With both arms."),
('c4',.9,"And on the kitchen door, there are three marks. Your dad's mark is down here. Your mom's mark is on the ceiling. And yours is somewhere in the middle."),
('c5',.8,"Every birthday, you stand there, and you hope. Maybe this year, you'll be tall, like Mom. Or small, like Dad. And every year, it's just half an inch. And everybody says, how nice."),
# ---------- d Wie sie sich fanden
('d1',1.3,"This is how they met. When people saw your mom in the window, they always screamed. They thought, she wanted to scare them. But she only wanted to see, what a living room looks like. She's never been in one. She doesn't fit."),
('d2',.8,"And one night, she looks into a window, and everybody runs away. And then, somebody shouts, halt."),
('d3',.8,"She looks left. She looks right. Down here, says the voice. And there, on the windowsill, stands a very small man, with a very small sword. And he isn't scared at all."),
('d4',.9,"Because when you're one inch tall, everybody is a giant. He didn't even notice, that she was a big one."),
('d5',.8,"And when you're eight feet tall, everybody is small. So she didn't notice either."),
('d6',.9,"They were the only two people in the world, who thought, that the other one was normal."),
('d7',.9,"Would you like to come in, he said. I don't fit in, said your mom. And he put away his sword. And he said, me neither."),
# ---------- e Der Hammer
('e1',1.3,"And in your living room, on the shelf, there's a little golden hammer. You're not allowed to touch it."),
('e2',.8,"A long time ago, your dad was swallowed by an ogre. That's in all the books. He walked around in his stomach, and poked him with the needle. And the ogre spit him out, and ran away. And he was in such a hurry, that he forgot his magic hammer."),
('e3',.8,"You swing it. You make a wish. And the wish comes true. But there's only one wish left in it."),
('e4',.8,"In the books, your dad wishes to be tall, and he marries a princess. The books are wrong. He put it on the shelf. I'm saving it, he said. For something important."),
# ---------- f Zwei Geheimnisse
('f1',1.3,"On Friday, your parents will be married for twelve years. And on Tuesday night, your dad climbs up your pillow. It takes him ten minutes. Can you keep a secret, he whispers."),
('f2',.9,"On Friday, at midnight, I'm going to use my wish. I'm going to be as tall as your mother. Because I want to dance with her. Just once. Don't tell her."),
('f3',1.0,"And you think, that's the most beautiful thing you've ever heard. And you promise."),
('f4',1.0,"And on Wednesday, your mom walks you to school. One step for her is nine for you. And at the gate, she folds herself together, until her face is next to yours. That takes a while. Can you keep a secret, she says."),
('f5',.9,"On Friday, at midnight, I'm going to take the hammer. And I'm going to be as small as your father. We've never danced. I'm always so scared, that I'll step on him. Don't tell him."),
('f6',1.4,"And you stand there. And you do the math."),
('f7',1.0,"He's going to be big. She's going to be small. There's only one hammer. And you promised both of them."),
# ---------- g Verstecken
('g1',1.2,"So you hide it. On Wednesday, you put it in the freezer, behind the peas. Your dad brings it back after an hour. He goes ice skating, behind the peas."),
('g2',.8,"On Thursday, you put it on top of the highest cupboard. Look, what was lying next to my glasses, says your mom."),
('g3',.9,"Whatever is too high for your dad, is right in front of your mom's nose. And whatever is too low for your mom, is right in front of his. There's only one place in the house, where nobody ever looks. The middle."),
('g4',.8,"So you put the hammer in your backpack. And it works."),
('g5',1.0,"And then, it's Friday evening. And your dad is sitting on the butter dish, in his good armor. And he's polishing his dancing shoes. They're two sunflower seeds. And your mom is in the kitchen, and she's dancing with the broom. She's so happy. She hits every lamp."),
('g6',.9,"Have you seen the little hammer, asks your dad. Have you seen the little hammer, asks your mom."),
('g7',1.2,"And you can't do it. You put it back."),
# ---------- h Mitternacht
('h1',1.4,"It's one minute to twelve. You're hiding behind the sofa. Down here, your dad is climbing up the shelf, on a rope. And up there, your mom is coming, on her tiptoes. It's very dark. And nobody sees anybody."),
('h2',.8,"Your dad grabs the handle. And your mom grabs the hammer. And they both close their eyes. And they both make a wish."),
('h3',2.6,"And then, there's a very tall man in your living room. He's looking around. Darling, he says. Where are you?"),
('h4',1.3,"And very quietly, somebody says,"),
('h5',.6,"Left shoe."),
('h6',1.4,"Your dad is eight feet tall. And your mom is one inch tall. And the hammer is dark."),
('h7',1.1,"It's so quiet. And then, you hear something, like a tiny little bell. That's your mom. She's laughing."),
# ---------- i Vertauscht
('i1',1.2,"On Saturday morning, your dad bumps into his very first lamp. He's so proud, that he does it again."),
('i2',.8,"And your mom moves into your old dollhouse. She walks from room to room. She sits down in every chair. And then, she just stands there, for a long time. It's the first living room, that she's ever fit in."),
('i3',.9,"And when she looks out of the window, on the second floor, there's a giant face, looking in. That's you."),
('i4',1.1,"But in the evening, your dad puts on some music. He goes down on his knees. He holds out one finger. And your mom puts both arms around it. And he's so scared to hurt her, that he doesn't move at all."),
('i5',1.0,"And they stand there, for the whole song. It's exactly like before. It's just the other way around."),
# ---------- j Der Oger
('j1',1.5,"And then, somebody knocks on the door. And the door falls into the house."),
('j2',.8,"He's red. He has two horns. And he's as big as the garage. He's been looking for twelve years, in every single house. I smell my hammer, says the ogre."),
('j3',.9,"But your dad isn't afraid of any ogre. He pulls out his sword. He runs to the door. And he isn't used to being tall."),
('j4',1.5,"So now, there's only you. And your mom. And she's one inch tall. And she's standing on the carpet, with a sewing needle. And she says, I've always wanted to know, what it looks like in there."),
('j5',1.6,"And then, you can hear your mother. From inside the ogre."),
('j6',.9,"It's lovely in here, she shouts. It has two windows. And she looks out of his nose. On the second floor."),
('j7',.9,"And she pokes him, just a little. And the ogre starts to giggle. He's very ticklish, on the inside. It was the same thing with your dad. In the books, it always says, he was in pain."),
('j8',.9,"And then, he sneezes. And your mom lands in the butter."),
# ---------- k Die richtige Groesse
('k1',1.3,"And the ogre sits down on the floor. He wipes his eyes. And you tell him everything. The two secrets, and the one hammer. And he looks at it. It isn't empty, he says. You just held it wrong."),
('k2',.9,"I can't use it, either, he says. My hands are too big. His hands were too small. Somebody made this hammer for a very special size."),
('k3',1.2,"And they all look at the handle. And then, they all look at you."),
('k4',1.2,"And you take the hammer. And it fits. It isn't too big. It isn't too small. It's the first thing in this house, that's exactly your size."),
# ---------- l Ein Tanz
('l1',1.2,"One wish, says the ogre. And for a second, you could be anything. You could be tall, like your mom. You could be small, like your dad. You'd never be the wrong size again."),
('l2',1.0,"And then, you look at them. Your dad is sitting on the floor, with frozen peas on his forehead. And your mom is standing in his hand, and she's holding on to his thumb."),
('l3',1.1,"And you close your eyes. And you say,"),
('l4',.8,"One dance."),
('l5',2.8,"And your mom isn't eight feet tall anymore. And she isn't one inch tall. And your dad isn't, either."),
('l6',1.2,"They're four foot two. Both of them."),
('l7',1.1,"They came out exactly your size."),
('l8',1.3,"And your dad looks straight ahead. And your mom looks straight ahead. And for the first time in twelve years, nobody has to look up. And nobody has to look down."),
('l9',1.2,"Halt, says your dad. Very softly. And he holds out his hand."),
('l10',3.2,"They're terrible at it. He steps on her foot. It's the first time, he's ever stepped on anybody. He's so happy, that he says it twice. I stepped on you!"),
('l11',1.4,"And then, they both hold out a hand. To you."),
('l12',1.4,"And you always thought, that you were the wrong size. But you're not too big. And you're not too small. You're where they meet."),
# ---------- m Schluss
('m1',2.0,"On Sunday morning, your mom bumps into a lamp. And your dad is swimming in your cereal. It was only one dance. But that's fine."),
('m2',.9,"The ogre stayed for breakfast. I don't fit in here, he says. And you all say, us neither."),
('m3',1.0,"And on the kitchen door, there's your dad's mark, down here. And your mom's mark is on the ceiling. And in the middle, there are three new marks. All at the same height."),
('m4',1.4,"And on Monday, your mom wants to put on her left shoe. And she stops. And she looks inside."),
('m5',1.0,"And there he is, in his good armor. And he holds out his hand. One more, he says?"),
('m6',1.2,"And she puts him on her shoulder. And she dances, all the way through the kitchen. She hits four lamps."),
('m7',.9,"He says sorry, to every single one."),
]
if __name__=='__main__':
    n=sum(len(t.split()) for _,_,t in S); p=sum(q for _,q,_ in S); print(len(S),'Zeilen',n,'Woerter; Pausen %.0f s; geschaetzt %.1f min'%(p,(n/3.02+p)/60))
    from collections import OrderedDict as O; d=O()
    for i,q,t in S: d.setdefault(i[0],[0,0]); d[i[0]][0]+=len(t.split()); d[i[0]][1]+=q
    t0=0
    for k,(w,q) in d.items(): x=w/3.02+q; print(f"{k}: ab {int(t0//60)}:{int(t0%60):02d}  {x:.0f} s"); t0+=x
    ids=[i for i,_,_ in S]; assert len(set(ids))==len(ids); assert all(k in ids for k in [*HOCH,*TIEF])
