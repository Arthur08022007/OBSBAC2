# MATH0006-3 - Introduction to numerical analysis

Retour à [[Cours du Q1]]

Prof. Q. Louveaux · 5 crédits · examen écrit de 4 questions, formulaire fourni, calculatrice non connectée autorisée, réponses en français ou en anglais.

## Le fil du cours

Un ordinateur ne sait faire que des additions et des multiplications, avec un nombre fini de chiffres. Tout le cours consiste à **ramener un problème difficile à des problèmes linéaires**, puis à se demander deux choses : à quelle vitesse ça converge, et combien de chiffres sont fiables.

**Chapitre 1 - Interpolation et régression**

1. [[Interpolation et régression]] : Lagrange, moindres carrés, polynômes orthogonaux ⭐

**Chapitre 2 - Systèmes linéaires**

2. [[Méthodes directes et factorisation LU]] : Gauss, LU, pivotage ⭐
3. [[Conditionnement et erreurs]] : normes, $\kappa(A)$, résidu ⭐
4. [[Méthodes itératives]] : Jacobi, Gauss-Seidel, convergence ⭐

**Chapitre 3 - Valeurs propres**

5. [[Valeurs propres et méthode de la puissance]] : puissance, inverse, déflation, QR ⭐

**Chapitre 4 - Optimisation linéaire**

6. [[Optimisation linéaire et simplexe]] : forme standard, tableau, phase I (absent des examens 2025 et 2026)

**Chapitre 5 - Systèmes non linéaires**

7. [[Systèmes non linéaires]] : Newton, Broyden, point fixe ⭐

**Chapitre 6 - Dérivation numérique**

8. [[Dérivation numérique et Richardson]] : construire une formule, ordre, extrapolation ⭐

**Chapitre 7 - Intégration numérique**

9. [[Intégration numérique]] : trapèzes, Simpson, Romberg, Gauss-Legendre ⭐

**Chapitre 8 - Équations différentielles**

10. [[Équations différentielles]] : Euler, Runge-Kutta, Adams, stabilité ⭐

⭐ = tombé en janvier 2025 ou en janvier 2026.

