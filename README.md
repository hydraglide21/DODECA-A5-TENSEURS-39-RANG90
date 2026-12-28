

# DODECA-A5-TENSEURS-39-RANG90

**Construction exacte de représentations, sous-espaces invariants et géométrie algébrique de 39 tenseurs sur** \(\mathbb Q(\sqrt5)\).

Projet de recherche en algèbre linéaire exacte, théorie des représentations, géométrie des tenseurs et structures spectrales.

---

## 1. Présentation générale

Ce projet étudie une famille de 39 tenseurs symétriques de taille \(3\times3\), leurs orbites sous différents groupes, les sous-espaces invariants qu'ils engendrent et les structures algébriques induites par les actions de groupes.

Le calcul est effectué sur le corps exact :

\[
K=\mathbb Q(\sqrt5).
\]

L'objectif est de construire et de certifier une chaîne de transformations algébriques à partir des tenseurs originaux, sans modifier leurs coefficients.

La construction principale étudiée est :

\[
(T_{01},\ldots,T_{39})
\longrightarrow W_{90}
\longrightarrow W_{71}
\longrightarrow V_{19}.
\]

Une seconde branche étudie le raccordement des 39 tenseurs à la trace polynomiale, aux représentations de \(S_4\), au cube magique normal \(3\times3\times3\) et à certaines formes polynomiales exceptionnelles.

Les calculs sont effectués exactement : les rangs, noyaux, images, identités matricielles, projecteurs et entrelaceurs ne reposent pas sur des approximations numériques.

**Principe fondamental : les 39 tenseurs originaux restent inchangés.**

---

## 2. Les 39 tenseurs originaux

Le fichier de référence est :

`TENSEURS_39_V1.json`

Schéma :

`DODECA_TENSEURS_39_V1`

Il contient 39 tenseurs symétriques de taille \(3\times3\).

Répartition par degré :

- T01 à T03 : degré 0 ;
- T04 à T12 : degré 2 ;
- T13 à T39 : degré 4.

Les coefficients sont rationnels.

La représentation des tenseurs dans l'espace ambiant utilise :

\[
6\times22=132
\]

coordonnées.

Résultats de référence :

| Propriété | Résultat |
|---|---:|
| Nombre de tenseurs | 39 |
| Coefficients rationnels non nuls | 566 |
| Dimension de l'espace ambiant | 132 |
| Rang exact de la famille | 39 |

Les tenseurs originaux constituent les données de référence de toutes les constructions ultérieures.

---

## 3. Action du groupe \(A_5\)

Le groupe \(A_5\) est représenté sur :

\[
K=\mathbb Q(\sqrt5).
\]

Les générateurs utilisés sont \(R\) et \(H\), satisfaisant :

\[
R^5=I,\qquad H^2=I,\qquad (RH)^3=I.
\]

Le groupe possède 60 éléments.

L'étude des orbites des 39 tenseurs conduit à :

\[
39\times60=2340
\]

images.

La matrice globale des images est de taille :

\[
132\times2340.
\]

Le rang exact obtenu est :

\[
\boxed{\dim_K W_{90}=90.}
\]

La stabilité sous les générateurs est vérifiée :

\[
R(W_{90})\subseteq W_{90},
\qquad
H(W_{90})\subseteq W_{90}.
\]

Les contrôles de rang donnent :

\[
\operatorname{rang}[B\mid R(B)]=90,
\]

\[
\operatorname{rang}[B\mid H(B)]=90.
\]

Ici, \(B\) désigne une base de \(W_{90}\) dans l'espace ambiant.

### Provenance de W90

Les fichiers historiques comprennent notamment :

- `JOURNAL/base_exacte_90.pkl`
- `indices_base_90.pkl`
- `JOURNAL/certification_stabilite_A5.log`
- `JOURNAL/RESULTAT_CERTIFICATION_A5.json`
- `test_A5_dimension89.py`

Empreinte SHA256 de la base exacte :

```text
1d950ffe7709c68516871b9f6b486bb82d95ba7b847e1ffe08dc00304240dcd6
```

La certification historique confirme le rang 90 et la stabilité sous les générateurs de \(A_5\).

La provenance de la base finale est raccordée aux sources originales et à leurs empreintes. Les anciens blocs d'orbites sauvegardés n'ont toutefois pas tous fait l'objet d'une comparaison individuelle avec un recalcul indépendant.

---

## 4. Espace ambiant et certification de W90

L'espace ambiant est de dimension 132.

Une base de \(W_{90}\) est représentée par :

\[
B\in M_{132,90}(K).
\]

Le complément de contraintes est décrit par :

\[
L\in M_{42,132}(K).
\]

Les résultats certifiés sont :

\[
\operatorname{rang}(B)=90,
\]

\[
\operatorname{rang}(L)=42,
\]

\[
LB=0.
\]

On retrouve ainsi :

\[
\boxed{132=90+42.}
\]

La matrice \(L\) décrit les 42 contraintes indépendantes qui annihilent \(W_{90}\).

Fichier de certification :

`CERTIFICATION_EQUATIONS_W90_20261218`

SHA256 de la matrice des contraintes :

```text
b7de21c82a353cbc5d876f5b6f4fc813417ffc85fefd940bce97bfef6dcd6c2e
```

---

## 5. Reconstruction géométrique de W71

