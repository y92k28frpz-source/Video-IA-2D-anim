# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', 0.28, 1.75, 1660, 'Moi, tu me dis pas/« *sale blédard* » !'),
 ('p', 1.77, 3.75, 1660, 'Moi, je suis/*Slimini*, sahbi !'),
 ('p', 4.37, 5.20, 1660, '{\\fs104}*Chkoune* hada ?!'),
 ('p', 5.52, 7.40, 1660, 'Moi, personne me/*manque de respect* !'),
 ('p', 7.62, 8.72, 1660, 'Qu’est-ce qu’il fait/ce *farkh* ?!'),
 ('p', 8.74, 9.95, 1660, 'Hada rah *yhachem*/f’bledna !'),
 ('p', 10.47, 11.70, 1660, 'Yallah…/*téléportation* !'),
 ('p', 14.52, 18.40, 1660, '{\\fs104}OOOOH ! *CHEB HASNI* !/MON FRÈRE !!!'),
 ('p', 18.72, 20.25, 1660, 'Je peux avoir/un *autographe* ?!'),
 ('p', 21.52, 22.10, 1660, '{\\fs104}*Attends toi !*'),
 ('p', 22.12, 22.92, 1660, 'Qu’est-ce tu fais, *nta* ?!'),
 ('p', 22.94, 23.50, 1660, '{\\fs104}*Mquawoud* !'),
 ('p', 23.57, 24.55, 1660, 'T’es en train de/nous *ficha* là,'),
 ('p', 24.57, 25.85, 1660, 'avec ton/*accent de merde* !'),
 ('p', 25.97, 27.98, 1660, '{\\fs104}AHHH *SAYER*/MON FRÈRE !'),
 ('p', 28.00, 29.10, 1660, 'C’est une *honneur* !'),
 ('p', 29.22, 30.42, 1660, '{\\fs104}*HONNEUR ?!*'),
 ('p', 30.44, 31.28, 1660, 'Sahbi, *assis-toi*,'),
 ('p', 31.30, 32.35, 1660, 'tu me donnes/*mal à la tête* !'),
 ('p', 32.52, 33.15, 1660, 'Monsieur *Hasni*…'),
 ('p', 33.17, 34.65, 1660, 'comment expliquez-vous/votre *apparition* ?'),
 ('p', 34.82, 35.92, 1660, '*Ferme ta gueule*/deux secondes,'),
 ('p', 35.94, 37.05, 1660, 'je règle un/*problème national*.'),
 ('p', 37.14, 38.30, 1660, 'Cheb, *franchement*,'),
 ('p', 38.32, 40.05, 1660, 'je suis ton/*plus grand fan* !'),
 ('p', 40.27, 41.50, 1660, 'Ah ouais ?/*Chante*-moi une chanson.'),
 ('p', 41.67, 44.32, 1660, 'Je pense que le plus dur,/c’était *Van Dijk* !'),
 ('p', 44.36, 46.70, 1660, 'Je pense que le plus dur,/c’était *Van Dijk* !'),
 ('p', 46.77, 48.20, 1660, '{\\fs104}*AAAAAAH !*'),
 ('p', 48.22, 49.08, 1660, '{\\fs104}*Coupez* le micro !'),
 ('p', 49.10, 50.35, 1660, 'Appelez la/*protection civile* !'),
 ('p', 51.57, 52.42, 1660, 'Mais Cheb,'),
 ('p', 52.44, 53.85, 1660, 'j’ai une voix/*mélodieuse* !'),
 ('p', 53.97, 55.20, 1660, '{\\fs104}Frère… *toi* !'),
 ('p', 55.42, 56.30, 1660, 'Attends Cheb,'),
 ('p', 56.32, 57.95, 1660, 'on fait une *trend*/*TikTok* ensemble !'),
 ('p', 58.12, 58.88, 1660, '{\\fs104}Une *quoi* ?!'),
 ('p', 58.97, 60.15, 1660, 'Une *trend*,/mon frère !'),
 ('p', 60.17, 61.60, 1660, 'Regarde,/c’est *facile* !'),
 ('p', 61.77, 64.55, 1660, '{\\fs104}*ALLÔ*/*DOUDOUUUUU* !'),
 ('p', 66.22, 66.85, 1660, '{\\fs104}*Ya rabbi…*'),
 ('p', 66.87, 68.10, 1660, '{\\fs104}Espèce de *106* ?!'),
 ('p', 68.27, 69.85, 1660, '{\\fs104}*ALLÔ*/*DOUDOUUU* !'),
 ('p', 69.87, 71.83, 1660, '{\\fs104}AHHH *SAYER*/MON FRÈRE !'),
 ('p', 72.02, 72.68, 1660, '{\\fs104}*SAHBI…*'),
 ('p', 72.70, 73.78, 1660, '{\\fs104}*RANI CH3ELT !*'),
 ('p', 75.77, 77.40, 1660, '{\\fs104}*AAAAAAAAH !!!*'),
 ('p', 79.57, 81.00, 1660, 'Mais… qu’est-ce que/vous *venez de faire* ?!'),
 ('p', 83.67, 84.25, 1660, '*Écoute-moi* bien…'),
 ('p', 84.27, 85.20, 1660, 'c’est pas/un *Algérien*, lui.'),
 ('p', 85.22, 85.75, 1660, '*L’écoute pas.*'),
 ('p', 86.52, 87.85, 1660, '{\\fs104}Hada *mquawoud*…')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [x_.replace('∗', '•') for x_ in [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
