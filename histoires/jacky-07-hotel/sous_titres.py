# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .10, 1.28, BAS, 'Ils n’ont *pas de visage*…'), ('n', 1.30, 3.22, BAS, 'Et ce soir,/ils veulent *le sien* !'), ('p', 3.30, 4.72, 1660, 'Et y a même pas/de *dessert*.'),
 ('n', 4.80, 6.34, BAS, 'Jacky Lune,/gardien *de nuit*.'), ('n', 6.36, 7.90, BAS, 'Cent chambres,/*zéro client*.'), ('n', 7.92, 9.60, BAS, 'Mais chaque nuit,/*une clé* tombe.'),
 ('p', 9.75, 11.45, 1660, 'Chambre *13*./Original.'), ('p', 15.15, 16.40, 1660, 'Tu manges/*avec nous* ?'), ('p', 16.6, 17.92, 1660, 'Ça dépend./C’est *halal* ?'),
 ('p', 23.05, 24.58, 1600, '*DONNE-NOUS*/*TON VISAGE !*'), ('p', 24.75, 26.38, 1660, 'Il est à moi./Et il est *cher*.'),
 ('p', 28.45, 29.50, 1660, '{\\fs112}*HII-HII !*'), ('p', 29.95, 30.95, 1660, 'Couture d’ombre !/*KAGE-NUI !*'), ('n', 31.15, 32.80, BAS, 'Il a *cousu*/leurs *ombres* !'),
 ('p', 36.85, 37.55, 1660, 'Mon *chapeau*.'), ('p', 37.57, 38.75, 1660, 'Là, t’as fait/une *erreur*.'), ('p', 40.6, 41.95, 1660, 'La clé de la lune !/*TSUKI NO KAGI !*'),
 ('p', 48.4, 49.80, 1660, 'Merci, *monsieur*.'), ('p', 50.0, 51.45, 1660, 'Le petit-déj est/à *8 heures*.'),
 ('p', 55.0, 57.20, 1600, 'Jacky…/*laisse-moi sortir*.'),
 ('n', 59.0, 59.94, BAS, 'Demain,/*quelle porte* ?'), ('n', 59.96, 62.08, BAS, '*7*, *66* ou *99* ?'), ('n', 62.10, 63.25, BAS, 'Dis-le *en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