Une seconde construction part de cinq tenseurs originaux sélectionnés :

\[
T_{01},\quad T_{04},\quad T_{13},\quad T_{15},\quad T_{17}.
\]

Leur fermeture sous l'action infinitésimale de \(SO(3)\) conduit à un sous-espace de dimension 71.

La succession des dimensions obtenues est :

\[
15\longrightarrow49\longrightarrow71\longrightarrow71.
\]

La dernière étape confirme la stabilité.

Les trois opérateurs infinitésimaux sont :

\[
J_x,\qquad J_y,\qquad J_z.
\]

Le sous-espace reconstruit est stable sous ces trois opérateurs.

On obtient :

\[
\boxed{\dim_K W_{71}=71.}
\]

Fichiers de référence :

- `B71_BASE_AMBIANTE_132.pkl`
- `RAPPORT_RECONSTRUCTION_W71.json`

Répertoire de certification :

`CERTIFICATION_RECONSTRUCTION_W71_B3_SO3`

Cette construction établit le raccordement entre les tenseurs sélectionnés, la fermeture infinitésimale et le sous-espace \(W_{71}\).

---

## 6. Raccordement exact de W71 à W90

On dispose de :

\[
B\in M_{132,90}(K)
\]

pour la base de \(W_{90}\), et de :

\[
W\in M_{132,71}(K)
\]

pour la base ambiante de \(W_{71}\).

Le calcul construit :

\[
C\in M_{90,71}(K)
\]

telle que :

\[
\boxed{BC=W.}
\]

La projection vers le quotient est représentée par :

\[
P\in M_{19,90}(K).
\]

Les identités vérifiées sont :

\[
BC=W,\qquad PC=0.
\]

Les rangs sont :

\[
\operatorname{rang}(P)=19,
\]

\[
\operatorname{rang}(W)=71,
\]

\[
\operatorname{rang}(C)=71.
\]

Il en résulte :

\[
\operatorname{Im}(C)=\ker(P).
\]

Dans les coordonnées de \(W_{90}\) :

\[
\boxed{W_{71}=\ker(P).}
\]

La dimension vérifie :

\[
90=71+19.
\]

On obtient la suite exacte :

\[
0\longrightarrow W_{71}
\longrightarrow W_{90}
\overset{P}{\longrightarrow}V_{19}
\longrightarrow0.
\]

Ainsi :

\[
\boxed{V_{19}=W_{90}/W_{71}.}
\]

Fichier de référence :

`C_COORDONNEES_90x71.pkl`

SHA256 :

```text
6979a291e9a9444b1e3cb9fcef8435b0264b543b43c43a77aa32e877a1c50ca1
```

Archive :

`SAUVEGARDE_CALCUL_W71_DANS_W90_6CPU_20261225.zip`

SHA256 :

```text
91840cba0b52ecaf7ee0a951e6433735d3b87cecbfd30b7a31617397dfa6e455
```

---

## 7. Action de S4 sur W90

Les 24 rotations propres du cube sont utilisées pour construire une action du groupe \(S_4\).

Les matrices correspondantes dans les coordonnées de \(W_{90}\) sont notées :

\[
T_{90}(g),\qquad g\in S_4.
\]

Les 24 matrices sont construites et leur loi de groupe est vérifiée :

\[
T_{90}(g_1g_2)
=
T_{90}(g_1)T_{90}(g_2).
\]

Les 576 compositions sont contrôlées exactement.

Fichier de référence :

`CHECKPOINT_ROTATIONS_QUOTIENT_19_V3.pkl`

SHA256 :

```text
62ae970c3f332555e071c2ad524266615fe51919ea41e34237ef455c4bc33d61
```

---

## 8. Action de S4 sur W71

L'action sur \(W_{71}\) est construite à partir du raccordement :

\[
C\in M_{90,71}(K).
\]

Pour chaque rotation \(g\), une matrice :

\[
T_{71}(g)\in M_{71,71}(K)
\]

est obtenue.

L'identité fondamentale vérifiée est :

\[
\boxed{T_{90}(g)C=CT_{71}(g).}
\]

Les 24 identités sont vérifiées exactement.

La loi de groupe est également contrôlée :

\[
T_{71}(g_1g_2)
=
T_{71}(g_1)T_{71}(g_2).
\]

Les 576 compositions sont vérifiées sans erreur.

Archives :

- `SAUVEGARDE_ACTION_S4_W71_V1.zip`
- `CERTIFICATION_LOI_GROUPE_W71_V1.zip`

SHA256 :

```text
bc7303cbabe5f843e0c9bc25a9d8a0fd8205c9236cfed30668e21f79214d64f9
785c325acd0e75dc4d3c0c6a342d3bc94eb1a07704c264b4dbb96e2ae61462b1
```

---

## 9. Action induite sur le quotient V19

Le quotient est défini par :

\[
V_{19}=W_{90}/W_{71}.
\]

La projection est :

\[
P\in M_{19,90}(K).
\]

Les matrices de l'action induite sont :

\[
T_{19}(g)\in M_{19,19}(K).
\]

L'identité d'entrelacement vérifiée est :

\[
\boxed{PT_{90}(g)=T_{19}(g)P.}
\]

Cette identité est vérifiée pour les 24 rotations.

La loi de groupe est :

\[
T_{19}(g_1g_2)
=
T_{19}(g_1)T_{19}(g_2).
\]

