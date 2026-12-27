# Le « Harsseh ! Harsseh ! » officiel de Cheb Hasni Prime
`harsseh.wav` : choisi par la personne (version 1), à partir de sa propre prononciation. **À utiliser dans tous les prochains épisodes** chaque fois que Hasni dit « Harsseh ! Harsseh ! » ; ne plus le faire générer par la synthèse. Sous-titre : « HARSSEH ! HARSSEH ! ».
1. Générer la réplique avec ses autres mots (« HARSSEUH ! HARSSEUH ! » gardé pour réserver la place), la découper dans `voix/` et remplir `pistes.json`.
2. `python3 voix-hasni/pose_harsseh.py histoires/X nom debut fin arrivee` : efface l'ancien passage, pose le bon, recale les lèvres, ne change pas la durée.
Autre vocal à convertir : ElevenLabs `speech-to-speech`, modèle `eleven_multilingual_sts_v2`, voix `dbXZnF5pfQqN00XGwlRF`, stability 0.45, similarity_boost 0.85, style 0.
