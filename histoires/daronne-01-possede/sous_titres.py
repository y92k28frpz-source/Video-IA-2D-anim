# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .05, 1.90, BAS, 'Ce démon a possédé/*un gosse*…'), ('n', 1.92, 3.48, BAS, 'mais il avait pas vu/*SA DARONNE* !'),
 ('p', 3.52, 4.95, BAS, 'T’as *école* demain.'), ('p', 4.97, 5.93, BAS, '{\\fs112}*DESCENDS.*'),
 ('n', 6.0, 7.9, BAS, 'Une heure avant,/*trois heures du matin*.'), ('n', 7.92, 9.50, BAS, 'Un démon de *600 ans*'), ('n', 9.52, 11.40, BAS, 'choisit une maison/*au hasard*.'),
 ('n', 11.45, 14.02, BAS, 'La *PIRE maison*/du quartier !'),
 ('p', 14.15, 16.40, BAS, 'Cet enfant…/est à *MOI* !'), ('p', 16.45, 17.25, BAS, 'Ah ouais ?'), ('p', 17.27, 18.55, BAS, 'Alors tu paies/*la cantine*.'),
 ('n', 18.62, 19.85, BAS, 'Il lui fait la tête/*qui tourne* !'), ('n', 19.87, 21.25, BAS, 'Les murs/*qui saignent* !'),
 ('p', 21.32, 22.55, BAS, 'Et c’est *qui*/qui nettoie ?'), ('p', 22.57, 23.28, BAS, 'C’est *toi* ?'),
 ('p', 23.36, 25.0, BAS, 'Je suis *la nuit* !'), ('p', 25.02, 26.75, BAS, 'Je suis *la peur* !'),
 ('p', 26.80, 28.95, BAS, 'T’es surtout *pieds nus*/sur mon carrelage.'),
 ('n', 29.12, 30.75, BAS, 'Il se *transforme* !'), ('n', 30.77, 32.48, BAS, '*Trois mètres*/de haut !'),
 ('n', 35.60, 38.62, BAS, 'Attends, mais y a *QUOI*/dans ce sac ?!'), ('p', 38.70, 40.22, BAS, 'Pousse-toi,/j’ai *une lessive*.'),
 ('n', 41.72, 43.70, BAS, 'Oh non… *pas ça*…'), ('p', 43.95, 45.90, BAS, 'Mon… *Tupperware*.'),
 ('p', 46.38, 47.02, BAS, '*MODE…*'), ('p', 47.04, 48.07, BAS, '{\\fs118}*DARONNE !*'),
 ('n', 48.13, 49.42, BAS, 'Elle se *TRANSFORME* !'), ('n', 49.44, 50.93, BAS, '*Neuf queues*, frérot !'), ('n', 50.95, 51.52, BAS, '{\\fs112}*NEUF !*'),
 ('p', 51.60, 53.32, BAS, 'Je vais te/*DÉTRUIRE* !'),
 ('n', 53.38, 54.62, BAS, 'Il envoie *TOUT* !'), ('n', 54.64, 56.36, BAS, 'Et elle, elle esquive/*TOUT* !'),
 ('p', 56.80, 57.55, BAS, 'C’est *tout* ?'),
 ('n', 57.63, 58.95, BAS, 'Oh la *vitesse* !'), ('n', 58.97, 60.25, BAS, 'Il la voit/*même plus* !'),
 ('p', 60.30, 61.48, BAS, 'La *CLAQUETTE*…'), ('p', 61.50, 62.35, BAS, '{\\fs112}*TOURNANTE !*'),
 ('p', 63.10, 64.95, BAS, '{\\fs140}*UN !!!*'), ('n', 65.20, 66.7, BAS, 'Elle compte !/*ELLE COMPTE* !'), ('n', 66.72, 67.78, BAS, '*Cours*, frérot !'),
 ('p', 67.92, 68.85, BAS, '{\\fs140}*DEUX !!!*'), ('p', 69.15, 71.65, BAS, 'Madame…/on peut *discuter*…'), ('p', 71.72, 73.0, BAS, 'Deux et *DEMI* !'),
 ('p', 74.06, 75.15, BAS, '{\\fs118}*ALLEZ, AU LIT !*'),
 ('p', 78.12, 79.2, BAS, '*Pardon* madame.'), ('p', 79.22, 80.45, BAS, 'Je suis *désolé*.'),
 ('p', 80.52, 81.85, BAS, 'Tiens, t’es *tout maigre*.'), ('p', 81.87, 83.5, BAS, 'Et tu me *RAMÈNES*/la boîte !'),
 ('n', 83.60, 85.28, BAS, 'Personne a jamais vu/*le TROIS*.'), ('n', 85.30, 87.2, BAS, 'Et ta daronne,/elle s’arrête à *combien* ?'), ('n', 87.22, 88.75, BAS, 'Dis-le *en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
