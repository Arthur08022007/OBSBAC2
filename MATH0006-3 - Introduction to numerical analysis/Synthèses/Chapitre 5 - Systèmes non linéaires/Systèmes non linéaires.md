# Systèmes non linéaires

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Optimisation linéaire et simplexe]] · suivant : [[Dérivation numérique et Richardson]]

> [!warning] Tombé à l'examen
> **Janvier 2026** : une itération de Newton pour Euler implicite. **Janvier 2025** (10 pts) : Newton avec Gauss-Seidel. Newton, quasi-Newton et point fixe sont aussi tombés en 2015, 2016, 2017 et 2019.

## Une seule équation : $f(x)=0$

| Méthode | Itération | Ordre | À savoir |
| --- | --- | :-: | --- |
| Bissection | on garde la moitié où $f$ change de signe | 1 | converge toujours si $f$ est continue et $f(a)f(b)<0$ ; lente |
| Point fixe | $x_{k+1}=g(x_k)$ | 1 | exige $\lvert g'\rvert<1$ près de la racine |
| Sécante | $x_{k+1}=x_k-\dfrac{f(x_k)(x_k-x_{k-1})}{f(x_k)-f(x_{k-1})}$ | 1,618 | sans dérivée, un seul nouvel appel à $f$ |
| Newton | $x_{k+1}=x_k-\dfrac{f(x_k)}{f'(x_k)}$ | 2 | il faut $f'$ et un bon départ |

![[ananum-newton-secante.svg|740]]

**Ordre $p$** : $e_{n+1}\approx Ce_n^p$, avec $e_n:=\lvert x_n-\bar x\rvert$ et $\bar x$ la racine. À l'ordre 2, le nombre de décimales correctes double environ à chaque itération. Quand $f$ est chère à évaluer, la sécante peut battre Newton : garde $f(x_{k-1})$ en mémoire au lieu de la recalculer.

En dimension $n$, tout se généralise **sauf la bissection**.

## Newton pour un système

On cherche $F(\underline x)=\underline0$ (les vecteurs sont **soulignés**). La dérivée devient la **jacobienne** $\frac{\partial F(\underline x)}{\partial\underline x}$, d'éléments $\frac{\partial F_i}{\partial x_j}$ :

$$\underline x_{k+1}=\underline x_k-\left(\frac{\partial F(\underline x_k)}{\partial\underline x}\right)^{-1}F(\underline x_k)$$

À chaque étape :

$$\boxed{\frac{\partial F(\underline x_k)}{\partial\underline x}\,\underline\Delta_k=F(\underline x_k),\qquad\underline x_{k+1}=\underline x_k-\underline\Delta_k}$$

On **résout** ce système linéaire (LU ou méthode itérative), on n'inverse pas la jacobienne.

> [!warning] Les pièges
> - Mets d'abord le système sous la forme $F(\underline x)=\underline0$ : $3x^2+xyz=2$ devient $3x^2+xyz-2$.
> - Avec des cosinus et sinus, calculatrice en **radians**.
> - Le signe : les slides résolvent avec $+F$, puis **soustraient** $\underline\Delta_k$. Beaucoup de corrigés résolvent avec $-F$, puis additionnent. C'est équivalent si le système est résolu exactement, mais ne mélange pas les deux.

Newton converge quadratiquement **si le départ est assez proche**. Sinon il peut errer longtemps, changer de racine ou diverger : sur l'exemple du cours, le départ $(1;1)$ demande 18 itérations, contre 4 depuis $(-1;-1)$.

## Quasi-Newton (Broyden)

On remplace la jacobienne par une approximation $A^{(k)}$, corrigée à chaque pas pour imiter la sécante, $A^{(k)}(x^{(k)}-x^{(k-1)})=F(x^{(k)})-F(x^{(k-1)})$, en la modifiant le moins possible :

$$\begin{aligned}d^{(k-1)}&:=x^{(k)}-x^{(k-1)}\\y^{(k-1)}&:=F(x^{(k)})-F(x^{(k-1)})\end{aligned}\qquad\boxed{A^{(k)}=A^{(k-1)}+\frac{(y^{(k-1)}-A^{(k-1)}d^{(k-1)})(d^{(k-1)})^T}{(d^{(k-1)})^Td^{(k-1)}}}$$

Marche à suivre : 1) résoudre $A^{(k)}\Delta^{(k)}=F(x^{(k)})$ ; 2) $x^{(k+1)}=x^{(k)}-\Delta^{(k)}$, donc $d^{(k)}=-\Delta^{(k)}$ ; 3) calculer $y^{(k)}$ ; 4) mettre $A$ à jour. Souvent, $A^{(1)}=I$.

