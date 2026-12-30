# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
# débuts calés sur les mots mesurés dans les voix, affichés 0,05 s avant
T = [('n', 0.00, 1.30, BAS, 'Ce démon a possédé/*un gosse*…'),
 ('n', 1.30, 2.87, BAS, 'mais il avait pas vu/*SA DARONNE* !'),
 ('p', 3.49, 4.97, BAS, 'T’as *école* demain.'),
 ('p', 4.97, 5.75, BAS, '{\\fs112}*DESCENDS.*'),
 ('n', 5.94, 7.36, BAS, 'Une heure avant,/*trois heures du matin*.'),
 ('n', 7.36, 8.56, BAS, 'Un démon de *600 ans*'),
 ('n', 8.56, 10.25, BAS, 'choisit une maison/*au hasard*.'),
 ('n', 11.25, 13.50, BAS, 'La *PIRE maison*/du quartier !'),
 ('p', 13.97, 16.10, BAS, 'Cet enfant…/est à *MOI* !'),
 ('p', 16.42, 16.84, BAS, 'Ah ouais ?'),
 ('p', 16.84, 18.20, BAS, 'Alors tu paies/*la cantine*.'),
 ('n', 18.50, 19.69, BAS, 'Il lui fait la tête/*qui tourne* !'),
 ('n', 19.69, 21.00, BAS, 'Les murs/*qui saignent* !'),
 ('p', 21.28, 22.33, BAS, 'Et c’est *qui*/qui nettoie ?'),
 ('p', 22.33, 23.15, BAS, 'C’est *toi* ?'),
 ('p', 23.31, 24.55, BAS, 'Je suis *la nuit* !'),
 ('p', 24.55, 26.20, BAS, 'Je suis *la peur* !'),
 ('p', 26.77, 28.95, BAS, 'T’es surtout *pieds nus*/sur mon carrelage.'),
 ('n', 29.02, 29.73, BAS, 'Oh là là !'),
 ('n', 29.73, 30.64, BAS, 'Il se *transforme* !'),
 ('n', 30.64, 31.95, BAS, '*Trois mètres*/de haut !'),
 ('n', 35.47, 37.95, BAS, 'Attends, mais y a *QUOI*/dans ce sac ?!'),
 ('p', 38.67, 40.30, BAS, 'Pousse-toi,/j’ai *une lessive*.'),
 ('n', 41.52, 43.15, BAS, 'Oh non… *pas ça*…'),
 ('p', 43.89, 45.45, BAS, 'Mon… *Tupperware*.'),
 ('p', 46.32, 46.97, BAS, '*MODE…*'),
 ('p', 46.97, 47.99, BAS, '{\\fs118}*DARONNE !*'),
 ('n', 48.01, 49.07, BAS, 'Elle se *TRANSFORME* !'),
 ('n', 49.07, 50.17, BAS, '*Neuf queues*, frérot !'),
 ('n', 50.17, 51.10, BAS, '{\\fs112}*NEUF !*'),
 ('p', 51.52, 53.25, BAS, 'Je vais te/*DÉTRUIRE* !'),
 ('n', 53.27, 54.07, BAS, 'Il envoie *TOUT* !'),
 ('n', 54.07, 55.80, BAS, 'Et elle, elle esquive/*TOUT* !'),
 ('p', 56.57, 57.45, BAS, 'C’est *tout* ?'),
 ('n', 57.57, 58.67, BAS, 'Oh la *vitesse* !'),
 ('n', 58.67, 60.00, BAS, 'Il la voit/*même plus* !'),
 ('p', 60.25, 61.14, BAS, 'La *CLAQUETTE*…'),
 ('p', 61.14, 62.25, BAS, '{\\fs112}*TOURNANTE !*'),
 ('p', 63.06, 64.45, BAS, '{\\fs140}*UN !!!*'),
 ('n', 65.11, 66.25, BAS, 'Elle compte !/*ELLE COMPTE* !'),
 ('n', 66.25, 67.30, BAS, '*Cours*, frérot !'),
 ('p', 67.93, 68.95, BAS, '{\\fs140}*DEUX !!!*'),
 ('p', 69.09, 71.10, BAS, 'Madame…/on peut *discuter*…'),
 ('p', 71.70, 73.15, BAS, 'Deux et *DEMI* !'),
 ('p', 74.02, 75.15, BAS, '{\\fs118}*ALLEZ, AU LIT !*'),
 ('p', 77.92, 78.75, BAS, '*Pardon* madame.'),
 ('p', 78.75, 79.95, BAS, 'Je suis *désolé*.'),
 ('p', 80.42, 81.73, BAS, 'Tiens, t’es *tout maigre*.'),
 ('p', 81.73, 83.25, BAS, 'Et tu me *RAMÈNES*/la boîte !'),
 ('n', 83.47, 84.75, BAS, 'Personne a jamais vu/*le TROIS*.'),
 ('n', 84.75, 86.13, BAS, 'Et ta daronne,/elle s’arrête à *combien* ?'),
 ('n', 86.13, 87.55, BAS, 'Dis-le *en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