Les 576 compositions sont vérifiées exactement.

La section utilisée pour le raccordement vérifie également :

\[
PS=I_{19}.
\]

Fichiers de référence :

- `MATRICES_ROTATIONS_QUOTIENT_19_V4.pkl`
- `RAPPORT_ACTION_ROTATIONS_QUOTIENT_19_V4.json`

Archive :

`CERTIFICATION_LOI_GROUPE_V19_V1.zip`

SHA256 :

```text
3ee828fdcb62e0c4033bb0161d7d8099e3ae2d3c4299f62962c2f19d90830292
```

---

## 10. Commutant de l'action S4 sur V19

On étudie l'algèbre des endomorphismes qui commutent avec toutes les matrices de l'action :

\[
\mathcal A=\operatorname{End}_{S_4}(V_{19}).
\]

Autrement dit :

\[
\mathcal A=
\left\{
X\in M_{19}(K)
\mid
XT_{19}(g)=T_{19}(g)X
\text{ pour tout }g\in S_4
\right\}.
\]

Le calcul exact donne :

\[
\boxed{\dim_K\mathcal A=20.}
\]

Les contrôles comprennent :

- système linéaire de rang 341 ;
- 8664 équations ;
- 361 inconnues ;
- base indépendante du commutant ;
- 480 commutateurs vérifiés nuls.

---

## 11. Centre du commutant et structure algébrique

Le centre de l'algèbre du commutant est de dimension :

\[
\boxed{\dim_K Z(\mathcal A)=4.}
\]

Quatre idempotents centraux indépendants sont obtenus.

Leurs rangs sont :

\[
3,\quad6,\quad9,\quad1.
\]

La décomposition algébrique certifiée est :

\[
\boxed{
\mathcal A
\simeq
K\oplus M_3(K)\oplus M_3(K)\oplus K.
}
\]

La dimension totale est cohérente :

\[
1+9+9+1=20.
\]

Fichiers de référence :

- `RAPPORT_COMMUTANT_S4_QUOTIENT_19_V1.json`
- `RAPPORT_RACCORDEMENT_CENTRE_K4_V19_V1.json`

Archive :

`SAUVEGARDE_RACCORDEMENT_CENTRE_K4_V19_V1.zip`

---

## 12. Résultat distinct : quotient W90/W80

Une autre construction concerne le sous-espace \(W_{80}\subset W_{90}\).

Elle conduit au quotient :

\[
W_{90}/W_{80}
\]

de dimension :

\[
90-80=10.
\]

Sa caractérisation en représentations est :

\[
2V_5.
\]

Le caractère correspondant est :

\[
(10,2,-2,0,0).
\]

Cette construction doit être distinguée du quotient principal :

\[
V_{19}=W_{90}/W_{71}.
\]

Les deux quotients correspondent à des constructions différentes.

---

## 13. Études spectrales et représentations de SO(3)

Le projet comprend une étude des opérateurs infinitésimaux de \(SO(3)\) et de leurs opérateurs de Casimir.

Les valeurs propres du Casimir sont :

\[
\lambda=l(l+1),
\]

avec les valeurs étudiées :

\[
0,\quad2,\quad6,\quad12,\quad20,\quad30,\quad42.
\]

### Décomposition spectrale de l'espace ambiant 132D

Les rangs des projecteurs spectraux dans l'espace ambiant sont :

| Valeur propre \(\lambda\) | Rang |
|---:|---:|
| 0 | 5 |
| 2 | 6 |
| 6 | 40 |
| 12 | 21 |
| 20 | 36 |
| 30 | 11 |
| 42 | 13 |
| **Total** | **132** |

### Décomposition spectrale de W90

Les rangs des projecteurs spectraux restreints à \(W_{90}\) sont différents :

| Valeur propre \(\lambda\) | Rang dans W90 |
|---:|---:|
| 0 | 0 |
| 2 | 5 |
| 6 | 14 |
| 12 | 27 |
| 20 | 11 |
| 30 | 0 |
| 42 | 13 |
| **Total** | **90** |

La distinction entre les projecteurs de l'espace ambiant et ceux de \(W_{90}\) est essentielle.

La décomposition de \(W_{90}\) correspond aux composantes de dimensions :

\[
5,\quad14,\quad27,\quad11,\quad13.
\]

Les résultats comprennent :

- les opérateurs infinitésimaux exacts ;
- les polynômes d'annihilation ;
- les projecteurs spectraux ;
- les rangs des projecteurs ;
- les raccordements entre les espaces concernés.

Archives principales :

- `CERTIFICATION_PROJECTEURS_SPECTRAUX_SO3_A5.zip`
- `CERTIFICATION_PROJECTEURS_QUOTIENT_42_V1.zip`
- `RACCORDEMENT_SPECTRAL_132_V1`

---

## 14. Études B3 et invariants

Une branche complémentaire étudie l'action de \(B_3\) sur certaines familles de tenseurs.

Les calculs portent notamment sur :

- les orbites de \(B_3\) ;
- les intersections avec l'espace engendré par les 39 tenseurs ;
- les fermetures sous les opérateurs infinitésimaux de \(SO(3)\) ;
- les invariants de l'action ;
- les décompositions spectrales associées.

Résultats obtenus :

