# Conditionnement et erreurs

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Méthodes directes et factorisation LU]] · suivant : [[Méthodes itératives]]

> [!warning] Tombé à l'examen
> **Janvier 2026** (3 pts sur 10) : $\kappa$, puis borne sur la précision. Août 2018 : le résidu garantit-il la précision ? Sept. 2017 : définir $\kappa$ et son utilité.

## Le problème

Deux choses différentes peuvent mal tourner :

- le **problème** est mal conditionné : une petite erreur sur les données change beaucoup la solution. Aucun algorithme n'y peut rien ;
- l'**algorithme** est instable : il amplifie ses propres erreurs d'arrondi. Le pivotage aide.

Exemple du cours : changer $a_{11}$ de 51 à 50,99 fait passer la solution de $(-9;2;8)$ à $(-2{,}91;1{,}94;1{,}83)$.

## Normes matricielles

| Norme | Calcul |
| --- | --- |
| $\lVert A\rVert_1$ | $\max_{1\le j\le n}\sum_{i=1}^n\lvert a_{ij}\rvert$ : plus grande somme de **colonne** |
| $\lVert A\rVert_\infty$ | $\max_{1\le i\le n}\sum_{j=1}^n\lvert a_{ij}\rvert$ : plus grande somme de **ligne** |
| $\lVert A\rVert_2$ | (plus grande valeur propre de $A^TA$)$^{1/2}$ |
| $\lVert A\rVert_F$ | $\left(\sum_{i,j=1}^n\lvert a_{ij}\rvert^2\right)^{1/2}$ |

Moyen mnémotechnique : le 1 est vertical (colonne), le $\infty$ est couché (ligne). Une norme compatible vérifie en plus $\|Ax\|\le\|A\|\|x\|$ et $\|AB\|\le\|A\|\|B\|$.

## Nombre de conditionnement

$$\boxed{\kappa(A)=\|A\|\,\|A^{-1}\|\ge1}$$

$$\text{erreur sur }b:\ \boxed{\frac{\|\delta x\|}{\|x\|}\le\kappa(A)\frac{\|\delta b\|}{\|b\|}}\qquad\text{erreur sur }A:\ \frac{\|\delta x\|}{\|x+\delta x\|}\le\kappa(A)\frac{\|\delta A\|}{\|A\|}$$

$\kappa$ est le **facteur d'amplification** de l'erreur relative, dans le pire des cas. Règle pratique *(complément)* : si $\kappa\approx10^k$, on peut perdre jusqu'à $k$ chiffres significatifs.

**D'où vient la première borne ?** De $\delta x=A^{-1}\delta b$, on tire $\|\delta x\|\le\|A^{-1}\|\|\delta b\|$. De $b=Ax$, on tire $\|b\|\le\|A\|\|x\|$. On multiplie les deux.

## Le résidu ne suffit pas

Soit $x+\delta x$ la solution calculée et $x$ la solution de $Ax=b$. Le résidu $r=b-A(x+\delta x)$ mesure à quel point l'équation est satisfaite, **pas** la distance à la vraie solution.

**Exemple du TP2**, solution exacte $(1;-1)$ :

| Approximation $x+\delta x$ | $\lVert r\rVert_\infty$ | Erreur réelle $\lVert\delta x\rVert_\infty$ |
| --- | :-: | :-: |
| $(0{,}999;-1{,}001)$ | $1{,}6\cdot10^{-3}$ | **0,001** |
| $(0{,}341;-0{,}087)$ | $10^{-6}$ | **0,913** |

La mauvaise solution a le plus petit résidu. Explication : $\kappa(A)\approx2{,}7\cdot10^6$.

> [!tip] Réponse type (août 2018)
> Non, sauf si $\kappa(A)$ est petit. Comme $\dfrac{\|\delta x\|}{\|x\|}\le\kappa(A)\dfrac{\|r\|}{\|b\|}$, un petit résidu ne garantit une petite erreur que pour une matrice bien conditionnée.

## Exemple résolu - borne sur la précision (janv. 2026)

$A=\begin{pmatrix}1&1&1\\2&2&1\\-1&3&-1\end{pmatrix}$, $b=(1{,}1;1{,}4;0)$ connu avec **2 chiffres significatifs**, $\|A^{-1}\|_\infty=3$.

1. Sommes de lignes : 3, 5, 5, donc $\|A\|_\infty=5$ et $\kappa=5\times3=15$.
2. Deux chiffres significatifs : le dernier chiffre est la première décimale, donc l'erreur vaut **une demi-unité** de ce chiffre, $\|\delta b\|_\infty=0{,}05$.
3. $\|b\|_\infty=1{,}4$, d'où

$$\frac{\|\delta x\|_\infty}{\|x\|_\infty}\le15\times\frac{0{,}05}{1{,}4}\approx\mathbf{0{,}54}$$

L'erreur relative peut atteindre 54 %. C'est une borne, pas une estimation : l'erreur réelle est souvent bien plus petite.

## Mise à l'échelle

On multiplie l'équation $j$ par $\beta_j$ et on pose $x_j=\alpha_jx_j'$ : le système devient $D_2AD_1x'=D_2b$, avec $D_1=\operatorname{diag}(\alpha_j)$ et $D_2=\operatorname{diag}(\beta_j)$. Diviser les lignes par leur plus grand élément (« équilibrer ») peut réduire $\kappa$. Exemple du TP2, $b=(1{,}02;4{,}75;53{,}2)$ :

| | $\kappa_\infty$ | Borne sur l'erreur relative |
| --- | :-: | :-: |
| système de départ | 122 797 | 115 |
| lignes divisées par leur plus grand élément | 4 560 | 4,8 |
| lignes divisées par la somme de leurs $\lvert a_{ij}\rvert$ | 3 193 | 3,4 |

N'oublie pas de mettre aussi à l'échelle $b$ **et** $\delta b$.

> [!note] Ce que la mise à l'échelle change vraiment
> Avec des facteurs puissances de 2 et **les mêmes pivots**, Gauss donne exactement la même solution. L'intérêt est donc de changer le choix des pivots, et d'obtenir une borne moins pessimiste.

## Erreurs d'arrondi dans Gauss

Les matrices calculées $\bar L$ et $\bar U$ sont la factorisation exacte d'une matrice voisine, $\bar L\bar U=A+E$, avec $\|E\|_\infty\le n^2g_n\epsilon_M\|A\|_\infty$. Le facteur $g_n=\dfrac{\max_{i,j,k}|\bar a_{ij}^{(k)}|}{\max_{i,j}|a_{ij}|}$ mesure la croissance des éléments pendant l'élimination : c'est lui que le pivotage maîtrise.

## Où relire

- sensibilité : [[2017 - 2.Linear system.pdf#page=17|slide 2-17]] ; normes : [[2017 - 2.Linear system.pdf#page=18|slide 2-18]], [[2017 - 2.Linear system.pdf#page=19|slide 2-19]] ; $\kappa$ : [[2017 - 2.Linear system.pdf#page=20|slide 2-20]], [[2017 - 2.Linear system.pdf#page=21|slide 2-21]]
- arrondis : [[2017 - 2.Linear system.pdf#page=22|slide 2-22]], [[2017 - 2.Linear system.pdf#page=23|slide 2-23]] ; mise à l'échelle : [[2017 - 2.Linear system.pdf#page=24|slide 2-24]]
- exercices : [[2016 - TP2 - Solution.pdf#page=1|TP2, questions 1 et 2]]
