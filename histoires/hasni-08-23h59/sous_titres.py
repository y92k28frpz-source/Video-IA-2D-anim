# Sous-titres (ASS) de « 23H59 » : python3 sous_titres.py sortie.ass. Montserrat 800, blanc, un mot clé en rouge ; le jnoun en gris pâle, lettres écartées.
import sys, re, json
V = json.load(open('plans.json'))['VOIX']; Y = 1500
T = [('h01', 0, 1.80, 'h', 'Ahhh…'), ('h01', 1.82, 3.05, 'h', 'Sahbi… enfin/*tranquille*…'), ('h02', .2, 1.12, 'h', 'Attends…'), ('h02', 1.14, 2.95, 'h', 'je mets juste/la *chemma*.'),
 ('h03', 0, 1.70, 'h', 'Hein ? C’est quoi/ce *délire* encore ?'), ('j01', 0, 2.45, 'j', 'Ne regarde pas…/derrière toi…'), ('h04', 0, 2.10, 'h', 'C’est… c’est *qui*, ça ?'), ('j02', 0, 2.70, 'j', 'Tu croyais vraiment…/être seul ?'),
 ('hrs', 0, 1.05, 'h', '{\\fs116}*HARSSEH ! HARSSEH !*'), ('h05', .05, 1.38, 'h', '*Non non non non !*'), ('h05', 1.40, 3.45, 'h', 'Reste *là-bas* !/Reste *là-bas* !'), ('j03', 0, 2.35, 'j', 'Tu as peur…/de toi-même ?'),
 ('h06', 0, 1.74, 'h', 'MAIS TU VAS ME LAISSER/*TRANQUILLE*, OUI ?!'), ('h07', 0, 1.56, 'h', '{\\fs116}*HADA MQUAWOUD !*'), ('h07', 1.58, 2.32, 'h', 'Espèce de *farkh* !'), ('h07', 2.34, 3.40, 'h', 'TU M’AS CASSÉ/*LA TÊTE !*'),
 ('h08', 0, 1.86, 'h', '{\\fs128}*AAAAAAAH !*'), ('h08', 1.88, 3.15, 'h', 'C’EST BON,/*MAINTENANT !*'), ('h09', 0, 1.44, 'k', 'KAAAA…'), ('h09', 1.46, 2.66, 'k', 'RAAAN…'), ('h09', 2.70, 4.30, 'k', 'TIIII…'), ('h10', 0, 3.1, 'k', 'KAAAAAAA !!!')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'; out = []
for n, a, b, q, x in T:
    a += V[n]; b += V[n]; L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?'); f = {'h': '', 'j': '\\fad(260,300)', 'k': f'\\fscx70\\fscy70\\t(0,120,\\fscx108\\fscy108)\\t(120,{int((b - a) * 1000)},\\fscx122\\fscy122)'}[q]
    for i, v in enumerate(L): out.append(f'Dialogue: 0,{h(a)},{h(b)},{q.upper()},,0,0,0,,{{\\pos(540,{Y + (i - (len(L) - 1) / 2) * 104:.0f}){f}}}{r(v)}')
st = lambda n, s, c, o, sp, bd: f'Style: {n},SousTitre,{s},{c},{c},{o},{o},0,0,0,0,100,100,{sp},0,1,{bd},3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + '\n'.join([st('H', 98, '&H00FFFFFF', '&H000A0508', -1, 5), st('J', 88, '&H00D8CFC8', '&H00100408', 5, 4), st('K', 150, '&H00FFF4E0', '&H00C04A10', 0, 7)]) + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