- une orbite de 240 images ;
- un espace d'orbite de rang 15 ;
- une fermeture \(SO(3)\) de dimension 71 ;
- un espace d'invariants \(B_3\) de dimension 11.

Ces résultats sont documentés dans les archives B3 et SO(3), notamment :

`CERTIFICATION_RECONSTRUCTION_W71_B3_SO3`

---

## 15. Méthodes de calcul et exigences de vérification

Le projet privilégie les calculs exacts.

Les méthodes comprennent :

- calculs sur \(\mathbb Q\) et \(\mathbb Q(\sqrt5)\) ;
- calculs de rang exact ;
- vérification des identités matricielles ;
- construction de bases indépendantes ;
- contrôle des noyaux et des images ;
- vérification des lois de groupe ;
- vérification des commutateurs ;
- construction de projecteurs spectraux ;
- contrôle des empreintes SHA256 ;
- archivage des rapports et des données intermédiaires.

Les approximations flottantes ne sont pas utilisées comme preuve des identités algébriques.

Les calculs longs sont accompagnés, lorsque nécessaire, de compteurs de progression, de checkpoints et de rapports de temps.

Les archives sont destinées à préserver la reproductibilité et la traçabilité des résultats.

---

## 16. Raccordement des 39 tenseurs au quotient V19

Une étape établit le raccordement exact de la famille complète des 39 tenseurs originaux au quotient \(V_{19}\).

On note :

\[
X\in M_{132,39}(\mathbb Q)
\]

la matrice des 39 tenseurs dans les coordonnées ambiantes, et :

\[
B_{90}\in M_{132,90}(K)
\]

la base exacte de \(W_{90}\).

La résolution exacte construit une matrice de coordonnées \(N\) telle que :

\[
B_{90}N=dX,
\]

où \(d\) est le dénominateur commun utilisé dans la représentation exacte.

Les contrôles donnent :

\[
\operatorname{rang}(X)=39,
\qquad
\operatorname{rang}(N)=39.
\]

La projection vers le quotient est :

\[
V=RN\in M_{19,39}(K).
\]

Son rang exact est :

\[
\boxed{\operatorname{rang}(V)=9.}
\]

On définit :

\[
U_9=\operatorname{Im}(V)\subset V_{19}.
\]

La stabilité de \(U_9\) sous les 24 rotations de \(S_4\) est vérifiée exactement :

\[
\operatorname{rang}[V\mid T_{19}(g)V]=9
\]

pour chacun des 24 éléments \(g\in S_4\).

Le caractère de cette représentation, dans l'ordre des classes identité, transposition, double transposition, cycle d'ordre 3 et cycle d'ordre 4, est :

\[
\chi_{U_9}=(9,3,-3,0,-3).
\]

Il correspond à :

\[
\boxed{U_9\simeq3\cdot\mathbf3_A.}
\]

Cette construction relie directement les 39 tenseurs initiaux à une représentation de dimension 9 du groupe \(S_4\).

Fichiers de référence :

- `RACCORDEMENT_39_TENSEURS_V19_V2.pkl`
- `RAPPORT_STABILITE_39_V19_S4.json`
- `RAPPORT_CARACTERE_U9_S4.json`

---

## 17. Commutant et projecteurs spectraux sur U9

L'algèbre des endomorphismes qui commutent avec l'action de \(S_4\) sur \(U_9\) a été calculée exactement.

Le système linéaire associé possède :

\[
81\text{ inconnues},
\qquad
\operatorname{rang}=72,
\]

d'où :

\[
\boxed{\dim\operatorname{End}_{S_4}(U_9)=9.}
\]

Cette dimension est cohérente avec :

\[
U_9\simeq3\cdot\mathbf3_A,
\]

puisque le commutant est isomorphe à :

\[
M_3(K).
\]

Un élément séparateur du commutant permet de construire trois projecteurs spectraux :

\[
P_4,\qquad P_3,\qquad P_{-1}.
\]

Ils sont associés aux valeurs propres \(4,3,-1\).

Leurs rangs sont :

\[
\operatorname{rang}(P_4)
=
\operatorname{rang}(P_3)
=
\operatorname{rang}(P_{-1})
=3.
\]

Les trois projecteurs définissent trois sous-espaces de dimension 3.

Fichiers de référence :

- `COMMUTANT_U9_S4.pkl`
- `PROJECTEURS_U9_S4.pkl`
- `ACTION_S4_NOYAU_U9.pkl`

---

## 18. Entrelacement de U9 avec l'image de dimension 14

Un entrelaceur exact a été construit entre \(U_9\) et l'image de dimension 14 de l'entrelaceur cube–\(V_{19}\).

On dispose d'une application :

\[
F:U_9\longrightarrow\operatorname{Im}\Phi_{14},
\]

représentée par une matrice :

\[
F\in M_{14,9}(K).
\]

Les résultats certifiés sont :

\[
\boxed{\operatorname{rang}(F)=6.}
\]

L'entrelacement est vérifié exactement pour les 24 éléments de \(S_4\).

Son noyau est de dimension 3 :

\[
\dim\ker F=3,
\]

et sa représentation est :

\[
\ker F\simeq\mathbf3_A.
\]

Les trois composantes spectrales de \(U_9\) sont notées :

\[
A=\operatorname{Im}(P_4),\qquad
B=\operatorname{Im}(P_3),\qquad
C=\operatorname{Im}(P_{-1}).
\]

