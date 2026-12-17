DODECA-A5-TENSEURS-39-RANG90

Fermeture exacte sous le groupe icosaédrique A5 de 39 tenseurs polynomiaux symétriques

Projet : étude algébrique et représentationnelle des tenseurs associés au « dodécaèdre magique ».

Corps de calcul exact : (\mathbb{Q}(\sqrt{5}))

État des résultats : certifications exactes des espaces invariants de dimensions 90 et 80, de leur décomposition en représentations irréductibles et du caractère du quotient de dimension 10.

---

1. Objet du projet

Ce dépôt documente l'étude de 39 tenseurs polynomiaux symétriques (3\times3), soumis à l'action du groupe icosaédrique (A_5).

L'objectif est de déterminer exactement :

- l'espace vectoriel engendré par les tenseurs et leurs images sous (A_5) ;
- les dimensions et les propriétés de stabilité des sous-espaces obtenus ;
- la structure en représentations irréductibles de ces espaces ;
- les relations entre les sous-espaces de dimensions 90 et 80 ;
- le rôle de l'automorphisme de Galois de (\mathbb{Q}(\sqrt5)).

Les calculs sont effectués dans le corps exact (\mathbb{Q}(\sqrt5)), et non par approximation flottante.

2. Données initiales

Le jeu de données canonique est :

"TENSEURS_39_V1.json"

Il contient 39 tenseurs symétriques (3\times3).

La représentation polynomiale utilisée possède une dimension ambiante de 132, correspondant à 6 composantes indépendantes d'une matrice symétrique multipliées par 22 monômes de degrés 0, 2 et 4.

Le groupe (A_5) est représenté par deux générateurs exacts (R) et (H), vérifiant :

[
R^5=I,\qquad H^2=I,\qquad (RH)^3=I.
]

Les 60 éléments distincts du groupe ont été reconstruits et vérifiés.

3. Premier résultat : espace invariant de dimension 90

La fermeture sous (A_5) des 39 tenseurs donne un espace :

[
W_{90}\subset \mathbb{Q}(\sqrt5)^{132},
\qquad \dim W_{90}=90.
]

Les résultats certifiés comprennent :

- 39 tenseurs initiaux ;
- 60 éléments distincts du groupe ;
- 2340 images calculées ;
- une matrice de travail de dimension (132\times2340) ;
- une base exacte de dimension 90 ;
- la stabilité exacte sous les générateurs (R) et (H).

Le caractère de cette représentation, dans l'ordre des classes (1A,2A,3A,5A,5B), est :

[
\chi_{W_{90}}=
\left(
90,,
6,,
-3,,
-\frac{5+\sqrt5}{2},,
-\frac{5-\sqrt5}{2}
\right).
]

La certification initiale et ses contre-vérifications sont conservées dans les archives du dépôt.

4. Deuxième résultat : sous-espace invariant de dimension 80

Un sous-espace invariant (W_{80}) a été construit à partir de l'intersection associée à la structure (S_3) de dimension 3.

Les calculs établissent :

[
W_{80}\subset W_{90},
\qquad
\dim W_{80}=80.
]

La stabilité sous (R) et (H) a été vérifiée exactement.

Le rang 80 est également soutenu par un certificat de rang modulaire : un mineur d'ordre 80 est non nul modulo (p=1,000,000,009).

Le caractère obtenu est :

[
\chi_{W_{80}}=
\left(
80,,
4,,
-1,,
-\frac{5+\sqrt5}{2},,
-\frac{5-\sqrt5}{2}
\right).
]

5. Décomposition irréductible de W80

La décomposition exacte en représentations irréductibles de (A_5) est :

