# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', 9.67, 10.32, 1660, '{\\fs104}*HARSSEH !*'), ('p', 10.34, 11.00, 1660, '{\\fs104}*HARSSEH !!*'), ('p', 11.02, 12.25, 1660, 'T’as *pas de porte*/chez toi ou quoi ?!'),
 ('p', 12.42, 13.36, 1660, '*Désolé*, Hasni…'), ('p', 13.38, 14.84, 1660, 'Mais aujourd’hui t’es pas/*passé au studio*.'), ('p', 14.86, 15.88, 1660, 'Je me suis/*inquiété* pour toi.'),
 ('p', 16.02, 17.92, 1660, 'Wesh sahbi, je peux même pas/*rester tranquille* chez moi ?'), ('p', 17.94, 19.42, 1660, 'J’ai le droit d’être/*déprimé* ou pas ?'),
 ('p', 19.55, 21.12, 1660, 'Hasni, justement…/*j’ai besoin de toi*.'), ('p', 21.14, 22.56, 1660, 'Il vient de se passer/quelque chose de *grave*.'),
 ('p', 22.70, 23.60, 1660, '*Regarde* cette vidéo.'), ('p', 23.62, 24.82, 1660, 'C’est une caméra/de *surveillance*'), ('p', 24.84, 26.15, 1660, 'd’un *hôtel abandonné*/à Oran.'),
 ('p', 31.40, 32.95, 1660, '{\\fs104}AHAHAHA !'), ('p', 32.97, 34.42, 1660, 'Sahbi, *c’est quoi ça* ?'), ('p', 34.44, 35.30, 1660, 'Un montage *TikTok* ?'),
 ('p', 35.45, 36.02, 1660, '*Non*, Hasni…'), ('p', 36.04, 38.00, 1660, 'hier, *trois personnes*/sont entrées dans cet hôtel.'), ('p', 38.02, 38.95, 1660, '*Aucune* n’est ressortie.'),
 ('p', 39.64, 40.40, 1660, 'Hada *mquawoud*…'), ('p', 40.42, 41.58, 1660, 'il m’appelle que quand/y a des *jnoun* !'), ('p', 41.60, 43.22, 1660, 'Il a cru que j’étais/un *imam*, ce *farkh* ?'),
 ('p', 43.40, 45.70, 1660, 'Hasni, même *les policiers*/refusent d’entrer là-bas.'), ('p', 45.72, 47.08, 1660, 'Tu es *le seul*/qui peut nous aider.'),
 ('p', 47.25, 49.05, 1660, 'Sahbi, *regarde-moi bien*…'), ('p', 49.07, 49.72, 1660, 'je suis en *dépression*,'), ('p', 49.74, 51.35, 1660, 'je veux juste/écouter *mon bouss*'), ('p', 51.37, 52.22, 1660, 'et *manger tranquille*.'),
 ('p', 52.40, 53.27, 1660, 'D’accord, Hasni…'), ('p', 53.29, 54.40, 1660, '*désolé* de t’avoir/dérangé.'),
 ('p', 55.24, 56.02, 1660, 'Wesh ! *Tu vas où ?*'), ('p', 56.04, 56.44, 1660, '*Attends !*'), ('p', 56.46, 57.62, 1660, 'Tu crois vraiment/que je vais laisser'), ('p', 57.64, 59.05, 1660, 'un *fantôme* faire/la loi *à Oran* ?!'),
 ('p', 60.68, 61.42, 1660, '{\\fs104}*YALLAH*, sahbi !'), ('p', 61.44, 62.60, 1660, 'On va voir/ce *mquawoud* !'),
 ('p', 62.85, 63.56, 1660, 'Ya sahbi…'), ('p', 63.58, 64.52, 1660, 'j’espère au moins'), ('p', 64.54, 65.80, 1660, 'qu’il y a du *chauffage*/dans cet hôtel.'),
 ('p', 78.38, 79.20, 1660, '{\\fs104}OH *PUTAIN* !'), ('p', 79.22, 80.30, 1660, '{\\fs104}Hada *mquawoud* !')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [x_.replace('∗', '•') for x_ in [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