**Pour réviser** : [[Questions d'examen - Analyse numérique]], avec les réponses de 12 examens et ce que le formulaire ne donne pas.

## Formulaire

[[Formulaire - Analyse numérique]] : le formulaire de l'examen de janvier 2019, retranscrit, avec la page originale.

> [!warning] Des slides de 2017
> Les slides disponibles datent de 2012 à 2017, et le programme a bougé depuis : les équations différentielles et la méthode QR n'y figurent pas, et le simplexe semble avoir disparu. À comparer avec les slides de cette année.

## Les ordres de convergence

**Méthodes itératives**, $e_{n+1}\approx Ce_n^p$ avec $e_n:=\lvert x_n-\bar x\rvert$ :

| Méthode | $p$ |
| --- | :-: |
| bissection, point fixe, puissance, Jacobi, Gauss-Seidel | 1 |
| sécante | 1,618 |
| Newton | 2 |

**Méthodes à pas $h$**, erreur en $\mathcal O(h^k)$ :

| Méthode | $k$ |
| --- | :-: |
| différence avant, Euler | 1 |
| différence centrée, trapèzes composites, RK2, Adams d'ordre 2 | 2 |
| Simpson composite, RK4 | 4 |

Ces deux « ordres » sont des notions différentes : ne les mélange pas.

## Les coûts

| Opération, matrice pleine $n\times n$ | Coût |
| --- | :-: |
| système triangulaire, produit matrice-vecteur | $\mathcal O(n^2)$ |
| factorisation LU | $\frac23n^3$ |
| une itération de Jacobi, de Gauss-Seidel ou de la puissance | $\mathcal O(n^2)$ |
| une itération de la méthode QR | $\mathcal O(n^3)$ |

Sur une matrice creuse, un produit matrice-vecteur ne coûte que le nombre d'éléments non nuls.

## Les mêmes idées, d'un chapitre à l'autre

| Idée | Où elle revient |
| --- | --- |
| factoriser LU une fois, réutiliser souvent | systèmes, puissance inverse, simplexe, Newton |
| Lagrange pour fabriquer une formule | dérivation, intégration |
| Taylor pour trouver l'ordre | Newton, dérivation, Euler |
| Richardson | dérivées, trapèzes (Romberg) |
| $\lvert\lambda\rvert<1$ ou $\lvert g'\rvert<1$ | Jacobi, Gauss-Seidel, point fixe, stabilité d'Euler |
| linéariser | logarithmes en régression, jacobienne en non linéaire |

## Notations à surveiller

Les notes suivent la **notation des slides**. Ce qui peut prêter à confusion :

- $\bar x$ : la solution **exacte** dans les slides ; mais dans le formulaire des équations différentielles, $\bar x_i$ est la valeur **approchée**.
- $p_i$ : polynômes orthogonaux ; $q_k$ : polynôme de régression de degré $k$. Le formulaire note les polynômes orthogonaux $q_i$.
- Itérations : $x^{(k)}$ pour les systèmes linéaires et quasi-Newton, $\underline x_k$ pour Newton et le point fixe. Départ au numéro **1**, sauf pour la puissance ($w^{(0)}$).
- Newton : les slides résolvent avec $+F$ puis soustraient $\underline\Delta_k$.
- $J(\underline x)$ : jacobienne de $G$ (point fixe) ; celle de $F$ s'écrit $\frac{\partial F(\underline x)}{\partial\underline x}$.
- $B$ : ensemble des indices de base **ou** matrice de base $A_B$.
- $k$ : numéro d'itération **ou** ordre de la méthode dans Richardson ; $q$ : rapport des pas **ou** polynôme dans Gauss-Legendre ; $Q$ : matrice d'itération **ou** matrice orthogonale de QR.
- $h$ : distance entre deux points voisins dans les formules composites.

## Supports

| Chapitre | Slides | TP : énoncé | TP : corrigé |
| --- | --- | --- | --- |
| 1 | [[2017 - 1.Introduction.pdf#page=1\|ouvrir]] | [[2017 - TP1 - Enoncé.pdf#page=1\|TP1]] | |
| 2 | [[2017 - 2.Linear system.pdf#page=1\|ouvrir]] | [[2017 - TP2 - Enoncé.pdf#page=1\|TP2]], [[2017 - TP3 - Enoncé.pdf#page=1\|TP3]] | [[2016 - TP2 - Solution.pdf#page=1\|TP2]], [[2016 - TP3 - Solution.pdf#page=1\|TP3]] |
| 3 | [[2017 - 3.Eigenvalue.pdf#page=1\|ouvrir]] | [[2017 - TP3 - Enoncé.pdf#page=1\|TP3]] | [[2016 - TP3 - Solution.pdf#page=1\|TP3]] |
| 4 | [[2017 - 4.Linear optimization.pdf#page=1\|ouvrir]] | [[2017 - TP4 - Enoncé.pdf#page=1\|TP4]], [[2017 - TP5 - Enoncé.pdf#page=1\|TP5]] | [[2016 - TP4 - Solution.pdf#page=1\|TP4]], [[2016 - TP5 - Solution.pdf#page=1\|TP5]] |
| 5 | [[2017 - 5.Non linear system.pdf#page=1\|ouvrir]] | [[2017 - TP6 - Enoncé.pdf#page=1\|TP6]] | [[2016 - TP6 - Solution.pdf#page=1\|TP6]] |
| 6 | [[2017 - 6.Derivative.pdf#page=1\|ouvrir]] | [[2017 - TP7 - Enoncé.pdf#page=1\|TP7]] | [[2016 - TP7 - Solution.pdf#page=1\|TP7]] |
| 7 | [[2017 - 7.Integration.pdf#page=1\|ouvrir]] | [[2017 - TP8 - Enoncé.pdf#page=1\|TP8]] | [[2016 - TP8 - Solution.pdf#page=1\|TP8]] |
| 8 | | | |

Synthèses d'autres étudiants : [[2022 - Synthèse-1.pdf#page=1|2022]] · [[2025 - Synthèse_méthodes.pdf#page=1|2025, coûts des méthodes]]
