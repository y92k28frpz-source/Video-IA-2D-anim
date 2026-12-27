# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', 2.03, 2.86, 1660, '{\\fs104}OH *PUTAIN* !'),
 ('p', 2.88, 3.90, 1660, '{\\fs104}Hada *mquawoud* !'),
 ('p', 7.62, 9.45, 1660, 'Hasni… j’ai/*vraiment peur*.'),
 ('p', 9.62, 10.28, 1660, '{\\fs104}AHAHAHA !'),
 ('p', 10.30, 11.20, 1660, 'Wesh *sahbi* ?!'),
 ('p', 11.22, 12.10, 1660, 'T’es *venu avec moi*'),
 ('p', 12.12, 12.98, 1660, 'et maintenant/*tu trembles* ?'),
 ('p', 13.00, 13.55, 1660, '{\\fs104}AHAHAHA !'),
 ('p', 13.72, 14.28, 1660, '{\\fs104}*PARTEZ…*'),
 ('p', 14.30, 16.18, 1660, 'Cet endroit ne vous/*appartient pas*…'),
 ('p', 16.32, 17.50, 1660, '{\\fs104}*HARSSEH ! HARSSEH !*'),
 ('p', 17.52, 17.98, 1660, '*Qui parle ?*'),
 ('p', 18.00, 18.76, 1660, 'Viens ici, *sahbi* !'),
 ('p', 21.02, 23.08, 1660, 'Je vais *dévorer*/*ton âme* !'),
 ('p', 23.22, 23.86, 1660, '{\\fs104}AHAHAHA !'),
 ('p', 23.88, 24.66, 1660, 'Hada *mquawoud* !'),
 ('p', 24.68, 25.68, 1660, 'Sahbi, tu crois que/je suis venu ici'),
 ('p', 25.70, 27.18, 1660, 'pour faire/du *tourisme* ?!'),
 ('p', 30.22, 31.48, 1660, '{\\fs104}*Raté*, sahbi !'),
 ('p', 34.47, 34.95, 1660, '{\\fs104}*YALLAH !*'),
 ('p', 34.97, 36.05, 1660, '{\\fs104}*HARSSEH ! HARSSEH !*'),
 ('p', 43.12, 45.70, 1660, 'Qui a osé toucher/à *mes serviteurs* ?!'),
 ('p', 45.87, 46.62, 1660, '{\\fs104}*Moi*, sahbi !'),
 ('p', 46.64, 47.16, 1660, '*Pourquoi ?*'),
 ('p', 47.18, 48.26, 1660, 'Tu veux/*porter plainte* ?'),
 ('p', 48.28, 49.42, 1660, '{\\fs104}AHAHAHA !'),
 ('p', 49.62, 51.72, 1660, 'Je suis *le roi*/de cet hôtel !'),
 ('p', 51.74, 53.38, 1660, '*Personne*/ne peut me vaincre !'),
 ('p', 53.52, 54.68, 1660, 'Wesh, c’est lui/le *propriétaire* ?'),
 ('p', 54.70, 56.28, 1660, 'Il faut *payer combien*/pour sortir d’ici ?'),
 ('p', 58.92, 61.00, 1660, '{\\fs104}*HASNIIII !*'),
 ('p', 63.42, 64.34, 1660, 'Bon… *sayer*.'),
 ('p', 64.36, 65.90, 1660, 'Tu commences à me/*casser la tête*, sahbi.'),
 ('p', 66.52, 68.60, 1660, '{\\fs104}Disparais *à jamais* !'),
 ('p', 71.07, 71.60, 1660, '{\\fs104}*BON !*'),
 ('p', 71.62, 72.95, 1660, '{\\fs104}*HARSSEH ! HARSSEH !*'),
 ('p', 74.27, 74.88, 1660, '{\\fs104}*NON !*'),
 ('p', 74.90, 76.28, 1660, 'Quelle est cette/*puissance* ?!'),
 ('p', 76.37, 77.08, 1660, '{\\fs104}*SAHBI !*'),
 ('p', 77.10, 79.18, 1660, '{\\fs104}ANA *CHEB HASNI*/*L’ORANI* !'),
 ('p', 90.55, 92.12, 1660, 'Hasni… mais c’était/*incroyable* !'),
 ('p', 92.14, 93.78, 1660, 'Tu as détruit/*le roi des jnoun* !'),
 ('p', 98.27, 99.90, 1660, 'Alors, ça va/ta *dépression* ?'),
 ('p', 100.02, 100.96, 1660, 'T’es *mquawoud*, toi !'),
 ('p', 100.98, 102.20, 1660, 'Comment tu veux être/en *dépression*'),
 ('p', 102.22, 103.32, 1660, 'quand t’es/*un Algérien* ?!'),
 ('p', 103.92, 105.25, 1660, '{\\fs104}Hada *mquawoud* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [x_.replace('∗', '•') for x_ in [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
