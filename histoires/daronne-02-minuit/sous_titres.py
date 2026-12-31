# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
# débuts calés sur les mots mesurés dans les voix, affichés 0,05 s avant
T = [('n', 0.02, 1.24, BAS, 'Ce gosse a/*dix secondes*'),
 ('n', 1.24, 2.26, BAS, 'pour quitter *2026*…'),
 ('n', 2.26, 3.70, BAS, 'sinon il y reste/pour *TOUJOURS* !'),
 ('p', 3.70, 5.20, BAS, '{\\fs118}*MAMAAAN !*'),
 ('n', 5.27, 6.55, BAS, 'À minuit, tout le monde/passe *la porte*.'),
 ('n', 6.55, 7.95, BAS, 'Lui ? Il finissait/*sa partie* !'),
 ('n', 7.97, 8.86, BAS, 'Et ceux *qui restent*…'),
 ('n', 8.86, 10.10, BAS, 'c’est *LUI*/qui les garde.'),
('p', 10.20, 11.05, BAS, 'Trop *tard*.'),
 ('p', 11.05, 12.50, BAS, 'Tu es à *MOI* !'),
 ('n', 12.73, 13.63, BAS, 'Il a arrêté/*le TEMPS* !'),
 ('n', 13.63, 14.75, BAS, 'Plus *RIEN*/ne bouge !'),
 ('n', 16.37, 17.25, BAS, '*Sauf ça.*'),
 ('p', 18.30, 19.45, BAS, 'J’ai dit *minuit*.'),
 ('p', 19.45, 20.60, BAS, 'PAS *minuit UNE* !'),
 ('p', 20.65, 21.60, BAS, 'Personne *ne revient*'),
 ('p', 21.60, 22.75, BAS, 'de *2027* !'),
 ('p', 22.75, 24.15, BAS, 'J’y suis restée/*deux minutes*.'),
 ('p', 24.15, 25.40, BAS, 'Tout a *DÉJÀ*/augmenté.'),
 ('p', 25.40, 26.47, BAS, 'Je garde *les âmes*'),
 ('p', 26.47, 27.65, BAS, 'depuis *MILLE ANS* !'),
 ('p', 27.70, 28.45, BAS, '*Mille ans*…'),
 ('p', 28.45, 29.50, BAS, 'et toujours pas/*marié* ?'),
 ('n', 31.65, 32.09, BAS, 'Oh non…'),
 ('n', 32.09, 33.70, BAS, 'il a marché/dans *le couscous*.'),
 ('p', 34.15, 34.95, BAS, '*Six heures*…'),
 ('p', 34.95, 35.90, BAS, 'de *cuisson*.'),
 ('n', 36.25, 37.14, BAS, '{\\fs112}*MODE DARONNE !*'),
 ('n', 37.14, 38.60, BAS, 'Les *neuf queues*/sont de SORTIE !'),
 ('p', 42.57, 43.90, BAS, 'Je *rembobine*/le temps !'),
 ('p', 44.20, 44.98, BAS, '*Rembobine.*'),
 ('p', 44.98, 45.95, BAS, 'Je te *la remets*.'),
 ('n', 45.97, 47.12, BAS, 'Il rembobine…'),
 ('n', 47.12, 48.01, BAS, 'et il se la *REPREND* !'),
 ('n', 48.01, 48.58, BAS, 'Encore !'),
 ('n', 48.58, 49.22, BAS, '{\\fs112}*ENCORE !*'),
 ('p', 49.25, 50.65, BAS, 'Tu veux jouer/avec *l’heure* ?'),
 ('p', 52.07, 53.00, BAS, 'Non, madame…'),
 ('p', 53.00, 53.75, BAS, 'pas *le TROIS* !'),
 ('p', 53.75, 54.75, BAS, '{\\fs140}*TROIS !!!*'),
 ('p', 54.97, 55.85, BAS, '{\\fs140}*DEUX !!!*'),
 ('p', 56.07, 56.98, BAS, '{\\fs140}*UN !!!*'),
 ('p', 57.27, 58.25, BAS, '{\\fs130}*AU LIT !!!*'),
 ('p', 62.80, 63.92, BAS, '*Bonne année*,/madame.'),
 ('p', 63.93, 64.65, BAS, '*Recommence.*'),
 ('p', 64.65, 65.55, BAS, 'Y a des *grumeaux*.'),
 ('n', 65.56, 67.30, BAS, 'Et toi, t’as laissé *QUI*/en 2026 ?'),
 ('n', 67.30, 68.50, BAS, 'Dis-le *en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
