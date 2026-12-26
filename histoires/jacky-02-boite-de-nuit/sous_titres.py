# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .08, 1.72, BAS, 'Ce mec est entré/dans une boîte de *jnouns*'), ('n', 1.74, 3.45, BAS, 'et il a critiqué/*la musique*.'),
 ('p', 3.55, 4.62, BAS, 'C’est ça,/votre *ambiance* ?'), ('p', 4.64, 6.20, BAS, 'On dirait un mariage/*sans gâteau* !'),
 ('n', 6.35, 7.72, BAS, 'Sous ce cinéma,/il y a une boîte.'), ('n', 7.74, 8.82, BAS, 'Elle ouvre/à *trois heures*.'), ('n', 8.84, 10.58, BAS, 'Celui qui danse mal/ne *ressort jamais*.'),
 ('p', 10.65, 11.55, BAS, '*Entrée gratuite* ?'), ('p', 11.57, 12.85, BAS, 'Franchement, *j’adore*.'),
 ('n', 12.97, 14.45, BAS, 'Frérot…/regarde *le miroir*.'),
 ('p', 14.55, 15.12, BAS, '*Parfait*.'), ('p', 15.14, 16.25, BAS, 'Y a que *moi* dedans.'),
 ('p', 16.40, 18.25, 1660, 'Tu bois quelque chose…/de *chaud* ?'),
 ('p', 18.38, 19.20, BAS, 'Un *jus d’orange*.'), ('p', 19.22, 20.85, BAS, 'Et souris moins, tu fais/peur à *la paille*.'),
 ('n', 22.40, 24.05, BAS, 'Toute la piste/lui *saute dessus* !'),
 ('p', 24.30, 25.50, BAS, '*Grosses basses* !'),
 ('n', 25.60, 27.40, BAS, 'Il les oblige/à *danser*, le mec !'),
 ('p', 27.50, 28.30, 1660, 'Vas-y toi,'), ('p', 28.32, 29.65, 1660, 'je suis *fatigué*.'),
 ('n', 29.75, 31.75, BAS, 'Il envoie *son ombre*/se battre à sa place !'),
 ('p', 33.50, 34.45, BAS, '*Répétition générale* !'), ('p', 34.47, 35.48, BAS, 'Tout le monde *danse* !'),
 ('n', 35.55, 36.95, BAS, 'Il leur apprend/*la chorégraphie* !'), ('n', 36.97, 38.75, BAS, 'Et y en a un qui part/*à gauche* !'),
 ('p', 40.40, 42.65, BAS, 'Qui a coupé/*MON SON* ?'), ('p', 42.88, 43.98, BAS, 'C’était du *son*, ça ?'),
 ('n', 45.60, 46.42, 1660, 'Oh le *bâtard*…'), ('n', 46.44, 47.50, 1660, 'il a taché/*son gant*.'),
 ('p', 48.00, 48.60, 1660, '*Mon gant*.'), ('p', 48.62, 49.60, 1660, 'Il est lavé/*à la main*.'),
 ('p', 51.75, 52.45, BAS, '*Coup fatal* !'), ('p', 52.47, 53.60, BAS, '{\\fs112}*MICRO GÉANT !!!*'),
 ('n', 56.85, 58.70, BAS, 'Il l’a transformé/en *boule disco* !'),
 ('p', 59.08, 59.55, 1660, '*Voilà*.'), ('p', 59.57, 61.55, 1660, 'Même heure demain,/et on *s’échauffe* !'),
 ('n', 61.65, 63.05, BAS, 'Et toi, tu *danses*/ou tu *cours* ?'), ('n', 63.07, 64.12, BAS, 'Dis-le *en commentaire*.'),
 ('p', 64.30, 65.35, 1660, 'Et toi, *à gauche*…'), ('p', 65.37, 66.50, 1660, '*travaille*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
