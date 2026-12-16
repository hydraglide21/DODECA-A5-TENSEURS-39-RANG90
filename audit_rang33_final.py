import pickle
import hashlib
import sympy as sp
from fractions import Fraction
from pathlib import Path
import time
import json

P = 1000000009
R5 = 383008016
ROOT = Path(__file__).resolve().parent

SRC = ROOT / "RESULTATS_QUOTIENT_A5_DIMENSION10/JOURNAL/base80_iteration_03.pkl"
MAT = ROOT / "MATRICE_BASE33_MOD_P1000000009.pkl"
OUT = ROOT / "CERTIFICAT_RANG33_MODULAIRE.json"

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def mul(x, y):
    a,b=x
    c,d=y
    return (a*c+5*b*d, a*d+b*c)

def conv(x):
    if x.is_Rational:
        return (Fraction(int(x.p),int(x.q)), Fraction(0))
    if x == sp.sqrt(5):
        return (Fraction(0),Fraction(1))
    if x.is_Add:
        z=(Fraction(0),Fraction(0))
        for t in x.args:
            z=add(z,conv(t))
        return z
    if x.is_Mul:
        z=(Fraction(1),Fraction(0))
        for t in x.args:
            z=mul(z,conv(t))
        return z
    if x.is_Pow and x.exp.is_Integer:
        n=int(x.exp)
        z=conv(x.base)
        if n<0:
            a,b=z
            den=a*a-5*b*b
            if den==0:
                raise ZeroDivisionError()
            z=(a/den,-b/den)
            n=-n
        out=(Fraction(1),Fraction(0))
        while n:
            if n&1:
                out=mul(out,z)
            z=mul(z,z)
            n >>= 1
        return out
    raise ValueError("Expression non prise en charge : "+str(x)[:200])

def modfrac(x):
    den=x.denominator % P
    if den==0:
        raise ZeroDivisionError("Dénominateur divisible par P")
    return x.numerator % P * pow(den,-1,P) % P

def to_mod(x):
    a,b=conv(x)
    return (modfrac(a)+R5*modfrac(b)) % P

def determinant(A):
    A=[row[:] for row in A]
    n=len(A)
    det=1
    for j in range(n):
        pivot=next((i for i in range(j,n) if A[i][j]%P),None)
        if pivot is None:
            return 0
        if pivot!=j:
            A[j],A[pivot]=A[pivot],A[j]
            det=(-det)%P
        v=A[j][j]%P
        det=det*v%P
        inv=pow(v,-1,P)
        for i in range(j+1,n):
            if A[i][j]:
                q=A[i][j]*inv%P
                for k in range(j+1,n):
                    A[i][k]=(A[i][k]-q*A[j][k])%P
                A[i][j]=0
    return det

def main():
    t=time.time()
    print("1 — Vérification des fichiers",flush=True)

    raw=SRC.read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    expected="5c3eba8b0282a357568adf58e98c70b9a205addac68fe94769fbdccc61df6437"
    assert sha==expected, "SHA source incorrect"

    B=pickle.loads(raw)
    obj=pickle.load(open(MAT,"rb"))
    assert obj["sha256"]==expected
    assert obj["P"]==P and obj["racine5"]==R5
    M=obj["matrix"]
    assert obj["shape"]==(132,33)
    assert len(M)==132 and all(len(r)==33 for r in M)
    assert all(isinstance(v,int) and 0<=v<P for r in M for v in r)
    print("Fichiers et dimensions confirmés.",flush=True)

    print("2 — Vérification indépendante des 33 colonnes",flush=True)
    for j in range(33):
        for i in range(132):
            v=to_mod(B[i,j])
            if v!=M[i][j]:
                raise RuntimeError(
                    f"Désaccord ligne {i}, colonne {j}: {v} != {M[i][j]}"
                )
        print(f"Colonne {j+1}/33 vérifiée",flush=True)

    print("3 — Calcul du rang modulo P",flush=True)
    A=[row[:] for row in M]
    row_ids=list(range(132))
    pivot_rows=[]
    r=0

    for j in range(33):
        pivot=next((i for i in range(r,132) if A[i][j]%P),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        row_ids[r],row_ids[pivot]=row_ids[pivot],row_ids[r]

        inv=pow(A[r][j],-1,P)
        for k in range(j,33):
            A[r][k]=A[r][k]*inv%P

        for i in range(r+1,132):
            q=A[i][j]
            if q:
                for k in range(j,33):
                    A[i][k]=(A[i][k]-q*A[r][k])%P

        pivot_rows.append(row_ids[r])
        r+=1

    print("Rang modulaire :",r,flush=True)
    print("Lignes du mineur :",pivot_rows,flush=True)

    if r!=33:
        raise RuntimeError("Le rang modulaire n'est pas 33")

    minor=[[M[i][j] for j in range(33)] for i in pivot_rows]
    det=determinant(minor)
    print("Déterminant du mineur modulo P :",det,flush=True)

    if det==0:
        raise RuntimeError("Mineur nul : certificat non valide")

    cert={
        "statut":"VERIFIE",
        "sha256_source":sha,
        "premier":P,
        "racine5_modulaire":R5,
        "dimensions":[132,33],
        "verification_independante_33_colonnes":True,
        "rang_modulaire":33,
        "lignes_mineur":pivot_rows,
        "colonnes_mineur":list(range(33)),
        "determinant_mineur_modulaire":det,
        "rang_exact_corps_Q_sqrt5":33
    }

    OUT.write_text(json.dumps(cert,indent=2),encoding="utf-8")
    print("CERTIFICAT :",OUT.name,flush=True)
    print("Durée totale :",round(time.time()-t,2),"secondes",flush=True)
    print("AUDIT TERMINE",flush=True)

if __name__=="__main__":
    main()
