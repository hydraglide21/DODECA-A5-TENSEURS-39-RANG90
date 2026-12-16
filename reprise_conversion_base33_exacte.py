import os
import pickle
import hashlib
import tempfile
import time
from pathlib import Path
from fractions import Fraction

import sympy as sp

ROOT = Path(__file__).resolve().parent

SOURCE = ROOT / "RESULTATS_QUOTIENT_A5_DIMENSION10/JOURNAL/base80_iteration_03.pkl"
CHECKPOINT = ROOT / "CHECKPOINT_CONVERSION_BASE33.pkl"
FINAL = ROOT / "MATRICE_BASE33_MOD_P1000000009.pkl"
LOG = ROOT / "CONVERSION_BASE33_EXACTE.log"

P = 1000000009
R5 = 383008016
EXPECTED_SHA = "5c3eba8b0282a357568adf58e98c70b9a205addac68fe94769fbdccc61df6437"

def log(msg):
    msg = str(msg)
    print(msg, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
        f.flush()

def save_atomic(path, data):
    fd, tmp = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=path.parent
    )
    try:
        with os.fdopen(fd, "wb") as f:
            pickle.dump(data, f, protocol=pickle.HIGHEST_PROTOCOL)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def mul(x, y):
    a, b = x
    c, d = y
    return (a*c + 5*b*d, a*d + b*c)

def conv(x):
    if x.is_Rational:
        return (
            Fraction(int(x.p), int(x.q)),
            Fraction(0)
        )

    if x == sp.sqrt(5):
        return (Fraction(0), Fraction(1))

    if x.is_Add:
        z = (Fraction(0), Fraction(0))
        for t in x.args:
            z = add(z, conv(t))
        return z

    if x.is_Mul:
        z = (Fraction(1), Fraction(0))
        for t in x.args:
            z = mul(z, conv(t))
        return z

    if x.is_Pow and x.exp.is_Integer:
        n = int(x.exp)
        z = conv(x.base)

        if n < 0:
            a, b = z
            den = a*a - 5*b*b
            if den == 0:
                raise ZeroDivisionError("Inverse quadratique impossible")
            z = (a/den, -b/den)
            n = -n

        out = (Fraction(1), Fraction(0))
        while n:
            if n & 1:
                out = mul(out, z)
            z = mul(z, z)
            n >>= 1
        return out

    raise ValueError(
        "Structure non prise en charge : " + str(x)[:300]
    )

def fraction_mod(x):
    den = x.denominator % P
    if den == 0:
        raise ZeroDivisionError("Dénominateur divisible par P")
    return (x.numerator % P) * pow(den, -1, P) % P

def to_mod(x):
    a, b = conv(x)
    return (
        fraction_mod(a) +
        fraction_mod(b) * R5
    ) % P

def main():
    if not SOURCE.exists():
        raise FileNotFoundError(SOURCE)

    raw = SOURCE.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()

    if sha != EXPECTED_SHA:
        raise RuntimeError("SHA-256 source incorrect : " + sha)

    B = pickle.loads(raw)

    if B.shape != (132, 33):
        raise RuntimeError("Dimensions source inattendues : " + str(B.shape))

    if pow(R5, 2, P) != 5:
        raise RuntimeError("Racine modulaire de 5 invalide")

    if not CHECKPOINT.exists():
        raise FileNotFoundError("Checkpoint initial absent")

    state = pickle.load(open(CHECKPOINT, "rb"))

    if state.get("sha256") != EXPECTED_SHA:
        raise RuntimeError("SHA du checkpoint incorrect")
    if state.get("P") != P or state.get("racine5") != R5:
        raise RuntimeError("Paramètres du checkpoint incorrects")

    cols = state.get("colonnes")
    if not isinstance(cols, dict):
        raise RuntimeError("Format des colonnes incorrect")

    for j, col in cols.items():
        if j not in range(33) or len(col) != 132:
            raise RuntimeError("Colonne invalide : " + str(j))
        if any(not isinstance(v, int) or not 0 <= v < P for v in col):
            raise RuntimeError("Valeur modulaire invalide, colonne " + str(j))

    if set(cols) != set(range(18)):
        raise RuntimeError(
            "Le checkpoint ne contient pas exactement les 18 colonnes attendues"
        )

    log("SHA source confirmé : " + sha)
    log("Dimensions : 132 x 33")
    log("Colonnes déjà présentes : 18")
    log("Reprise à la colonne 19")

    start = time.time()

    for j in range(18, 33):
        t = time.time()
        col = []

        for i in range(132):
            try:
                col.append(to_mod(B[i, j]))
            except Exception as e:
                raise RuntimeError(
                    "Erreur ligne " + str(i) +
                    ", colonne " + str(j) +
                    " : " + repr(e)
                ) from e

        cols[j] = col

        state["colonnes"] = cols
        save_atomic(CHECKPOINT, state)

        log(
            "Colonne " + str(j+1) + "/33 sauvegardée"
            " — durée " + str(round(time.time()-t, 3)) + " s"
        )

    # Assemblage final en matrice 132 x 33
    matrix = [
        [cols[j][i] for j in range(33)]
        for i in range(132)
    ]

    if len(matrix) != 132 or any(len(row) != 33 for row in matrix):
        raise RuntimeError("Dimensions finales incorrectes")

    result = {
        "sha256": EXPECTED_SHA,
        "P": P,
        "racine5": R5,
        "shape": (132, 33),
        "matrix": matrix
    }

    save_atomic(FINAL, result)

    log("Matrice finale sauvegardée : " + str(FINAL.name))
    log("Dimensions finales : 132 x 33")
    log("Durée totale : " + str(round(time.time()-start, 3)) + " s")
    log("CONVERSION TERMINEE")

if __name__ == "__main__":
    main()