**Newton ou quasi-Newton ?** (août 2016)

| | Newton | Quasi-Newton |
| --- | --- | --- |
| à fournir | $n^2$ dérivées à chaque pas | seulement $F$ |
| coût par pas | élevé | plus faible |
| convergence | quadratique | superlinéaire, donc plus d'itérations |
| utile si | la jacobienne est simple à calculer | la jacobienne est inconnue ou chère |

Attention à la forme du numérateur : une **colonne** fois une **ligne**, donc une matrice $n\times n$. Le dénominateur est un nombre.

## Point fixe

On réécrit $F(\underline x)=\underline0$ sous la forme $\underline x=G(\underline x)$, de l'une des nombreuses façons possibles, puis on itère $\underline x_{k+1}=G(\underline x_k)$ depuis $\underline x_1$. La solution est un **point fixe** : $G(\underline{\bar x})=\underline{\bar x}$.

![[ananum-point-fixe.svg|740]]

**Condition suffisante** : dans la boule $B=\{\underline x\mid\|\underline x-\underline{\bar x}\|\le r\}$, la fonction $G$ est lipschitzienne, $\|G(\underline x)-G(\underline{\bar x})\|\le L\|\underline x-\underline{\bar x}\|$ avec $0<L<1$. C'est le cas si une norme de $J(\underline x)$, la jacobienne **de $G$**, reste strictement inférieure à 1 (la slide écrit $\le1$, c'est une coquille). En norme $\infty$, il faut pour **chaque ligne** $j=1,\dots,n$ :

$$\boxed{\sum_{i=1}^n\left\lvert\frac{\partial G_j(\underline x)}{\partial x_i}\right\rvert<1}$$

Comme elle n'est que suffisante, si elle échoue on ne peut pas affirmer que ça diverge.

> [!tip] Trouver une bonne réécriture
> Isoler une variable au hasard donne souvent des dérivées trop grandes. Essaie d'isoler **l'autre** variable, ou de combiner les équations. Les racines et les logarithmes « écrasent » les dérivées ; les puissances et les divisions par un petit nombre les amplifient. Évite $\underline x=\underline x+aF(\underline x)$ : le 1 de la dérivée gêne la convergence.

## Exemples résolus

### Exemple résolu - Newton avec Gauss-Seidel (janv. 2025)

Système $3x^2+xyz=2$, $-2y^3+xz=1$, $2z^2-2xy=0$, départ $(1;1;1)$. Chaque système linéaire est résolu par **une** itération de Gauss-Seidel partant de $(0{,}5;0{,}5;0{,}5)$.

$$\frac{\partial F(\underline x)}{\partial\underline x}=\begin{pmatrix}6x+yz&xz&xy\\z&-6y^2&x\\-2y&-2x&4z\end{pmatrix}$$

L'énoncé ne dit pas quel signe prendre, et ici ça **change le résultat**, car le départ de Gauss-Seidel est imposé. Le corrigé résout avec $-F$ et additionne : je le suis dans cet exemple.

**Itération 1.** $F(\underline x_1)=(2;-2;0)$, on résout donc $\frac{\partial F(\underline x_1)}{\partial\underline x}\underline\Delta_1=(-2;2;0)$ :

$$\begin{aligned}7\Delta_1&=-2-0{,}5-0{,}5&&\Rightarrow\Delta_1=-\tfrac37\\\Delta_1-6\Delta_2&=2-0{,}5&&\Rightarrow\Delta_2=-\tfrac9{28}\\-2\Delta_1-2\Delta_2+4\Delta_3&=0&&\Rightarrow\Delta_3=-\tfrac38\end{aligned}$$

$\underline x_2=\underline x_1+\underline\Delta_1=(\frac47;\frac{19}{28};\frac58)\approx(0{,}571;0{,}679;0{,}625)$.

**Itération 2.** On recalcule la jacobienne et $F$ en ce point, et on repart de $(0{,}5;0{,}5;0{,}5)$ : $\underline\Delta_2\approx(0{,}105;-0{,}332;-0{,}097)$, donc

$$\underline x_3\approx\mathbf{(0{,}677;\ 0{,}347;\ 0{,}528)}$$

Le départ $(0{,}5;0{,}5;0{,}5)$ concerne $\underline\Delta$, **pas** $\underline x$ : les confondre coûtait 2 points.

