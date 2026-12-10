import json
import sympy as sp

x, y, z = sp.symbols("x y z")
s = sp.sqrt(5)
I = sp.eye(3)

# Premier generateur : rotation de 72 degres
R = sp.Matrix([
    [(1+s)/4, (1-s)/4, sp.Rational(1,2)],
    [(1-s)/4, sp.Rational(1,2), (1+s)/4],
    [-sp.Rational(1,2), -(1+s)/4, (s-1)/4]
])

# Axe de R et vecteur perpendiculaire
phi = (1+s)/2
n = sp.Matrix([-phi, 1, 0])
p = sp.Matrix([1, phi, 0])

# Axe unitaire du deuxieme generateur
u = n/s + p*(s-1)/(2*s)

# Deuxieme generateur : rotation de 180 degres
H = (2*u*u.T - I).applyfunc(sp.simplify)

print("===== RELATIONS DES GENERATEURS =====")
print("R orthogonale :", sp.simplify(R.T*R) == I)
print("H orthogonale :", sp.simplify(H.T*H) == I)
print("det(R) :", sp.simplify(R.det()))
print("det(H) :", sp.simplify(H.det()))
print("R puissance 5 :", R**5 == I)
print("H puissance 2 :", H**2 == I)
print("(R*H) puissance 3 :", (R*H)**3 == I)

# Verification du groupe engendre
def matrix_key(M):
    return tuple(sp.srepr(sp.simplify(v)) for v in M)

group = [I]
seen = {matrix_key(I)}
index = 0

while index < len(group) and len(group) <= 60:
    M = group[index]
    for Q in (R, H):
        N = (M*Q).applyfunc(sp.simplify)
        key = matrix_key(N)
        if key not in seen:
            seen.add(key)
            group.append(N)
    index += 1

print("ORDRE DU GROUPE ENGENDRE :", len(group))

# Chargement des 39 tenseurs canoniques
with open("TENSEURS_39_V1.json", encoding="utf-8") as f:
    data = json.load(f)

T = [
    sp.Matrix([[sp.sympify(v) for v in row] for row in mat])
    for mat in data["tensors"]
]

# Monomes homogenes de degres 0, 2 et 4
monoms = []
for d in (0, 2, 4):
    for a in range(d, -1, -1):
        for b in range(d-a, -1, -1):
            c = d-a-b
            monoms.append(x**a*y**b*z**c)

pairs = [(i,j) for i in range(3) for j in range(i,3)]

def vectorise(M):
    out = []
    for i,j in pairs:
        poly = sp.Poly(sp.expand(M[i,j]), x,y,z)
        out.extend(poly.coeff_monomial(m) for m in monoms)
    return sp.Matrix(out)

def transform_tensor(M, Q):
    X = sp.Matrix([x,y,z])
    XT = Q.T*X
    subs = {x: XT[0], y: XT[1], z: XT[2]}
    substituted = M.applyfunc(
        lambda f: sp.expand(f.subs(subs, simultaneous=True))
    )
    return (Q*substituted*Q.T).applyfunc(sp.expand)

K = sp.QQ.algebraic_field(s)

def exact_rank(M):
    return sp.polys.matrices.DomainMatrix.from_Matrix(M).convert_to(K).rank()

# Construction de l'espace pentagonal de dimension 89
orbit = []
current = T

for k in range(5):
    orbit.extend(current)
    current = [transform_tensor(t, R) for t in current]

A = sp.Matrix.hstack(*[vectorise(t) for t in orbit])

# Application du deuxieme generateur H
rotated_H = [transform_tensor(t, H) for t in orbit]
B = sp.Matrix.hstack(*[vectorise(t) for t in rotated_H])

print("\\n===== TEST DE STABILITE A5 =====")
print("RANG INITIAL :", exact_rank(A))
print("RANG APRES H :", exact_rank(A.row_join(B)))
print("DIMENSIONS AJOUTEES :", exact_rank(A.row_join(B))-exact_rank(A))

if len(group) == 60 and exact_rank(A.row_join(B)) == exact_rank(A):
    print("RESULTAT : STABILITE SOUS LES GENERATEURS DE A5")
elif len(group) != 60:
    print("RESULTAT : GROUPE ENGENDRE DIFFERENT DE 60 ELEMENTS")
else:
    print("RESULTAT : ESPACE NON STABLE SOUS H")
