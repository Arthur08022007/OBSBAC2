# Valeurs propres et méthode de la puissance

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Méthodes itératives]] · suivant : [[Optimisation linéaire et simplexe]]

> [!warning] Tombé à l'examen
> **Janvier 2026** et **janvier 2025** : un vrai ou faux de 3 pts chacun. Puissance inverse avec LU en 2015, 2016 et 2019. Question de cours posée deux fois (2018, 2019) : les 3 plus grandes valeurs propres d'une matrice symétrique creuse.

## Rappels

$Av=\lambda v$ avec $v\ne0$. À la main, on résout $\det(A-\lambda I)=0$ : impossible pour une grande matrice.

- $\prod_{i=1}^n\lambda_i=\det(A)$ et $\sum_{i=1}^n\lambda_i=\operatorname{tr}(A)$ : deux vérifications gratuites.
- $PAP^{-1}$ a les mêmes valeurs propres que $A$.
- $A$ symétrique : valeurs propres réelles et vecteurs propres orthogonaux.
- Pour chaque valeur propre $\lambda_i$ de $M=(m_{ij})$, il existe une ligne $t$ telle que $\lvert\lambda_i\rvert\le\sum_{j=1}^n\lvert m_{tj}\rvert$ (slide 2-32).

> [!example]- Démonstration de la dernière propriété (sept. 2015)
> Soit $Mv=\lambda_iv$, et $t$ l'indice où $\lvert v_t\rvert$ est maximal. La ligne $t$ donne $\lambda_iv_t=\sum_jm_{tj}v_j$, donc $\lvert\lambda_i\rvert\lvert v_t\rvert\le\sum_j\lvert m_{tj}\rvert\lvert v_j\rvert\le\lvert v_t\rvert\sum_j\lvert m_{tj}\rvert$. On divise par $\lvert v_t\rvert\ne0$.

## Méthode de la puissance

On suppose $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert\ge\dots\ge\lvert\lambda_n\rvert$ (première inégalité **stricte**) et une base de vecteurs propres $v^{(1)},\dots,v^{(n)}$. Si $w^{(0)}=\alpha_1v^{(1)}+\dots+\alpha_nv^{(n)}$ :

$$w^{(k)}=A^kw^{(0)}=\lambda_1^k\left(\alpha_1v^{(1)}+\alpha_2\left(\frac{\lambda_2}{\lambda_1}\right)^kv^{(2)}+\dots+\alpha_n\left(\frac{\lambda_n}{\lambda_1}\right)^kv^{(n)}\right)$$

Les termes en $(\lambda_j/\lambda_1)^k$ tendent vers 0 : il ne reste que la direction de $v^{(1)}$. En pratique, on normalise à chaque itération :

$$\boxed{z^{(k)}=\frac{w^{(k)}}{\|w^{(k)}\|},\qquad w^{(k+1)}=Az^{(k)}}\qquad\boxed{\lambda\approx\frac{v^TAv}{v^Tv}}$$

La normalisation évite que les nombres explosent ou s'annulent. La convergence est linéaire, de taux $\lvert\lambda_2/\lambda_1\rvert$ : lente si les deux plus grandes sont proches.

> [!warning] Le vecteur de départ
> Si $\alpha_1=0$, la méthode ne va **pas** vers $v^{(1)}$, mais vers le vecteur propre dominant parmi ceux qui sont présents dans $w^{(0)}$. Elle converge quand même !
>
> **Vrai ou faux de janv. 2026** : « si le départ est parallèle au vecteur propre de plus petit module, la méthode ne converge pas ». **Faux** : elle converge en une itération, mais vers ce vecteur-là. *(Complément : sur machine, les arrondis réintroduisent souvent un peu de $v^{(1)}$.)*
>
> En pratique, on prend un départ aléatoire : tomber sur $\alpha_1=0$ est très improbable.

## Les variantes

| On cherche | On applique la puissance à | On récupère |
| --- | --- | --- |
| $\lambda$ de plus grand module | $A$ | $\lambda$ |
| $\lambda$ de plus petit module | $A^{-1}$ | $1/\lambda$ |
| $\lambda$ la plus éloignée de $m$ | $A-mI$ | $\lambda-m$ |
| $\lambda$ la plus proche de $m$ | $(A-mI)^{-1}$ | $1/(\lambda-m)$ |
| $\lambda_2$ si $A$ est symétrique | $A_1:=A-\lambda_1v^{(1)}v^{(1)T}$ avec $\lVert v^{(1)}\rVert_2=1$ | $\lambda_2$ |

**Puissance inverse** : on ne calcule jamais $A^{-1}$. On factorise $A=LU$ **une fois**, puis à chaque itération on résout $Ly=z^{(k)}$ et $Uw^{(k+1)}=y$.

