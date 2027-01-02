# Sprechertext Film 8 (28.12.).  Jede Zeile: (id, Pause davor in s, Text)
# Titel: What If MEDUSA Was Your Mom and the INVISIBLE MAN Was Your Dad? (You've Never Seen Either)      Bild: "DON'T LOOK!" / "WHERE'S DAD?"
# Kern: Du wohnst mit beiden zusammen und hast noch nie einen von beiden gesehen.  Mama: Papiertuete mit einem Gesicht, das DU jeden Morgen malst.  Papa: Hut, Schal, Strickjacke.
# Rote Faeden: Tueten-Gesichter | "Papa?" vor jedem Hinsetzen | Zeitung verkehrt herum, Licht aus, Schritte zaehlen, "Tell me about it" (Papa ist blind) | "Like Sunday morning" | Helden im Garten mit Schal | deine Ohren | kein Spiegel im Haus
#   | Hausaufgabe "Draw your family" -> am Ende malst du DICH | Familienfoto (Anfang: Tuete, Hut, steinerner Fotograf -> Schluss: im Spiegel)
# Mamas Gesicht wird dem Zuschauer erst im Schild gezeigt!
TIEF={k:.86 for k in ('i4','n9')}; HOCH={}
S=[
# ---------- a Einstieg
('a1',.0,"This is your family photo. That's you. That's a hat. And the gray thing on the left is the photographer."),
('a2',.8,"You're eleven years old. You live with your mom and your dad. And you've never seen either of them."),
('a3',.9,"If you look at your mom, you turn to stone. And if you look at your dad, there's nobody there."),
('a4',.9,"So in your house, there are only two rules. Never look at Mom. And never sit down, without asking first."),
('a5',.9,"Dad?"),
('a6',.8,"And on Thursday night, you're going to find out what they really look like. Both of them. It takes one bag of flour, and a man who wants to cut off your mother's head."),
# ---------- b Mama
('b1',2.2,"Your mom is Medusa. She's three thousand years old. She has twenty-three snakes on her head, and every single one of them is hungry."),
('b2',.8,"Everybody knows the story. One look at her face, and you're a rock. So at home, she wears a paper bag."),
('b3',.8,"And every morning, before school, you draw her a face. On Monday, she's happy. On Tuesday, she's surprised. On Wednesday, you almost missed the bus."),
('b4',1.1,"You've drawn your mother's face two thousand times. You just don't know, if it looks like her."),
('b5',.9,"She's a wonderful mom. She just can't go to the hairdresser. She's been to nine of them. They're all still there."),
('b6',.9,"And your garden is full of statues. They're heroes. Every few years, one of them comes, with a helmet, and a sword. He wants to cut off her head. And he always looks."),
('b7',.8,"She feels terrible about it. In the winter, she knits them scarves."),
# ---------- c Papa
('c1',1.3,"And your dad is the Invisible Man. When he's dressed, he's a hat, and a scarf, and a gray cardigan. When he isn't dressed, please knock."),
('c2',.8,"He's the best dad in the world. He's just very hard to find. You're playing hide and seek with him right now. Since Sunday."),
('c3',.8,"After lunch, there's a sandwich, floating through the living room. It takes about three hours. You don't ask."),
('c4',.8,"And before you sit down, anywhere, you always ask the chair."),
('c5',.8,"Dad?"),
('c6',1.0,"And sometimes, he's a little bit strange. He holds the newspaper upside down. He never turns on the light. And when he goes up the stairs, he counts. Fourteen. Every single time."),
('c7',.8,"You think, that's just how dads are."),
('c8',.9,"And when you show him a picture, he takes it in both hands. And he always says the same thing. That's wonderful. Tell me about it."),
# ---------- d Wie sie sich fanden
('d1',1.3,"This is how they met. Your mom lived on an island, at the end of the world, with her two sisters. Nobody had looked at her for a very long time. Well. Nobody had looked at her twice."),
('d2',.8,"And one night, there was a storm. And somebody knocked on the door."),
('d3',.8,"Don't look at me, she shouted. And she put her hands in front of her face. And a voice said, I won't."),
('d4',1.1,"And she waited. She waited for the sound. It's a kind of crack. But there was no crack."),
('d5',.9,"And she opened one eye. And there was nobody there. And nobody said, it smells wonderful in here."),
('d6',.9,"He stayed for soup. And then, he stayed for the winter. And then, he stayed."),
('d7',1.0,"So he's the only person in the world, who can look at your mom. Every day, for as long as he wants. And sometimes, you're so jealous, that you can't sleep."),
# ---------- e Wie sieht sie aus?
('e1',1.0,"So you ask him. Dad, what does she look like?"),
('e2',.9,"And it's quiet for a while. And then, he says, like Sunday morning."),
('e3',.9,"What color are her eyes, you ask. And the hat looks at the floor. Ask me something else, he says."),
# ---------- f Schule
('f1',1.4,"And then, it's Monday. And your teacher says, for Friday, everybody draws their family. What they really look like."),
('f2',.8,"So you draw your family."),
('f3',1.0,"That's a bag, says Oliver. And that's a hat. You don't have parents. You have a closet."),
('f4',1.0,"And everybody laughs. And then, Oliver looks at your ears. Everybody always looks at your ears, sooner or later. They stick out like two car doors. And where did you get those, he says."),
('f5',1.1,"And that's the thing. You don't know."),
('f6',.9,"Other kids have their mother's nose. Or their grandpa's chin. And you have a paper bag, and a hat."),
('f7',1.0,"So you make a plan. By Friday, you're going to see both of them."),
# ---------- g Papa sehen: Versuche
('g1',1.3,"You start with your dad. On Tuesday, you try blue paint. You put the bucket on top of the door, and you wait. You didn't know, that the mailman was coming."),
('g2',.8,"On Wednesday, you try steam. You boil every pot in the house. And there, for one second, is a shoulder. You're almost sure it's a shoulder."),
('g3',.9,"And on Thursday, you take flour. Five pounds. You climb on the kitchen table. The hat comes in. And you empty the whole bag."),
('g4',2.2,"And then, it's very white, and very quiet. And there, in the middle of the kitchen, stands your dad."),
('g5',1.4,"He's thinner than you thought. He has a crooked nose, and little lines next to his mouth, from laughing. And he has the biggest ears you've ever seen."),
('g6',1.1,"They stick out like two car doors."),
('g7',1.6,"You can't say anything. You just stand on the table, and you wave."),
('g8',1.3,"And he doesn't wave back."),
# ---------- h Papa ist blind
('h1',1.2,"He's smiling. But he's smiling at the refrigerator. Is that you, he says. You're so quiet."),
('h2',1.0,"You make a face. You stick out your tongue. You hold up three fingers. And nothing happens."),
('h3',1.2,"And then, you understand. You can see, because the light stops inside your eyes. But if your eyes are invisible, it doesn't stop. It goes straight through."),
('h4',.9,"That's real science, by the way. The Invisible Man is blind."),
('h5',1.4,"The newspaper. The light. The fourteen stairs. That's wonderful, tell me about it."),
('h6',1.2,"He's never seen one of your pictures. He's never seen you. And he's never seen your mom."),
('h7',1.0,"That's why he never turned to stone."),
# ---------- i Papas Geheimnis
('i1',1.3,"He sits down on the kitchen floor, in all that flour. And he tells you. That first night, on the island, your mom started to cry. You looked at me, she said. You're the first one, who ever looked at me, and stayed."),
('i2',1.0,"And she was so happy. And I couldn't tell her, he says. And the next day, I couldn't either. And now, it's been twelve years."),
('i3',1.0,"So what does she really look like, you ask."),
('i4',1.1,"I don't know, he says. But I know how she sounds, when she's reading to you. And that sounds like Sunday morning."),
('i5',1.1,"Please don't tell her. She thinks, there's one person in the world who sees her every day."),
# ---------- j Kein Spiegel
('j1',1.4,"And that night, you can't sleep. Because there's one more thing you never thought about. There isn't a single mirror in your house. Not in the hall. Not in the bathroom. Not one."),
('j2',.9,"Your mom doesn't know what she looks like, either. She only knows what the heroes say. They always shout the same word, before they look. Monster."),
('j3',1.2,"So that's your family. Nobody knows, what anybody looks like. And you've got a blank piece of paper, and it's due tomorrow."),
# ---------- k Der Held
('k1',1.4,"And then, downstairs, you hear the garden gate."),
('k2',.8,"This one isn't like the others. This one has read the book. You never look at Medusa. You only look at her reflection. That's how Perseus did it. In the book, at least. In real life, he sneezed. He's next to the roses."),
('k3',.9,"But the trick is good. So this hero has a shield, as shiny as a mirror. And he walks through the garden, backwards, past all the others."),
('k4',.8,"Your mom is asleep on the sofa. Even the snakes are asleep. And her bag is on the table."),
('k5',.9,"And the hero lifts his sword. And he looks into his shield. And behind him, somebody says, can I help you?"),
('k6',.9,"It's your dad. And on any other night, that would be the end of it. Nobody wins a fight, against somebody he can't see."),
# ---------- l Der Kampf im Dunkeln
('l1',1.0,"But it's Thursday. And your dad is still full of flour. The hero can see every bit of him. And that's your fault."),
('l2',.8,"And you're standing on the stairs. And you know something, that nobody else in this room knows. So you do the only thing, that helps."),
('l3',.8,"You turn off the light."),
('l4',1.4,"Now, nobody can see anything. And one person in this room is used to it."),
('l5',.8,"Four steps to the sofa. Two to the lamp. He knows every chair in this house. He's been sat on, in all of them."),
('l6',1.2,"It takes eleven seconds. You hear a sword. You hear a vase. You hear a grown man, falling into an umbrella stand. And then, you hear your dad. Light, please."),
# ---------- m Der Spiegel
('m1',1.2,"And you turn it on. And the shield is lying on the floor, right in front of your feet. And you look down. You don't mean to. It just happens."),
('m2',2.4,"And there's a woman in it."),
('m3',1.3,"She has a little dimple in her chin, and a gap between her teeth. And she looks a bit tired, like somebody, who's been getting up at six for eleven years. She isn't a monster. She's your mom."),
('m4',1.2,"And she sees you. That's how mirrors work, you know. If you can see somebody's eyes in a mirror, then they can see yours."),
('m5',1.0,"Don't look, she screams. And she wants to cover her face. And you say, it's okay. It's just the mirror."),
('m6',1.4,"And then, very slowly, she puts her hands down. And for the first time in your life, you look at each other."),
('m7',1.3,"And then, she looks at herself. For the first time in three thousand years. And one by one, all the snakes look, too."),
('m8',1.0,"Is it bad, she whispers."),
('m9',1.2,"No, you say. It's like Sunday morning."),
# ---------- n Beide Geheimnisse
('n1',1.6,"And your dad is standing there, in his flour. And he forgets everything he ever promised. And he says, please. What does she look like?"),
('n2',1.8,"And it's so quiet, that you can hear the refrigerator."),
('n3',1.0,"You've never seen me, says your mom. And he shakes his head. Not once, he says. I'm so sorry. I've been lying to you for twelve years."),
('n4',1.3,"And your mom looks at him, for a very long time. And then, she says,"),
('n5',.9,"Honey. You've been holding the newspaper upside down for twelve years."),
('n6',1.4,"She knew. She knew it after three days. She never said anything, because he was so proud of that newspaper."),
('n7',1.0,"Everybody who ever looked at me, is standing in the garden, she says. You never looked. And you stayed. Do you know, how much better that is?"),
('n8',1.1,"And while we're at it, she says. I wear a paper bag. On my head. With a face on it."),
('n9',1.0,"You wear a what?"),
# ---------- o Das Bild
('o1',1.5,"And then, they both turn to you. Because you're the only person in the whole world, who has seen both of them."),
('o2',.9,"So you tell them. You tell your dad about the gap between her teeth. It whistles a little, when she laughs. I know, he says. That's my favorite part. And you tell your mom about his ears."),
('o3',1.0,"How big, she asks. And you turn your head to the side. And you say, like this."),
('o4',1.6,"And she puts her hand on your ear. And she starts to laugh. And it whistles."),
('o5',1.1,"And suddenly, you know, what you have to draw."),
# ---------- p Freitag
('p1',1.5,"On Friday morning, your teacher holds up your picture. And Oliver says, that's not your family. That's just you."),
('p2',1.0,"No, you say. That's my mom's chin. That's her gap. And those are my dad's ears."),
('p3',1.4,"You spent eleven years wondering what your parents look like. And you were wearing them, the whole time."),
# ---------- q Schluss
('q1',1.5,"The hero couldn't get out of the umbrella stand. So your mom made him soup. And he told her something, that he'd read in his book. In the old days, people put her face on their front doors. And over their ovens. To keep bad things out."),
('q2',.9,"They weren't scared of it. It made them feel safe. And do you know, what the name Medusa means? It means guardian. That's true. You can look it up."),
('q3',1.1,"And there's one more thing in the book. In a mirror, everything is backwards. So on Saturday, your mom carries the shield out into the garden. And she looks at them, one last time. The other way around."),
('q4',2.0,"And now, there are thirty-one very embarrassed heroes, waiting for the bus. They all said sorry. Most of them kept the scarf. And the hairdressers just picked up their scissors again. So, they said. What are we doing today?"),
('q5',1.0,"And the photographer got a new camera. A good camera has a little mirror inside. That's true, too."),
('q6',1.2,"So this is your new family photo. That's your mom. That's your dad. He's holding very still, because of the flour."),
('q7',1.0,"And that's you, in the middle. With your eyes wide open."),
('q8',1.4,"You sit down on the sofa. And somebody says, ow."),
('q9',.8,"Sorry, Dad."),
]
if __name__=='__main__':
    n=sum(len(t.split()) for _,_,t in S); p=sum(q for _,q,_ in S); print(len(S),'Zeilen',n,'Woerter; Pausen %.0f s; geschaetzt %.1f min'%(p,(n/3.02+p)/60))
    from collections import OrderedDict as O; d=O()
    for i,q,t in S: d.setdefault(i[0],[0,0]); d[i[0]][0]+=len(t.split()); d[i[0]][1]+=q
    t0=0
    for k,(w,q) in d.items(): x=w/3.02+q; print(f"{k}: ab {int(t0//60)}:{int(t0%60):02d}  {x:.0f} s"); t0+=x
    ids=[i for i,_,_ in S]; assert len(set(ids))==len(ids); assert all(k in ids for k in [*HOCH,*TIEF])
