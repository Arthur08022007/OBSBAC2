# MATH0006-3 - Introduction to numerical analysis

Retour à [[Cours du Q1]]

Prof. Q. Louveaux · 5 crédits · examen écrit de 4 questions, formulaire fourni, calculatrice non connectée autorisée, réponses en français ou en anglais.

## Le fil du cours

Un ordinateur ne sait faire que des additions et des multiplications, avec un nombre fini de chiffres. Tout le cours consiste à **ramener un problème difficile à des problèmes linéaires**, puis à se demander deux choses : à quelle vitesse ça converge, et combien de chiffres sont fiables.

**Chapitre 1 - Systèmes linéaires**

1. [[1.1 - Méthodes directes et factorisation LU|Méthodes directes et factorisation LU]] : Gauss, LU, pivotage ⭐
2. [[1.2 - Conditionnement et erreurs|Conditionnement et erreurs]] : normes, $\kappa(A)$, arrondis ⭐
3. [[1.3 - Méthodes itératives|Méthodes itératives]] : Jacobi, Gauss-Seidel, convergence ⭐

**Chapitre 2 - Valeurs propres**

4. [[2.1 - Valeurs propres et méthode de la puissance|Valeurs propres et méthode de la puissance]] : puissance, inverse, déflation, QR ⭐

**Chapitre 3 - Régression**

5. [[3.1 - Interpolation et régression|Interpolation et régression]] : moindres carrés, polynômes orthogonaux, choix du degré ⭐

**Chapitre 4 - Équations non linéaires**

6. [[4.1 - Équations non linéaires|Équations non linéaires]] : bissection, point fixe, sécante, Newton (sert de base au suivant)
7. [[4.2 - Systèmes non linéaires|Systèmes non linéaires]] : point fixe, Newton, optimisation, descente du gradient ⭐

**Chapitre 5 - Dérivation numérique**

8. [[5.1 - Dérivation numérique et Richardson|Dérivation numérique et Richardson]] : construire une formule, ordre, extrapolation ⭐

**Chapitre 6 - Intégration numérique**

9. [[6.1 - Intégration numérique|Intégration numérique]] : trapèzes, Simpson, Romberg, Gauss-Legendre ⭐

**Chapitre 7 - Équations différentielles**

10. [[7.1 - Équations différentielles|Équations différentielles]] : stabilité, Euler, Taylor, Runge-Kutta ⭐
11. [[7.2 - Méthodes multipas, systèmes et raideur|Méthodes multipas, systèmes et raideur]] : pas adaptatif, Adams, systèmes, problèmes raides ⭐

⭐ = tombé en 2025 ou en 2026, janvier ou août.

