# Méthodes itératives

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Conditionnement et erreurs]] · suivant : [[Valeurs propres et méthode de la puissance]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2025** (10 pts) : Gauss-Seidel à l'intérieur de Newton. Jacobi et sa convergence en 2016 et 2018. Cours : pourquoi itérer sur une matrice creuse (2018), Jacobi contre Gauss-Seidel (2019).

## Pourquoi itérer ?

Sur une grande matrice **creuse**, l'élimination de Gauss peut remplir les zéros (*fill-in*). Dans l'exemple de la slide 28, une matrice dont seules la diagonale, la première ligne et la première colonne sont non nulles (environ $3n$ éléments) devient pleine à 100 % **après une seule étape**.

Une méthode itérative ne modifie jamais $A$ : elle ne fait que des produits matrice-vecteur, qui coûtent le nombre d'éléments non nuls. En échange, elle **ne converge pas toujours**.

## Le principe

On ajoute $Qx$ des deux côtés de $Ax=b$, avec $Q$ au choix, et on en fait un point fixe :

$$Qx=Qx-Ax+b\qquad\Rightarrow\qquad\boxed{x^{(k+1)}=Q^{-1}\left((Q-A)x^{(k)}+b\right)}$$

Soit $e^{(k)}:=x^{(k)}-\bar x$ l'erreur, avec $\bar x$ la solution exacte :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{e^{(k)}=(I-Q^{-1}A)\,e^{(k-1)}}$$

À chaque itération, l'erreur est multipliée par la **même matrice**. Le choix de $Q$ est un compromis :

- $Q$ **proche de $A$** pour converger vite. Avec $Q=A$, une itération suffit, mais il faut résoudre le système de départ : on tourne en rond ;
- $Q$ **facile à résoudre** : diagonale (Jacobi) ou triangulaire (Gauss-Seidel).

On découpe $A=L+D+U$ : triangle inférieur strict, diagonale, triangle supérieur strict. Ce ne sont **pas** les matrices de la factorisation LU.

## Jacobi : $Q=D$

Dans l'équation $i$, on isole $x_i$ et on prend les valeurs de l'itération **précédente** pour toutes les autres inconnues :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{x_i^{(k+1)}=\frac1{a_{ii}}\left(b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}\right)}\qquad\text{soit}\quad x^{(k+1)}=(I-D^{-1}A)x^{(k)}+D^{-1}b$$

Tous les $a_{ii}$ doivent être non nuls, sinon on permute d'abord les équations.

## Gauss-Seidel : $Q=L+D$

Même calcul, mais on se sert **tout de suite** des composantes déjà mises à jour :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{x_i^{(k+1)}=\frac1{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j^{(k+1)}-\sum_{j=i+1}^na_{ij}x_j^{(k)}\right)}\qquad\text{soit}\quad(L+D)\,x^{(k+1)}=-Ux^{(k)}+b$$

> [!tip] En pratique
> N'inverse jamais $Q$ : écris les équations ligne par ligne et substitue. À l'examen de 2025, inverser une matrice dans Gauss-Seidel coûtait 2 points.

## Accélération (*overrelaxation*)

On fait $\omega$ fois le pas proposé par Gauss-Seidel, noté $g(x^{(k)})$ :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{x^{(k+1)}=(1-\omega)\,x^{(k)}+\omega\,g(x^{(k)})}$$

- $\omega>1$ : aide à accélérer la convergence ;
- $\omega=1$ : exactement Gauss-Seidel ;
- $\omega<1$ : freine, et peut rendre convergent un processus qui diverge.

*(Complément : hors de $0<\omega<2$, la convergence est impossible.)*

> [!note] Coquille dans la slide 34
> Elle écrit $Q=L+\omega D$. Pour correspondre à la formule ci-dessus, il faut $Q=L+\frac1\omega D$. Les deux coïncident pour $\omega=1$.

## Les trois méthodes sur un même exemple

$$\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}x=\begin{pmatrix}0\\0\\4\end{pmatrix},\qquad\bar x=(1;2;3),\qquad x^{(1)}=(0;0;0)$$

| | Jacobi | Gauss-Seidel |
| --- | --- | --- |
| formules | $x_1=\frac{x_2}2,\ x_2=\frac{x_1+x_3}2,\ x_3=\frac{x_2+4}2$, tout en **anciennes** valeurs | les mêmes, avec les valeurs **à jour** |
| $x^{(2)}$ | $(0;0;2)$ | $(0;0;2)$ |
| $x^{(3)}$ | $(0;1;2)$ | $(0;1;2{,}5)$ |
| $x^{(4)}$ | $(0{,}5;1;2{,}5)$ | $(0{,}5;1{,}5;2{,}75)$ |

Erreur $\|x^{(k)}-\bar x\|_\infty$ :

