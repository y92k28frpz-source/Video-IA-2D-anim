# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# ¤ = astérisque affiché (gros mots cachés à l'écran, gardés dans la voix)
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .12, 1.62, BAS, 'Quand la dernière/bougie *s’éteint*…'), ('n', 1.64, 3.0, BAS, 'elle soulève/*son voile* !'), ('p', 3.12, 4.38, 1660, 'Recule,/*gros f¤¤n*.'), ('p', 4.40, 5.36, 1660, 'Tu me fais/de *l’ombre*.'),
 ('n', 5.5, 7.20, BAS, 'Ce couvent est *vide*/depuis *cent ans*.'), ('n', 7.22, 8.95, BAS, 'Mais chaque nuit,/*la cloche sonne*.'), ('p', 9.05, 9.90, 1660, 'Y en a qui/*dorment*,'), ('p', 9.92, 10.95, 1660, '*sale b¤tard* !'),
 ('n', 12.75, 13.78, BAS, 'Elle n’a *pas*/*de pieds*.'), ('n', 13.80, 15.3, BAS, 'Et elle avance/*dans le noir* !'), ('p', 23.25, 24.25, 1660, 'Ah. T’es *là*.'),
 ('p', 25.95, 27.42, 1660, '*REGARDE-MOI !*'), ('p', 27.50, 28.72, 1660, 'Quelle/*sale gueule* !'), ('p', 28.74, 29.72, 1660, 'Je préférais/*avant*.'), ('p', 29.95, 31.0, 1660, '{\\fs112}*HII-HII !*'),
 ('p', 33.40, 34.66, 1660, 'Clair de lune !/*TSUKIAKARI !*'), ('n', 34.80, 36.85, BAS, 'Il rallume le couloir/*avec la lune* !'),
 ('p', 38.90, 39.62, 1660, 'Mon *gant* !'), ('p', 39.64, 40.62, 1660, '*Sale F.¤.¤.*'), ('p', 40.64, 41.78, 1660, 'Tu vas/*t’éteindre*.'), ('p', 43.60, 45.38, 1660, 'Chapeau géant !/*KYODAI BŌSHI !*'),
 ('p', 50.90, 52.38, 1660, 'Merci. Vous l’avez/*enfermée* ?'), ('p', 52.45, 53.28, 1660, 'Elle est sous/*le chapeau*,'), ('p', 53.30, 54.28, 1660, 'cette *b¤tarde*.'),
 ('n', 56.40, 57.66, BAS, 'T’aurais regardé/*sous le voile* ?'), ('n', 57.68, 58.95, BAS, 'Dis-le/*en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?').replace('¤', '*')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
