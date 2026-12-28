# Systèmes non linéaires

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Équations non linéaires]] · suivant : [[Dérivation numérique et Richardson]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2026** : une itération de Newton pour Euler implicite. **Janvier 2025** (10 pts) : Newton avec Gauss-Seidel. Newton, quasi-Newton et point fixe sont aussi tombés en 2015, 2016, 2017 et 2019.

On cherche $F(\underline x)=\underline0$ avec $F:\mathbb R^n\to\mathbb R^n$ (les vecteurs sont soulignés). La sécante, le point fixe et Newton se généralisent, **pas la bissection**.

## Point fixe

On réécrit le système sous la forme $\underline x=G(\underline x)$ et on itère $\underline x_{k+1}=G(\underline x_k)$. La condition est la même qu'à une dimension, avec des normes : si, sur la boule $B=\{\underline x\mid\|\underline x-\underline{\bar x}\|\le r\}$, on a $\|G(\underline x)-G(\underline{\bar x})\|\le L\|\underline x-\underline{\bar x}\|$ avec $0<L<1$, ça converge depuis tout $\underline x_1\in B$.

En pratique, on regarde $J$, la jacobienne **de $G$** : il suffit que $\|J(\underline x)\|<1$ sur $B$ (la slide 27 écrit $\le1$, c'est une coquille). En norme $\infty$, pour **chaque ligne** $j$ :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{\sum_{i=1}^n\left\lvert\frac{\partial G_j(\underline x)}{\partial x_i}\right\rvert<1\qquad j=1,\dots,n}$$

La condition est **suffisante** : si elle échoue, on ne peut pas affirmer que ça diverge.

### L'exemple du cours

$$\begin{cases}xy^3+x^2y+1=0\\x^2+y^2-4=0\end{cases}$$

**Réécriture 1**, $\underline x=\underline x+aF(\underline x)$ :

$$J_1=\begin{pmatrix}1+a(y^3+2xy)&a(3xy^2+x^2)\\2ax&1+2ay\end{pmatrix}$$

Les 1 de la diagonale gênent. En $(-2;0)$, $J_1=\begin{pmatrix}1&4a\\-4a&1\end{pmatrix}$ : pas de convergence. En $(0;-2)$, $J_1=\begin{pmatrix}1-8a&0\\0&1-4a\end{pmatrix}$ : convergence si $a\in(0;\frac14)$. Avec $a=1$, ça explose ; avec $a=0{,}1$ depuis $(-1;-1)$, ça se rapproche de $(0{,}12;-2{,}00)$.

**Réécriture 2**, isoler les variables (en supposant $x<0$) :

$$G_2=\begin{pmatrix}-\sqrt{4-y^2}\\\frac{-1-xy^3}{x^2}\end{pmatrix},\qquad J_2(-2;0)=\begin{pmatrix}0&0\\-\frac14&0\end{pmatrix}$$

La norme $\infty$ vaut $\frac14<1$ : ça converge près de $(-2;0)$. Depuis $(-1{,}5;-0{,}5)$, on arrive à $(-1{,}9825;-0{,}2637)$ en une dizaine d'itérations. Depuis $(-0{,}5;-0{,}5)$, trop loin, ça échoue dès la deuxième : $y=-4{,}25$, et $4-y^2$ devient négatif sous la racine.

> [!tip] Trouver une bonne réécriture
> Racines et logarithmes « écrasent » les dérivées ; puissances et divisions par un petit nombre les amplifient. Essaie d'isoler l'**autre** variable, ou de combiner les équations.

## Newton-Raphson

La dérivée devient la **jacobienne de $F$**, d'éléments $\frac{\partial F_i}{\partial x_j}$ :

$$\underline x_{k+1}=\underline x_k-\left(\frac{\partial F(\underline x_k)}{\partial\underline x}\right)^{-1}F(\underline x_k)$$

On n'inverse jamais : à chaque étape, on **résout** un système linéaire (LU ou méthode itérative).

$$\boxed{\frac{\partial F(\underline x_k)}{\partial\underline x}\,\underline\Delta_k=F(\underline x_k),\qquad\underline x_{k+1}=\underline x_k-\underline\Delta_k}$$

**Sur l'exemple du cours**, depuis $(1;1)$ : $F=\begin{pmatrix}3\\-2\end{pmatrix}$ et $\frac{\partial F}{\partial\underline x}=\begin{pmatrix}y^3+2xy&3xy^2+x^2\\2x&2y\end{pmatrix}=\begin{pmatrix}3&4\\2&2\end{pmatrix}$. On trouve $\underline\Delta=(-7;6)$, donc $\underline x_2=(1;1)-(-7;6)=(8;-5)$.

Le départ change tout (slides 35 et 36) :

| Départ | Itérations | Racine atteinte |
| :-: | :-: | :-: |
| $(-1;-1)$ | 4 | $(-1{,}6918;-1{,}0666)$ |
| $(-3;-3)$ | 6 | $(-1{,}6918;-1{,}0666)$ |
| $(1;1)$ | 18 | $(0{,}1220;-1{,}9963)$, après un détour jusqu'à $x\approx-107$ |

> [!warning] Les pièges
> - Mets d'abord le système sous la forme $F(\underline x)=\underline0$ : $3x^2+xyz=2$ devient $3x^2+xyz-2$.
> - Sinus et cosinus : calculatrice en **radians**.
> - Le signe : les slides résolvent avec $+F$, puis **soustraient** $\underline\Delta_k$. D'autres résolvent avec $-F$, puis additionnent. C'est équivalent si le système est résolu exactement, mais ne mélange pas.

## Quasi-Newton (Broyden)

*(Cette formule est dans le formulaire 2026, mais pas dans les slides de cette année. Elle est tombée en 2017 et 2019.)* On remplace la jacobienne par une approximation $A_k$, corrigée à chaque pas pour imiter la sécante :

$$\begin{aligned}\underline d_{k-1}&:=\underline x_k-\underline x_{k-1}\\\underline y_{k-1}&:=F(\underline x_k)-F(\underline x_{k-1})\end{aligned}\qquad\boxed{A_k=A_{k-1}+\frac{(\underline y_{k-1}-A_{k-1}\underline d_{k-1})\,\underline d_{k-1}^T}{\underline d_{k-1}^T\underline d_{k-1}}}$$

Le numérateur est une **colonne** fois une **ligne**, donc une matrice ; le dénominateur est un nombre. Contrôle : $A_k\underline d_{k-1}=\underline y_{k-1}$.

| | Newton | Quasi-Newton |
| --- | --- | --- |
| à fournir | $n^2$ dérivées à chaque pas | seulement $F$ |
| convergence | quadratique | superlinéaire, donc plus d'itérations |
| utile si | la jacobienne est simple | elle est inconnue ou chère |

## Optimisation à plusieurs variables

On cherche un minimum local de $F:\mathbb R^n\to\mathbb R$ (attention, ici $F$ est un **nombre**).

> [!danger] 🔴 Conditions d'un minimum local
> 1. Premier ordre : $\nabla F=\underline0$.
> 2. Deuxième ordre : la **hessienne** $\left(\frac{\partial^2F}{\partial x_i\partial x_j}\right)$ est semi-définie positive, donc toutes ses valeurs propres sont $\ge0$.

**Newton** : on applique la méthode à $\nabla F=\underline0$. La jacobienne nécessaire est alors la hessienne de $F$.

**Descente du gradient**, si on n'a pas la hessienne. $-\nabla F$ est une direction où $F$ descend :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{\underline x^{(n+1)}=\underline x^{(n)}-d_n\,\nabla F(\underline x^{(n)})}$$

Tout est dans le choix du pas $d_n$ :

- trop grand : pas de convergence du tout ; trop petit : convergence lente. **Mieux vaut trop petit** ;
- s'il tend vers 0, on peut prouver la convergence vers un minimum local *(complément : à condition de ne pas décroître trop vite)* ;
- idéalement, il vient de la hessienne ; un quasi-Newton l'approxime.

**Exemple** *(complément)* : $F=x^2+10y^2$ donne $\nabla F=(2x;20y)$. Avec un pas constant $d$, $x$ est multiplié par $1-2d$ et $y$ par $1-20d$ à chaque itération. Il faut $d<0{,}1$ à cause de $y$, et du coup $x$ avance lentement.

## Exemples résolus

### Exemple résolu - Newton avec Gauss-Seidel (janv. 2025)

Système $3x^2+xyz=2$, $-2y^3+xz=1$, $2z^2-2xy=0$, départ $(1;1;1)$. Chaque système linéaire est résolu par **une** itération de Gauss-Seidel partant de $(0{,}5;0{,}5;0{,}5)$.

$$\frac{\partial F(\underline x)}{\partial\underline x}=\begin{pmatrix}6x+yz&xz&xy\\z&-6y^2&x\\-2y&-2x&4z\end{pmatrix}$$

Le corrigé résout avec $-F$ et additionne : je le suis ici, car le départ imposé de Gauss-Seidel fait que le signe **change le résultat**.

**Itération 1.** $F(\underline x_1)=(2;-2;0)$, second membre $(-2;2;0)$ :

$$\begin{aligned}7\Delta_1&=-2-0{,}5-0{,}5&&\Rightarrow\Delta_1=-\tfrac37\\\Delta_1-6\Delta_2&=2-0{,}5&&\Rightarrow\Delta_2=-\tfrac9{28}\\-2\Delta_1-2\Delta_2+4\Delta_3&=0&&\Rightarrow\Delta_3=-\tfrac38\end{aligned}$$

$\underline x_2=\underline x_1+\underline\Delta_1\approx(0{,}571;0{,}679;0{,}625)$.

**Itération 2.** On recalcule la jacobienne et $F$, et on repart de $(0{,}5;0{,}5;0{,}5)$ : $\underline\Delta_2\approx(0{,}105;-0{,}332;-0{,}097)$, donc

$$\underline x_3\approx\mathbf{(0{,}677;\ 0{,}347;\ 0{,}528)}$$

Le départ $(0{,}5;0{,}5;0{,}5)$ concerne $\underline\Delta$, **pas** $\underline x$ : les confondre coûtait 2 points.

> [!note] Avec le signe des slides ($+F$, puis soustraction)
> On obtient $(0{,}857;0{,}560;0{,}708)$, puis $(0{,}857;-0{,}064;0{,}315)$. Ce n'est pas une erreur : c'est un autre départ pour Gauss-Seidel. Annonce ta convention sur ta copie.

### Exemple résolu - quasi-Newton (sept. 2017)

$F=(xy+x^2y+1;\ xy+y^2-1)$, départ $\underline x_1=(1;1)$, $A_1=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

1. $F(\underline x_1)=(3;1)$. $A_1\underline\Delta_1=(3;1)$ donne $\underline\Delta_1=(2;1)$, donc $\underline x_2=(-1;0)$ et $\underline d_1=(-2;-1)$.
2. $F(\underline x_2)=(1;-1)$, donc $\underline y_1=(-2;-2)$.
3. $A_1\underline d_1=(-3;-1)$, donc $\underline y_1-A_1\underline d_1=(1;-1)$, et $\underline d_1^T\underline d_1=5$ :

$$A_2=\begin{pmatrix}1&1\\0&1\end{pmatrix}+\frac15\begin{pmatrix}1\\-1\end{pmatrix}\begin{pmatrix}-2&-1\end{pmatrix}=\begin{pmatrix}0{,}6&0{,}8\\0{,}4&1{,}2\end{pmatrix}$$

Contrôle : $A_2\underline d_1=(-2;-2)=\underline y_1$ ✓

### Exemple résolu - bonne réécriture en point fixe (janv. 2019)

$xy+e^x+1=0$ et $xy+e^y-1=0$, solution proche de $(-1{,}5;0{,}8)$.

**Tentative naïve** : $x=-(1+e^x)/y$ donne $\left\lvert\frac{\partial G_1}{\partial y}\right\rvert=(1+e^x)/y^2\approx1{,}9>1$. Condition non vérifiée.

**Mieux** : la deuxième équation donne $x=\dfrac{1-e^y}y$ ; la différence des deux donne $y=\ln(e^x+2)$.

- $\left\lvert\dfrac{\partial G_1}{\partial y}\right\rvert=\left\lvert\dfrac{e^y(1-y)-1}{y^2}\right\rvert\approx0{,}87<1$ ✓
- $\left\lvert\dfrac{\partial G_2}{\partial x}\right\rvert=\dfrac{e^x}{e^x+2}\approx0{,}10<1$ ✓

Les deux lignes passent : le point fixe converge si on part assez près.

## Où relire

- point fixe : [[4.NonLinearEq_2026.pdf#page=25|slides 25 à 27]] ; exemple : [[4.NonLinearEq_2026.pdf#page=28|28 à 32]] ; Newton : [[4.NonLinearEq_2026.pdf#page=33|33 à 36]] ; optimisation : [[4.NonLinearEq_2026.pdf#page=37|37]], [[4.NonLinearEq_2026.pdf#page=38|38]]
- exercices : [[2017 - TP6 - Enoncé.pdf#page=1|TP6]] et son [[2016 - TP6 - Solution.pdf#page=1|corrigé]]
