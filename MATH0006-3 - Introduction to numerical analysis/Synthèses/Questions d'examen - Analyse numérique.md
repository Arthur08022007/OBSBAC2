# Questions d'examen - Analyse numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Méthodes multipas, systèmes et raideur]]

Douze examens avec énoncé : 2015 à 2019 (janvier et août/septembre), janvier 2025, janvier 2026. Quatre questions par examen, la première étant de la théorie. Les réponses ci-dessous sont **recalculées** ; seuls 2025 et 2026 ont un barème officiel.

> [!warning] Le style a changé
> En 2025 et 2026, la question 1 est un **vrai ou faux justifié en 5 lignes maximum**, le simplexe a disparu (il n'est plus non plus dans les slides), et les équations différentielles sont apparues. Commence par ces deux examens, puis utilise les plus anciens comme exercices.

## Ce qui revient

Nombre d'examens, sur les douze, où le sujet apparaît :

| Sujet | 2015-2019 (10) | 2025 | 2026 | Note |
| --- | :-: | :-: | :-: | --- |
| LU, pivotage, conditionnement | **10** | ✓ | ✓ | [[Méthodes directes et factorisation LU\|LU]], [[Conditionnement et erreurs\|κ]] |
| valeurs propres | 7 | ✓ | ✓ | [[Valeurs propres et méthode de la puissance\|puissance]] |
| dérivation, Richardson | 6 | ✓ | ✓ | [[Dérivation numérique et Richardson\|Richardson]] |
| intégration, Romberg | 6 | ✓ | ✓ | [[Intégration numérique\|intégration]] |
| systèmes non linéaires | 5 | ✓ | ✓ | [[Systèmes non linéaires\|Newton]] |
| régression | 5 | ✓ | | [[Interpolation et régression\|régression]] |
| Jacobi, Gauss-Seidel | 5 | ✓ | | [[Méthodes itératives\|itératives]] |
| simplexe | 8 | | | *hors programme : plus dans les slides* |
| équations différentielles | 0 | | ✓ | [[Équations différentielles\|Euler]], [[Méthodes multipas, systèmes et raideur\|systèmes]] |

## Janvier 2026

[[2026 - Janv - Solution_Jean Putters.pdf#page=9|énoncé]] · [[2026 - Janv - Solution_Jean Putters.pdf#page=1|barème et copie à 37/39]]

**Q1 (9). Vrai ou faux.**
1. Stocker LU prend moins de place que $A^{-1}$ : faux en dense, vrai en creux, à justifier. → [[Méthodes directes et factorisation LU#Pourquoi LU et pas l'inverse ? (question de cours récurrente)|réponse]]
2. Départ parallèle au vecteur propre de plus petit module, donc pas de convergence : **faux**. → [[Valeurs propres et méthode de la puissance#Méthode de la puissance|réponse]]
3. Richardson supprime les arrondis : **faux**. → [[Dérivation numérique et Richardson#Extrapolation de Richardson|réponse]]

**Q2 (10). Euler explicite, implicite, stabilité** : $(0{,}2;1{,}054)$, puis $(0{,}182;1{,}036)$, puis stable. → [[Équations différentielles#Exemple résolu - janvier 2026, question 2|réponse]]

**Q3 (10). Énergie photovoltaïque** : 21,75 kWh en heures creuses, 8,42 kWh en heures pleines. → [[Intégration numérique#Exemple résolu - l'installation photovoltaïque (janv. 2026)|réponse]]

**Q4 (10). LU avec pivotage, $\kappa$, précision** : $x=(0{,}025;0{,}275;0{,}8)$, $\kappa=15$, borne 0,54. → [[Méthodes directes et factorisation LU#Exemple résolu - LU avec pivotage partiel (janv. 2026)|LU]], [[Conditionnement et erreurs#Exemple résolu - borne sur la précision (janv. 2026)|précision]]

## Janvier 2025

[[2025 - Janv - Solution_Gabriel K.pdf#page=7|énoncé]] · [[2025 - Janv - Solution_Gabriel K.pdf#page=1|barème et copie à 37/39]]

**Q1 (9). Vrai ou faux.** LU pour plusieurs $b$ : **vrai**, $\mathcal O(n^3)$ une fois puis $\mathcal O(n^2)$ par système. QR pour une valeur propre d'une grande matrice creuse : **faux**. Romberg plus précis que les trapèzes composites : **vrai**.

**Q2 (10). Newton avec Gauss-Seidel** : $(0{,}677;0{,}347;0{,}528)$. → [[Systèmes non linéaires#Exemple résolu - Newton avec Gauss-Seidel (janv. 2025)|réponse]]

**Q3 (10). Demi-vie d'un médicament** : 2,35 h. → [[Interpolation et régression#Exemple résolu - demi-vie d'un médicament (janv. 2025)|réponse]]

**Q4 (10). Formule pour $f''$ à 4 points** : ordre 2. → [[Dérivation numérique et Richardson#Exemple résolu - dérivée seconde avec quatre points (janv. 2025)|réponse]]

## 2015 à 2019 : réponses pour t'autocorriger

### Janvier 2019 · [[2019 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** pivotage partiel et complet ; principe de Richardson.
- **Q2** (a) Newton : $(-2;0)$ puis $(-10{,}39;0)$, ça diverge. (b) quasi-Newton : $x^{(2)}=(-2;0)$ et $A^{(2)}=\begin{pmatrix}0{,}432&0\\0&1\end{pmatrix}$. (c) → [[Systèmes non linéaires#Exemple résolu - bonne réécriture en point fixe (janv. 2019)|point fixe]].
- **Q3** on intègre $v^3$, **pas** $v$. Romberg avec $h=4,2,1$ : site 1 ≈ 809, site 2 ≈ 1077. Le **site 2** produit le plus.
- **Q4** $\lambda\approx0{,}856$. → [[Valeurs propres et méthode de la puissance#Puissance inverse avec LU (janv. 2019)|réponse]]

### Août 2019 · [[2019 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** coût de Jacobi et de Gauss-Seidel ; 3 plus grandes valeurs propres.
- **Q2** simplexe : à sauter.
- **Q3** degré 2. → [[Interpolation et régression#Exemple résolu - quel degré ? (août 2019)|réponse]]
- **Q4** → [[Dérivation numérique et Richardson#Exemple résolu - formule, ordre et Richardson (août 2019)|réponse]]

### Janvier 2018 · [[2018 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** 3 plus grandes valeurs propres ; principe de Romberg.
- **Q2** simplexe (le régime) : à sauter.
- **Q3** variances 7,44 ; 0,22 ; 0,206 ; 0,026. Le degré 2 n'apporte rien, on garde le **degré 1** : $0{,}8+1{,}9\,t$ avec $t$ en périodes de 30 jours, soit $190/30\approx6{,}3$ m³ par jour. (c) Soustraire à chaque hiver sa valeur initiale, puis faire une seule régression sur les deux séries.
- **Q4** $\lvert a\rvert<3$, puis $(1;-\frac13)$ et $(\frac23;-\frac13)$. → [[Méthodes itératives#Convergence de Jacobi (janv. 2018)|réponse]]

### Août 2018 · [[2018 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** itératif et matrices creuses ; résidu et précision.
- **Q2** simplexe : à sauter.
- **Q3** régression sur les logarithmes, pente $a\approx\mathbf{1{,}57}$.
- **Q4** $h=1$ : 1,5 ; $h=3$ : 1,333 ; $q=\frac13$, $k=2$, donc $f'(0)\approx\mathbf{1{,}521}$.

### Janvier 2017 · [[2017 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** LU contre inverse ; racines de Legendre.
- **Q2** simplexe : à sauter.
- **Q3** (a) $70/3\approx23{,}3$ m/s². (b) polynôme $(t-3)^2(at+b)$ : $200/9\approx22{,}2$ m/s².
- **Q4** $z^{(1)}=(1;\frac23;-\frac23)$, $z^{(2)}=(1;0{,}5625;-0{,}5625)$ ; mauvais départ : $(0;1;1)$.

### Septembre 2017 · [[2017 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** polynômes orthogonaux ; conditionnement.
- **Q2** $x=(0{,}5;0{,}5;-1{,}5;-0{,}5)$.
- **Q3** Lagrange donne $3-(x-3)^2$, dont l'intégrale de 0 à 5 vaut $\frac{10}3$. On extrapole hors de $[2,4]$ : peu fiable.
- **Q4** → [[Systèmes non linéaires#Exemple résolu - quasi-Newton (sept. 2017)|quasi-Newton]].

### Janvier 2016 · [[2016 - Janv - Enoncé.pdf#page=1|énoncé]] · [[2016 - Janv - Solution - 2.pdf#page=1|copie]]

- **Q1** pivotage partiel ; sommet ⇒ point extrême (simplexe, à sauter).
- **Q2** $U=\begin{pmatrix}1&2&4\\0&-6&-6\\0&0&-1\end{pmatrix}$, puis $(x,y,z)=(-1;0{,}5;2)$.
- **Q3** aire ≈ 0,1175. → [[Intégration numérique#Exemple résolu - l'aire entre deux courbes (janv. 2016)|réponse]]
- **Q4** $\lvert\lambda\rvert=\sqrt{2/3}<1$, donc ça converge ; itérés $(-1;\frac23)$ puis $(-\frac13;0)$.

### Août 2016 · [[2016 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** Newton ou quasi-Newton ; façons de résoudre un système linéaire.
- **Q2** pivot nul, il faut permuter les lignes 2 et 3. Itéré : $(0{,}5;-2{,}5;-2)$.
- **Q3** $h=0{,}4$ : 8,75 ; $h=0{,}1$ : 10 ; $q=\frac14$, $k=2$, donc $f'(0)\approx\mathbf{10{,}08}$. (b) Combiner par Taylor (ou dériver Lagrange) des points autour de 0,2 : 0 ; 0,1 et 0,4.
- **Q4** simplexe : à sauter.

### Janvier 2015 · [[2015 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** Romberg = Simpson ; Legendre.
- **Q2** variances 1,69 ; 0,175 ; 0,1125 ; 0 : **degré 1**, $y=16-1{,}1x$.
- **Q3** $U=\begin{pmatrix}1&-1&2\\0&1&5\\0&0&1\end{pmatrix}$ ; itérés $(1;1;0)$ puis $(10;7;-1)$, donc $\lambda\approx0{,}11$.
- **Q4** simplexe : à sauter.

### Août 2015 · [[2015 - Sept - Enoncé.pdf#page=1|énoncé]] · [[2015 - Sept - Solution.pdf#page=1|copie]]

- **Q1** borne sur $\lvert\lambda\rvert$ ; 5 plus grandes valeurs propres : puissance avec déflation, ou QR.
- **Q2** $\dfrac{f(x+2h)-f(x-h)}{3h}$, ordre 1 ; Richardson : $f'(0)\approx\mathbf{-0{,}5}$.
- **Q3** simplexe : à sauter.
- **Q4** $(1;-0{,}5)$ puis $(0{,}901;-0{,}449)$.

## Le formulaire 2026 : ce qu'il ne contient pas

[[2026 - Janv - Solution_Jean Putters.pdf#page=8|Le voir.]] Il donne Taylor, Lagrange, la variance, les différences centrées, Richardson, Newton-Cotes **simples**, Gauss-Legendre, les normes, $\kappa$, la forme générale des méthodes itératives, $A-\lambda_1v_1v_1^T$, la sécante, Newton, quasi-Newton, Euler, RK2, Adams d'ordre 2 et des polynômes orthogonaux (notés $q_i$, ce sont les $p_i$ des slides).

**À connaître par cœur :**

- **systèmes linéaires** : les coûts ; $\frac{\|\delta x\|}{\|x\|}\le\kappa\frac{\|\delta b\|}{\|b\|}$ ; $Q=D$ pour Jacobi, $Q=L+D$ pour Gauss-Seidel ; les conditions de convergence
- **valeurs propres** : la puissance normalisée, la puissance inverse, $\lambda\approx\frac{v^TAv}{v^Tv}$, l'algorithme QR
- **régression** : les **équations normales** (encore données en 2025), $a_i=\frac{\langle u,p_i\rangle}{\langle p_i,p_i\rangle}$, les lois à linéariser
- **non linéaire** : les ordres, la condition du point fixe et sa démonstration, Newton pour l'optimisation, la descente du gradient
- **dérivation** : comment construire une formule, $k=1$ ou $k=2$ dans Richardson
- **intégration** : les formules **composites**, l'erreur $-\frac{b-a}{12}h^2f''(\xi)$, le degré exact $2n+1$, le passage de $[-1,1]$ à $[a,b]$
- **équations différentielles** : le signe de $J$ (ou de $\operatorname{Re}\lambda_j$), $-2<hJ<0$, la récurrence de l'erreur globale, RK4, la réduction à l'ordre 1

## Erreurs repérées dans les documents

| Document | Problème |
| --- | --- |
| [[1.linear_2025.pdf#page=8\|Chapitre 1, slides 8 et 9]] | second membre faux après l'étape 2 : $\frac72$ et $\frac32$, pas $\frac52$ et $\frac92$. La bonne solution est $(-\frac32;\frac32;\frac72;-\frac{11}4)$ |
| [[1.linear_2025.pdf#page=34\|Chapitre 1, slide 34]] | accélération : $Q=L+\frac1\omega D$, pas $L+\omega D$ |
| [[4.NonLinearEq_2026.pdf#page=12\|Chapitre 4, slides 12]] et [[4.NonLinearEq_2026.pdf#page=27\|27]] | point fixe : $\lvert g'\rvert<1$ et $\lVert J\rVert<1$, pas $\le1$ |
| [[5.derivatives_2023.pdf#page=8\|Chapitre 5, slide 8]] | avec un pas divisé par 10 : $\frac{10g_{h/10}-g_h}9$ ; la slide oublie de diviser par 9 |
| [[7.ode.pdf#page=10\|Chapitre 7, slide 10]] | développement de Taylor : c'est $\bar x_{i+1}$ à gauche, pas $\bar x_{i-1}$ |
| [[7.ode.pdf#page=18\|Chapitre 7, slide 18]] | RK2 : c'est $\bar x_{i+1}$ à gauche, pas $\bar x_i$ |
| Synthèse 2022 | erreur de Simpson composite : $\frac1{180}$, pas $\frac1{90}$ ; puissance : il faut $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert$ **strictement** |
| [[2016 - Janv - Solution - 1.pdf#page=1\|Janvier 2016, solution 1]] | $F_1(1;1;1)$ vaut $1+2-4=-1$, pas $-2$ ; la solution 2 est juste |
| Copie de janvier 2026, Q3 | 20 h remplacé par 21 h : 8,42 kWh, pas 8,67 |

## Autres corrections disponibles

Le dossier « Correction Dawid » couvre 2012 à 2022, mais **sans énoncés** pour 2012-2014 et 2020-2022. Les thèmes sont les mêmes, simplexe compris jusqu'en janvier 2022 : saute ces questions-là.
