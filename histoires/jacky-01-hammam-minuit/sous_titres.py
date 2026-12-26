# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .10, 1.93, BAS, 'Ce mec s’est fait masser/par *un jnoun*'), ('n', 1.95, 3.10, BAS, 'et il lui a mis/*une étoile*.'),
 ('p', 3.16, 3.78, 1660, '*Plus fort* !'), ('p', 3.80, 5.15, 1660, 'Tu masses comme/une *crevette* !'),
 ('n', 5.30, 6.28, BAS, 'Les anciens disent :'), ('n', 6.30, 7.70, BAS, 'jamais au hammam/*après minuit*.'), ('n', 7.72, 9.25, BAS, 'Lui il y va/parce que *c’est vide*.'),
 ('p', 9.36, 9.99, BAS, '*Personne* !'), ('p', 10.01, 11.24, BAS, 'Pas de fans,/pas de *photos* !'), ('p', 11.26, 12.00, BAS, 'La *belle vie* !'),
 ('n', 13.33, 14.90, BAS, 'Frérot…/regarde *ses pieds*.'),
 ('p', 15.20, 15.67, BAS, 'Ouh là !'), ('p', 15.69, 17.15, BAS, 'Faut couper/*les ongles*, mon grand !'),
 ('p', 17.34, 19.33, BAS, 'Ton masseur, il a/des *pieds de chèvre* !'),
 ('p', 19.62, 20.72, 1660, 'Comme *ceux-là* ?'),
 ('p', 21.98, 23.00, BAS, 'C’est une *famille*/ou quoi ?'), ('p', 23.02, 24.05, BAS, '*Rembourse-moi* !'),
 ('n', 24.25, 26.05, BAS, 'Toute la vapeur/se transforme en *jnouns* !'), ('n', 26.07, 27.96, BAS, 'Et Jacky, il a même pas/posé *sa serviette* !'),
 ('p', 28.02, 29.40, BAS, '*Souffle de l’eau* !'),
 ('n', 29.60, 31.75, BAS, 'Il a sorti *un dragon*/d’un seau d’eau le mec !'),
 ('p', 31.85, 32.71, BAS, '*Viens là*, toi !'), ('p', 32.73, 33.78, BAS, 'Je vais te *frotter* !'),
 ('n', 33.85, 35.10, BAS, 'Il les frotte/*tellement vite*…'), ('n', 35.12, 36.48, BAS, 'ils ressortent/*tout propres* !'),
 ('p', 36.55, 38.10, 1660, 'Extension du *territoire* !'), ('p', 38.12, 39.75, BAS, '*Savon de Marseille* !'),
 ('n', 39.85, 41.30, BAS, 'Tout le monde *glisse*/sur le savon !'), ('n', 41.32, 42.35, BAS, 'Personne tient *debout* !'),
 ('p', 42.85, 44.45, BAS, 'Qui a éteint/*MON FEU* ?'),
 ('p', 44.58, 45.60, BAS, 'Tu peux monter/*le chauffage* ?'), ('p', 45.62, 46.70, BAS, 'J’ai *froid*, moi !'),
 ('n', 46.85, 48.08, BAS, 'Il lui vide *cent litres*'), ('n', 48.10, 49.18, BAS, 'd’eau *bouillante*/sur la tête !'),
 ('p', 49.25, 50.07, BAS, '*Hi hi* !'), ('p', 50.09, 52.10, BAS, 'Enfin, l’eau/est *chaude* !'),
 ('n', 52.50, 53.34, 1660, 'Oh le *bâtard*…'), ('n', 53.36, 54.48, 1660, 'il a mouillé/*son chapeau*.'),
 ('p', 54.55, 55.29, 1660, 'Mon *chapeau* !'), ('p', 55.31, 56.55, 1660, 'Il était *propre* !'),
 ('n', 56.78, 57.92, BAS, 'Regarde sa *claquette* !'), ('n', 57.94, 59.05, BAS, 'Elle est en train/de *fumer* !'),
 ('p', 59.15, 60.62, BAS, 'Technique de la *star* !'), ('p', 60.68, 62.80, BAS, '{\\fs112}*CLAQUETTE*/{\\fs112}*MOUILLÉÉÉÉE !!!*'),
 ('n', 64.10, 65.30, BAS, 'Il l’a renvoyé *direct*'), ('n', 65.32, 66.50, BAS, 'dans *sa chaudière* !'),
 ('p', 66.96, 68.27, 1660, 'Franchement,/*bon massage*.'), ('p', 68.29, 69.25, 1660, 'Mais le gant, *il gratte*.'), ('p', 69.27, 69.88, 1660, '*Une étoile* !'),
 ('n', 69.92, 71.95, BAS, 'Et toi, tu irais/dans un hammam *à minuit* ?'), ('n', 71.97, 72.88, BAS, 'Dis-le *en commentaire*.'),
 ('p', 72.95, 74.60, 1660, 'Et frottez bien/*les coins* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