> [!tip] Réponse type : les 3 plus grandes valeurs propres d'une matrice symétrique creuse (2018, 2019)
> 1. Puissance sur $A$ : chaque produit ne coûte que le nombre de non-nuls. On obtient $v^{(1)}$, puis $\lambda_1=v^{(1)T}Av^{(1)}$ avec $\|v^{(1)}\|_2=1$.
> 2. **Déflation** : $A_1:=A-\lambda_1v^{(1)}v^{(1)T}$ a pour valeurs propres $0,\lambda_2,\dots,\lambda_n$. On recommence, puis une troisième fois avec $A_2:=A_1-\lambda_2v^{(2)}v^{(2)T}$.
> 3. Pour rester rapide, on ne forme pas $A_1$, qui serait pleine : on calcule $A_1z=Az-\lambda_1v^{(1)}(v^{(1)T}z)$.

## Méthode QR

*(Absente des slides de 2017, mais présente dans la synthèse 2025 et à l'examen de janvier 2025.)*

On factorise $A_k=Q_kR_k$, avec $Q_k$ orthogonale et $R_k$ triangulaire supérieure, puis on pose $A_{k+1}=R_kQ_k$. Comme $A_{k+1}=Q_k^TA_kQ_k$, les valeurs propres sont conservées, et $A_k$ tend vers une forme triangulaire dont la diagonale contient les $\lambda_i$. Coût : $\mathcal O(n^3)$ par itération sur une matrice dense. En pratique, on passe d'abord à la forme de Hessenberg et on utilise des décalages.

> [!note] Vrai ou faux (janv. 2025) : « QR est adaptée pour **une** valeur propre d'une grande matrice creuse »
> **Faux**, pour deux raisons : QR calcule **toutes** les valeurs propres, et l'orthogonalisation **remplit** la matrice. On préfère la méthode de la puissance.

## Exemples résolus

### Puissance inverse avec LU (janv. 2019)

$A=\begin{pmatrix}1&1&-2\\1&2&-1\\-2&-1&0\end{pmatrix}$, départ $z^{(0)}=(0{,}5;-0{,}8;-0{,}4)$.

$$L=\begin{pmatrix}1&0&0\\1&1&0\\-2&1&1\end{pmatrix},\qquad U=\begin{pmatrix}1&1&-2\\0&1&1\\0&0&-5\end{pmatrix}$$

1. $y=(0{,}5;-1{,}3;1{,}9)$, puis $w^{(1)}=(0{,}66;-0{,}92;-0{,}38)$. En norme $\infty$ : $z^{(1)}=(0{,}717;-1;-0{,}413)$.
2. Deuxième résolution : $w^{(2)}=(0{,}791;-1{,}170;-0{,}548)$.
3. $\lambda\approx\dfrac{w^{(2)T}Aw^{(2)}}{w^{(2)T}w^{(2)}}\approx\mathbf{0{,}856}$.

### Choisir un mauvais départ (janv. 2017)

$A=\begin{pmatrix}4&1&-1\\1&2&-1\\-1&-1&2\end{pmatrix}$, et $v^{(1)}=(2;1;-1)$ est dominant ($\lambda_1=5$). $A$ est **symétrique**, donc ses vecteurs propres sont orthogonaux : tout départ orthogonal à $v^{(1)}$ a $\alpha_1=0$. Par exemple $(0;1;1)$, car $0+1-1=0$.

## Application : PageRank

L'importance d'une page est la somme pondérée de celle des pages qui pointent vers elle : $\tilde M^Tv=v$. $\tilde M$ est stochastique (lignes de somme 1), donc sa valeur propre dominante est 1 : la méthode de la puissance sur $\tilde M^T$ donne le classement.

## Où relire

- propriétés : [[2017 - 3.Eigenvalue.pdf#page=5|slide 3-5]] ; puissance : [[2017 - 3.Eigenvalue.pdf#page=6|slide 3-6]], [[2017 - 3.Eigenvalue.pdf#page=7|slide 3-7]] ; inverse : [[2017 - 3.Eigenvalue.pdf#page=8|slide 3-8]] ; décalage : [[2017 - 3.Eigenvalue.pdf#page=9|slide 3-9]]
- autres valeurs propres : [[2017 - 3.Eigenvalue.pdf#page=10|slide 3-10]] ; PageRank : [[2017 - 3.Eigenvalue.pdf#page=12|slide 3-12]] ; QR : [[2025 - Synthèse_méthodes.pdf#page=4|synthèse 2025]]
- exercices : [[2016 - TP3 - Solution.pdf#page=2|TP3, question 2]], très complet
