# Répliques de l'épisode 5 « Miraculix de Paname » : python3 textes.py → nom|voix|[ton] texte|vitesse|langue
C='dbXZnF5pfQqN00XGwlRF';P='NVRXBDmA6I8ZAldiUWuB';F='FvmvwvObRqIHojkEGh5N';M='5Qfm4RqcAer0xoyWtoHC';V='GFj5Qf6cNQ3Lgp8VKBwc'
A=', very thick Algerian accent from Oran, strongly rolled r, fast talking, no pauses'
Q=', Algerian accent, fast talking'
L=[('p01',P,'shouting very loudly, calling someone, excited',"HASNIIIII !",1.05),
('h01',C,'shouting, annoyed, outraged, strong Algerian Oran accent',"HARSSEUH ! HARSSEUH ! Qu'est-ce t'as encore ?!",1.12),
('p02',P,'laughing, amazed, very excited'+Q,"Hahaha ! Mais c'est incroyable ! Quand tu fais ta téléportation, comment tu fais ça ?",1.15),
('h02',C,'laughing loudly, proud, boasting'+A,"HAHAHA ! C'est pas donné à tout le monde d'être algérien !",1.12),
('p03',P,'curious, plotting'+Q,"Mais attends… ça marche partout, ta téléportation ?",1.14),
('h03',C,'nonchalant, deadpan'+A,"J'sais pas وَالله, pourquoi ?",1.1),
('p04',P,'very excited, having a brilliant idea'+Q,"Mais tu peux pas voyager dans les séries et sauver directement les personnages ?",1.16),
('h04',C,'confused, intrigued, loud'+A,"Comment ça ?!",1.08),
('p05',P,'excited, daring him'+Q,"Je sais pas moi… par exemple, Miraculix de Paname ! Allez, téléporte-toi dedans !",1.15),
('h05',C,'laughing, boasting, cocky'+A,"Hahaha ! Tu me prends pour qui, صَاحْبِي ? Attends, regarde.",1.13),
('h06',C,'shouting, confident, powerful'+A,"يَالله !",1.05),
('c01',F,'shouting, panicked, in the middle of a battle, heroic',"Matou ! On ne va pas tenir longtemps !",1.12),
('m01',M,'shouting, desperate, out of breath, in battle',"On a besoin d'un miracle !",1.12),
('h07',C,'shouting, outraged, furious, strong Algerian Oran accent',"HARSSEUH ! HARSSEUH ! C'est quoi ce cirque ?!",1.12),
('v01',V,'theatrical cartoon villain, outraged, shouting',"Mais… qui êtes-vous ?!",1.1),
('h08',C,'annoyed, cutting, then calm'+A,"Ferme ta gueule, toi ! Bon… allez, بِسْمِ الله.",1.12),
('h09',C,'screaming a super attack at the top of his lungs, epic, very long final vowel',"SUPER… KARANTIKAAAAAAAA !!!",1.0),
('v02',V,'long scream of terror, flying away, theatrical cartoon villain',"NOOOOOOOOOON !!!",1.0),
('c02',F,'amazed, breathless, impressed',"Mais… qui est cet homme ?!",1.12),
('h10',C,'bragging, loud, cocky'+A,"C'est bon ! Rendez pas fou, vous !",1.12),
('h11',C,'bossy, ordering, loud'+A,"Vous deux ! Enlevez vos masques !",1.12),
('h12',C,'shocked, then laughing, very excited'+A,"AHHH ! C'était vous depuis le début ?! Allez, faites-vous un bisou ! Rendez pas fou !",1.14),
('m02',M,'shy, embarrassed, awkward',"Euh… merci, monsieur ?",1.08),
('h13',C,'cool, friendly, then warning'+A,"De rien, صَاحْبِي. Et la prochaine fois, appelez-moi avant que ça parte en كَاوْكَاوْ !",1.14),
('p06',P,'extremely excited, impatient'+Q,"Alors ?! T'as kiffé ?!",1.14),
('h14',C,'laughing loudly, bragging'+A,"Hahaha ! صَاحْبِي, c'était rien ! J'ai réglé leur problème en deux secondes !",1.14),
('p07',P,'amazed, admiring'+Q,"Non وَالله… c'est incroyable !",1.12),
('p08',P,'friendly, talking to the audience, curious'+Q,"Et vous, vous voulez quel film ou dessin animé pour la prochaine fois ?",1.14)]
if __name__=='__main__':
    for n,v,t,x,s in L: print(f'{n}|{v}|[{t}] {x}|{s}|'+('fr' if n[0] in 'cmv' else 'libre'))
