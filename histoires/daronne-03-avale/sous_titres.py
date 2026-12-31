# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
# débuts calés sur les mots mesurés dans les voix, affichés 0,05 s avant
T = [('n', 0.05, 1.43, BAS, 'Ce gosse a avalé/un *JNOUN*…'),
 ('n', 1.43, 2.03, BAS, 'et sa *daronne*'),
 ('n', 2.03, 3.17, BAS, 'va *descendre*/le chercher !'),
 ('p', 3.17, 3.92, BAS, '*Ouvre* la bouche.'),
 ('p', 3.92, 4.65, BAS, '{\\fs112}*Plus grand.*'),
 ('n', 6.52, 7.42, BAS, 'À *trois heures*/du mat’,'),
 ('n', 7.42, 8.29, BAS, 'il a mangé *un bonbon*'),
 ('n', 8.29, 9.30, BAS, 'qui n’était/*PAS à lui*.'),
 ('p', 9.42, 10.36, BAS, 'T’as mangé *quoi* ?'),
 ('p', 10.42, 11.35, BAS, '{\\fs112}*Rien !*'),
 ('n', 11.32, 12.25, BAS, '*Mauvaise* réponse.'),
 ('n', 12.25, 13.21, BAS, 'Ce jnoun se nourrit'),
 ('n', 13.21, 14.14, BAS, 'de *MENSONGES* !'),
 ('n', 15.09, 16.13, BAS, 'Elle est *DEDANS* !'),
 ('p', 18.97, 19.81, BAS, 'Des *chips*…'),
 ('p', 19.81, 20.59, BAS, 'des *bonbons*…'),
 ('p', 20.59, 21.96, BAS, 'et *MES gâteaux*/pour *les INVITÉS* ?!'),
 ('n', 22.02, 22.50, BAS, 'Oh non…'),
 ('n', 22.50, 24.09, BAS, 'elle a trouvé/*la salle des mensonges*.'),
 ('p', 24.12, 25.19, BAS, 'J’ai pas de *devoirs* !'),
 ('p', 25.22, 26.03, BAS, 'C’est *pas moi*,'),
 ('p', 26.03, 27.12, BAS, 'c’est *le chat* !'),
 ('p', 27.12, 28.05, BAS, 'On n’a *PAS* de chat.'),
 ('p', 31.02, 32.16, BAS, 'Chaque *mensonge*'),
 ('p', 32.16, 33.36, BAS, 'me rend/*PLUS GRAND* !'),
 ('p', 33.42, 34.48, BAS, 'T’as fait/*tes devoirs* ?'),
 ('p', 34.52, 35.70, BAS, 'Euh…'),
 ('p', 35.70, 36.30, BAS, '{\\fs118}*OUI !*'),
 ('n', 37.97, 39.06, BAS, '{\\fs112}Mais *TAIS-TOI* !'),
 ('n', 39.15, 39.93, BAS, '{\\fs112}*MODE DARONNE !*'),
 ('n', 39.93, 40.96, BAS, 'Les *neuf queues* !'),
 ('p', 47.62, 48.31, BAS, 'Mon *fils*.'),
 ('p', 48.31, 49.06, BAS, 'La *vérité*.'),
 ('p', 49.06, 49.85, BAS, '{\\fs118}*MAINTENANT.*'),
 ('p', 49.89, 50.43, BAS, 'C’est *MOI*'),
 ('p', 50.43, 51.52, BAS, 'qui ai cassé/*la télé* !'),
 ('p', 51.52, 52.43, BAS, 'Non… *NON !*'),
 ('p', 52.43, 53.50, BAS, 'Je *rétrécis* !'),
 ('p', 53.57, 54.69, BAS, '*Allez.*'),
 ('p', 54.87, 56.31, BAS, '{\\fs130}*OUVRE/LA BOUCHE !*'),
 ('p', 59.89, 60.99, BAS, 'Merci *maman*…'),
 ('p', 61.37, 61.91, BAS, 'De *rien*.'),
 ('p', 61.91, 62.57, BAS, 'Tu m’as dit quoi…'),
 ('p', 62.57, 63.32, BAS, 'sur *la télé* ?'),
 ('n', 65.27, 66.35, BAS, 'Et toi, *ta daronne*'),
 ('n', 66.35, 67.46, BAS, 'trouverait/*QUEL* mensonge ?'),
 ('n', 67.46, 68.51, BAS, 'Dis-le *en commentaire* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
