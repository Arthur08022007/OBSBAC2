# Méthodes itératives

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Conditionnement et erreurs]] · suivant : [[Valeurs propres et méthode de la puissance]]

> [!warning] Tombé à l'examen
> **Janvier 2025** (10 pts) : Gauss-Seidel à l'intérieur de Newton. Jacobi et sa convergence en 2016 et 2018. Cours : pourquoi itérer sur une matrice creuse (2018), Jacobi contre Gauss-Seidel (2019).

## Pourquoi itérer ?

Sur une matrice **creuse**, l'élimination de Gauss peut remplir les zéros (*fill-in*) : on perd l'avantage en mémoire et en calcul. Une méthode itérative ne modifie jamais $A$ : elle ne fait que des produits matrice-vecteur, qui coûtent le nombre d'éléments non nuls. En échange, elle ne converge pas toujours.

## Le principe

On choisit $Q$ facile à « inverser » et proche de $A$ :

$$\boxed{x^{(k+1)}=Q^{-1}\left((Q-A)x^{(k)}+b\right)}$$

Si $\bar x$ est la solution de $Ax=b$, l'erreur $e^{(k)}:=x^{(k)}-\bar x$ vérifie $e^{(k)}=(I-Q^{-1}A)\,e^{(k-1)}$. Le point de départ se note $x^{(1)}$.

Avec $A=L+D+U$ (triangle inférieur strict, diagonale, triangle supérieur strict) :

| Méthode | $Q$ | Utilise |
| --- | --- | --- |
| Jacobi | $D=\operatorname{diag}(A)$ | uniquement les valeurs de l'itération précédente |
| Gauss-Seidel | $L+D$ | les valeurs **déjà mises à jour** |
| Surrelaxation | facteur d'accélération $\omega$ | $x^{(k+1)}=(1-\omega)x^{(k)}+\omega g(x^{(k)})$, où $g$ est le résultat de Gauss-Seidel |

$\omega=1$ redonne Gauss-Seidel, $\omega>1$ accélère, $\omega<1$ peut stabiliser une méthode qui diverge.

> [!note] Une coquille probable dans la slide 2-31
> Elle écrit $Q=L+\omega D$. Pour correspondre à la formule du tableau, il faut $Q=L+\frac1\omega D$. Les deux coïncident pour $\omega=1$.

$$\text{Jacobi : }x_i^{(k+1)}=-\sum_{j\ne i}\frac{a_{ij}}{a_{ii}}x_j^{(k)}+\frac{b_i}{a_{ii}}$$

$$\text{Gauss-Seidel : }x_i^{(k+1)}=-\sum_{j=1}^{i-1}\frac{a_{ij}}{a_{ii}}x_j^{(k+1)}-\sum_{j=i+1}^n\frac{a_{ij}}{a_{ii}}x_j^{(k)}+\frac{b_i}{a_{ii}}$$

> [!tip] En pratique
> N'inverse jamais $Q$ : écris les équations ligne par ligne et substitue. À l'examen de 2025, inverser une matrice dans Gauss-Seidel coûtait 2 points.

**Jacobi ou Gauss-Seidel ?** Une itération coûte le même prix ($\approx2n^2$ en dense, le nombre de non-nuls en creux). Gauss-Seidel demande en général moins d'itérations et un seul vecteur en mémoire. Jacobi se parallélise mieux, car les composantes sont indépendantes.

**Arrêt** : $\|x^{(k+1)}-x^{(k)}\|$ plus petit qu'une tolérance, avec un nombre maximal d'itérations au cas où ça diverge.

## Convergence

1. **Nécessaire et suffisant** : toutes les valeurs propres de $I-Q^{-1}A$ vérifient $\boxed{\lvert\lambda_i\rvert<1}$. La méthode converge alors vers $\bar x$ depuis **n'importe quel** départ $x^{(1)}$.
2. **Suffisant seulement** : $A$ est à **diagonale strictement dominante**, $\sum_{j\ne i}\lvert a_{ij}\rvert<\lvert a_{ii}\rvert$ pour tout $i=1,\dots,n$. Jacobi et Gauss-Seidel convergent.

> [!warning] Ne pas conclure trop vite
> Si la diagonale ne domine pas, on ne peut **rien** conclure : il faut calculer les valeurs propres. Essaie aussi de permuter les équations, ça suffit parfois à rendre la diagonale dominante.

## Exemples résolus

### Convergence de Jacobi (janv. 2018)

$A=\begin{pmatrix}1&-1\\a&3\end{pmatrix}$. Avec $Q=D$ : $I-D^{-1}A=\begin{pmatrix}0&1\\-\frac a3&0\end{pmatrix}$, donc $\lambda^2=-\frac a3$ et

$$\lvert\lambda\rvert=\sqrt{\lvert a\rvert/3}<1\iff\boxed{\lvert a\rvert<3}$$

Les valeurs propres sont complexes si $a>0$ : c'est bien le **module** qui compte.

Avec $a=1$, $b=(1;0)$, départ $x^{(1)}=(1;0)$ : $x^{(2)}=(1;-\frac13)$, puis $x^{(3)}=(\frac23;-\frac13)$.

### Convergence de Gauss-Seidel (TP3)

$A=\begin{pmatrix}1&2\\a&4\end{pmatrix}$. Avec $Q=L+D$ :

$$-(L+D)^{-1}U=\begin{pmatrix}0&-2\\0&\frac a2\end{pmatrix}\;\Rightarrow\;\lambda\in\{0;\tfrac a2\}\;\Rightarrow\;\boxed{\lvert a\rvert<2}$$

Pour $a=0{,}05$ et $b=(5;8{,}2)$, en partant de $x^{(1)}=(0{,}8;1{,}5)$ : $(2;2{,}025)\to(0{,}95;2{,}0381)\to(0{,}9238;2{,}0385)\to(0{,}9231;2{,}0385)$. C'est rapide, car $\lambda=0{,}025$.

L'exemple de janvier 2025 est traité dans [[Systèmes non linéaires#Exemple résolu - Newton avec Gauss-Seidel (janv. 2025)|Systèmes non linéaires]].

## Où relire

- remplissage : [[2017 - 2.Linear system.pdf#page=25|slide 2-25]] ; principe : [[2017 - 2.Linear system.pdf#page=26|slide 2-26]], [[2017 - 2.Linear system.pdf#page=27|slide 2-27]] ; Jacobi : [[2017 - 2.Linear system.pdf#page=28|slide 2-28]] ; Gauss-Seidel : [[2017 - 2.Linear system.pdf#page=30|slide 2-30]]
- relaxation : [[2017 - 2.Linear system.pdf#page=31|slide 2-31]] ; convergence : [[2017 - 2.Linear system.pdf#page=32|slide 2-32]]
- exercices : [[2016 - TP3 - Solution.pdf#page=1|TP3, question 1]]
