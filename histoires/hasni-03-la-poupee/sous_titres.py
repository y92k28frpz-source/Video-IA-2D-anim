# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .32, 1.05, 1690, 'AHAHA !'), ('p', 1.07, 1.60, 1690, 'Une *poupée* ?!'), ('p', 1.62, 2.40, 1690, '{\\fs104}*YALLAH !*'),
 ('n', 3.25, 4.60, BAS, 'Oran, *deux heures plus tôt*…'),
 ('p', 4.65, 7.65, 1660, '♪ Aaaah *ya galbi*… ♪'),
 ('p', 9.97, 10.65, 1660, '{\\fs104}*HARSSEUH !*'), ('p', 10.67, 11.38, 1660, '{\\fs104}*HARSSEUH !!*'),
 ('p', 11.52, 12.00, 1660, '*Hasni* !'), ('p', 12.02, 12.84, 1660, 'Il faut que *tu nous aides* !'), ('p', 12.86, 14.00, 1660, 'Cette poupée/s’appelle *Annabila*.'), ('p', 14.02, 15.15, 1660, 'Elle *terrorise*/tout le monde !'),
 ('p', 15.27, 16.05, 1660, 'Wesh *sahbi* ?'), ('p', 16.07, 16.80, 1660, 'Une *poupée* ?'), ('p', 16.82, 17.50, 1660, 'AHAHAHA !'), ('p', 17.52, 18.02, 1660, 'Hada *mquawoud* !'), ('p', 18.04, 19.02, 1660, 'Tu m’appelles/pour *une poupée* ?'),
 ('p', 19.10, 20.36, 1660, 'Hasni, je suis *sérieux* !'), ('p', 20.38, 21.32, 1660, 'Elle a *tué* tous ceux'), ('p', 21.34, 22.25, 1660, 'qui sont entrés/dans *cette maison* !'),
 ('p', 22.42, 23.08, 1660, 'Bon, *saha*…'), ('p', 23.10, 23.75, 1660, 'bouge pas, *sahbi*.'), ('p', 23.77, 24.98, 1660, 'Je vais lui apprendre/*le respect*.'),
 ('p', 30.02, 30.58, 1660, '*Wesh* ?!'), ('p', 30.60, 31.36, 1660, 'Même *la porte*,'), ('p', 31.38, 32.38, 1660, 'elle est/*mquawouda* ici !'),
 ('p', 34.22, 36.05, 1660, 'Tu n’aurais *jamais*/dû entrer ici…'),
 ('p', 36.17, 36.60, 1660, 'AHAHAHA !'), ('p', 36.62, 38.18, 1660, 'Sahbi, t’es/*mquawouda* toi !'), ('p', 38.20, 39.15, 1660, 'Tu *me connais pas*/ou quoi ?'),
 ('p', 40.27, 41.95, 1660, 'JE VAIS PRENDRE/*TON ÂME !*'),
 ('p', 42.12, 42.95, 1660, 'OHHHH !'), ('p', 42.97, 43.98, 1660, '{\\fs104}*LA BÂTARDE !!!*'),
 ('p', 44.82, 47.00, 1660, 'JE SUIS LE DÉMON/*LE PLUS PUISSANT !*'),
 ('p', 47.12, 47.58, 1660, 'AHAHAHA !'), ('p', 47.60, 48.10, 1660, '{\\fs112}*TG !*'),
 ('p', 51.02, 51.50, 1660, '*YALLAH !*'), ('p', 51.52, 52.08, 1660, '*HARSSEUH !*'), ('p', 52.10, 52.72, 1660, '*HARSSEUH !!*'),
 ('p', 56.22, 57.96, 1660, '♪ Ohé ohé ohé ohé ! ♪'), ('p', 57.98, 59.25, 1660, '{\\fs108}*VIVE*/{\\fs108}*MOULOUDIA !*'),
 ('p', 60.97, 62.10, 1660, 'JE VAIS TE *DÉTRUIRE*,'), ('p', 62.12, 63.12, 1660, '{\\fs104}*CHEB HASNI !*'),
 ('p', 63.32, 64.08, 1660, 'Bon, *sayer*…'), ('p', 64.10, 65.22, 1660, 'j’ai pas *que ça*/à faire, sahbi.'),
 ('p', 66.90, 69.38, 1700, '{\\fs116}*SUPER*/{\\fs116}*HAMRAWIIII !!!*'),
 ('p', 69.52, 69.98, 1660, '*NON !*'), ('p', 70.00, 71.05, 1660, '*IMPOSSIBLE !*'),
 ('p', 71.14, 72.24, 1660, '{\\fs150}*106 !*'),
 ('p', 78.42, 79.46, 1660, 'S’il te plaît…'), ('p', 79.48, 80.56, 1660, 'ne me fais *plus de mal*…'),
 ('p', 80.64, 81.32, 1660, 'Alors dis :'), ('p', 81.34, 82.12, 1660, '*VIVE L’ALGÉRIE !*'),
 ('p', 82.22, 82.98, 1660, '*VIVE L’ALGÉRIE !*'), ('p', 83.00, 83.86, 1660, 'Et *Cheb Hasni* !'),
 ('p', 85.67, 86.66, 1660, 'Hadi *mquawouda* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [x_.replace('∗', '•') for x_ in [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
