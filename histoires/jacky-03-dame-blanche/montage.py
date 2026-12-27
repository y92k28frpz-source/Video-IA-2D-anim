# Fin raccourcie : les images 1611 à 1870 (vieille dame qui parle, photo, « bien habillé ») sont retirées au montage par couper.sh.
# Les temps des fichiers restent en « temps scène » ; vers() donne le temps dans la vidéo. Pour recalculer toute la scène avec rendre.sh : FIN = 65.6.
A, B = 1611, 1871
FIN = 65.6 - (B - A) / 30
vers = lambda t: t if t < A / 30 else max(A / 30, t - (B - A) / 30)
