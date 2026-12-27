# Répliques de l'épisode 4 « Slimini » : python3 textes.py → nom|voix|[ton] texte|vitesse|langue
C='dbXZnF5pfQqN00XGwlRF';M='JvNKdNXWUbl2cNBNljB9';J='j1qkMM79X5JLC4ZM86vA'
A=', very thick Algerian accent from Oran, strongly rolled r, fast talking, no pauses'
B=', thick Algerian accent, over the top, fast talking'
L=[('s01',M,'boasting, offended, proud'+B,"Moi, tu me dis pas « sale blédard » ! Moi je suis Slimini, صَاحْبِي !",1.12),
('h01',C,'annoyed, suspicious, deadpan'+A,"شْكُون هَادَا ؟!",1.05),
('s02',M,'boasting, angry, proud'+B,"Moi, personne me manque de respect !",1.12),
('h02',C,'shouting, outraged, furious'+A,"Qu'est-ce qu'il fait ce فَرْخ ؟! هَادَا رَاه يْحَشَّم فِي بْلَادْنَا !",1.12),
('h03',C,'calm, confident, cool'+A,"يالله… téléportation !",1.05),
('s03',M,'screaming with joy, hysterical fan, crying of happiness, very long',"OOOOOOOH ! CHEB HASNI ! MON FRÈRE !!!",1.1),
('s04',M,'screaming, hysterical fan, begging'+B,"JE PEUX AVOIR UN AUTOGRAPHE ?!",1.12),
('h04',C,'shouting, outraged, disgusted'+A,"Attends toi ! Qu'est-ce tu fais, نْتَا ؟! مْقَوَّد !",1.12),
('h05',C,'shouting, outraged, furious'+A,"T'es en train de nous ficha là, avec ton accent de merde !",1.13),
('s05',M,'delighted, honored, laughing, naive'+B,"Ahhh صَايِي mon frère ! C'est une honneur !",1.12),
('h06',C,'exasperated, shouting, tired'+A,"Honneur ?! صَاحْبِي, assis-toi, tu me donnes mal à la tête !",1.13),
('j01',J,'shocked, stammering, professional TV journalist',"Monsieur Hasni… comment expliquez-vous votre apparition ?",1.15),
('h07',C,'annoyed, cutting, deadpan'+A,"Ferme ta gueule deux secondes, je règle un problème national.",1.13),
('s06',M,'begging, admiring, emotional fan'+B,"Cheb, franchement, je suis ton plus grand fan !",1.14),
('h08',C,'doubtful, mocking, deadpan'+A,"Ah ouais ? Chante-moi une chanson.",1.12),
('s07',M,'singing very badly, off-key, out of tune, passionate, voice cracking',"Ana… ana… anaaaa l'amouuuur… ya lilaaaaaay !",1.0),
('h09',C,'screaming in pain, horrified, desperate'+A,"AAAAAH ! Coupez le micro ! Appelez la protection civile !",1.13),
('s08',M,'offended, sad, naive'+B,"Mais Cheb, j'ai une voix mélodieuse !",1.12),
('h10',C,'disgusted, exasperated, short'+A,"Frère… toi !",1.05),
('s09',M,'very excited, enthusiastic'+B,"Attends Cheb, on fait une trend TikTok ensemble !",1.15),
('h11',C,'confused, disgusted'+A,"Une quoi ?!",1.05),
('s10',M,'excited, enthusiastic'+B,"Une trend, mon frère ! Regarde, c'est facile !",1.15),
('s11',M,'screaming, singing, hysterical, very long vowels, crying of joy',"ALLÔ DOUDOUUUUUUU !",1.05),
('h12',C,'shocked, whispering then shouting, horrified'+A,"يَا رَبِّي… Espèce de cent six ?!",1.1),
('s12',M,'screaming, singing, hysterical'+B,"ALLÔ DOUDOUUU ! Ahhh صَايِي mon frère !",1.08),
('h13',C,'powerful, furious, slow then exploding, epic'+A,"صَاحْبِي… رَانِي شْعَلْت !",1.03),
('s13',M,'long scream of terror, flying away',"AAAAAAAAAAAAH !!!",1.0),
('j02',J,'shocked, breathless, TV journalist',"Mais… qu'est-ce que vous venez de faire ?!",1.13),
('h14',C,'calm, serious, giving advice, deadpan'+A,"Écoute-moi bien… c'est pas un Algérien, lui. L'écoute pas.",1.12)]
if __name__=='__main__':
    for n,v,t,x,s in L: print(f'{n}|{v}|[{t}] {x}|{s}|'+('fr' if n[0]=='j' else 'libre'))
