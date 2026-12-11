# DODECA-A5-TENSEURS-39-RANG90

Étude de la fermeture sous le groupe icosaédrique A5
des 39 tenseurs polynomiaux symétriques originaux.

## Résultat du recalcul

- Tenseurs originaux : 39
- Groupe A5 : 60 rotations distinctes
- Matrice de travail : 132 x 2340
- Corps exact : Q(sqrt(5))
- Rang obtenu : 90
- Dimensions ajoutées aux 39 : 51
- Dimensions ajoutées à l'espace de dimension 89 : 1

Le résultat est consigné dans RESULTAT_RECALCUL_RANG90.txt.

## Reproduction

Exécuter :
python recalcul_independant_rang90.py
Archive complète de certification A5 — 11 décembre 2026

Une archive complète des calculs de fermeture et de stabilité sous le groupe A5 est disponible dans ce dépôt.

Fichier : "DODECA-A5-TENSEURS-39-RANG90_CERTIFICATION.zip"

Cette archive contient :

- Les 39 tenseurs originaux ("TENSEURS_39_V1.json").
- Les scripts de construction et de calcul.
- Le script de certification de stabilité sous A5.
- Les 60 blocs d'orbite.
- La base exacte de dimension 90.
- Les indices des colonnes indépendantes.
- Le rapport JSON de certification.
- Le journal complet du calcul.

Résultats numériques enregistrés

Contrôle| Résultat
Groupe engendré| A5
Ordre du groupe| 60
Tenseurs originaux| 39
Images calculées| 2340
Matrice de travail| 132 × 2340
Corps de calcul| Q(√5)
Rang de l'espace| 90
Rang de la base| 90
Rang sous R| 90
Rang sous H| 90

Les tests enregistrés donnent :

- Stabilité sous le générateur R : "True"
- Stabilité sous le générateur H : "True"
- Stabilité sous A5 : "True"

Le rapport détaillé est conservé dans "JOURNAL/RESULTAT_CERTIFICATION_A5.json".

Reproductibilité et portée

Les scripts et données nécessaires à la reproduction du calcul sont inclus dans l'archive.

Ces résultats documentent le rang exact et les contrôles de stabilité obtenus par l'implémentation utilisée. Une contre-vérification indépendante de l'action sur les tenseurs reste souhaitable avant toute conclusion définitive sur l'originalité mathématique.
