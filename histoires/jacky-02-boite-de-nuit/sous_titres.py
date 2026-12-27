# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .05, 1.68, BAS, 'Ce soir,/Jacky veut *danser*.'), ('n', 1.70, 2.90, BAS, 'Mais la *seule boîte*/ouverte,'), ('n', 2.92, 3.92, BAS, 'c’est celle/*des jnouns*.'),
 ('n', 3.95, 5.45, BAS, 'Et là-bas,/si tu *danses mal*,'), ('n', 5.47, 7.10, BAS, 'tu restes *enfermé*/pour toujours.'),
 ('p', 7.34, 8.48, BAS, 'L’entrée/est *gratuite* ?'), ('p', 8.50, 9.00, BAS, '*J’y vais*.'),
 ('n', 10.17, 11.62, BAS, 'Frérot,/regarde *le miroir*.'), ('n', 11.64, 13.00, BAS, 'Les autres/n’ont *pas de reflet* !'),
 ('p', 13.15, 13.72, BAS, '*Parfait*.'), ('p', 13.74, 14.82, BAS, 'Y a que *moi* dedans.'),
 ('p', 15.00, 16.64, 1660, 'À toi de *danser*,/humain.'), ('p', 16.66, 18.25, 1660, 'Si tu rates,/tu *restes ici*.'),
 ('p', 18.50, 18.98, BAS, '*Moi* ?!'), ('p', 19.00, 20.75, BAS, 'C’est *vous*/qui dansez mal !'),
 ('n', 22.27, 23.38, BAS, 'Il les a *vexés* !'), ('n', 23.40, 25.05, BAS, 'Toute la piste/lui *saute dessus* !'),
 ('p', 25.25, 26.40, BAS, '*Grosses basses* !'),
 ('n', 26.50, 27.88, BAS, 'Il tape *son micro*/par terre,'), ('n', 27.90, 29.27, BAS, 'et ça les oblige/à *danser* !'),
 ('p', 29.50, 30.48, 1660, 'Vas-y, *toi*.'), ('p', 30.50, 31.90, 1660, 'Moi, je suis *fatigué*.'),
 ('n', 32.05, 34.05, BAS, 'Il envoie *son ombre*/se battre à sa place !'),
 ('p', 35.80, 36.75, BAS, '*Répétition générale* !'), ('p', 36.77, 37.72, BAS, 'Tout le monde *danse* !'),
 ('n', 37.76, 39.86, BAS, 'Maintenant, il leur donne/un *cours de danse* !'), ('n', 39.88, 41.40, BAS, 'Et y en a un qui part/*à gauche* !'),
 ('p', 42.80, 44.48, BAS, 'Qui commande/dans *MA BOÎTE* ?'),
 ('n', 44.50, 45.56, BAS, 'Ça, c’est *le patron*.'), ('n', 45.58, 46.58, BAS, 'Et il vient de *salir*'), ('n', 46.60, 48.10, 1660, 'le *gant préféré*/de Jacky.'),
 ('p', 48.70, 49.30, 1660, '*Mon gant*.'), ('p', 49.32, 50.30, 1660, 'Il est lavé/*à la main*.'),
 ('p', 52.45, 53.15, BAS, '*Coup fatal* !'), ('p', 53.17, 54.18, BAS, '{\\fs112}*MICRO GÉANT !!!*'),
 ('n', 57.55, 59.40, BAS, 'Il l’a coincé/dans la *boule disco* !'),
 ('p', 59.98, 60.62, 1660, '*Voilà*.'), ('p', 60.64, 61.88, 1660, 'Là, vous *dansez bien*.'), ('p', 61.90, 62.72, 1660, '*Même heure*/demain !'),
 ('n', 62.80, 64.20, BAS, 'Et toi, tu *danses*/ou tu *cours* ?'), ('n', 64.22, 65.30, BAS, 'Dis-le *en commentaire*.'),
 ('p', 65.55, 66.60, 1660, 'Et toi, *à gauche*…'), ('p', 66.62, 67.75, 1660, '*travaille*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
