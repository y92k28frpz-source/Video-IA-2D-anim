C='dbXZnF5pfQqN00XGwlRF';D='5Qfm4RqcAer0xoyWtoHC';T='IRHApOXLvnW57QJPQH2P';S='aQROLel5sQbj1vuIVi6B'
A=', very thick Algerian accent from Oran, strongly rolled r, fast talking, no pauses'
L=[('h00',C,'laughing loudly, mocking'+A,'هَادِي هِيَّ la boxe تَاعَك ؟ Haha !',1.1),
('h01',C,'singing slowly, long held notes, melancholic love song'+A.replace(', fast talking, no pauses',''),'Aaaaaaah يا قلبييييي…',.88),
('h02',C,'relaxed, answering the phone'+A,'Allô صاحبي ! Ça va ?',1.1),
('d01',D,'crying, sobbing, panicking, voice breaking',"Hasniiii ! S'il te plaît, viens m'aider ! Je vais combattre, j'ai trop peur, il va me tuer !",1.12),
('h03',C,'shocked, mocking, amused'+A,"واش ؟! هَادَا مْقَوَّد ؟ T'as peur قَاع هَاكَا ؟",1.1),
('d02',D,'crying, begging, desperate',"Je t'en supplie, viens vite !",1.12),
('h04',C,'confident, unbothered'+A,"صَحَّة صَاحْبِي ! Bouge pas, j'arrive !",1.12),
('h05',C,'ordering, calling out loud'+A,"حبّسلي l'instru !",1.1),
('h06',C,'shouting, outraged, strong Algerian Oran accent',"HARSSEUH ! HARSSEUH !",1.1),
('s01',S,'shouting, boxing ring announcer, hyped, epic',"Mesdames et messieurs ! Dans le coin jaune, Doumbi ! Dans le coin rouge, Tank ! Que le combat commence !",1.15),
('d03',D,'screaming with relief and joy',"Hasniiiiii !",1.0),
('h07',C,'bored, nonchalant, looking around'+A,"Il est où, هَادَا المْقَوَّد ؟",1.1),
('t01',T,'furious, aggressive, shouting',"Who are you? Get out of here!",1.05),
('h08',C,'laughing loudly'+A,"Haha ! صَاحْبِي، c'est Hasni الوَهْرَانِي !",1.1),
('t02',T,'roaring, screaming in rage, charging',"Raaaaah! Come here!",1.0),
('h09',C,'laughing loudly, mocking, dancing'+A,"يالله ! هَادِي هِيَّ la boxe تَاعَك ؟ Haha !",1.12),
('t03',T,'screaming with rage',"I'm gonna destroy you!",1.05),
('h10',C,'shouting, laughing, mocking'+A,"Ohhh le bâtard ! هَادَا مْقَوَّد !",1.1),
('h11',C,'suddenly annoyed, fed up'+A,"Bon, ça y est, j'ai pas que ça à faire, moi !",1.12),
('h12',C,'screaming at the top of his lungs, epic battle cry, rolled r',"Super karantika !",.95),
('d04',D,'amazed, stunned, breathless',"Hasni… mais comment tu fais ça ?!",1.08),
('h13',C,'calm, proud, cool'+A,"Ci parce que ji suis algérien.",1.05),
('h14',C,'deadpan, unimpressed'+A,"هَادَا مْقَوَّد.",1.0)]
import sys
W=sys.argv[1]
for i,(n,v,t,x,s) in enumerate(L):
    if i%4==int(W): print(f'{n}|{v}|[{t}] {x}|{s}|'+('en' if n[0]=='t' else 'fr' if n[0] in 'ds' else 'libre'))