**Pour réviser** : [[Questions d'examen - Analyse numérique]], avec les énoncés et solutions officielles de 2021 à 2026, et ce que le formulaire ne donne pas.

**Pour résoudre un exercice** : [[Procédure de résolution - Analyse numérique]], un graphe qui mène de l'énoncé à la bonne méthode, puis une fiche par type d'exercice.

## Formulaire

[[Formulaire - Analyse numérique]] : le formulaire de l'examen de janvier 2019, retranscrit, avec la page originale. Le plus récent est celui de [[2026 - Janv - Enoncé.pdf#page=2|janvier 2026]].

[[À connaître par cœur - Analyse numérique]] : toutes les formules importantes que le formulaire d'examen **ne donne pas**, chapitre par chapitre.

> [!note] Ce qui a changé avec les nouveaux slides
> L'**optimisation linéaire (simplexe) a disparu**. Les **équations différentielles** ont maintenant leurs slides, et la méthode **QR**, l'**optimisation par Newton** et la **descente du gradient** sont apparues. Les TP disponibles datent encore de 2016-2017 : saute les TP4 et TP5 (simplexe).

## Les ordres de convergence

**Méthodes itératives**, $e_{n+1}\approx Ce_n^p$ avec $e_n:=\lvert x_n-\bar x\rvert$ :

| Méthode | $p$ |
| --- | :-: |
| bissection, point fixe, puissance, Jacobi, Gauss-Seidel | 1 |
| sécante | 1,618 |
| Müller | 1,84 |
| Newton | 2 |

**Méthodes à pas $h$**, erreur en $\mathcal O(h^k)$ :

| Méthode | $k$ |
| --- | :-: |
| différence avant, Euler | 1 |
| différence centrée, trapèzes composites, RK2, Adams d'ordre 2 | 2 |
| Adams d'ordre 3 | 3 |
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
| factoriser LU une fois, réutiliser souvent | systèmes, puissance inverse, Newton |
| Lagrange pour fabriquer une formule | dérivation, intégration, Adams |
| Taylor pour trouver l'ordre | Newton, dérivation, Euler, Runge-Kutta |
| Richardson | dérivées, trapèzes (Romberg) |
| $\lvert\lambda\rvert<1$ ou $\lvert g'\rvert<1$ | Jacobi, Gauss-Seidel, point fixe, stabilité d'Euler |
| linéariser | logarithmes en régression, jacobienne en non linéaire |
| Newton à l'intérieur d'une autre méthode | optimisation, Euler implicite |
| les valeurs propres | convergence des itératives, stabilité des systèmes différentiels, minimum d'une fonction |

## Notations à surveiller

Les notes suivent la **notation des slides**. Ce qui peut prêter à confusion :

- $\bar x$ : la solution **exacte** dans les chapitres 1 et 4 ; mais pour les équations différentielles, $\bar x_i$ est la valeur **approchée**.
- $p_i$ : polynômes orthogonaux ; $q_k$ : polynôme de régression de degré $k$. Le formulaire note les polynômes orthogonaux $q_i$.
- Itérations : départ au numéro **1**, sauf pour la puissance ($w^{(0)}$), QR ($A_0$) et les équations différentielles ($\bar x_0$).
- Newton : les slides résolvent avec $+F$, puis soustraient $\underline\Delta_k$.
- $J$ : jacobienne de $G$ (point fixe) ou de $f$ (équations différentielles) ; celle de $F$ s'écrit $\frac{\partial F(\underline x)}{\partial\underline x}$.
- $F$ : un vecteur dans les systèmes, mais un **nombre** en optimisation.
- $Q$ : matrice d'itération (Jacobi, Gauss-Seidel) **ou** matrice orthogonale de QR ; $q$ : rapport des pas **ou** polynôme dans Gauss-Legendre.
- $L$ : triangle strict de $A=L+D+U$, facteur de $A=LU$, **ou** constante de Lipschitz.
- $K_i$ de Runge-Kutta 4 : $h$ est déjà dedans.

## Supports

| Chapitre | Slides | TP : énoncé | TP : corrigé |
| --- | --- | --- | --- |
| 1 | [[1.linear_2025.pdf#page=1\|2025]] | [[2017 - TP2 - Enoncé.pdf#page=1\|TP2]], [[2017 - TP3 - Enoncé.pdf#page=1\|TP3]] | [[2016 - TP2 - Solution.pdf#page=1\|TP2]], [[2016 - TP3 - Solution.pdf#page=1\|TP3]] |
| 2 | [[2.eigenvalues_2022.pdf#page=1\|2022]] | [[2017 - TP3 - Enoncé.pdf#page=1\|TP3]] | [[2016 - TP3 - Solution.pdf#page=1\|TP3]] |
| 3 | [[3.Regression_2025.pdf#page=1\|2025]] | [[2017 - TP1 - Enoncé.pdf#page=1\|TP1]] | |
| 4 | [[4.NonLinearEq_2026.pdf#page=1\|2026]] | [[2017 - TP6 - Enoncé.pdf#page=1\|TP6]] | [[2016 - TP6 - Solution.pdf#page=1\|TP6]] |
| 5 | [[5.derivatives_2023.pdf#page=1\|2023]] | [[2017 - TP7 - Enoncé.pdf#page=1\|TP7]] | [[2016 - TP7 - Solution.pdf#page=1\|TP7]] |
| 6 | [[6.integration_2018.pdf#page=1\|2018]] | [[2017 - TP8 - Enoncé.pdf#page=1\|TP8]] | [[2016 - TP8 - Solution.pdf#page=1\|TP8]] |
| 7 | [[7.ode.pdf#page=1\|ouvrir]] | | |

Synthèses d'autres étudiants : [[MATH0006-3 - Introduction to numerical analysis/support de cours/Synthèses pdf/2022 - Synthèse-1.pdf#page=1|2022]] · [[2025 - Synthèse_méthodes.pdf#page=1|2025, coûts des méthodes]]
