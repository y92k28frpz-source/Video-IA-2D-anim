# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
# débuts calés sur les mots mesurés dans les voix, affichés 0,05 s avant
T = [('n', 0.07, 0.78, BAS, 'Regarde *bien*…'),
 ('n', 0.78, 1.38, BAS, 'cette femme,'),
 ('n', 1.38, 2.62, BAS, 'c’est *PAS*/*sa mère* !'),
 ('p', 3.20, 3.92, BAS, '*Lâche.*'),
 ('p', 3.92, 4.38, BAS, 'Mon.'),
 ('p', 4.38, 5.18, BAS, '{\\fs118}*Fils.*'),
 ('n', 5.20, 6.21, BAS, 'Y a *DEUX*/*daronnes*…'),
 ('n', 6.21, 6.84, BAS, 'et y en a une,'),
 ('n', 6.84, 7.68, BAS, 'c’est un *JNOUN* !'),
 ('p', 8.55, 9.20, BAS, 'Mon *fils* !'),
 ('p', 9.20, 10.18, BAS, 'Viens *manger* !'),
 ('p', 11.05, 11.73, BAS, '*Descends pas.*'),
 ('p', 11.73, 12.28, BAS, 'Moi aussi,'),
 ('p', 12.28, 13.12, BAS, 'je l’ai *entendue*.'),
 ('p', 14.70, 15.85, BAS, 'Tu parles/*à QUI*, là ?'),
 ('n', 17.37, 18.20, BAS, 'Même *visage* !'),
 ('n', 18.20, 19.12, BAS, 'Même *robe*/*de chambre* !'),
 ('n', 19.12, 19.97, BAS, 'Même *CLAQUETTE* !'),
 ('p', 20.00, 20.72, BAS, 'C’est *MOI*,'),
 ('p', 20.72, 21.53, BAS, '{\\fs112}*ta mère !*'),
 ('n', 21.55, 22.55, BAS, 'Le petit a/*UNE question*.'),
 ('n', 22.55, 23.30, BAS, 'S’il *se trompe*,'),
 ('n', 23.30, 23.86, BAS, 'il est *mort* !'),
 ('p', 23.86, 24.36, BAS, '*Maman*…'),
 ('p', 24.36, 25.72, BAS, 'on peut commander/*un burger* ?'),
 ('p', 25.75, 27.38, BAS, '*Bien sûr*,/mon cœur !'),
 ('p', 27.40, 28.62, BAS, 'Y a *à manger*/*à la maison*.'),
 ('p', 28.93, 29.53, BAS, 'C’est *ELLE*,'),
 ('p', 29.53, 30.30, BAS, 'la *VRAIE* !'),
 ('p', 32.40, 33.75, BAS, 'Je *vole*/les visages'),
 ('p', 33.75, 34.85, BAS, 'depuis *MILLE ANS* !'),
 ('p', 34.90, 35.92, BAS, 'Et t’as choisi/*le mien*'),
 ('p', 35.92, 37.03, BAS, 'un jour/de *LESSIVE* ?'),
 ('n', 37.05, 37.92, BAS, 'Il copie *TOUT* !'),
 ('n', 37.92, 38.92, BAS, 'Même/*ses pouvoirs* !'),
 ('n', 38.94, 39.87, BAS, '{\\fs112}*MODE DARONNE !*'),
 ('n', 39.87, 40.44, BAS, '*Neuf* queues…'),
 ('n', 40.44, 41.45, BAS, 'contre/*NEUF QUEUES* !'),
 ('p', 44.00, 45.70, BAS, 'Je connais *TOUTES*/tes techniques !'),
 ('p', 45.75, 46.18, BAS, 'Ah ouais ?'),
 ('p', 46.18, 46.85, BAS, 'Et *celle-là* ?'),
 ('n', 47.50, 48.20, BAS, 'Oh non…'),
 ('n', 48.20, 48.88, BAS, '*le REGARD*.'),
 ('p', 49.40, 50.08, BAS, '*Pardon*…'),
 ('p', 50.08, 51.05, BAS, 'pardon *MAMAN* !'),
 ('p', 51.13, 52.11, BAS, 'Rends-moi…'),
 ('p', 52.11, 52.82, BAS, '{\\fs118}*MA TÊTE !*'),
 ('p', 55.10, 55.57, BAS, '*Maman*…'),
 ('p', 55.57, 56.50, BAS, 'et *le burger* ?'),
 ('p', 56.65, 57.90, BAS, 'Mange/*tes lentilles*.'),
 ('p', 58.40, 59.05, BAS, 'Mon *fils* !'),
 ('p', 59.05, 60.05, BAS, 'Viens *manger* !'),
 ('n', 61.58, 62.35, BAS, 'Et toi,'),
 ('n', 62.35, 63.50, BAS, '*ta daronne* dit/*QUELLE* phrase,'),
 ('n', 63.50, 64.57, BAS, 'pour que tu saches/que c’est *la vraie* ?'),
 ('n', 64.57, 65.60, BAS, 'Dis-le/*en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