> [!note] Avec le signe des slides ($+F$, puis soustraction)
> Partir de $\underline\Delta=(0{,}5;0{,}5;0{,}5)$ donne alors $\underline x_2\approx(0{,}857;0{,}560;0{,}708)$ et $\underline x_3\approx(0{,}857;-0{,}064;0{,}315)$. Ce n'est pas une erreur de calcul : c'est un autre départ pour Gauss-Seidel. Annonce ta convention sur ta copie.

### Exemple résolu - quasi-Newton (sept. 2017)

$F=(xy+x^2y+1;\ xy+y^2-1)$, départ $x^{(1)}=(1;1)$, $A^{(1)}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

1. $F(x^{(1)})=(3;1)$. On résout $A^{(1)}\Delta^{(1)}=(3;1)$ : $\Delta^{(1)}=(2;1)$, donc $x^{(2)}=x^{(1)}-\Delta^{(1)}=(-1;0)$ et $d^{(1)}=(-2;-1)$.
2. $F(x^{(2)})=(1;-1)$, donc $y^{(1)}=(1-3;-1-1)=(-2;-2)$.
3. $A^{(1)}d^{(1)}=(-3;-1)$, donc $y^{(1)}-A^{(1)}d^{(1)}=(1;-1)$, et $(d^{(1)})^Td^{(1)}=5$ :

$$A^{(2)}=\begin{pmatrix}1&1\\0&1\end{pmatrix}+\frac15\begin{pmatrix}1\\-1\end{pmatrix}\begin{pmatrix}-2&-1\end{pmatrix}=\begin{pmatrix}0{,}6&0{,}8\\0{,}4&1{,}2\end{pmatrix}$$

Contrôle : $A^{(2)}d^{(1)}=(-2;-2)=y^{(1)}$ ✓

### Exemple résolu - bonne réécriture en point fixe (janv. 2019)

$xy+e^x+1=0$ et $xy+e^y-1=0$, solution proche de $(-1{,}5;0{,}8)$.

**Tentative naïve** : $x=-(1+e^x)/y$ donne $\left\lvert\dfrac{\partial G_1}{\partial y}\right\rvert=(1+e^x)/y^2\approx1{,}9>1$. Condition non vérifiée.

**Mieux** : la 2e équation donne $x=\dfrac{1-e^y}y$ ; la différence des deux donne $e^y=e^x+2$, donc $y=\ln(e^x+2)$.

- $\left\lvert\dfrac{\partial G_1}{\partial y}\right\rvert=\left\lvert\dfrac{e^y(1-y)-1}{y^2}\right\rvert\approx0{,}87<1$ ✓
- $\left\lvert\dfrac{\partial G_2}{\partial x}\right\rvert=\dfrac{e^x}{e^x+2}\approx0{,}10<1$ ✓

Les deux lignes passent : le point fixe converge si on part assez près.

> [!note] Dans ce même examen, Newton diverge
> Depuis $(0;0)$, les deux itérations donnent $(-2;0)$ puis $(-10{,}4;0)$ : on s'éloigne de la racine. Ce n'est pas une erreur de calcul, mais un mauvais départ : la 2e équation est déjà satisfaite en $y=0$, et l'itération y reste coincée.

## Où relire

*(Numéros de page du PDF : les animations y sont dépliées.)*

- sécante : [[2017 - 5.Non linear system.pdf#page=7|p. 7]] ; Newton : [[2017 - 5.Non linear system.pdf#page=10|p. 10]] ; systèmes : [[2017 - 5.Non linear system.pdf#page=16|p. 16]] ; exemple : [[2017 - 5.Non linear system.pdf#page=23|p. 23]], [[2017 - 5.Non linear system.pdf#page=24|p. 24]]
- quasi-Newton : [[2017 - 5.Non linear system.pdf#page=29|p. 29]], [[2017 - 5.Non linear system.pdf#page=30|p. 30]] ; point fixe : [[2017 - 5.Non linear system.pdf#page=37|p. 37]] ; convergence : [[2017 - 5.Non linear system.pdf#page=42|p. 42]], [[2017 - 5.Non linear system.pdf#page=45|p. 45]] ; choix de $G$ : [[2017 - 5.Non linear system.pdf#page=50|p. 50]], [[2017 - 5.Non linear system.pdf#page=58|p. 58]]
- ordres comparés : [[2017 - 1.Introduction.pdf#page=11|slide 1-11]] ; exercices : [[2016 - TP6 - Solution.pdf#page=1|TP6]]