Leurs images satisfont :

\[
\dim F(A)=\dim F(B)=\dim F(C)=3,
\]

avec :

\[
F(A)=F(C),
\]

et :

\[
F(A)\cap F(B)=\{0\}.
\]

Ainsi, les trois composantes de dimension 3 de la source donnent deux composantes indépendantes de dimension 3 dans l'image.

Archive :

`CERTIFICATION_U9_VERS_IMAGE14_RANG6_20261227.zip`

SHA256 :

```text
f3fb8db0c92fd19584a2c55a46d9d4a2db387c452653e726884a236f16b10fa4
```

---

## 19. Matrice de multiplicité exacte 2×3

Le raccordement précédent a été exprimé sous la forme d'une matrice de multiplicité.

On choisit une base source adaptée :

\[
S=[A\mid B\mid C],
\]

et une base cible :

\[
T=[FB\mid FA].
\]

Dans ces bases, l'application \(F\) est représentée par :

\[
\boxed{
M=
\begin{pmatrix}
0&1&0\\
1&0&1
\end{pmatrix}.
}
\]

Chaque entrée représente une application scalaire entre deux copies de la représentation irréductible de dimension 3.

La factorisation exacte vérifiée est :

\[
\boxed{FS=T(M\otimes I_3).}
\]

La matrice de multiplicité possède :

\[
\operatorname{rang}(M)=2,
\]

et :

\[
\ker M=\operatorname{Vect}\{(1,0,-1)\}.
\]

Cette relation exprime précisément la réduction de trois copies de \(\mathbf3_A\) en deux copies indépendantes.

Archive :

`CERTIFICATION_MULTIPLICITE_S4_2x3_20261227.zip`

SHA256 :

```text
35e05f6c2c50d51bdb2f412296b5618bdba643b8f427fbe987b12b179fc4c99f
```

---

## 20. Raccordement au cube magique normal 3×3×3

Une branche de recherche étudie le cube magique normal constitué des entiers de 1 à 27.

Le cube considéré possède 27 lignes axiales, chacune de somme :

\[
42.
\]

Sa matrice d'incidence est :

\[
A\in M_{27,27}(\mathbb Q).
\]

Son rang exact est :

\[
\boxed{\operatorname{rang}(A)=19.}
\]

Le noyau est donc de dimension 8.

Le quotient associé possède la même dimension que \(V_{19}\), ce qui a motivé la construction d'un entrelaceur entre le quotient du cube et \(V_{19}\).

L'entrelaceur exact de rang 14 a été certifié pour les 24 rotations propres du cube.

La décomposition de son image est :

\[
\mathbf1
\oplus2\cdot\mathbf2
\oplus2\cdot\mathbf3_A
\oplus\mathbf3_B.
\]

La présente étude établit un raccordement représentationnel exact entre le modèle du cube et \(V_{19}\).

Elle ne démontre pas encore une identification canonique entre les 27 cases du cube et les 39 tenseurs originaux.

Archive :

`CERTIFICATION_ENTRELACEUR_CUBE_V19_RANG14_20261226.zip`

SHA256 :

```text
46b16ea82b577239038ee6bbc17be90581bc76c61ff44a0ceb84e01892d31ae2
```

---

## 21. Géométrie de la trace des 39 tenseurs

Une nouvelle étude porte sur l'application qui associe à chaque tenseur sa trace polynomiale.

On définit :

\[
\Theta:K^{39}\longrightarrow K^{22}.
\]

Pour chaque matrice symétrique \(T_j\), sa trace est :

\[
\tau_j(x,y,z)=\operatorname{tr}(T_j(x,y,z)).
\]

Les traces sont calculées directement à partir des coefficients diagonaux des matrices originales.

Les résultats exacts sont :

\[
\boxed{\operatorname{rang}(\Theta)=9.}
\]

Le raccordement avec le quotient \(V_{19}\) donne également :

\[
\operatorname{rang}(V)=9,
\]

et :

\[
\operatorname{rang}
\begin{pmatrix}
V\\
\Theta
\end{pmatrix}
=9.
\]

Les noyaux sont donc égaux :

\[
\boxed{\ker\Theta=\ker V.}
\]

Il existe ainsi un isomorphisme unique entre les images :

\[
\operatorname{Im}\Theta
\simeq
\operatorname{Im}V.
\]

La matrice complète de l'application sur tout \(K^{22}\) n'est pas unique hors de l'image de \(\Theta\). En revanche, sa restriction à \(\operatorname{Im}\Theta\) est déterminée exactement.

Fichiers de référence :

- `FACTEUR_TRACE_V19.pkl`
- `RAPPORT.json`
- `RAPPORT_EQUIVARIANCE.json`

SHA256 du facteur de trace :

```text
8448dfc7da226ecab37981ed7bc659e11a61819c24d16fcc20661f98b239ce6d
```

---

## 22. Décomposition polynomiale de l'image de la trace

L'image de \(\Theta\) admet une décomposition exacte en trois sous-espaces de dimension 3 :

\[
\boxed{
\operatorname{Im}\Theta=Q\oplus r^2Q\oplus H,
}
\]

où :

\[
r^2=x^2+y^2+z^2.
\]

Le premier sous-espace est :

\[
Q=\operatorname{span}\{xy,yz,xz\}.
\]

Le deuxième est :