| | Jacobi | Gauss-Seidel | $\omega=1{,}2$ |
| --- | :-: | :-: | :-: |
| $x^{(4)}$ | 1 | 0,5 | 0,136 |
| $x^{(6)}$ | 0,5 | 0,125 | 0,0011 |
| itérations pour une erreur $<10^{-3}$ | 22 | 12 | 6 |
| plus grand $\lvert\lambda_i\rvert$ de $I-Q^{-1}A$ | 0,71 | 0,5 | 0,2 |

La dernière ligne explique tout : plus ce nombre est petit, plus l'erreur fond vite.

## Jacobi ou Gauss-Seidel ? (août 2019)

| | Jacobi | Gauss-Seidel |
| --- | --- | --- |
| coût par itération | $\approx2n^2$ en plein, $\approx2\times$ le nombre de non-nuls en creux | pareil |
| mémoire | 2 vecteurs | 1 vecteur |
| ordre des équations | sans importance | **change** les itérés |
| en parallèle | facile | difficile |
| vitesse | souvent plus lent | souvent plus rapide |

## Convergence

1. 🔴 Si toutes les valeurs propres de $I-Q^{-1}A$ vérifient $\boxed{\lvert\lambda_i\rvert<1}$, la méthode converge depuis **n'importe quel** départ. *(Complément : la condition est aussi nécessaire.)*
2. 🔴 Si $A$ est à **diagonale strictement dominante**, $\boxed{\sum_{j\ne i}\lvert a_{ij}\rvert<\lvert a_{ii}\rvert}$ pour **tout** $i$, alors Jacobi et Gauss-Seidel convergent. Condition **suffisante seulement**.

**Pourquoi 1 ?** $e^{(k)}=(I-Q^{-1}A)^{k-1}e^{(1)}$ : dans une base de vecteurs propres, chaque composante est multipliée par $\lambda_i^{k-1}$.

**Pourquoi 2, pour Jacobi ?** La ligne $i$ de $I-D^{-1}A$ contient 0 et les $-a_{ij}/a_{ii}$, de somme absolue $<1$. Or toute valeur propre d'une matrice $M$ vérifie $\lvert\lambda\rvert\le\sum_j\lvert m_{tj}\rvert$ pour une certaine ligne $t$ (slide 35, démonstration dans [[Valeurs propres et méthode de la puissance#Rappels|Valeurs propres]]).

> [!warning] Ne pas conclure trop vite
> Si la diagonale ne domine pas, on ne peut **rien** conclure : calcule les valeurs propres. C'est le cas de l'exemple ci-dessus : à la ligne 2, $1+1=2$ n'est pas strictement inférieur à 2, et pourtant ça converge. Essaie aussi de permuter les équations.

## Exemples résolus

### Convergence de Jacobi (janv. 2018)

$A=\begin{pmatrix}1&-1\\a&3\end{pmatrix}$ : $I-D^{-1}A=\begin{pmatrix}0&1\\-\frac a3&0\end{pmatrix}$, donc $\lambda^2=-\frac a3$ et

$$\lvert\lambda\rvert=\sqrt{\lvert a\rvert/3}<1\iff\boxed{\lvert a\rvert<3}$$

Si $a>0$, les valeurs propres sont complexes : c'est bien le **module** qui compte. Avec $a=1$, $b=(1;0)$ et $x^{(1)}=(1;0)$ : $x^{(2)}=(1;-\frac13)$, puis $x^{(3)}=(\frac23;-\frac13)$.

### Convergence de Gauss-Seidel (TP3)

$A=\begin{pmatrix}1&2\\a&4\end{pmatrix}$ : $-(L+D)^{-1}U=\begin{pmatrix}0&-2\\0&\frac a2\end{pmatrix}$, donc $\lambda\in\{0;\frac a2\}$ et $\boxed{\lvert a\rvert<2}$.

Pour $a=0{,}05$ et $b=(5;8{,}2)$, depuis $(0{,}8;1{,}5)$ : $(2;2{,}025)\to(0{,}95;2{,}0381)\to(0{,}9238;2{,}0385)\to(0{,}9231;2{,}0385)$. C'est rapide, car $\lambda=0{,}025$.

Janvier 2025 est traité dans [[Systèmes non linéaires#Exemple résolu - Newton avec Gauss-Seidel (janv. 2025)|Systèmes non linéaires]].

## Où relire

- remplissage : [[1.linear_2025.pdf#page=28|slide 28]] ; principe : [[1.linear_2025.pdf#page=29|29]], [[1.linear_2025.pdf#page=30|30]] ; Jacobi : [[1.linear_2025.pdf#page=31|31]] ; Gauss-Seidel : [[1.linear_2025.pdf#page=32|32]], [[1.linear_2025.pdf#page=33|33]]
- accélération : [[1.linear_2025.pdf#page=34|34]] ; convergence : [[1.linear_2025.pdf#page=35|35]]
- exercices : [[2017 - TP3 - Enoncé.pdf#page=1|TP3, question 1]] et son [[2016 - TP3 - Solution.pdf#page=1|corrigé]]
