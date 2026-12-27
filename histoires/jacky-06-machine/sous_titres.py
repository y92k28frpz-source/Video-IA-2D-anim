# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .15, 2.25, BAS, 'S’il fait un seul *bruit*,/il *meurt*.'), ('p', 2.85, 3.90, 1660, 'J’ai pas *mangé*.'),
 ('n', 4.05, 6.62, BAS, 'Chaque nuit, Jacky libère/une machine *enchaînée*.'), ('n', 6.75, 8.35, BAS, 'Dans chaque boule,/il y a *un monde*.'), ('n', 8.37, 10.12, BAS, 'Et la rouge, c’est/la plus *mortelle* !'),
 ('p', 10.25, 11.98, 1660, 'Elle va avec rien,/cette *couleur*.'),
 ('n', 17.0, 18.72, BAS, 'Ici, un géant a mangé/*tous les sons*.'), ('n', 18.74, 20.68, BAS, 'Si tu fais du bruit,/il te *mange* aussi !'),
 ('p', 23.35, 24.85, 1660, '{\\fs112}*J’AI ENTENDU !*'), ('p', 25.0, 26.88, 1660, 'Avec *ces oreilles*,/j’espère.'),
 ('n', 26.95, 28.10, BAS, 'Le géant *frappe* !'), ('n', 28.12, 29.95, BAS, 'Mais Jacky danse sans/faire *un bruit* !'),
 ('p', 30.0, 31.05, BAS, '*Pas silencieux !*'), ('p', 32.8, 34.48, BAS, '*Écho !*'), ('n', 35.75, 37.42, BAS, 'Il s’est frappé/*lui-même* !'),
 ('p', 39.3, 40.35, 1660, 'Mon *chapeau*.'), ('p', 40.95, 42.0, 1660, 'Tu voulais/du *bruit* ?'), ('p', 42.2, 44.08, BAS, 'Coup fatal !/*CRI GÉANT !!!*'), ('p', 44.6, 45.65, 1660, '{\\fs112}*HII-HII !*'),
 ('n', 46.9, 48.30, BAS, 'Il a rendu/*tous les sons* !'), ('n', 48.32, 49.55, BAS, 'La ville *revit* !'), ('p', 49.8, 51.05, 1660, 'Merci, *monsieur* !'), ('p', 51.3, 53.10, 1660, 'Finalement,/c’était *mieux avant*.'),
 ('n', 53.4, 54.55, BAS, 'Il est *rentré*.'), ('n', 54.57, 56.35, BAS, 'Mais regarde la chaîne :/il manque *un maillon* !'), ('p', 57.2, 58.40, BAS, '{\\fs112}*Encore…*'), ('p', 58.75, 60.30, 1660, 'Demain./J’ai *sommeil*.'),
 ('n', 60.45, 61.68, BAS, 'Demain, *quelle couleur* ?'), ('n', 61.70, 62.88, BAS, 'Verte, bleue, ou *noire* ?'), ('n', 62.90, 63.95, BAS, 'Dis-le *en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
