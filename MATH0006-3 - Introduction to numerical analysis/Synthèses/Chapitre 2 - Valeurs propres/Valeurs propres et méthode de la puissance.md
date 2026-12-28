# Valeurs propres et méthode de la puissance

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Méthodes itératives]] · suivant : [[Interpolation et régression]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2025** et **janvier 2026** : un vrai ou faux de 3 pts chacun. Puissance inverse avec LU en 2015, 2016 et 2019. Question de cours posée deux fois (2018, 2019) : les 3 plus grandes valeurs propres d'une matrice symétrique creuse.

## Rappels

$Av=\lambda v$ avec $v\ne0$. À la main, on résout $\det(A-\lambda I)=0$. Pour une matrice $1000\times1000$, c'est exclu : déterminant symbolique, puis racines d'un polynôme de degré 1000. On procède donc par itérations.

**Exemple du cours** : $A=\begin{pmatrix}5&-3\\6&-4\end{pmatrix}$ donne $\lambda^2-\lambda-2=0$, donc $\lambda=-1$ ou $2$.

- *(Complément)* 🔴 $\prod\lambda_i=\det A$ et $\sum\lambda_i=\operatorname{tr}A$ : deux vérifications gratuites. Ici $-2$ et $1$ ✓
- $PAP^{-1}$ a les mêmes valeurs propres que $A$.
- 🔴 Pour chaque valeur propre de $M=(m_{ij})$, il existe une ligne $t$ telle que $\lvert\lambda\rvert\le\sum_{j=1}^n\lvert m_{tj}\rvert$.

> [!example]- Démonstration de la dernière propriété (sept. 2015)
> Soit $Mv=\lambda v$, et $t$ l'indice où $\lvert v_t\rvert$ est maximal. La ligne $t$ donne $\lambda v_t=\sum_jm_{tj}v_j$, donc $\lvert\lambda\rvert\lvert v_t\rvert\le\sum_j\lvert m_{tj}\rvert\lvert v_j\rvert\le\lvert v_t\rvert\sum_j\lvert m_{tj}\rvert$. On divise par $\lvert v_t\rvert\ne0$.

## Méthode de la puissance

But : la valeur propre de **plus grand module**. On suppose $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert\ge\dots\ge\lvert\lambda_n\rvert$ (première inégalité **stricte**) et une base de vecteurs propres. Avec $w^{(0)}=\alpha_1v^{(1)}+\dots+\alpha_nv^{(n)}$ :

> [!danger] 🔴 Pas dans le formulaire
> $$w^{(k)}=A^kw^{(0)}=\lambda_1^k\left(\alpha_1v^{(1)}+\alpha_2\left(\frac{\lambda_2}{\lambda_1}\right)^kv^{(2)}+\dots+\alpha_n\left(\frac{\lambda_n}{\lambda_1}\right)^kv^{(n)}\right)$$

Les $(\lambda_j/\lambda_1)^k$ tendent vers 0 : il ne reste que la direction de $v^{(1)}$. On normalise à chaque pas, sinon les nombres explosent ou s'annulent :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{z^{(k)}=\frac{w^{(k)}}{\|w^{(k)}\|},\qquad w^{(k+1)}=Az^{(k)}}\qquad\boxed{\lambda\approx\frac{v^TAv}{v^Tv}}$$
>
> (Le quotient $\frac{v^TAv}{v^Tv}$, dit de Rayleigh, est un *complément* : les slides ne disent pas comment lire $\lambda$.)

🔴 Convergence linéaire, de taux $\lvert\lambda_2/\lambda_1\rvert$ : lente si les deux plus grandes sont proches.

> [!warning] Le vecteur de départ
> Si $\alpha_1=0$, la méthode ne va **pas** vers $v^{(1)}$, mais vers le vecteur propre dominant parmi ceux présents dans $w^{(0)}$.
>
> **Vrai ou faux de janv. 2026** : « si le départ est parallèle au vecteur propre de plus petit module, la méthode ne converge pas ». **Faux** : elle converge en une itération, mais vers ce vecteur-là. *(Complément : sur machine, les arrondis réintroduisent souvent un peu de $v^{(1)}$.)*

## Les variantes

| On cherche | On applique la puissance à | On récupère |
| --- | --- | --- |
| 🔴 $\lambda$ de plus grand module | $A$ | $\lambda$ |
| 🔴 $\lambda$ de plus petit module | $A^{-1}$ | $1/\lambda$ |
| 🔴 $\lambda$ la plus éloignée de $m$ | $A-mI$ | $\lambda-m$ |
| 🔴 $\lambda$ la plus proche de $m$ | $(A-mI)^{-1}$ | $1/(\lambda-m)$ |
| $\lambda_2$ si $A$ est symétrique | $A_1:=A-\lambda_1v^{(1)}v^{(1)T}$, avec $\lVert v^{(1)}\rVert_2=1$ | $\lambda_2$ |

Un bon décalage $m$ peut aussi **accélérer** la convergence, en améliorant le rapport des deux plus grands modules.

**Puissance inverse** : $w^{(k+1)}=A^{-1}z^{(k)}$ veut dire résoudre $Aw^{(k+1)}=z^{(k)}$. On factorise $A=LU$ **une fois**, puis on fait une descente et une remontée par itération.

**Déflation**, pour les valeurs propres suivantes :

- $A$ **symétrique** : $A-\lambda_1v^{(1)}v^{(1)T}$ a pour valeurs propres $0,\lambda_2,\dots,\lambda_n$. Le vecteur doit être **normé** en norme 2.
- $A$ **quelconque** 🔴 : on cherche $P$ telle que $Pv^{(1)}=(1,0,\dots,0)^T$. Alors $PAP^{-1}=\begin{pmatrix}\lambda_1&b^T\\0&A_1\end{pmatrix}$ et on continue sur le bloc $A_1$, plus petit.

> [!tip] Réponse type : les 3 plus grandes valeurs propres d'une matrice symétrique creuse (2018, 2019)
> 1. Puissance sur $A$ : chaque produit ne coûte que le nombre de non-nuls. On obtient $v^{(1)}$, qu'on norme, puis $\lambda_1=v^{(1)T}Av^{(1)}$.
> 2. Déflation : $A_1:=A-\lambda_1v^{(1)}v^{(1)T}$, on recommence, puis une troisième fois avec $A_2:=A_1-\lambda_2v^{(2)}v^{(2)T}$.
> 3. On ne forme pas $A_1$, qui serait pleine : on calcule $A_1z=Az-\lambda_1v^{(1)}(v^{(1)T}z)$.

## Méthode QR

🔴 Toute matrice s'écrit $A=QR$, avec $Q$ **orthogonale** ($QQ^T=I$) et $R$ triangulaire supérieure (par exemple par Gram-Schmidt). L'algorithme :

> [!danger] 🔴 Pas dans le formulaire
> $$A_0:=A,\qquad\text{répéter :}\quad\boxed{A_k=Q_kR_k,\quad A_{k+1}:=R_kQ_k}$$

À la convergence, $A_k$ est triangulaire supérieure, avec **toutes** les valeurs propres sur la diagonale. *(Complément)* Ça marche parce que $A_{k+1}=Q_k^TA_kQ_k$ a les mêmes valeurs propres que $A_k$. Coût : $\mathcal O(n^3)$ par itération sur une matrice pleine.

> [!note] Vrai ou faux (janv. 2025) : « QR est adaptée pour **une** valeur propre d'une grande matrice creuse »
> **Faux**, pour deux raisons : QR calcule toutes les valeurs propres, et l'orthogonalisation **remplit** la matrice. On préfère la puissance.

## Exemples résolus

### Puissance inverse avec LU (janv. 2019)

$A=\begin{pmatrix}1&1&-2\\1&2&-1\\-2&-1&0\end{pmatrix}$, départ $z^{(0)}=(0{,}5;-0{,}8;-0{,}4)$.

$$L=\begin{pmatrix}1&0&0\\1&1&0\\-2&1&1\end{pmatrix},\qquad U=\begin{pmatrix}1&1&-2\\0&1&1\\0&0&-5\end{pmatrix}$$

1. $y=(0{,}5;-1{,}3;1{,}9)$, puis $w^{(1)}=(0{,}66;-0{,}92;-0{,}38)$. En norme $\infty$ : $z^{(1)}=(0{,}717;-1;-0{,}413)$.
2. Deuxième résolution : $w^{(2)}=(0{,}791;-1{,}170;-0{,}548)$.
3. $\lambda\approx\dfrac{w^{(2)T}Aw^{(2)}}{w^{(2)T}w^{(2)}}\approx\mathbf{0{,}856}$.

### Choisir un mauvais départ (janv. 2017)

$A=\begin{pmatrix}4&1&-1\\1&2&-1\\-1&-1&2\end{pmatrix}$, et $v^{(1)}=(2;1;-1)$ est dominant ($\lambda_1=5$). $A$ est **symétrique**, donc ses vecteurs propres associés à des valeurs propres distinctes sont orthogonaux : tout départ orthogonal à $v^{(1)}$ a $\alpha_1=0$. Par exemple $(0;1;1)$.

### Puissance sans normaliser (TP3)

$Z=\begin{pmatrix}4&3&-3\\2&4&-2\\2&3&-1\end{pmatrix}$ depuis $(1;0;0)$ : $(4;2;2)\to(16;12;12)\to(64;56;56)\to(256;240;240)\to(1024;992;992)$. Chaque pas multiplie par environ 4 et la direction tend vers $(1;1;1)$ : $\lambda_1=4$, $v^{(1)}=(1;1;1)$. Contrôle : $4+3-3=4$ ✓

## Où relire

- définition : [[2.eigenvalues_2022.pdf#page=2|slides 2 à 4]] ; puissance : [[2.eigenvalues_2022.pdf#page=5|5]], [[2.eigenvalues_2022.pdf#page=6|6]] ; inverse : [[2.eigenvalues_2022.pdf#page=7|7]] ; décalage : [[2.eigenvalues_2022.pdf#page=8|8]] ; déflation : [[2.eigenvalues_2022.pdf#page=9|9]] ; QR : [[2.eigenvalues_2022.pdf#page=10|10]]
- borne sur $\lvert\lambda\rvert$ : [[1.linear_2025.pdf#page=35|chapitre 1, slide 35]]
- exercices : [[2017 - TP3 - Enoncé.pdf#page=1|TP3, question 2]] et son [[2016 - TP3 - Solution.pdf#page=2|corrigé]], très complet
