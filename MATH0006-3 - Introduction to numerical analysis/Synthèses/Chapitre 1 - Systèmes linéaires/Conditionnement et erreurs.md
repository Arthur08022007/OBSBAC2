# Conditionnement et erreurs

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Méthodes directes et factorisation LU]] · suivant : [[Méthodes itératives]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2026** (3 pts sur 10) : $\kappa$, puis borne sur la précision. Août 2018 : le résidu garantit-il la précision ? Sept. 2017 : définir $\kappa$ et son utilité.

## Le problème

Deux choses différentes peuvent mal tourner :

- le **problème** est mal conditionné : une petite erreur sur les données change beaucoup la solution. Aucun algorithme n'y peut rien ;
- l'**algorithme** est instable : il amplifie ses propres arrondis. Le pivotage aide.

**Exemple du cours** (slide 20) : changer $a_{11}$ de 51 à 50,99 fait passer la solution de $(-9;2;8)$ à $(-2{,}91;1{,}94;1{,}83)$.

## Normes matricielles

| Norme | Calcul |
| --- | --- |
| $\lVert A\rVert_1$ | $\max_j\sum_i\lvert a_{ij}\rvert$ : plus grande somme de **colonne** |
| $\lVert A\rVert_\infty$ | $\max_i\sum_j\lvert a_{ij}\rvert$ : plus grande somme de **ligne** |
| $\lVert A\rVert_2$ | (plus grande valeur propre de $A^TA$)$^{1/2}$ |
| $\lVert A\rVert_F$ | $\left(\sum_{i,j}\lvert a_{ij}\rvert^2\right)^{1/2}$ |

Moyen mnémotechnique : le 1 est debout (colonne), le $\infty$ est couché (ligne).

**Exemple du cours** : pour $A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&9\end{pmatrix}$, on a $\|A\|_1=18$, $\|A\|_\infty=24$, $\|A\|_2\approx16{,}85$ et $\|A\|_F\approx16{,}88$.

🔴 **Axiomes** : positivité (nulle seulement pour $A=0$), inégalité triangulaire, $\|\alpha A\|=\lvert\alpha\rvert\|A\|$. La norme est **compatible** avec la norme vectorielle si en plus $\|Ax\|\le\|A\|\|x\|$ et $\|AB\|\le\|A\|\|B\|$.

## Nombre de conditionnement

$$\boxed{\kappa(A)=\|A\|\,\|A^{-1}\|}\qquad(\ge1)$$

> [!danger] 🔴 Pas dans le formulaire
> $$\text{erreur sur }b:\ \boxed{\frac{\|\delta x\|}{\|x\|}\le\kappa(A)\frac{\|\delta b\|}{\|b\|}}\qquad\text{erreur sur }A:\ \boxed{\frac{\|\delta x\|}{\|x+\delta x\|}\le\kappa(A)\frac{\|\delta A\|}{\|A\|}}$$

$\kappa$ est le **facteur d'amplification** de l'erreur relative, dans le pire des cas. *(Complément : si $\kappa\approx10^k$, on peut perdre jusqu'à $k$ chiffres significatifs.)*

> [!example]- Démonstration des deux bornes
> **Erreur sur $b$.** $\delta x=A^{-1}\delta b$ donne $\|\delta x\|\le\|A^{-1}\|\|\delta b\|$, et $b=Ax$ donne $\|b\|\le\|A\|\|x\|$. On multiplie les deux inégalités et on divise par $\|x\|\|b\|$.
>
> **Erreur sur $A$.** $(A+\delta A)(x+\delta x)=b=Ax$ donne $\delta x=-A^{-1}\,\delta A\,(x+\delta x)$. On prend les normes et on divise par $\|x+\delta x\|$ :
> $$\frac{\|\delta x\|}{\|x+\delta x\|}\le\|A^{-1}\|\|\delta A\|=\kappa(A)\frac{\|\delta A\|}{\|A\|}$$
> D'où le $\|x+\delta x\|$ : $\delta A$ multiplie la solution **perturbée**.

**Comment obtenir $\delta A$ ou $\delta b$ ?**

- on connaît la donnée perturbée : on fait la différence, élément par élément ;
- on connaît seulement la **précision** : chaque nombre est faux d'au plus une demi-unité de son dernier chiffre.

**Exemple du cours** (slide 24), où 51 devient 50,99 :

1. $\|A\|_\infty=152+90+149=391$ et $\|A^{-1}\|_\infty=212+30+51=293$, donc $\kappa=391\times293=114\,563$.
2. $\delta A$ n'a qu'un élément non nul, $-0{,}01$ : $\|\delta A\|_\infty/\|A\|_\infty=0{,}01/391\approx2{,}6\cdot10^{-5}$.
3. Borne : $114\,563\times\frac{0{,}01}{391}=\mathbf{2{,}93}$ (la slide écrit 2,8, à cause des arrondis).
4. Réalité : $\delta x\approx(6{,}09;-0{,}06;-6{,}17)$, donc le rapport vaut $6{,}17/2{,}91\approx2{,}1$. Sous la borne ✓

## Le résidu ne suffit pas

*(Vu au TP2, pas dans les slides.)* Soit $\tilde x=x+\delta x$ la solution calculée. Le résidu $r=b-A\tilde x$ mesure si l'équation est satisfaite, **pas** la distance à la vraie solution. Au TP2, la solution exacte est $(1;-1)$ :

| Approximation | $\lVert r\rVert_\infty$ | Erreur réelle |
| --- | :-: | :-: |
| $(0{,}999;-1{,}001)$ | $1{,}6\cdot10^{-3}$ | **0,001** |
| $(0{,}341;-0{,}087)$ | $10^{-6}$ | **0,913** |

La mauvaise solution a le plus petit résidu, parce que $\kappa(A)\approx2{,}7\cdot10^6$.

> [!tip] Réponse type (août 2018)
> Non, sauf si $\kappa(A)$ est petit. 🔴 Comme $\dfrac{\|\delta x\|}{\|x\|}\le\kappa(A)\dfrac{\|r\|}{\|b\|}$, un petit résidu ne garantit une petite erreur que pour une matrice bien conditionnée.

## Exemple résolu - borne sur la précision (janv. 2026)

$A=\begin{pmatrix}1&1&1\\2&2&1\\-1&3&-1\end{pmatrix}$, $b=(1{,}1;1{,}4;0)$ connu avec **2 chiffres significatifs**, $\|A^{-1}\|_\infty=3$.

1. Sommes de lignes : 3, 5, 5. Donc $\|A\|_\infty=5$ et $\kappa=15$.
2. Le dernier chiffre connu est la première décimale : $\|\delta b\|_\infty=0{,}05$.
3. $\|b\|_\infty=1{,}4$, d'où

$$\frac{\|\delta x\|_\infty}{\|x\|_\infty}\le15\times\frac{0{,}05}{1{,}4}\approx\mathbf{0{,}54}$$

L'erreur relative peut atteindre 54 %. C'est une borne : l'erreur réelle est souvent bien plus petite.

## Mise à l'échelle

On multiplie l'équation $j$ par $\beta_j$ et on pose $x_j=\alpha_jx_j'$. 🔴 Le système devient $D_2AD_1x'=D_2b$, avec $D_1=\operatorname{diag}(\alpha_j)$ et $D_2=\operatorname{diag}(\beta_j)$.

**Théorème (slide 27).** Si les facteurs sont des puissances de la base (2 en général) et que les pivots restent **les mêmes**, Gauss donne exactement la même solution, à l'échelle près. L'effet réel vient donc du **changement de pivots**.

Diviser les lignes par leur plus grand élément peut aussi réduire $\kappa$, et donc la borne. Au TP2, avec $b=(1{,}02;4{,}75;53{,}2)$ :

| | $\kappa_\infty$ | Borne |
| --- | :-: | :-: |
| système de départ | 122 797 | 115 |
| lignes divisées par leur plus grand élément | 4 560 | 4,8 |
| lignes divisées par la somme de leurs $\lvert a_{ij}\rvert$ | 3 193 | 3,4 |

N'oublie pas de mettre à l'échelle $b$ **et** $\delta b$.

## Erreurs d'arrondi

🔴 **Dans Gauss** : les matrices calculées $\bar L$ et $\bar U$ sont la factorisation **exacte** d'une matrice voisine. Avec pivotage et un epsilon machine $\epsilon_M$ :

$$\bar L\bar U=A+E,\qquad\|E\|_\infty\le n^2g_n\epsilon_M\|A\|_\infty,\qquad g_n=\frac{\max_{i,j,k}\lvert\bar a_{ij}^{(k)}\rvert}{\max_{i,j}\lvert a_{ij}\rvert}$$

$g_n$ mesure la croissance des éléments pendant l'élimination : c'est lui que le pivotage maîtrise.

🔴 **Dans un système triangulaire** : le $\bar x$ calculé est la solution exacte de $(L+\delta L)\bar x=b$, avec $\|\delta L\|_\infty\le\frac{n(n+1)}2\epsilon_M\max_{i,j}\lvert l_{ij}\rvert$.

L'idée commune : l'arrondi équivaut à une petite perturbation de la matrice, et c'est ensuite $\kappa$ qui dit ce qu'elle coûte.

## Où relire

- sensibilité : [[1.linear_2025.pdf#page=20|slide 20]] ; normes : [[1.linear_2025.pdf#page=21|21]], [[1.linear_2025.pdf#page=22|22]] ; $\kappa$ : [[1.linear_2025.pdf#page=23|23]], [[1.linear_2025.pdf#page=24|24]]
- arrondis : [[1.linear_2025.pdf#page=25|25]], [[1.linear_2025.pdf#page=26|26]] ; mise à l'échelle : [[1.linear_2025.pdf#page=27|27]]
- exercices : [[2017 - TP2 - Enoncé.pdf#page=1|TP2, questions 1 et 2]] et leur [[2016 - TP2 - Solution.pdf#page=1|corrigé]]
