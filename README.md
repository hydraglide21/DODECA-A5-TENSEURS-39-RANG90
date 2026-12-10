# DODECA-A5-TENSEURS-39-RANG90

Dossier de travail pour l'etude de la fermeture des 39 tenseurs polynomiaux
sous le groupe de rotations engendre par R et H.

## Fichier indispensable encore a ajouter

Le fichier `TENSEURS_39_V1.json` n'est pas inclus dans cette archive :
son contenu complet n'a pas ete transmis dans cette conversation. Il faut
copier le fichier canonique original dans ce dossier, sans modifier ses
coefficients.

La structure attendue est celle deja utilisee dans le projet :
- schema : `DODECA_TENSEURS_39_V1`
- count : 39
- tensors : liste des 39 matrices 3 x 3.

## Fichiers

- `test_A5_dimension89.py` : construit R, H, le groupe, charge les 39 tenseurs,
  et effectue le test de stabilite de l'espace C5 sous H.
- `fermeture_complete_A5_39.py` : calcule la fermeture sous les 60 elements
  du groupe et son rang exact.
- `RESULTATS_CALCUL.txt` : transcription des resultats communiques par
  l'auteur du calcul.

## Execution dans Termux

Installer SymPy si necessaire :

    pip install sympy

Placer les trois fichiers Python/JSON dans le meme dossier, puis executer :

    python test_A5_dimension89.py
    python fermeture_complete_A5_39.py

Le second script reutilise le premier. Les deux scripts doivent donc rester
dans le meme dossier que `TENSEURS_39_V1.json`.

## Reproductibilite et statut scientifique

Les valeurs ci-dessous sont les sorties rapportees par l'auteur. Cette archive
ne constitue pas une verification independante de leur execution. Pour
certifier le resultat, conserver les sorties completes et effectuer une
verification independante du rang exact et de la stabilite sous les generateurs.
