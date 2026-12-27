# Répliques de l'épisode 2 « Super Hamrawi » : python3 textes.py → nom|voix|[ton] texte|vitesse|langue
C='dbXZnF5pfQqN00XGwlRF';P='NVRXBDmA6I8ZAldiUWuB';V='O31r762Gb3WFygrEOGh0';M='vfaqCOvlrKi4Zp7C2IAm'
A=', very thick Algerian accent from Oran, strongly rolled r, fast talking, no pauses'
L=[('h00',C,'laughing loudly, mocking'+A,"Haha ! Une poupée ؟! يالله !",1.1),
('h01',C,'singing slowly with emotion, long held melodic notes, melancholic rai love song, vibrato','Aaaaaaah يا قلبييييي…',.92),
('h02',C,'shouting, outraged, strong Algerian Oran accent',"HARSSEUH ! HARSSEUH !",1.1),
('p01',P,'panicking, breathless, begging',"Hasni ! Il faut que tu nous aides ! Cette poupée s'appelle Annabila. Elle terrorise tout le monde !",1.15),
('h03',C,'amused, mocking, laughing'+A,"واش صَاحْبِي ؟ Une poupée ? Haha ! هَادَا مْقَوَّد ! Tu m'appelles pour une poupée ?",1.13),
('p02',P,'very serious, scared, whispering loudly',"Hasni, je suis sérieux ! Elle a tué tous ceux qui sont entrés dans cette maison !",1.15),
('h04',C,'relaxed, unbothered, confident'+A,"Bon, صَحَّة, bouge pas صَاحْبِي. Je vais lui apprendre le respect.",1.12),
('h05',C,'surprised then amused, complaining'+A,"Wesh ?! Même la porte, elle est m'kaw-da, ici !",1.05),
('a01',V,'creepy whisper, slow, childlike, haunted doll',"Tu n'aurais jamais dû entrer ici…",1.0),
('h06',C,'laughing loudly, mocking'+A,"Haha ! صَاحْبِي, t'es مْقَوْدَة toi ! Tu me connais pas ou quoi ?",1.12),
('a02',V,'screaming, demonic, furious',"Je vais prendre ton âme !",1.05),
('h07',C,'shouting, shocked and amused'+A,"Ohhhh ! La bâtarde !",1.05),
('a03',V,'screaming, evil, powerful, possessed',"Je suis le démon le plus puissant !",1.05),
('h08',C,'laughing, dismissive'+A,"Haha ! Ta gueule !",1.05),
('h09',C,'shouting, dancing, party mood'+A,"يالله ! HARSSEUH ! HARSSEUH !",1.1),
('h10',C,'singing loudly like a football fan in the stadium, joyful chant'+A.replace(', fast talking, no pauses',''),"Ohé ohé ohé ohé ! Vive Mouloudia !",1.0),
('a04',M,'roaring, gigantic demon, furious',"Je vais te détruire, Cheb Hasni !",1.05),
('h11',C,'sighing, suddenly annoyed, fed up'+A,"Bon, ça y est… j'ai pas que ça à faire, صَاحْبِي.",1.12),
('h12',C,'screaming at the top of his lungs, epic battle cry, rolled r',"Super Hamraouiiii !",.95),
('a05',M,'terrified, screaming, panicking',"Non ! Impossible !",1.08),
('h13',C,'screaming with rage, throwing a punch, epic battle cry',"Cent six !",1.0),
('a06',V,'crying, traumatized, tiny scared voice, sobbing',"S'il te plaît… ne me fais plus de mal…",1.05),
('h14',C,'ordering, amused, proud'+A,"Alors dis : vive l'Algérie !",1.08),
('a07',V,'shouting, crying, scared, obeying',"Vive l'Algérie ! Et Cheb Hasni !",1.08),
('h15',C,'deadpan, amused, talking to the camera'+A,"هَادِي مْقَوْدَة !",1.0)]
if __name__=='__main__':
    for n,v,t,x,s in L: print(f'{n}|{v}|[{t}] {x}|{s}|'+('libre' if n[0]=='h' else 'fr'))
