# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .15, .62, BAS, '*Minuit*.'), ('n', .64, 2.34, BAS, 'Jacky se regarde/dans *le miroir*.'), ('n', 2.36, 3.95, BAS, 'Et son reflet bouge/*en retard*.'),
 ('p', 4.05, 5.30, 1660, 'Tu es *lent*, toi.'), ('n', 5.40, 6.20, BAS, 'Frérot, *attention* !'), ('n', 6.22, 7.52, BAS, 'Si ton reflet est/*en retard*,'), ('n', 7.54, 8.90, BAS, 'ne lui tourne *jamais*/*le dos*.'), ('n', 8.92, 10.25, BAS, 'Sinon, il prend/*ta place* !'),
 ('p', 10.35, 11.70, 1660, 'Attends, je vérifie/*derrière*.'), ('n', 11.80, 13.00, BAS, 'Il a tourné *le dos* !'), ('n', 13.02, 14.62, BAS, 'Et le reflet, lui,/*le regarde encore*.'),
 ('p', 16.0, 17.75, BAS, '{\\fs104}*DONNE-MOI*/{\\fs104}*TA PLACE !*'), ('p', 17.90, 19.42, BAS, 'Tu fais des *traces*/sur la vitre.'),
 ('n', 19.50, 21.25, BAS, 'Il l’attrape et il le tire/*dans le miroir* !'), ('n', 21.27, 22.95, BAS, 'Mais un reflet est/obligé de *copier*.'), ('p', 23.05, 24.15, 1660, 'Alors *copie ça*.'),
 ('p', 24.25, 25.45, BAS, '*Marche lunaire !*'), ('n', 25.55, 26.68, BAS, 'Il danse *à l’envers* !'), ('n', 26.70, 27.80, BAS, 'Le reflet est *en retard*,'), ('n', 27.82, 29.02, BAS, 'et il s’emmêle/*les jambes* !'),
 ('n', 29.10, 29.90, BAS, 'Il *s’énerve*,'), ('n', 29.92, 31.12, BAS, 'et il lui arrache/*un bouton*.'), ('p', 31.25, 31.83, 1660, '*Mon bouton*.'), ('p', 31.85, 33.15, 1660, 'Là, je fais/*le ménage*.'),
 ('p', 33.25, 33.80, 1660, '*Coup fatal* !'), ('p', 33.82, 34.85, 1660, '{\\fs112}*CHIFFON GÉANT !!!*'),
 ('n', 36.60, 37.80, BAS, 'Il l’efface *du miroir* !'), ('n', 37.82, 38.75, BAS, 'Le miroir est *vide* !'), ('n', 38.77, 39.95, BAS, 'Jacky a *gagné* !'),
 ('n', 40.05, 41.00, BAS, 'Il remet *son chapeau*,'), ('n', 41.02, 42.10, BAS, 'et il rentre *chez lui*.'), ('n', 42.20, 42.54, 1660, '*Attends*.'), ('n', 42.56, 44.05, 1660, 'Regarde *la lune*/sur son chapeau.'), ('n', 44.07, 45.35, 1660, 'Elle est du/*mauvais côté* !'),
 ('n', 45.45, 47.30, BAS, 'Le vrai Jacky est resté/*dans le miroir* !'), ('p', 47.40, 48.20, 1660, 'C’est *pas grave*.'), ('p', 48.22, 49.70, 1660, 'Ici, la lumière est/*meilleure*.'),
 ('n', 49.80, 51.55, 1660, 'Et toi, ton reflet,/il est *à l’heure* ?'), ('n', 51.57, 52.60, 1660, 'Dis-le *en commentaire*.')]
T += [('n', 60.05, 61.28, BAS, 'Le reflet veut/le *frapper* !'), ('n', 61.30, 62.90, BAS, 'Mais Jacky esquive/*en dansant* !'), ('p', 64.05, 65.05, 1660, '{\\fs112}*HII-HII !*'), ('p', 65.4, 66.35, 1660, 'Trop *lent*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
