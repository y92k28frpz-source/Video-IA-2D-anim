# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .25, 1.22, 1660, 'AHAHAHA !'), ('p', 1.24, 2.55, 1660, 'Hadi hiya *la boxe ta3ek* ?'), ('p', 2.57, 3.25, 1660, 'AHAHA !'),
 ('n', 3.45, 5.30, BAS, 'Oran, *deux heures plus tôt*…'),
 ('p', 5.60, 8.88, 1660, '♪ Aaaah *ya galbi*… ♪'),
 ('p', 10.55, 11.66, 1660, 'Allô *sahbi*, ça va ?'),
 ('p', 11.78, 12.62, 1440, '*HASNIIII !*'), ('p', 12.64, 13.70, 1440, 'S’il te plaît,/*viens m’aider* !'), ('p', 13.72, 14.98, 1390, 'Je vais combattre,/j’ai *trop peur* !'), ('p', 15.00, 15.88, 1390, 'Il va *me tuer* !'),
 ('p', 15.97, 16.37, 1660, '*Wesh* ?!'), ('p', 16.39, 17.00, 1660, 'Hada *mka∗∗∗* ?'), ('p', 17.02, 17.98, 1660, 'T’as peur *ga3 haka* ?'),
 ('p', 18.07, 19.86, 1440, 'Je t’en supplie,/*viens vite* !'),
 ('p', 19.97, 20.68, 1660, 'Saha *sahbi* !'), ('p', 20.70, 21.52, 1660, 'Bouge pas, *j’arrive* !'),
 ('p', 22.14, 23.05, 1660, 'Habesli *l’instru* !'),
 ('p', 24.52, 25.18, 1660, '{\\fs104}*HARSSEUH !*'), ('p', 25.20, 26.04, 1660, '{\\fs104}*HARSSEUH !!*'),
 ('p', 26.17, 27.14, 1660, 'Mesdames et messieurs !'), ('p', 27.16, 28.60, 1390, 'Dans le coin jaune :/*DOUMBI* !'), ('p', 28.62, 29.78, 1660, 'Dans le coin rouge :/*TANK* !'), ('p', 29.80, 30.95, 1660, 'Que le *combat* commence !'),
 ('p', 33.97, 35.45, 1660, '{\\fs104}*HASNIIIIII !!*'),
 ('p', 35.77, 36.95, 1660, 'Il est où hada/*l’mka∗∗∗* ?'),
 ('p', 37.30, 38.15, 1660, '*Who are you* ?'), ('p', 38.17, 39.06, 1660, 'Get *out of here* !'),
 ('p', 39.14, 40.28, 1660, 'AHAHAHA !'), ('p', 40.30, 41.28, 1660, 'Sahbi…'), ('p', 41.30, 42.88, 1660, 'c’est *Hasni l’Orani* !'),
 ('p', 42.97, 44.10, 1660, '*RAAAAAH !*'), ('p', 44.12, 45.05, 1660, '*Come here* !'),
 ('p', 46.70, 47.20, 1660, '*YALLAH !*'), ('p', 47.22, 48.62, 1660, 'Hadi hiya/*la boxe ta3ek* ?'), ('p', 48.64, 49.33, 1660, 'AHAHAHA !'),
 ('p', 49.47, 51.15, 1660, 'I’m gonna *destroy you* !'),
 ('p', 53.04, 54.18, 1660, 'Ohhh *le bâtard* !'), ('p', 54.20, 55.08, 1660, 'Hada *mka∗∗∗* !'),
 ('p', 55.22, 55.90, 1660, 'Bon, *ça y est*…'), ('p', 55.92, 57.05, 1660, 'j’ai pas *que ça*/à faire, moi !'),
 ('p', 57.44, 59.42, 1700, '{\\fs112}*SUPER*/{\\fs112}*KARANTIKAAA !!!*'),
 ('p', 63.42, 64.06, 1440, '*Hasni*…'), ('p', 64.08, 65.30, 1440, 'mais comment tu fais *ça* ?!'),
 ('p', 65.62, 66.50, 1660, 'Ci parce que…'), ('p', 66.52, 67.35, 1660, 'ji suis *algérien*.'),
 ('p', 67.77, 68.70, 1660, 'Hada *mka∗∗∗*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [x_.replace('∗', '•') for x_ in [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