\[
r^2Q=
\operatorname{span}
\{xy r^2,yz r^2,xz r^2\}.
\]

Le troisième est :

\[
H=\operatorname{span}\{h_1,h_2,h_3\},
\]

avec :

\[
h_1=xy(x^2+y^2-6z^2),
\]

\[
h_2=yz(y^2+z^2-6x^2),
\]

\[
h_3=xz(x^2+z^2-6y^2).
\]

Les trois sous-espaces sont de dimension 3 et leur somme est directe.

Les polynômes de \(H\) sont harmoniques :

\[
\boxed{\Delta h_i=0.}
\]

On a donc une décomposition de l'espace de trace de dimension 9 en trois composantes polynomiales explicites.

---

## 23. Structure de Fischer et orthogonalité

On utilise le produit scalaire de Fischer sur les polynômes :

\[
\langle x^ay^bz^c,x^ay^bz^c\rangle_F
=a!b!c!,
\]

les monômes distincts étant orthogonaux.

Dans les bases naturelles de \(Q\), \(r^2Q\) et \(H\), les matrices de Gram sont :

\[
G_Q=I_3,
\]

\[
G_{r^2Q}=14I_3,
\]

\[
G_H=84I_3.
\]

Les produits croisés sont nuls :

\[
Q^TWr^2Q=0,
\]

\[
Q^TWH=0,
\]

\[
(r^2Q)^TWH=0.
\]

La décomposition :

\[
\operatorname{Im}\Theta=Q\oplus r^2Q\oplus H
\]

est donc orthogonale pour le produit scalaire de Fischer.

On vérifie également :

\[
\Delta(r^2q)=14q
\]

pour \(q\) harmonique quadratique dans \(Q\).

Le facteur 14 apparaît ainsi à la fois dans la relation avec le laplacien et dans la matrice de Gram de \(r^2Q\).

Cette orthogonalité est spécifique au produit de Fischer ; elle ne doit pas être confondue avec l'orthogonalité pour le produit euclidien naïf des coefficients.

---

## 24. Action de S4 sur les trois composantes de la trace

Les trois sous-espaces :

\[
Q,\qquad r^2Q,\qquad H
\]

sont stables sous les 24 rotations propres du cube.

Leur caractère commun, dans l'ordre des classes identité, transposition, double transposition, cycle d'ordre 3 et cycle d'ordre 4, est :

\[
\boxed{(3,1,-1,0,-1).}
\]

Chacune des trois composantes réalise donc une copie de la représentation irréductible :

\[
\mathbf3_A.
\]

Les espaces \(Q\), \(r^2Q\) et \(H\) sont isomorphes comme représentations de \(S_4\).

Les entrelaceurs entre chacune de ces paires d'espaces forment un espace de dimension 1. Les générateurs obtenus sont les identifications naturelles de leurs bases.

Ces résultats sont cohérents avec le théorème de Schur pour les copies d'une même représentation irréductible.

---

## 25. Signatures des 39 tenseurs dans la décomposition de la trace

On définit une base polynomiale :

\[
D=[Q\mid r^2Q\mid H].
\]

La matrice des signatures \(Z\) vérifie :

\[
\Theta=DZ.
\]

Les résultats exacts sont :

- T01 à T30 ont une trace identiquement nulle ;
- T31 à T33 donnent les trois directions de \(Q\) ;
- T34 à T36 donnent les trois directions de \(r^2Q\) ;
- T37 à T39 combinent \(r^2Q\) et \(H\).

Plus précisément :

\[
\tau_{31}=2xy,\qquad
\tau_{32}=2yz,\qquad
\tau_{33}=2xz,
\]

\[
\tau_{34}=2xy r^2,\qquad
\tau_{35}=2yz r^2,\qquad
\tau_{36}=2xz r^2.
\]

Enfin :

\[
\tau_{37}=2(r^2xy+h_1),
\]

\[
\tau_{38}=2(r^2yz+h_2),
\]

\[
\tau_{39}=2(r^2xz+h_3).
\]

Autrement dit :

\[
\boxed{
\begin{aligned}
\tau_{37}&=2xy(x^2+y^2-2z^2),\\
\tau_{38}&=2yz(y^2+z^2-2x^2),\\
\tau_{39}&=2xz(x^2+z^2-2y^2).
\end{aligned}
}
\]

Les traces directes calculées à partir du JSON original ont été comparées aux traces obtenues via les coordonnées ambiantes : aucune différence n'a été détectée.

Fichier :

`SIGNATURES_39_TRACE.pkl`

SHA256 :

```text
11875ba5d42e5d3078637f0cb4dbbbc28d93b23eaf72cac72b652f6f797e7b8b
```

---

## 26. Invariants spectraux des 39 matrices

Pour chaque matrice \(T\), trois invariants spectraux ont été calculés exactement :

\[
I_1=\operatorname{tr}(T),
\]

\[
I_2=\operatorname{tr}(T^2),
\]

\[
I_3=\det(T).
\]

Les distributions obtenues sont :

| Invariant | Nuls | Non nuls |
|---|---:|---:|
| Trace \(I_1\) | 30 | 9 |
| Trace carrée \(I_2\) | 0 | 39 |
| Déterminant \(I_3\) | 10 | 29 |

Les degrés observés sont :

