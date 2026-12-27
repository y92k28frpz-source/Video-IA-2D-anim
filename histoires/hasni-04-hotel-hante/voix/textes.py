# Répliques de l'épisode 3 « L'hôtel hanté, partie 1 » : python3 textes.py → nom|voix|[ton] texte|vitesse|langue
C='dbXZnF5pfQqN00XGwlRF';P='NVRXBDmA6I8ZAldiUWuB'
A=', very thick Algerian accent from Oran, strongly rolled r, fast talking, no pauses'
D=', gloomy, depressed, tired voice, very thick Algerian accent from Oran, strongly rolled r'
L=[('h01',C,'shouting, outraged, furious, strong Algerian Oran accent',"HARSSEUH ! HARSSEUH ! T'as pas de porte chez toi ou quoi ?!",1.12),
('p01',P,'apologetic, worried, out of breath',"Désolé Hasni… mais aujourd'hui t'es pas passé au studio. Je me suis inquiété pour toi.",1.15),
('h02',C,'annoyed, complaining, whining'+A,"Wesh صَاحْبِي ! Je peux même pas rester tranquille chez moi ? J'ai le droit d'être déprimé ou pas ?",1.13),
('p02',P,'very serious, tense',"Hasni, justement… j'ai besoin de toi. Il vient de se passer quelque chose de grave.",1.15),
('p03',P,'whispering loudly, scared, mysterious',"Regarde cette vidéo. C'est la caméra de surveillance d'un hôtel abandonné, à Oran.",1.15),
('h03',C,'laughing loudly, mocking'+A,"Haha ! صَاحْبِي, c'est quoi ça ? Un montage TikTok ?",1.12),
('p04',P,'very serious, scared, low voice',"Non Hasni… hier, trois personnes sont entrées dans cet hôtel. Aucune n'est ressortie.",1.13),
('h04',C,'sad then annoyed, muttering to himself'+A,"هَادَا مْقَوَّد… Il m'appelle que quand y a des جْنُون ! Il a cru que j'étais un imam, ce فَرْخ ?",1.12),
('p05',P,'begging, desperate',"Hasni, même les policiers refusent d'entrer là-bas. Tu es le seul qui peut nous aider !",1.15),
('h05',C,'sighing'+D,"صَاحْبِي, regarde-moi bien… Je suis en dépression. Je veux juste écouter mon bousse et manger tranquille.",1.12),
('p06',P,'sad, disappointed, quiet',"D'accord Hasni… désolé de t'avoir dérangé.",1.1),
('h06',C,'calling out, suddenly confident, proud'+A,"Wesh ! Tu vas où ? Attends ! Tu crois vraiment que je vais laisser un fantôme faire la loi à Oran ?",1.12),
('h07',C,'shouting, determined, energetic'+A,"يالله صَاحْبِي ! On va voir ce مْقَوَّد !",1.1),
('h08',C,'grumbling, nonchalant, deadpan'+A,"يا صَاحْبِي… j'espère au moins qu'il y a du chauffage, dans cet hôtel.",1.12),
('h09',C,'stunned, amused, loud, talking to the camera'+A,"Oh putain ! هَادَا مْقَوَّد !",1.05)]
if __name__=='__main__':
    for n,v,t,x,s in L: print(f'{n}|{v}|[{t}] {x}|{s}|'+('libre' if n[0]=='h' else 'fr'))
