# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# ¤ = astérisque affiché (gros mots cachés à l'écran, gardés dans la voix)
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .10, 1.80, BAS, 'Au Maroc, si une femme/*trop belle*'), ('n', 1.80, 2.56, BAS, 't’appelle la nuit…'), ('n', 2.58, 3.55, BAS, 'regarde *ses pieds* !'), ('p', 3.70, 5.15, 1660, 'Viens…/*approche…*'),
 ('p', 7.95, 9.28, 1660, 'Va chez *le pédicure*/d’abord,'), ('p', 9.30, 10.25, 1660, '*sale b¤t¤rde*.'), ('n', 10.40, 11.40, BAS, '*Aïcha Kandicha.*'), ('n', 11.42, 12.96, BAS, 'Elle attire les hommes/*au bord de l’eau…*'), ('n', 12.98, 14.18, BAS, 'et personne/*les revoit* !'),
 ('p', 14.25, 15.95, 1660, 'Avec cette *haleine*,/tu m’étonnes.'), ('p', 17.78, 19.26, 1660, '{\\fs112}*REGARDE-MOI !*'), ('p', 19.50, 21.4, 1660, 'Non merci,/j’ai *déjà mangé*.'), ('p', 23.20, 24.30, 1660, '{\\fs112}*HII-HII !*'),
 ('p', 26.55, 27.95, 1660, 'Marche lunaire !/*GETSUMEN HOKŌ !*'), ('n', 28.30, 29.80, BAS, 'Il recule…/*SUR L’EAU !*'), ('p', 33.85, 35.35, 1660, 'Descends de là,/*c¤¤¤ard*.'), ('p', 35.50, 37.06, 1660, 'Et toi,/*sale F.D.P…*'), ('p', 37.08, 38.18, 1660, 'tu vas prendre/*le bain*.'),
 ('p', 39.45, 40.95, 1660, 'Croissant de lune !/*MIKAZUKI GERI !*'), ('p', 45.75, 47.20, 1660, 'C’est quoi, *le monstre*/de ton pays ?'), ('p', 47.22, 47.90, 1660, '*J’arrive.*'), ('p', 47.95, 49.30, 1660, 'Viens…/*approche…*')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?').replace('¤', '*')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
