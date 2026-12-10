import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

exec(open("test_A5_dimension89.py").read().split(
    "# Construction de l'espace pentagonal"
)[0])

if len(group) != 60 or len({matrix_key(g) for g in group}) != 60:
    raise RuntimeError("Groupe A5 non certifie")

print("\n===== RECALCUL INDEPENDANT DU RANG =====")

columns = []
for k, g in enumerate(group):
    print("Groupe", k+1, "/ 60")
    for t in T:
        columns.append(vectorise(transform_tensor(t, g)))

M = sp.Matrix.hstack(*columns)

print("Dimensions de la matrice :", M.rows, "x", M.cols)
print("Calcul du rang exact dans Q(sqrt(5))...")
r = exact_rank(M)

print("\n===== RESULTAT =====")
print("Rang exact :", r)
print("Dimensions ajoutees aux 39 :", r-39)
print("Dimensions ajoutees aux 89 :", r-89)
print("RANG 90 CONFIRME :", r == 90)
