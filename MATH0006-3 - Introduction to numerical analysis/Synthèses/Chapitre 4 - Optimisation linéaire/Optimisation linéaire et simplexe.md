# Optimisation linéaire et simplexe

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Valeurs propres et méthode de la puissance]] · suivant : [[Systèmes non linéaires]]

> [!question] Encore au programme ?
> Le simplexe est tombé presque chaque année jusqu'en janvier 2022. Mais il n'y a **aucune question** dessus en janvier 2025 et 2026, et ses formules ont **disparu du formulaire**. Vérifie auprès du prof avant d'y passer du temps.

## Forme standard

$$\boxed{\min c^Tx\quad\text{s.t. }Ax=b,\ x\in\mathbb R^n_+}$$

| On a | On écrit |
| --- | --- |
| $\max f$ | $-\min(-f)$ |
| $f(x)\le b$ | $f(x)+s=b$, avec $s\ge0$ |
| $f(x)\ge b$ | $f(x)-s=b$, avec $s\ge0$ |
| $x\le0$ | $\hat x=-x\ge0$ |
| $x\in\mathbb R$ | $x=x^+-x^-$, avec $x^+,x^-\ge0$ |

## Géométrie

Les contraintes délimitent un **polyèdre**. Trois notions coïncident pour un point $x$ du polyèdre $P$ :

- **sommet** : il existe $c$ tel que $c^Tx<c^Ty$ pour tout autre $y\in P$ ;
- **point extrême** : $x$ n'est pas une combinaison convexe de deux autres points de $P$ ;
- **solution de base réalisable** : $n$ contraintes actives (*active* ou *tight*) linéairement indépendantes, et toutes les contraintes respectées.

> [!example]- Démonstration : sommet ⇒ point extrême (janv. 2016)
> Par l'absurde : $x=\lambda y+(1-\lambda)z$ avec $y,z\in P$ différents de $x$ et $\lambda\in[0,1]$. Comme $x$ est un sommet, $c^Tx<c^Ty$ et $c^Tx<c^Tz$. Alors $c^Tx=\lambda c^Ty+(1-\lambda)c^Tz>c^Tx$ : contradiction.

**En forme standard**, avec $m$ équations et $n$ variables : on choisit $m$ colonnes linéairement indépendantes $A_{B(1)},\dots,A_{B(m)}$, qui forment la **matrice de base** $A_B$ (notée aussi $B$ dans les slides). Les $n-m$ variables **hors base** valent 0, $x_N=0$, et on résout $A_Bx_B=b$ avec $x_B=(x_{B(1)},\dots,x_{B(m)})$. La base est réalisable si $x_B\ge0$.

Une solution de base a donc **au plus $m$ variables non nulles**. C'est la réponse à « pourquoi jamais les 4 ingrédients à la fois ? » (janv. 2018) : il n'y a que 3 contraintes.

**Dégénérescence** : plus de $n-m$ variables sont nulles. Plusieurs bases décrivent alors le même sommet.

## L'algorithme

On part d'une solution de base $x$ et on se déplace dans une direction $d$ : le nouveau point est $x+\theta d$. Si la variable hors base $j$ entre, $d_j=1$ et la **$j$-ième direction de base** est

$$\boxed{d_B=-B^{-1}A_j}\qquad\boxed{\bar c_j=c_j-c_B^TB^{-1}A_j}$$

$\bar c_j$ est le **coût réduit** : la variation de l'objectif par unité de $\theta$. Il est nul pour les variables de base.

1. **Optimal ?** Pour un min : si $\bar c_j\ge0$ pour tout $j$, stop.
2. **Entrante** : une variable avec $\bar c_j<0$, en général la plus négative.
3. **Sortante** : la variable $i$ qui réalise $\displaystyle\theta^*=\min_{\{i\in B\,|\,d_{B(i)}<0\}}\left(-\frac{x_{B(i)}}{d_{B(i)}}\right)$. Si $d_i\ge0$ pour tout $i\in B$, le problème est **non borné** ($OPT=-\infty$).
4. **Nouvelle base** : $B\leftarrow B\cup\{j\}\setminus\{i\}$, nouveau point $x+\theta^*d$. Dans un tableau : opérations sur les lignes pour obtenir une colonne de la matrice identité. Retour en 1.

> [!tip] Lire $d_B$ dans un tableau
> La colonne de la variable entrante contient $\bar a_{ij}=-d_{B(i)}$, et le membre de droite $\bar b_i=x_{B(i)}$. Le quotient devient $\bar b_i/\bar a_{ij}$ pour les $\bar a_{ij}>0$ : c'est la forme du formulaire de 2019.

> [!warning] Attention au signe
> Certains énoncés gardent un tableau « max » : la règle s'inverse, on fait entrer un coût réduit **positif** et on s'arrête quand ils sont tous $\le0$. Le quotient, lui, ne change jamais.

## Exemple résolu - les trois machines (TP4)

$\max300x_1+200x_2$ avec $4x_1+x_2\le60$, $x_1+5x_2\le50$, $2x_1+3x_2\le40$. Le corrigé s'arrête à la forme standard ; voici la suite.

![[ananum-simplexe.svg|740]]

| | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | $\bar b_i$ | $\bar b_i/\bar a_{ij}$ |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $\bar c_j$ | **−300** | −200 | 0 | 0 | 0 | | |
| $s_1$ | **4** | 1 | 1 | 0 | 0 | 60 | **15** ← sort |
| $s_2$ | 1 | 5 | 0 | 1 | 0 | 50 | 50 |
| $s_3$ | 2 | 3 | 0 | 0 | 1 | 40 | 20 |

$x_1$ entre, $s_1$ sort :

| | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | $\bar b_i$ | $\bar b_i/\bar a_{ij}$ |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $\bar c_j$ | 0 | **−125** | 75 | 0 | 0 | | |
| $x_1$ | 1 | 0,25 | 0,25 | 0 | 0 | 15 | 60 |
| $s_2$ | 0 | 4,75 | −0,25 | 1 | 0 | 35 | 7,4 |
| $s_3$ | 0 | **2,5** | −0,5 | 0 | 1 | 10 | **4** ← sort |

$x_2$ entre, $s_3$ sort :

| | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | $\bar b_i$ |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| $\bar c_j$ | 0 | 0 | 50 | 0 | 50 | |
| $x_1$ | 1 | 0 | 0,3 | 0 | −0,1 | 14 |
| $s_2$ | 0 | 0 | 0,7 | 1 | −1,9 | 16 |
| $x_2$ | 0 | 1 | −0,2 | 0 | 0,4 | 4 |

$\bar c_j\ge0$ pour tout $j$ : **14 unités de $P_1$ et 4 de $P_2$ par heure, profit 5000 €**. La machine 2 garde 16 minutes libres ($s_2=16$).

## Trouver une base de départ : la phase I

Si toutes les contraintes sont $\le$ avec $b\ge0$, les variables d'écart (*slack variables*) $s_1,\dots,s_m$ forment une base évidente. Sinon :

1. rendre $b\ge0$, puis ajouter une variable **artificielle** $\xi_i\ge0$ là où il manque une colonne de base ;
2. minimiser $\xi_1+\dots+\xi_m$, après avoir exprimé cet objectif avec les variables **hors base** ;
3. optimum $>0$ : le problème est **irréalisable**. Optimum $=0$ : on a une base réalisable ;
4. **phase II** : on supprime les $\xi_i$, on remet le vrai objectif en l'exprimant avec les variables hors base.

**Exemple (TP4, question 2).** $\max x_1+2x_2$ avec $x_1+x_2\ge2$, $-x_1+x_2\le0$, $x_1-2x_2\le2$. La phase I donne la base $(x_1,s_2,s_3)=(2,2,0)$. En phase II, avec $x_1=2-x_2+s_1$, l'objectif devient $\min-2-x_2-s_1$. Après un pivot dégénéré, la colonne de $x_2$ n'a que des coefficients négatifs : le problème est **non borné**.

## Simplexe avec LU

Style des examens 2017 à 2020 : on donne une base, il faut le tableau. Avec $A_B=LU$, on résout

- $A_Bx_B=b$ pour les membres de droite ;
- $A_Bd_B=-A_j$ pour la direction de base de chaque variable hors base $j$ (la colonne du tableau est $-d_B$) ;
- $\bar c_j=c_j+c_B^Td_B$ pour les coûts réduits.

### Exemple résolu - le régime (janv. 2018)

Bœuf, pommes de terre, tomates, tous strictement positifs : ils forment la base, et les 3 contraintes sont actives.

$$\begin{pmatrix}1&2&10\\20&5&0\\200&330&0\end{pmatrix}=\begin{pmatrix}1&0&0\\20&1&0\\200&2&1\end{pmatrix}\begin{pmatrix}1&2&10\\0&-35&-200\\0&0&-1600\end{pmatrix}$$

- $b=(5;15;430)$ → $x_B=(0{,}5;\ 1;\ 0{,}25)$, soit **50 g de bœuf, 100 g de pommes de terre, 25 g de tomates**, pour 6 g de sucre.
- Colonne du tofu, $(3;22{,}5;365)$ → $d_B=(-1;\ -0{,}5;\ -0{,}1)$.
- Coût réduit : $\bar c_j=1+(-4\cdot1-4\cdot0{,}5-0)=-5<0$, le tofu est intéressant.
- Quotients $-x_{B(i)}/d_{B(i)}$ : $0{,}5$ ; $2$ ; $2{,}5$. Donc $\theta^*=0{,}5$, atteint sur la première ligne : le tofu remplace le **bœuf**.

## Où relire

- formes : [[2017 - 4.Linear optimization.pdf#page=7|slide 4-7]], [[2017 - 4.Linear optimization.pdf#page=8|slide 4-8]] ; bases : [[2017 - 4.Linear optimization.pdf#page=17|slide 4-17]] à [[2017 - 4.Linear optimization.pdf#page=19|4-19]] ; sommets : [[2017 - 4.Linear optimization.pdf#page=20|slide 4-20]], [[2017 - 4.Linear optimization.pdf#page=21|slide 4-21]] ; dégénérescence : [[2017 - 4.Linear optimization.pdf#page=23|slide 4-23]]
- coûts réduits : [[2017 - 4.Linear optimization.pdf#page=27|slide 4-27]] ; algorithme : [[2017 - 4.Linear optimization.pdf#page=29|slide 4-29]] ; phase I : [[2017 - 4.Linear optimization.pdf#page=32|slide 4-32]]
- exercices : [[2016 - TP4 - Solution.pdf#page=1|TP4]], [[2016 - TP5 - Solution.pdf#page=1|TP5]]