| Invariant | Degrés |
|---|---|
| Trace | \(-1:30,\ 2:3,\ 4:6\) |
| Trace carrée | \(0:3,\ 4:12,\ 8:24\) |
| Déterminant | \(-1:10,\ 6:9,\ 12:20\) |

Les 30 tenseurs de trace nulle possèdent donc tous une trace carrée non nulle.

Fichier :

`INVARIANTS_SPECTRAUX_39.json`

SHA256 :

```text
b2347145c408e02e9b8c37773efb6051b483a3714c6add39b4aef9bf63d1bd1b
```

---

## 27. Rangs et discriminants des 39 matrices

Les rangs des matrices ont été calculés exactement sur le corps des fractions rationnelles.

Résultats :

| Rang | Nombre de matrices |
|---|---:|
| 1 | 0 |
| 2 | 10 |
| 3 | 29 |

Les dix matrices de rang 2 sont :

\[
T01,\ T02,\ T03,\ T04,\ T07,\ T08,\ T13,\ T18,\ T19,\ T24.
\]

Les 39 discriminants des polynômes caractéristiques sont non nuls.

Pour les matrices de trace nulle, le polynôme caractéristique est :

\[
\chi_T(\lambda)
=
\lambda^3-\frac{I_2}{2}\lambda-I_3.
\]

Son discriminant est :

\[
\boxed{\Delta=\frac{I_2^3}{2}-27I_3^2.}
\]

Les discriminants non nuls établissent que les spectres génériques sont simples sur le corps des fonctions considéré.

Fichier :

`ANALYSE_RANGS_DISCRIMINANTS_39.json`

SHA256 :

```text
76da9fdbee2a7abeb8896d7decd18ce89d764cca6be7eb36a6c276dab9b74e8c
```

---

## 28. Noyaux des dix matrices de rang 2

Les dix matrices singulières de rang 2 ont des noyaux de dimension 1.

Les directions exactes sont :

| Matrices | Direction du noyau |
|---|---|
| T01, T04, T13 | \((0,1,0)\) |
| T02, T07, T18, T24 | \((0,0,1)\) |
| T03, T08, T19 | \((1,0,0)\) |

Les noyaux ont été calculés et vérifiés exactement.

Ces résultats mettent en évidence une organisation suivant les trois axes coordonnés.

Fichier :

`NOYAUX_RANG2_39.json`

SHA256 :

```text
f6bb29fd3697cf9457954a9cd9860d625b9074cdf2d1dfec67e1527241068bd4
```

---

## 29. Blocs actifs 2×2 des matrices de rang 2

Pour chacune des dix matrices de rang 2, on extrait le bloc actif sur le plan complémentaire à la direction du noyau.

Neuf matrices donnent un bloc de la forme :

\[
B=f(u,v)
\begin{pmatrix}
0&1\\
1&0
\end{pmatrix}.
\]

Les facteurs sont :

| Matrices | Facteur |
|---|---|
| T01, T02, T03 | \(1\) |
| T04 | \(\frac32(x^2+z^2)\) |
| T07 | \(\frac32(x^2+y^2)\) |
| T08 | \(\frac32(y^2+z^2)\) |
| T13 | \(\frac52(x^4+z^4)\) |
| T18 | \(\frac52(x^4+y^4)\) |
| T19 | \(\frac52(y^4+z^4)\) |

T24 constitue une exception.

Son bloc actif est :

\[
B_{24}=
\begin{pmatrix}
A&B\\
B&-A
\end{pmatrix},
\]

avec :

\[
A=4xy(x^2-y^2),
\]

\[
B=\frac{x^4-12x^2y^2+y^4}{2}.
\]

Cette forme ne se réduit pas aux neuf formes précédentes par simple comparaison de leurs facteurs scalaires.

Fichier :

`COMPARAISON_BLOCS_SINGULIERS_39.json`

SHA256 :

```text
b1651ef9820c61c27557b62be71078541822c65a8886b65d9e5f69ad7cf77982
```

---

## 30. Forme exceptionnelle de T24

La forme active de T24 fait apparaître le polynôme homogène de degré 8 :

\[
P(x,y)=
x^8+40x^6y^2+18x^4y^4+40x^2y^6+y^8.
\]

L'identité exacte est :

\[
\boxed{P=4(A^2+B^2).}
\]

Le polynôme \(P\) est symétrique en \(x,y\), irréductible sur \(\mathbb Q[x,y]\) et non carré.

En posant :

\[
t=\frac{x^2}{y^2},
\]

la forme réduite est :

\[
t^4+40t^3+18t^2+40t+1.
\]

Elle est réciproque.

Avec :

\[
s=t+\frac1t,
\]

on obtient :

\[
s^2+40s+16=0,
\]

d'où :

\[
s=-20\pm8\sqrt6.
\]

Sur les réels, \(A=0\) et \(B=0\) impliquent \(x=y=0\). Par conséquent :

\[
P(x,y)>0
\]

hors de l'origine.

Les symétries vérifiées sont :

\[
A(y,x)=-A(x,y),
\]

\[
B(y,x)=B(x,y),
\]

\[
P(y,x)=P(x,y).
\]

Pour \(S=\operatorname{diag}(1,-1)\), le bloc satisfait :

\[
\boxed{
B_{24}(y,x)=-S B_{24}(x,y)S.
}
\]

Fichier :

`FORME_EXCEPTIONNELLE_T24.json`

