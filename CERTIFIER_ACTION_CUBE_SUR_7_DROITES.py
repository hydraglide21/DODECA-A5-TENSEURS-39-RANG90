import os
import json
import pickle
import hashlib
import time
import multiprocessing as mp
from pathlib import Path

import sympy as sp

T0 = time.time()
NCPU = 6

F_ACTIONS = "DECOMPOSITION_NOYAU_IMAGE_V19.pkl"
F_PLANS = "ORBITE_V4_SIX_PLANS_EXACTE.pkl"
F_DROITES = "CERTIFICATION_15_DROITES_ORBITE_V4.pkl"

F_OUT = "CERTIFICATION_ACTION_CUBE_7_DROITES.pkl"
F_JSON = "CERTIFICATION_ACTION_CUBE_7_DROITES.json"

ACTIONS = None
PLANS = None
DROITES = None
INCIDENCES = None


def log(msg):
    print(f"[{time.time()-T0:9.2f}s] {msg}", flush=True)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloc in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloc)
    return h.hexdigest()


def rang(M):
    M = sp.Matrix(M)
    return M.rank(iszerofunc=lambda x: sp.simplify(x) == 0)


def meme_plan(A, B):
    A = sp.Matrix(A)
    B = sp.Matrix(B)
    return rang(A.row_join(B)) == 2


def meme_droite(A, B):
    A = sp.Matrix(A)
    B = sp.Matrix(B)
    return rang(A.row_join(B)) == 1


def initialiser(actions, plans, droites, incidences):
    global ACTIONS, PLANS, DROITES, INCIDENCES
    ACTIONS = actions
    PLANS = plans
    DROITES = droites
    INCIDENCES = incidences


def traiter_action(item):
    numero, G = item
    G = sp.Matrix(G)

    permutation_plans = []
    for i, B in enumerate(PLANS):
        image = G * B
        cibles = [
            j for j, C in enumerate(PLANS)
            if meme_plan(image, C)
        ]
        if len(cibles) != 1:
            raise RuntimeError(
                f"Action {numero}: plan E{i+1}, "
                f"{len(cibles)} images candidates : {cibles}"
            )
        permutation_plans.append(cibles[0])

    if sorted(permutation_plans) != list(range(6)):
        raise RuntimeError(
            f"Action {numero}: permutation des plans invalide"
        )

    permutation_droites = []
    for i, v in enumerate(DROITES):
        image = G * v
        cibles = [
            j for j, w in enumerate(DROITES)
            if meme_droite(image, w)
        ]
        if len(cibles) != 1:
            raise RuntimeError(
                f"Action {numero}: droite L{i+1}, "
                f"{len(cibles)} images candidates : {cibles}"
            )
        permutation_droites.append(cibles[0])

    if sorted(permutation_droites) != list(range(7)):
        raise RuntimeError(
            f"Action {numero}: permutation des droites invalide"
        )

    # Vérification du transport exact des incidences.
    for i, ensemble in enumerate(INCIDENCES):
        image_ensemble = sorted(
            permutation_plans[j] for j in ensemble
        )

        cibles = [
            k for k, cible in enumerate(INCIDENCES)
            if sorted(cible) == image_ensemble
        ]

        if len(cibles) != 1 or cibles[0] != permutation_droites[i]:
            raise RuntimeError(
                f"Action {numero}: incidence non préservée "
                f"pour L{i+1}"
            )

    # Les quatre droites triples doivent rester triples,
    # les trois droites doubles doivent rester doubles.
    triples = {1, 2, 3, 4}
    doubles = {0, 5, 6}

    for i, j in enumerate(permutation_droites):
        source_type = "triple" if i in triples else "double"
        cible_type = "triple" if j in triples else "double"
        if source_type != cible_type:
            raise RuntimeError(
                f"Action {numero}: type d'incidence modifié "
                f"L{i+1} -> L{j+1}"
            )

    return {
        "action": numero,
        "permutation_plans": permutation_plans,
        "permutation_droites": permutation_droites,
        "incidences_preservees": True,
        "types_triple_double_preserves": True,
    }


def cycles(perm):
    vus = set()
    resultat = []

    for i in range(len(perm)):
        if i in vus:
            continue
        cycle = []
        j = i
        while j not in vus:
            vus.add(j)
            cycle.append(j + 1)
            j = perm[j]
        if len(cycle) > 1:
            resultat.append(cycle)

    return resultat


def sauvegarder_atomicement(obj, chemin):
    temporaire = chemin + ".tmp"
    with open(temporaire, "wb") as f:
        pickle.dump(obj, f, protocol=pickle.HIGHEST_PROTOCOL)
        f.flush()
        os.fsync(f.fileno())
    os.replace(temporaire, chemin)


