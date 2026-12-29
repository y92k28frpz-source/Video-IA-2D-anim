# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# ¤ = astérisque affiché (gros mots cachés à l'écran, gardés dans la voix)
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .30, 1.56, BAS, 'Si t’entends *ce bruit*/derrière toi,'), ('n', 1.58, 3.25, BAS, 'il te reste/*trois secondes* !'), ('p', 3.40, 4.28, 1660, 'Marche plus/*doucement*,'), ('p', 4.30, 5.08, 1660, '*sale b¤t¤rde*.'), ('p', 5.10, 6.15, 1660, 'J’ai mal/*au crâne*.'),
 ('n', 6.30, 7.80, BAS, 'Un train lui a pris/*ses jambes*.'), ('n', 7.82, 9.45, BAS, 'Depuis, elle prend/*celles des autres*.'), ('p', 13.40, 14.36, 1660, 'Qu’est-ce qu’elle a/*à sourire*,'), ('p', 14.38, 15.65, 1660, 'cette grosse/*tête de f¤¤n* ?'),
 ('p', 24.80, 26.30, 1660, 'Donne-moi…/*TES JAMBES !*'), ('p', 26.50, 27.52, 1660, 'Demande/*gentiment*,'), ('p', 27.54, 28.42, 1660, '*sale g¤¤¤le*.'), ('p', 28.70, 29.80, 1660, '{\\fs112}*HII-HII !*'),
 ('p', 32.10, 33.22, 1660, 'Couture d’ombre !/*KAGENUI !*'), ('n', 33.40, 35.25, BAS, 'Il a cousu *son ombre*/au quai !'), ('p', 37.10, 37.98, 1660, 'Mes *chaussures* !'), ('p', 38.00, 39.10, 1660, '*Sale F.D.P.*'), ('p', 39.12, 40.25, 1660, 'Tu vas rater/*ton train*.'),
 ('p', 42.00, 43.85, 1660, 'Train de la pleine lune !/*MANGETSU RESSHA !*'), ('p', 48.90, 50.55, 1660, 'Bon débarras,/*c¤¤¤asse*.'),
 ('n', 50.90, 52.24, BAS, 'Elle cherchait/*ses jambes*.'), ('n', 52.26, 53.98, BAS, 'Et ses jambes…/elles cherchent *qui* ?'), ('n', 54.00, 55.35, BAS, 'Dis-le/*en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?').replace('¤', '*')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
