# Répliques de « 23H59 – Ne réponds pas » : python3 textes.py → nom|voix|[ton] texte|vitesse|langue. j.. : le jnoun = la voix de Hasni, rendue grave ensuite (voir grave.sh)
C='dbXZnF5pfQqN00XGwlRF'
A=', very thick exaggerated Algerian accent from Oran, strongly rolled r'
L=[('h01',C,'long relaxed sigh, tired, nonchalant, alone at night'+A,"Ahhh… صَاحْبِي… enfin tranquille…",1.0),
('h02',C,'nonchalant, muttering to himself, busy'+A,"Attends… je mets juste la chemma.",1.06),
('h03',C,'confused, annoyed, suspicious'+A,"Hein ? C'est quoi ce délire encore ?",1.08),
('j01',C,'whispering slowly, cold, threatening, emotionless',"Ne regarde pas… derrière toi…",.86),
('h04',C,'whispering, frightened, breathless'+A,"C'est… c'est qui, ça ?",.96),
('j02',C,'slow, cold, menacing, amused, low voice',"Tu croyais vraiment… être seul ?",.86),
('h05',C,'panicking, terrified, shouting, begging'+A,"Non non non non ! Reste là-bas ! Reste là-bas !",1.14),
('j03',C,'whispering slowly, sinister, smiling',"Tu as peur… de toi-même ?",.84),
('h06',C,'exploding with anger, screaming, furious'+A,"MAIS TU VAS ME LAISSER TRANQUILLE, OUI ?!",1.1),
('h07',C,'screaming, furious, outraged, insulting'+A,"هَادَا مْقَوَّد ! Espèce de فَرْخ ! TU M'AS CASSÉ LA TÊTE !",1.12),
('h08',C,'long scream of rage getting louder, then shouting'+A,"AAAAAAAAH ! C'EST BON, MAINTENANT !",1.0),
('h09',C,'charging a super attack, epic, straining, each syllable very long, growing louder',"KAAAAA… RAAAAAN… TIIIII…",.9),
('h10',C,'screaming at the top of his lungs, epic, one very long vowel',"KAAAAAAAAAAAAAAAAA !!!",.9),
('j04',C,'horrible long scream of agony, terrified, dying',"NOOOOOOOOOOON ! AAAAAAAAAAH !",.9)]
if __name__=='__main__':
    for n,v,t,x,s in L: print(f'{n}|{v}|[{t}] {x}|{s}|libre')