def main():
    log("1/6 Vérification des fichiers sources")

    for f in (F_ACTIONS, F_PLANS, F_DROITES):
        if not Path(f).is_file():
            raise FileNotFoundError(f"Fichier absent : {f}")
        log(f"  {f} — SHA256 {sha256(f)}")

    with open(F_ACTIONS, "rb") as f:
        data_actions = pickle.load(f)
    with open(F_PLANS, "rb") as f:
        data_plans = pickle.load(f)
    with open(F_DROITES, "rb") as f:
        data_droites = pickle.load(f)

    actions = [
        sp.Matrix(M)
        for M in data_actions["actions_image_14x14"]
    ]
    plans = [
        sp.Matrix(B)
        for B in data_plans["bases_exactes"]
    ]
    droites = [
        sp.Matrix(d["vecteur"])
        for d in data_droites["droites_exactes"]
    ]

    if len(actions) != 24 or len(plans) != 6 or len(droites) != 7:
        raise RuntimeError(
            f"Dimensions inattendues : actions={len(actions)}, "
            f"plans={len(plans)}, droites={len(droites)}"
        )

    if any(B.shape != (14, 2) for B in plans):
        raise RuntimeError("Une base de plan n'est pas de taille 14x2")

    if any(v.shape != (14, 1) for v in droites):
        raise RuntimeError("Une droite n'est pas représentée en 14x1")

    log("2/6 Reconstruction de la structure d'incidence")

    incidences = []
    for d in data_droites["droites_exactes"]:
        ensemble = sorted({
            p
            for paire in d["paires"]
            for p in paire
        })
        incidences.append([p - 1 for p in ensemble])

    attendues = [
        [0, 1],
        [0, 2, 5],
        [0, 3, 4],
        [1, 2, 4],
        [1, 3, 5],
        [2, 3],
        [4, 5],
    ]

    if incidences != attendues:
        raise RuntimeError(
            "La structure d'incidence chargée ne correspond "
            f"pas à la configuration attendue : {incidences}"
        )

    log("  6 plans et 7 droites ; 4 triples et 3 doubles confirmés")

    log("3/6 Préparation des 24 actions du groupe")

    taches = list(enumerate(actions, start=1))
    resultats = []

    log(f"4/6 Calcul parallèle sur {NCPU} processus")

    with mp.Pool(
        processes=NCPU,
        initializer=initialiser,
        initargs=(actions, plans, droites, incidences),
    ) as pool:

        for resultat in pool.imap_unordered(
            traiter_action, taches, chunksize=1
        ):
            resultats.append(resultat)
            log(
                f"  Action {resultat['action']:02d}/24 vérifiée "
                f"— plans {resultat['permutation_plans']} "
                f"— droites {resultat['permutation_droites']}"
            )

    resultats.sort(key=lambda x: x["action"])

    log("5/6 Analyse des permutations induites")

    perms_plans = [
        tuple(r["permutation_plans"]) for r in resultats
    ]
    perms_droites = [
        tuple(r["permutation_droites"]) for r in resultats
    ]

    distinctes_plans = sorted(set(perms_plans))
    distinctes_droites = sorted(set(perms_droites))

    noyau_plans = sum(
        p == tuple(range(6)) for p in perms_plans
    )
    noyau_droites = sum(
        p == tuple(range(7)) for p in perms_droites
    )

    rapport = {
        "schema": "ACTION_CUBE_SUR_7_DROITES_V1",
        "corps": "Q(sqrt(5))",
        "nombre_actions": 24,
        "nombre_plans": 6,
        "nombre_droites": 7,
        "actions_verifiees": 24,
        "incidences_preservees": True,
        "types_triple_double_preserves": True,
        "permutations_plans_distinctes": len(distinctes_plans),
        "permutations_droites_distinctes": len(distinctes_droites),
        "noyau_action_plans": noyau_plans,
        "noyau_action_droites": noyau_droites,
        "action_plans_fidele": noyau_plans == 1,
        "action_droites_fidele": noyau_droites == 1,
        "permutations": resultats,
        "cycles_plans": [
            cycles(p) for p in perms_plans
        ],
        "cycles_droites": [
            cycles(p) for p in perms_droites
        ],
    }

    sauvegarder_atomicement(
        rapport, F_OUT
    )

    with open(F_JSON + ".tmp", "w", encoding="utf-8") as f:
        json.dump(rapport, f, ensure_ascii=False, indent=2)
        f.flush()
        os.fsync(f.fileno())
    os.replace(F_JSON + ".tmp", F_JSON)

    log("6/6 Résultats sauvegardés")

    print("\n===== BILAN =====")
    print("Actions vérifiées :", rapport["actions_verifiees"])
    print("Permutations distinctes des 6 plans :",
          rapport["permutations_plans_distinctes"])
    print("Noyau de l'action sur les plans :",
          rapport["noyau_action_plans"])
    print("Action sur les plans fidèle :",
          rapport["action_plans_fidele"])
    print("Permutations distinctes des 7 droites :",
          rapport["permutations_droites_distinctes"])
    print("Noyau de l'action sur les droites :",
          rapport["noyau_action_droites"])
    print("Action sur les droites fidèle :",
          rapport["action_droites_fidele"])

    print("\n===== SHA256 =====")
    print(F_OUT, sha256(F_OUT))
    print(F_JSON, sha256(F_JSON))

    log("CERTIFICATION TERMINÉE")


if __name__ == "__main__":
    mp.freeze_support()
    main()
