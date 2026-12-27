# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .10, 1.00, BAS, '*Trois heures*/du matin.'), ('n', 1.02, 2.05, BAS, 'Jacky rentre chez lui.'), ('n', 2.07, 3.08, BAS, 'Et sur le bord/de la route,'), ('n', 3.10, 4.40, BAS, 'il y a une/*femme en blanc*.'),
 ('p', 4.45, 6.20, 1660, 'Vous pouvez me ramener/*chez moi* ?'), ('p', 6.30, 6.82, BAS, '*Monte*.'), ('p', 6.84, 8.07, BAS, 'Mais tu mouilles pas/*mes sièges*.'),
 ('n', 8.15, 9.58, BAS, 'Frérot, c’est/la *Dame blanche* !'), ('n', 9.60, 11.38, BAS, 'Elle est *morte ici*,/dans le dernier virage.'),
 ('n', 11.42, 12.87, BAS, 'Si tu la regardes/*dans le rétro*'), ('n', 12.89, 13.76, BAS, 'pendant *le virage*,'), ('n', 13.78, 14.97, BAS, 'tu *meurs*/à sa place.'),
 ('p', 15.05, 16.02, BAS, 'Mets ta *ceinture*.'),
 ('n', 16.10, 17.79, BAS, 'Il se retourne :/le siège est *vide*.'), ('n', 17.81, 19.25, BAS, 'Il regarde le rétro :/elle est *là* !'),
 ('n', 19.30, 21.45, BAS, 'Et à chaque fois qu’il/regarde, elle est *plus près*.'),
 ('p', 21.60, 22.30, BAS, '*Flash info*.'), ('p', 22.32, 24.18, BAS, 'Un homme est *mort*/cette nuit, dans le virage.'), ('p', 24.20, 25.55, BAS, 'Il s’appelait/*Jacky Lune*.'),
 ('p', 25.60, 27.12, 1660, 'Ils ont même pas dit/que j’étais *beau*.'), ('n', 27.20, 28.20, BAS, 'Le rétro est *vide*.'), ('n', 28.22, 28.98, BAS, 'Elle est *partie* ?'),
 ('p', 29.80, 31.35, BAS, '{\\fs112}*REGARDE-MOI !*'), ('p', 31.50, 32.50, BAS, 'Tu caches *la route*.'),
 ('n', 32.60, 33.45, BAS, 'Le *virage* arrive !'), ('n', 33.47, 35.42, BAS, 'Elle lui attrape *la tête*/pour l’obliger à regarder !'), ('n', 35.44, 36.75, BAS, 'Et elle écrase/*son chapeau*.'),
 ('p', 36.90, 37.55, BAS, '*Mon chapeau*.'), ('p', 37.57, 38.60, BAS, 'Là, tu *descends*.'), ('p', 38.72, 40.12, BAS, 'La *sécurité*/d’abord !'),
 ('n', 40.30, 41.73, BAS, 'Il l’attache/avec *la ceinture* !'), ('n', 41.75, 43.07, BAS, 'Et il tourne *le rétro*/vers elle !'), ('n', 43.09, 44.40, BAS, 'C’est *elle*/qui se regarde !'),
 ('p', 44.60, 45.38, BAS, '*Coup fatal* !'), ('p', 45.40, 46.44, BAS, '{\\fs112}*AIRBAG GÉANT !!!*'),
 ('n', 47.90, 50.10, BAS, 'Il l’a envoyée jusque/*devant chez elle* !'), ('n', 50.30, 51.78, BAS, 'Une *vieille dame*/ouvre la porte.'),
 ('p', 51.90, 52.45, 1660, '*Bonsoir*.'), ('p', 52.47, 53.66, 1660, 'Je vous ramène/*votre fille*.'),
 ('p', 53.80, 55.76, 1660, 'Ma fille est *morte*/il y a trente ans.'), ('p', 55.78, 57.28, 1660, 'Avec *l’homme*/qui conduisait.'),
 ('n', 57.35, 59.25, 1660, 'Elle lui montre la *photo*/du conducteur.'), ('n', 59.27, 60.02, 1660, 'Et sur la photo…'), ('n', 60.04, 60.82, 1660, 'c’est *Jacky* !'),
 ('p', 60.90, 62.32, BAS, 'J’étais déjà/*bien habillé*.'), ('n', 62.40, 63.68, BAS, 'Et toi, tu l’aurais/*fait monter* ?'), ('n', 63.70, 64.80, BAS, 'Dis-le *en commentaire*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
