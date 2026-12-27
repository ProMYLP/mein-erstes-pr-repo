# Sprechertext Film 6, Fassung 1 (27.12.).  Jede Zeile: (id, Pause davor in s, Text)
# Titel: What If the GRIM REAPER Was Your Dad and MOTHER NATURE Was Your Mom? (Never Clap)     Bild: "DON'T CLAP!"
# Roter Faden: rechte Hand (Mama, waechst) | linke Hand (Papa, hoert auf) im schwarzen Handschuh | Regel: nie klatschen | Papa nimmt nur den Aermel
#   | Katze zaehlt herunter | Hunde kommen gerannt -> Tennisball | Milch-Aufkleber | Onkel und sein Knie | "You're late" | Herbst = sie halten sich an der Hand -> dein Name
# TIEF = Papas Stimme (tiefer, langsamer), HOCH = Mamas Ruf am Schluss
TIEF={k:.80 for k in ('c3','e6','e8','g3','g5','g7','h5','n3','n10','p3','p9')}
HOCH={'q6':1.1}
S=[
# ---------- a Einstieg
('a1',.0,"It's breakfast. You touch the bread with your right hand. And now, it's a wheat field."),
('a2',.8,"You touch the milk with your left hand. And now, it's cheese."),
('a3',.9,"Your right hand is from your mom. Everything she touches, grows. Your left hand is from your dad. Everything he touches, grew."),
('a4',1.0,"And in your house, there's only one rule. It's on the fridge, in big red letters. Never clap."),
('a5',.9,"Nobody ever told you why. And on the ninth of November, you're going to do it anyway."),
# ---------- b Wer sie sind
('b1',2.4,"Everybody knows your dad. He's very tall, he's very thin, and he has a long black coat. People have been painting him for more than six hundred years."),
('b2',.8,"He isn't mean. He's just very, very punctual."),
('b3',.8,"And everybody knows your mom. She made the trees, and the bees, and the whole ocean. She also made the mosquito. Everybody has a bad day, she says."),
('b4',.8,"She starts things. And he finishes them. They've been working together, for almost four billion years."),
('b5',.7,"There's only one little jellyfish, that cheats. When something goes wrong, it turns back into a baby, and starts again. That's really true. Your dad doesn't want to talk about it."),
# ---------- c Wie sie sich fanden
('c1',1.2,"This is how they met. The first thing your mom ever made was green, and a little bit slimy, and she was so proud of it. And one week later, a tall man in a black coat wanted to pick it up."),
('c2',.7,"Excuse me, said your mom. Who are you? And he took off his hood."),
('c3',.7,"I'm the next part."),
('c4',.9,"He felt so bad about it, that he brought her flowers. Of course, they were dead when he got there. So she touched them, and they were fine."),
('c5',.7,"He still brings her flowers, every Friday. It's the same bouquet."),
('c6',1.0,"And then, you were born. The doctor held your right hand, and his wooden chair had leaves. He held your left hand, and his watch stopped."),
('c7',.8,"Ten fingers, he said. And then he went on vacation."),
# ---------- d Leben mit Mama
('d1',1.2,"Living with your mom is wonderful. It's just a little bit crowded. There's a family of birds in her hair. And the kitchen table still grows apples, because nobody ever told it, that it's a table."),
('d2',.7,"You're the only kid in school, whose lunch has to be watered."),
('d3',.7,"And when she's angry, she doesn't shout. It just starts to rain. Only in your room."),
# ---------- e Leben mit Papa
('e1',1.1,"Your dad comes home at six. You always know it, because all the flowers in the hallway fall over. One after the other."),
('e2',.8,"He mows the lawn in one second. And on Thursdays, he plays cards with an old lady. He always lets her win. Don't tell her."),
('e3',.9,"And then, there's your cat. When you got him, his name was Nine."),
('e4',.9,"Now, his name is Six."),
('e5',.8,"He isn't a very careful cat."),
('e6',2.2,"Five."),
('e7',1.2,"But there's one thing, that your dad never does. He never holds your hand. When you cross the street, he takes your sleeve, with two fingers. Once, you asked him why. And he looked away. And he said,"),
('e8',.7,"My hands are cold."),
# ---------- f Deine zwei Haende
('f1',1.2,"Everybody loves your right hand. In kindergarten, you picked up an apple core. And ten minutes later, there was apple pie for the whole class. But the left hand stays in a black glove. All day. Even in the bathtub."),
('f2',.8,"And you never clap. At the school concert, everybody claps, and you wave. And when they sing, if you're happy and you know it, you have to leave the room."),
# ---------- g Berufetag
('g1',1.3,"And then, it's September. And it's Career Day. There's a firefighter. There's a dentist. And there's your dad."),
('g2',.8,"He practiced for three weeks. He even has little cards. He looks at the whole class. And he says,"),
('g3',.7,"I knew all of your great-grandparents."),
('g4',1.2,"Nobody says a word."),
('g5',1.0,"Lovely people."),
('g6',1.1,"And then, a boy raises his hand. What's the best part of your job? And your dad puts away his cards. And he thinks about it, for a long time."),
('g7',1.0,"The dogs."),
('g8',.9,"People are always a little bit afraid of him, he says. But the dogs come running. Every single time. They think, he's there to play."),
('g9',.9,"It's the best thing anybody said, the whole day. And you're so proud of him. For nine seconds."),
('g10',.8,"Because he's so happy, that he forgets about his hands. And on his way out, he pets the class hamster."),
('g11',2.0,"You fix it, of course. You touch the hamster with your right hand. But you're so nervous, that you hold on a little bit too long."),
('g12',1.0,"The hamster is fine. He's ten feet tall now. He makes the electricity for the whole school."),
('g13',.9,"But the next day, nobody wants to sit on your left side. And on your right side, there are nineteen kids."),
# ---------- h Der Satz
('h1',1.2,"And that evening, at dinner, you say it. I wish I had two hands from Mom."),
('h2',1.4,"It's very quiet. Even the table stops growing."),
('h3',.9,"Your dad folds his napkin. He goes down to the basement. And he hangs up his scythe, right next to the sled."),
('h4',.9,"And the next morning, he's wearing yellow rubber gloves."),
('h5',.8,"From now on, I'm a normal dad."),
('h6',.9,"And he never takes them off again. Not for work. Not for dinner. And your mom looks at the calendar. And she doesn't say anything."),
# ---------- i Normale Berufe
('i1',1.2,"So your dad needs a normal job. First, he works in a hospital. It's the best day, in the history of the hospital. He walks in. And everybody gets up, and goes home."),
('i2',.8,"Then, he's a lifeguard. He only stands there. And nobody goes into the water, for two weeks."),
('i3',.8,"And then, he finds something, that he's really good at. At the grocery store, he puts the dates on the milk. He doesn't have to look it up. He just knows."),
# ---------- j Nichts hoert auf
('j1',1.2,"And at first, everything is wonderful. The flowers stay fresh. The strawberries stay fresh. It's the longest summer in the world."),
('j2',.8,"And then, it's October. And all the mosquitoes are still there. All of them."),
('j3',.8,"Because things still start, you know. They just don't stop anymore."),
('j4',.8,"The grass is higher than the school bus. The mailman has had the hiccups, for nine days. And the math lesson started on Tuesday. The bell just doesn't ring."),
('j5',.7,"At the movies, the hero has saved the world four hundred times. And it never says, the end. And your uncle is still telling the story about his knee."),
('j6',.8,"The cat found out first. He bought a skateboard."),
# ---------- k Mama ist muede
('k1',1.2,"But it's the worst for your mom. Everything grows, and nothing ever stops, and she can't sleep. Because your mom only sleeps in the winter. That's what winter is."),
('k2',.8,"And some things need that. An apple seed, that never had a winter, just doesn't grow. That's really true, too. First, it has to be cold. And first, it has to be quiet."),
('k3',.8,"There's moss under her eyes. And last night, she watered the television."),
# ---------- l Mrs. Pepper
('l1',1.3,"Next door lives Mrs. Pepper. She's a hundred and one. And every morning, she sits on her porch, in her good coat. With a suitcase. And a tennis ball."),
('l2',.8,"Are you going on a trip, you ask her. Somebody was supposed to pick me up, she says. Five weeks ago, on a Tuesday. He's never late."),
('l3',.8,"And she isn't sad. That's the strange thing. She looks like somebody, who's waiting for the last bus home."),
('l4',.8,"I had such a good time, she says. But I'm so tired, sweetheart."),
('l5',1.2,"And for the first time in your life, you understand, what your dad does for a living."),
# ---------- m Was der Herbst ist
('m1',1.4,"It's the ninth of November. It's ninety degrees. And you ask your mom, why is it still summer? And she looks at the calendar. Because we didn't hold hands this year, she says."),
('m2',1.0,"And then, she tells you. A long time ago, your dad picked up one of her leaves. He only wanted to look at it. And it didn't turn gray. Not right away. First, it was yellow. And then, it was orange. And then, it was red. And your mom said, do that again."),
('m3',1.0,"So every year, in September, your parents hold hands. That's all. That's what autumn is."),
('m4',.9,"It's the most beautiful thing she ever made. And she didn't make it alone."),
('m5',1.1,"And you look at your right hand. And you look at your left hand. And now you know, why you're not allowed to clap."),
# ---------- n Das Klatschen
('n1',1.3,"You find your dad at the grocery store, in the middle of the night. He's still putting the stickers on the milk. But they're all empty."),
('n2',.8,"Dad, you say. Mrs. Pepper is waiting. And he looks at his yellow gloves."),
('n3',.8,"Somebody could get hurt."),
('n4',1.0,"So you take off your glove. The black one. You haven't looked at that hand in years. It's thin, and it's pale. And it looks exactly like his."),
('n5',.9,"And then, you do the one thing, that you're never allowed to do."),
('n6',3.2,"It starts very small. With one leaf. And then, it's the whole tree. And then, it's the whole street."),
('n7',.9,"It isn't gray. And it isn't scary. It smells like apples, and like rain."),
('n8',.8,"That's your hand, you say. And that's Mom's. And look, what they can do."),
('n9',.9,"And your dad picks up a leaf. And he looks at it, for a very long time."),
('n10',1.0,"That's her red."),
('n11',1.1,"And then, very slowly, he takes off the yellow gloves. And you hold out your hand. The left one."),
('n12',.9,"He's four billion years old. And he's never been so afraid. And then, he takes it."),
('n13',2.2,"And nothing happens."),
('n14',1.0,"Nothing turns gray. Nothing stops. It's just a hand. It's a little bit cold. They both are."),
('n15',1.1,"Your whole life, you thought it was the wrong one. But it's the only hand in the world, that he can hold. Just like that. On a Monday."),
# ---------- o Der schnellste Herbst
('o1',1.4,"When you come home, your mom is standing in the door. She's so tired, that there's a mushroom on her shoulder."),
('o2',.8,"You're late, she says. And your dad doesn't say anything. He only holds out his hand."),
('o3',2.6,"And the whole world turns gold."),
('o4',1.8,"The mosquitoes are gone. The hiccups stop. The bell rings. At the movies, it says, the end. And your uncle says, well, anyway."),
('o5',1.0,"It's a whole autumn, in one single night. And when the last leaf comes down, your mom is asleep, on your dad's shoulder. He carries her upstairs. And he turns off the light."),
('o6',1.4,"And it starts to snow."),
# ---------- p Mrs. Peppers Bus
('p1',1.4,"But there's one more thing to do. And for the first time, your dad asks you, if you want to come to work with him."),
('p2',.9,"Mrs. Pepper is still sitting on her porch. You're late, she says."),
('p3',.7,"I'm sorry. It was a family thing."),
('p4',.8,"I know, she says. I saw the leaves."),
('p5',1.0,"Your dad carries the suitcase. And you walk down the street together, through the snow. Very slowly, because she's a hundred and one. And then, a little bit faster. Because with every step, she's a little bit younger."),
('p6',.9,"And at the end of the street, there's a light. And she stops. Did he wait for me, she asks."),
('p7',1.6,"And then, something comes running. It's small, and it's brown. And it's so fast, that it falls over its own ears."),
('p8',1.2,"And Mrs. Pepper takes out the tennis ball."),
('p9',2.0,"The best part of the job."),
# ---------- q Schluss
('q1',1.8,"You don't wear the glove anymore. It turns out, that hand is really useful. It turns off alarm clocks. It ends math tests. And it ends the story about the knee."),
('q2',.8,"The cat's name is One now. He wears a helmet. And he looks left, and right, before he drinks his milk."),
('q3',.9,"Your dad went back to work. But every morning, he walks you to the bus. And when you cross the street, he doesn't take your sleeve anymore."),
('q4',1.2,"In four billion years, your parents only made two things together. One of them is red and gold, and it comes every September."),
('q5',1.0,"And the other one is late for school again."),
('q6',.8,"Autumn! The bus is here!"),
]
if __name__=='__main__':
    n=sum(len(t.split()) for _,_,t in S); p=sum(q for _,q,_ in S); print(len(S),'Zeilen',n,'Woerter; Pausen %.0f s; geschaetzt %.1f min'%(p,(n/3.02+p)/60))
    from collections import OrderedDict as O; d=O()
    for i,q,t in S: d.setdefault(i[0],[0,0]); d[i[0]][0]+=len(t.split()); d[i[0]][1]+=q
    print({k:round((w/3.02+q)) for k,(w,q) in d.items()}); ids=[i for i,_,_ in S]; assert len(set(ids))==len(ids); assert all(k in ids for k in [*HOCH,*TIEF])
