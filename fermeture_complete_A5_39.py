# Fermeture complete sous le groupe A5.
# Ce script reutilise les matrices, tenseurs, fonctions et le groupe
# construits dans test_A5_dimension89.py.

exec(open("test_A5_dimension89.py").read().split(
    "# Construction de l'espace pentagonal"
)[0])

if len(group) != 60:
    raise RuntimeError("Le groupe ne contient pas 60 elements.")

print("\\n===== FERMETURE COMPLETE A5 =====")
print("Rotations :", len(group))
print("Tenseurs originaux :", len(T))

columns = []

for k, g in enumerate(group):
    print("Rotation", k+1, "/ 60")
    for t in T:
        tg = transform_tensor(t, g)
        columns.append(vectorise(tg))

A5_matrix = sp.Matrix.hstack(*columns)

print("\\nNombre de colonnes :", A5_matrix.cols)
print("Nombre de lignes :", A5_matrix.rows)

rank_A5 = exact_rank(A5_matrix)

print("\\n===== RESULTAT FINAL =====")
print("RANG DE LA FERMETURE A5 :", rank_A5)
print("DIMENSIONS AJOUTEES AUX 39 :", rank_A5-39)
print("DIMENSIONS AJOUTEES AUX 89 :", rank_A5-89)

# Bloc de controle historique conserve tel que transmis.
AR = sp.Matrix.hstack(*[
    vectorise(transform_tensor(
        sp.Matrix(3, 3, lambda i,j: 0), R
    ))
]) if False else None

print("FIN DU CALCUL")
