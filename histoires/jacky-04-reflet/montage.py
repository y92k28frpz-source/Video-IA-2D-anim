# La scène de l'esquive (temps de scène 60 à 66,4) est glissée avant l'image 872 (29,05 s) : tout ce qui suit est décalé.
FIN0 = 54.0; INS = (872, 1800, 1992); D = (INS[2] - INS[1]) / 30; T1 = INS[0] / 30; FIN = FIN0 + D
vers = lambda t: t - 60 + T1 if 60 <= t < 70 else t + D if t >= T1 - .05 else t