SHA256 :

```text
0dfe926e0be5e3fc01579e994a490be3c7d00aa89a74b1c8a71279c74029ad9f
```

---

## 31. Géométrie angulaire et degré de T24

On considère la forme complexe :

\[
Z(x,y)=A(x,y)+iB(x,y).
\]

Dans la carte projective \(t=x/y\), les deux composantes deviennent :

\[
X(t)=4t^3-4t,
\]

\[
Y(t)=\frac{t^4-12t^2+1}{2}.
\]

On obtient :

\[
|Z|^2=
\frac{
t^8+40t^6+18t^4+40t^2+1
}{4}.
\]

La dérivée angulaire correcte est :

\[
\theta'(t)=
\frac{XY'-YX'}{X^2+Y^2}.
\]

Elle vaut :

\[
\boxed{
\theta'(t)=
\frac{
8(t^2+1)(t^4+8t^2+1)
}{
t^8+40t^6+18t^4+40t^2+1
}>0.
}
\]

Son intégrale exacte est :

\[
\int_{-\infty}^{+\infty}\theta'(t)\,dt=4\pi.
\]

Sur \(\mathbb{RP}^1\), l'application :

\[
[x:y]\longmapsto
\frac{Z(x,y)}{|Z(x,y)|}
\]

est bien définie, car :

\[
Z(-x,-y)=Z(x,y).
\]

Son degré topologique est :

\[
\boxed{2.}
\]

Les neuf autres blocs ordinaires admettent, dans la convention complexe choisie, une phase constante. Cette comparaison ne constitue cependant pas encore une classification intrinsèque indépendante de tous les choix de bases.

Le degré 2 de T24 est un résultat topologique de la représentation projective étudiée ; son interprétation comparative avec les autres blocs nécessite de préciser le cadre des changements de base admissibles.

Fichier :

`DEGRE_ARGUMENT_T24_V3.json`

SHA256 :

```text
1f50d9014474fa45ce669955629afb9c0087aee44c8233d01017467641d70ee3
```

---

## 32. Orientation actuelle des recherches

Les résultats récents conduisent à plusieurs directions complémentaires.

La chaîne de représentations étudiée est :

\[
K^{39}
\overset{V}{\longrightarrow}
U_9
\overset{F}{\longrightarrow}
\operatorname{Im}\Phi_{14}
\subset V_{19}.
\]

Les dimensions certifiées sont :

\[
39\longrightarrow9\longrightarrow6.
\]

La trace fournit une description polynomiale explicite de la même information de dimension 9 :

\[
\ker\Theta=\ker V.
\]

Son image possède la décomposition :

\[
\operatorname{Im}\Theta=Q\oplus r^2Q\oplus H.
\]

Les prochaines questions comprennent :

1. Décrire intrinsèquement l'action de \(S_4\) dans les coordonnées des 39 tenseurs.
2. Caractériser géométriquement le noyau de dimension 30 de l'application \(V:K^{39}\to U_9\).
3. Comprendre la relation entre les trois copies de \(\mathbf3_A\) dans la trace et les projecteurs spectraux de \(U_9\).
4. Établir un raccordement plus profond entre les 39 tenseurs et le cube magique normal.
5. Déterminer si la structure exceptionnelle de T24 est compatible avec une symétrie plus large.
6. Rechercher une classification intrinsèque des dix matrices de rang 2.
7. Étudier les liens entre les décompositions harmoniques, les représentations de \(S_4\) et les invariants spectraux.

Ces questions constituent des objectifs de recherche et non des résultats déjà démontrés.

---

## 33. Portée et limites scientifiques

Les résultats présentés établissent des propriétés algébriques exactes des tenseurs et des espaces construits à partir d'eux.

Ils démontrent notamment :

- le rang 39 de la famille originale ;
- l'existence de \(W_{90}\) ;
- la reconstruction de \(W_{71}\) ;
- le raccordement exact \(W_{90}/W_{71}=V_{19}\) ;
- les actions exactes de \(S_4\) ;
- la structure du commutant de \(V_{19}\) ;
- le sous-espace invariant \(U_9\) ;
- la factorisation exacte de la trace ;
- la décomposition polynomiale de l'image de la trace ;
- les propriétés spectrales et les noyaux des matrices originales ;
- la forme polynomiale exceptionnelle de T24 ;
- un entrelaceur exact de rang 14 avec le quotient du cube magique.

Ces résultats constituent des certifications algébriques et des pistes de recherche géométrique.

Ils ne suffisent pas, à eux seuls, à établir une nouvelle théorie physique ou une interprétation physique déterminée.

De même, la nouveauté par rapport à la littérature mathématique doit faire l'objet d'une comparaison bibliographique spécifique. Aucune revendication de priorité scientifique n'est formulée sans cette vérification.

---

## 34. Principe directeur

Le projet suit une règle méthodologique constante :

**Partir des 39 tenseurs originaux, construire les espaces et les actions, puis certifier chaque raccordement par des calculs exacts.**

Les coefficients des tenseurs ne sont pas modifiés.

Les résultats doivent rester vérifiables à partir des fichiers sources, des scripts, des rapports et des empreintes SHA256.

La recherche vise maintenant à comprendre la géométrie intrinsèque qui relie les structures algébriques, spectrales et polynomiales découvertes au cours des calculs.

