# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .15, .66, BAS, '*Minuit*.'), ('n', .68, 2.56, BAS, 'Jacky traverse une/*fête foraine fermée*.'), ('n', 2.58, 4.00, BAS, 'Et un clown lui tend/un *ballon*.'),
 ('p', 4.15, 5.25, 1660, 'Vous l’avez pas/en *violet* ?'), ('n', 5.30, 6.82, BAS, 'Frérot, c’est le/*clown tueur* !'), ('n', 6.84, 7.72, BAS, 'S’il te donne un ballon,'), ('n', 7.74, 8.95, BAS, 'tu *meurs*/quand il éclate !'),
 ('n', 9.0, 10.95, BAS, 'Et le ballon *gonfle*/tout seul !'), ('p', 11.1, 12.82, 1660, 'Au moins, c’est pas/de *l’arnaque*.'),
 ('n', 12.90, 14.72, BAS, 'À chaque fois que/la lumière *clignote*,'), ('n', 14.74, 15.46, BAS, 'il est *plus près*.'), ('n', 15.48, 16.75, BAS, 'Et là, il a *disparu*.'),
 ('p', 21.28, 22.55, BAS, '{\\fs112}*TU VEUX JOUER ?*'), ('p', 22.85, 24.18, BAS, 'Brosse-toi *les dents*/d’abord.'),
 ('n', 24.30, 25.92, BAS, 'Ses bras *s’allongent*,/et il l’attrape !'), ('n', 25.94, 27.15, BAS, 'Mais Jacky a/une *idée*.'), ('p', 27.25, 28.42, BAS, '*Chien en ballon !*'),
 ('n', 28.50, 29.90, BAS, 'Il fait *un nœud*/avec ses bras !'), ('n', 29.92, 31.72, BAS, 'Il l’a transformé en/*chien en ballon* !'),
 ('n', 31.85, 32.80, BAS, 'Le clown *s’énerve*,'), ('n', 32.88, 34.36, BAS, 'et il lui envoie une/*tarte à la crème*.'), ('n', 34.38, 35.25, BAS, 'Sur *sa veste*.'),
 ('p', 35.45, 36.05, 1660, '*Ma veste*.'), ('p', 36.07, 37.40, 1660, 'Tiens, je te rends/ton *ballon*.'), ('p', 37.60, 38.35, 1660, '*Coup fatal* !'), ('p', 38.37, 39.18, 1660, '{\\fs112}*BALLON GÉANT !!!*'),
 ('n', 41.0, 42.06, BAS, 'Le ballon *éclate* !'), ('n', 42.08, 43.80, BAS, 'Et c’est *le clown*/qui s’envole !'),
 ('p', 44.75, 45.30, 1660, '*Bonsoir*.'), ('p', 45.32, 47.12, 1660, 'Je vous ramène le clown/pour *l’anniversaire*.'), ('n', 47.20, 49.40, BAS, 'Et maintenant, c’est lui/qui a *peur* !'),
 ('n', 50.0, 51.45, BAS, 'Et toi, tu l’aurais *pris*,/le ballon ?'), ('n', 51.47, 52.60, BAS, 'Dis-le *en commentaire*.')]
T += [('n', 60.05, 61.28, BAS, 'Le clown veut/le *frapper* !'), ('n', 61.30, 62.90, BAS, 'Mais Jacky esquive/*en dansant* !'), ('p', 64.05, 65.05, 1660, '{\\fs112}*HII-HII !*'), ('p', 65.4, 66.75, 1660, 'Encore *raté*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
