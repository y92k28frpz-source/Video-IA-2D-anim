# Répliques de l'épisode 3, partie 2 « Le roi des jnouns » : python3 textes.py → nom|voix|[ton] texte|vitesse|langue
C='dbXZnF5pfQqN00XGwlRF';P='NVRXBDmA6I8ZAldiUWuB';M='vfaqCOvlrKi4Zp7C2IAm'
A=', very thick Algerian accent from Oran, strongly rolled r, fast talking, no pauses'
L=[('p01',P,'terrified, trembling, whispering loudly',"Hasni… j'ai vraiment peur !",1.12),
('h02',C,'mocking, laughing loudly'+A,"Wesh صَاحْبِي ? T'es venu avec moi et maintenant tu trembles ? Haha !",1.13),
('v01',M,'demonic, slow, ominous, deep whispering loud',"Partez… Cet endroit ne vous appartient pas…",1.1),
('h03',C,'shouting, outraged, furious, strong Algerian Oran accent',"HARSSEUH ! HARSSEUH ! Qui parle ? Viens ici صَاحْبِي !",1.12),
('m01',M,'screaming, monstrous, demonic, furious',"JE VAIS DÉVORER TON ÂME !",1.08),
('h04',C,'laughing loudly, mocking'+A,"Haha ! هَادَا مْقَوَّد ! صَاحْبِي, tu crois que je suis venu ici pour faire du tourisme ?",1.13),
('h05',C,'mocking, proud, playful'+A,"Raté, صَاحْبِي !",1.08),
('h06',C,'shouting, joyful, festive, strong Algerian Oran accent',"يالله ! HARSSEUH ! HARSSEUH !",1.1),
('r01',M,'roaring, gigantic demon king, furious, thunderous',"QUI A OSÉ TOUCHER À MES SERVITEURS ?!",1.06),
('h07',C,'casual, mocking, laughing at the end'+A,"Moi صَاحْبِي ! Pourquoi ? Tu veux porter plainte ? Haha !",1.13),
('r02',M,'roaring, gigantic demon king, proud, thunderous',"JE SUIS LE ROI DE CET HÔTEL ! PERSONNE NE PEUT ME VAINCRE !",1.1),
('h08',C,'nonchalant, curious, deadpan, talking aside'+A,"Wesh, c'est lui le propriétaire ? Il faut payer combien pour sortir d'ici ?",1.13),
('p02',P,'screaming in terror, desperate, very long scream',"HASNIIIIII !!!",1.0),
('h09',C,'annoyed, calm, tired, deadpan'+A,"Bon… صَايِي. Tu commences à me casser la tête, صَاحْبِي.",1.12),
('r03',M,'screaming with all his power, demonic, roaring',"DISPARAIS À JAMAIS !",1.05),
('h10',C,'shouting, powerful, furious, strong Algerian Oran accent',"BON ! HARSSEUH ! HARSSEUH !",1.1),
('r04',M,'terrified, shocked, screaming demon',"NON ! QUELLE EST CETTE PUISSANCE ?!",1.12),
('h11',C,'screaming epic war cry, extremely proud, powerful, strong Algerian Oran accent',"صَاحْبِي ! أَنَا الشَّاب حَسْنِي الوَهْرَانِي !",1.05),
('p03',P,'amazed, shocked, out of breath, admiring',"Hasni… mais c'était incroyable ! Tu as détruit le roi des jnounes !",1.15),
('p04',P,'gentle, curious, teasing',"Alors… ça va, ta dépression ?",1.1),
('h12',C,'amused, proud, outraged'+A,"T'es مْقَوَّد toi ! Comment tu veux être en dépression, quand t'es un Algérien ?!",1.13),
('h13',C,'loud, amused, proud, talking to the camera'+A,"هَادَا مْقَوَّد !",1.05)]
if __name__=='__main__':
    for n,v,t,x,s in L: print(f'{n}|{v}|[{t}] {x}|{s}|'+('libre' if n[0]=='h' else 'fr'))