[
\boxed{
W_{80}\cong
\mathbf{1}
\oplus 2V_3
\oplus 3V_{3'}
\oplus 6V_4
\oplus 8V_5
}
]

où les dimensions des représentations irréductibles sont respectivement :

[
1,\quad3,\quad3,\quad4,\quad5.
]

La vérification dimensionnelle donne :

[
1+2(3)+3(3)+6(4)+8(5)=80.
]

Les projecteurs centraux exacts associés aux cinq types irréductibles ont été construits et vérifiés : idempotence, orthogonalité mutuelle, centralité et somme égale à l'identité.

Les dimensions des composantes isotypiques sont :

Type| Dimension
(V_1)| 1
(V_3)| 6
(V_{3'})| 9
(V_4)| 24
(V_5)| 40
Total| 80

6. Conjugaison de Galois

Le corps de calcul est :

[
K=\mathbb{Q}(\sqrt5).
]

Son automorphisme non trivial est :

[
\sigma:\sqrt5\longmapsto-\sqrt5.
]

La conjugaison de Galois échange les deux représentations irréductibles de dimension 3 :

[
V_3\longleftrightarrow V_{3'}.
]

Cette action a été vérifiée sur les projecteurs et sur la représentation exacte, en conjuguant également les coefficients des matrices de représentation.

Une archive spécifique conserve les données et les vérifications de cette certification.

7. Quotient de dimension 10

L'inclusion (W_{80}\subset W_{90}) permet de considérer le quotient :

[
Q=W_{90}/W_{80}.
]

Son caractère est obtenu par différence :

[
\chi_Q=\chi_{W_{90}}-\chi_{W_{80}}
=(10,2,-2,0,0).
]

La décomposition en représentations irréductibles donne :

[
\boxed{
W_{90}/W_{80}\cong 2V_5
}
]

Le quotient est donc de dimension 10 et correspond à deux copies de la représentation irréductible de dimension 5 de (A_5).

État précis : le caractère et la décomposition irréductible du quotient sont établis exactement. En revanche, la construction explicite de matrices (R_{10}) et (H_{10}), ainsi que la séparation concrète des deux copies de (V_5), restent à réaliser.

Il ne faut donc pas confondre l'identification représentationnelle du quotient avec la construction complète de sa représentation matricielle explicite.
7 bis. Construction explicite du quotient : étape de réduction modulaire

Une étape supplémentaire a été engagée pour passer de l'identification abstraite du quotient à sa construction matricielle explicite.

Coordonnées de l'inclusion

Le calcul utilise une matrice exacte :

[
X\in M_{90\times80}(\mathbb Q(\sqrt5)),
]

représentant les coordonnées d'une base de (W_{80}) dans la base de (W_{90}).

Le checkpoint chargé possède bien la dimension :

[
X=(90,80).
]

Sélection modulaire des coordonnées

Une recherche modulaire des pivots a été effectuée modulo :

[
p=1,000,000,009.
]

Elle a identifié 80 indices pivots :

[
\begin{aligned}
I={&0,1,\ldots,70,73,74,75,76,77,78,79,80,83}.
\end{aligned}
]

Le complément de ces indices dans les 90 coordonnées est :

[
J={71,72,81,82,84,85,86,87,88,89}.
]

Ainsi, dix coordonnées complémentaires sont identifiées pour servir de représentants candidats du quotient.

État de la résolution exacte

Le programme a ensuite engagé la résolution exacte des coordonnées de l'action du générateur (R), en vue de construire la matrice induite sur le quotient.

Le journal s'arrête à :

"Résolution exacte : R : coordonnées W80"

La résolution exacte de (R), puis celle de (H), ainsi que la vérification des matrices induites de dimension 10, ne sont pas certifiées comme terminées à cette étape.

Les pivots modulaires constituent donc une étape préparatoire vérifiée, et non une certification finale de la représentation matricielle du quotient.

Fichiers et checkpoints associés

- "COORDONNEES_W80_DANS_W90.pkl"
- "PIVOTS_X_MODULAIRES.pkl"
- "COMPLEMENT_X_MODULAIRE.pkl"
- "construire_quotient_A5_rapide.py"
- "construire_quotient_explicite_A5.py"
- "calcul_rapide.log"
- "calcul.log"

Ces éléments sont conservés dans la sauvegarde maîtresse du 17 décembre 2026, dans le dossier "QUOTIENT_10_EN_COURS".

Prochaine étape : construire les opérateurs induits exacts sur le quotient à partir d'une méthode de réduction qui évite les résolutions exactes coûteuses déjà rencontrées.

8. Archives de certification disponibles

Les archives suivantes sont présentes dans ce dépôt.

Certifications principales

- "CERTIFICATION_A5_RANG80_2026-12-16.zip"
- "CERTIFICATION_REPRESENTATION_A5_W80_2026-12-16.zip"
- "CERTIFICATION_QUOTIENT_A5_DIM10_2026-12-16.zip"
- "CERTIFICATION_RANG33_A5_2026-12-16.zip"
- "CERTIFICATION_STABILITE_A5_EXACTE_2026-12-13.zip"

Certification de Galois W80

Les cinq fragments déposés sont :

- "CERTIFICATION_GALOIS_W80_PARTIE_01.zip"
- "CERTIFICATION_GALOIS_W80_PARTIE_02.zip"
- "CERTIFICATION_GALOIS_W80_PARTIE_03.zip"
- "CERTIFICATION_GALOIS_W80_PARTIE_04.zip"
- "CERTIFICATION_GALOIS_W80_PARTIE_05_METADATA.zip"

Ils doivent être conservés ensemble pour la reconstruction et la vérification de l'archive correspondante.

Archives historiques et contre-vérifications

Le dépôt conserve également les archives relatives :

- à la fermeture initiale de rang 90 ;
- aux classes d'ordre 5 de (A_5) ;
- à l'intersection et à l'inclusion de dimension 80 ;
- à la contre-vérification indépendante V4 ;
- aux représentations cubiques.

Ces archives historiques sont conservées pour assurer la traçabilité du travail.

9. Reproductibilité et vérification

Les fichiers sources principaux comprennent notamment :

- "TENSEURS_39_V1.json"
- "fermeture_complete_A5_39.py"
- "recalcul_independant_rang90.py"
- "audit_rang33_final.py"
- "reprise_conversion_base33_exacte.py"
- "test_A5_dimension89.py"

Les archives de certification contiennent les bases, matrices, rapports, journaux et données nécessaires aux contrôles correspondants.

Les empreintes SHA-256 doivent être vérifiées à partir des manifestes fournis avec les archives lorsqu'ils sont présents.

Les résultats exacts doivent être distingués des contrôles numériques ou modulaires utilisés comme certificats complémentaires.

10. Travaux restant ouverts

Les prochaines étapes de recherche sont :

1. Construire explicitement les matrices induites (R_{10}) et (H_{10}) sur le quotient.
2. Séparer concrètement les deux copies de (V_5), par exemple au moyen de l'étude du commutant.
3. Étudier un éventuel lien explicite avec la représentation des matrices symétriques traceless (3\times3) sous l'action icosaédrique.
4. Relier plus directement les résultats A5 à la structure initiale du cube magique (3\times3\times3).
5. Étudier la portée mathématique et l'originalité des constructions par comparaison avec la littérature scientifique.

Aucune revendication de priorité ou de nouveauté historique n'est formulée dans ce dépôt sans étude bibliographique spécifique.

11. Conclusion

Le travail a permis de passer de 39 tenseurs initiaux à un espace invariant exact de dimension 90, puis d'identifier un sous-espace invariant de dimension 80 et sa décomposition irréductible.

Le quotient de dimension 10 est identifié par son caractère comme deux copies de la représentation irréductible (V_5).

Ces résultats constituent une structure algébrique et représentationnelle précise pour poursuivre l'étude du lien entre les tenseurs, le groupe icosaédrique (A_5), le dodécaèdre et le cube magique.

---

Dépôt de recherche :
https://github.com/hydraglide21/DODECA-A5-TENSEURS-39-RANG90

Dernière synthèse scientifique : 17 décembre 2026.
