# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', -4.28, -3.50, 1660, '{\\fs104}*YALLAH !*'),
 ('p', -2.43, -1.17, 1660, '{\\fs104}*HARSSEH ! HARSSEH !*'),
 ('p', -1.15, -.12, 1660, 'C’est quoi/ce *cirque* ?!'),
 ('p', 2.12, 3.28, 1660, '{\\fs104}*HASNIIIII !*'),
 ('p', 3.47, 4.72, 1660, '{\\fs104}*HARSSEH ! HARSSEH !*'),
 ('p', 4.74, 5.65, 1660, 'Qu’est-ce t’as/*encore* ?!'),
 ('p', 5.82, 7.45, 1660, 'Hahaha ! Mais c’est/*incroyable* !'),
 ('p', 7.47, 8.52, 1660, 'Quand tu fais/ta *téléportation*,'),
 ('p', 8.54, 9.38, 1660, 'comment tu fais ça ?'),
 ('p', 9.52, 11.22, 1660, '{\\fs104}*AHAHAHA !*'),
 ('p', 11.24, 12.3, 1660, 'C’est pas donné/à *tout le monde*'),
 ('p', 12.32, 13.35, 1660, 'd’être *algérien* !'),
 ('p', 14.07, 14.68, 1660, 'Mais attends…'),
 ('p', 14.7, 16.33, 1660, 'ça marche *partout*,/ta téléportation ?'),
 ('p', 16.42, 17.64, 1660, 'J’sais pas wallah,/*pourquoi* ?'),
 ('p', 17.74, 19.05, 1660, 'Mais tu peux pas voyager/dans les *séries*'),
 ('p', 19.07, 20.7, 1660, 'et sauver directement/les *personnages* ?'),
 ('p', 20.78, 21.45, 1660, '{\\fs104}*Comment ça ?!*'),
 ('p', 22.02, 22.82, 1660, 'Je sais pas moi…'),
 ('p', 22.84, 24.4, 1660, 'par exemple,/*Miraculix de Paname* !'),
 ('p', 24.42, 25.55, 1660, 'Allez, *téléporte-toi*/dedans !'),
 ('p', 25.67, 26.58, 1660, '{\\fs104}*Hahaha !*'),
 ('p', 26.6, 27.93, 1660, 'Tu me prends/pour *qui*, sahbi ?'),
 ('p', 27.95, 28.7, 1660, 'Attends, *regarde*.'),
 ('p', 28.98, 29.75, 1660, '{\\fs104}*YALLAH !*'),
 ('p', 32.42, 33.98, 1660, 'Matou ! On ne va pas/*tenir longtemps* !'),
 ('p', 34.07, 35.33, 1660, 'On a besoin/d’un *miracle* !'),
 ('p', 37.32, 38.6, 1660, '{\\fs104}*HARSSEH ! HARSSEH !*'),
 ('p', 38.62, 39.63, 1660, 'C’est quoi/ce *cirque* ?!'),
 ('p', 39.72, 40.72, 1660, 'Mais… *qui êtes-vous* ?!'),
 ('p', 40.82, 41.65, 1660, '*Ferme ta gueule*, toi !'),
 ('p', 41.67, 42.58, 1660, 'Bon… allez,/bismillah.'),
 ('p', 43.12, 43.88, 1660, '{\\fs104}*SUPER…*'),
 ('p', 43.9, 46.55, 1660, '{\\fs104}*KARANTIKAAAA !!!*'),
 ('p', 46.62, 48.15, 1660, '{\\fs104}*NOOOOOON !!!*'),
 ('p', 49.72, 51.0, 1660, 'Mais… *qui est*/cet homme ?!'),
 ('p', 51.07, 51.8, 1660, 'C’est *bon* !'),
 ('p', 51.82, 53.03, 1660, '*Rendez pas fou*, vous !'),
 ('p', 53.12, 53.9, 1660, 'Vous deux !'),
 ('p', 53.92, 54.8, 1660, 'Enlevez vos *masques* !'),
 ('p', 56.27, 56.82, 1660, '{\\fs104}*AHHH !*'),
 ('p', 56.84, 58.1, 1660, 'C’était *vous*/depuis le début ?!'),
 ('p', 58.14, 59.33, 1660, 'Allez, faites-vous/un *bisou* !'),
 ('p', 59.35, 60.08, 1660, '*Rendez pas fou* !'),
 ('p', 63.32, 65.38, 1660, 'Euh… *merci*,/monsieur ?'),
 ('p', 65.47, 66.35, 1660, 'De rien, *sahbi*.'),
 ('p', 66.37, 67.45, 1660, 'Et la prochaine fois,/*appelez-moi*'),
 ('p', 67.47, 68.78, 1660, 'avant que ça parte/en *kawkaw* !'),
 ('p', 71.37, 72.7, 1660, 'Alors ?!/T’as *kiffé* ?!'),
 ('p', 72.77, 73.48, 1660, '{\\fs104}*Hahaha !*'),
 ('p', 73.5, 74.93, 1660, 'Sahbi, c’était *rien* !'),
 ('p', 74.95, 76.7, 1660, 'J’ai réglé leur problème/en *deux secondes* !'),
 ('p', 76.77, 77.72, 1660, 'Non wallah…'),
 ('p', 77.74, 78.85, 1660, 'c’est *incroyable* !'),
 ('p', 78.97, 79.3, 1660, 'Et *vous*,'),
 ('p', 79.32, 80.98, 1660, 'vous voulez quel *film*/ou *dessin animé*'),
 ('p', 81.0, 81.84, 1660, 'pour la *prochaine fois* ?'),
 ('p', 82.57, 83.95, 1660, '{\\fs104}Hada *mquawoud*…')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [x_.replace('∗', '•') for x_ in [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
# grands titres : accroche et retour en arrière
out += [f'Dialogue: 1,{h(a)},{h(b)},T,,0,0,0,,{{\\pos(540,{y}){an}}}{x}' for a, b, y, x, an in [
  (0, 2.45, 190, '{\\fs112}IL RENTRE DANS', ''), (0, 2.45, 296, '{\\fs132\\c&H4B2DFF&}LA TÉLÉ ?!', ''),
  (4.43, 6.35, 1330, '{\\fs260\\c&H3CC2FF&}2H', '\\fscx40\\fscy40\\t(0,130,\\fscx112\\fscy112)\\t(130,210,\\fscx100\\fscy100)'), (4.43, 6.35, 1530, '{\\fs180}PLUS TÔT…', '\\fscx40\\fscy40\\t(0,130,\\fscx112\\fscy112)\\t(130,210,\\fscx100\\fscy100)')]]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\nStyle: T,Bangers,150,&H00FFFFFF,&H00FFFFFF,&H00140608,&H00140608,0,0,0,0,100,100,1,0,1,11,6,5,40,40,0,1' + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
