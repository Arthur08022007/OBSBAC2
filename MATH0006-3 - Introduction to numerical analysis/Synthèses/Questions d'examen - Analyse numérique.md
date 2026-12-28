# Questions d'examen - Analyse numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[7.2 - Méthodes multipas, systèmes et raideur|Méthodes multipas, systèmes et raideur]]

Les examens de 2021 à 2026 viennent d'eCampus, avec les **solutions officielles** du prof. Quatre questions par examen, la première étant de la théorie. Les énoncés de 2015 à 2019 ne sont plus dans le dossier : leurs réponses ci-dessous sont **recalculées**, et restent comme aide-mémoire.

> [!warning] Dans quel ordre s'entraîner ?
> Commence par 2025 et 2026, les plus proches du programme actuel. La question 1 est toujours un **vrai ou faux justifié**. De 2021 à 2024, saute les questions de simplexe, qui n'est plus au programme.

## Énoncés et solutions officielles

| Année | Janvier | Août |
| --- | --- | --- |
| 2026 | [[2026 - Janv - Enoncé.pdf#page=4\|énoncé]] · [[2020-2026 - Solutions.pdf#page=6\|solution]] | [[2026 - Août - Enoncé.pdf#page=4\|énoncé]] · [[2020-2026 - Solutions.pdf#page=7\|solution]] |
| 2025 | [[2025 - Janv - Enoncé.pdf#page=4\|énoncé]] · [[2020-2026 - Solutions.pdf#page=5\|solution]] | [[2025 - Août - Enoncé.pdf#page=4\|énoncé]] · [[2020-2026 - Solutions.pdf#page=5\|solution]] |
| 2024 | [[2024 - Janv - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=4\|solution]] | [[2024 - Août - Enoncé.pdf#page=3\|énoncé]] · [[2020-2026 - Solutions.pdf#page=4\|solution]] |
| 2023 | [[2023 - Janv - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=3\|solution]] | [[2023 - Août - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=3\|solution]] |
| 2022 | [[2022 - Janv - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=2\|solution]] | [[2022 - Août - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=2\|solution]] |
| 2021 | [[2021 - Janv - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=1\|solution]] | [[2021 - Août - Enoncé.pdf#page=1\|énoncé]] · [[2020-2026 - Solutions.pdf#page=1\|solution]] |

Le fichier de solutions couvre aussi janvier et août 2020, sans énoncés. Il donne les résultats, pas les calculs. Il signale les questions qui ne sont plus au programme.

## Ce qui revient

Sur les 12 sessions de 2021 à 2026 : nombre de sessions avec un **exercice** (questions 2 à 4), puis avec le sujet **n'importe où**, vrai ou faux compris.

| Sujet | Exercice | Au total | Notes |
| --- | :-: | :-: | --- |
| LU, pivotage, conditionnement | **8** | 11 | [[1.1 - Méthodes directes et factorisation LU\|LU]], [[1.2 - Conditionnement et erreurs\|κ]] |
| dérivation, Richardson | **7** | 10 | [[5.1 - Dérivation numérique et Richardson\|Richardson]] |
| régression, ordre de convergence | **6** | 10 | [[3.1 - Interpolation et régression\|régression]] |
| valeurs propres | 5 | 11 | [[2.1 - Valeurs propres et méthode de la puissance\|puissance]] |
| systèmes non linéaires | 5 | 8 | [[4.2 - Systèmes non linéaires\|Newton]] |
| intégration, Romberg | 4 | 10 | [[6.1 - Intégration numérique\|intégration]] |
| Gauss-Seidel | 4 | 6 | [[1.3 - Méthodes itératives\|itératives]] |
| équations différentielles | 2 | 2 | [[7.1 - Équations différentielles\|Euler]] : **aux deux sessions de 2026** |
| simplexe | 4 | 7 | *plus au programme* |

Un même exercice compte souvent dans plusieurs lignes : LU puis puissance inverse, Newton avec Gauss-Seidel, Newton dans Euler implicite.

## Août 2026

[[2026 - Août - Enoncé.pdf#page=4|août 2026]] · [[2020-2026 - Solutions.pdf#page=7|solutions officielles]]

**Q1. Vrai ou faux.** Valeurs propres $<1$ : **faux** ; centrée moins sensible aux arrondis : **vrai** ; Romberg le plus précis avec 3 évaluations : **faux**, c'est Gauss-Legendre.

**Q2. Stabilité et Euler explicite** : stable pour $x<0$. → [[7.1 - Équations différentielles#Exemple résolu - région de stabilité (août 2026, question 2)|réponse]]

**Q3. Gauss-Seidel** : $\lvert a\rvert>\frac14$ → [[1.3 - Méthodes itératives#Convergence de Gauss-Seidel, avec un paramètre (août 2026)|réponse]], puis dans Newton → [[4.2 - Systèmes non linéaires#Exemple résolu - deux itérations de Gauss-Seidel dans Newton (août 2026)|réponse]]

**Q4. Hauteur d'une balle** : degré 2. → [[3.1 - Interpolation et régression#Même exercice, quatre fois depuis 2021|réponse]]

## Janvier 2026

[[2026 - Janv - Enoncé.pdf#page=4|énoncé]] · [[2020-2026 - Solutions.pdf#page=6|solutions officielles]]

**Q1 (9). Vrai ou faux.**
1. Stocker LU prend moins de place que $A^{-1}$ : faux en dense, vrai en creux, à justifier. → [[1.1 - Méthodes directes et factorisation LU#Pourquoi LU et pas l'inverse ? (question de cours récurrente)|réponse]]
2. Départ parallèle au vecteur propre de plus petit module, donc pas de convergence : **faux**. → [[2.1 - Valeurs propres et méthode de la puissance#Méthode de la puissance|réponse]]
3. Richardson supprime les arrondis : **faux**. → [[5.1 - Dérivation numérique et Richardson#Extrapolation de Richardson|réponse]]

**Q2 (10). Euler explicite, implicite, stabilité** : $(0{,}2;1{,}054)$, puis $(0{,}182;1{,}036)$, puis stable. → [[7.1 - Équations différentielles#Exemple résolu - janvier 2026, question 2|réponse]]

**Q3 (10). Énergie photovoltaïque** : 21,75 kWh en heures creuses, 8,42 kWh en heures pleines. → [[6.1 - Intégration numérique#Exemple résolu - l'installation photovoltaïque (janv. 2026)|réponse]]

**Q4 (10). LU avec pivotage, $\kappa$, précision** : $x=(0{,}025;0{,}275;0{,}8)$, $\kappa=15$, borne 0,54. → [[1.1 - Méthodes directes et factorisation LU#Exemple résolu - LU avec pivotage partiel (janv. 2026)|LU]], [[1.2 - Conditionnement et erreurs#Exemple résolu - borne sur la précision (janv. 2026)|précision]]

## Janvier 2025

[[2025 - Janv - Enoncé.pdf#page=4|énoncé]] · [[2020-2026 - Solutions.pdf#page=5|solutions officielles]]

**Q1 (9). Vrai ou faux.** LU pour plusieurs $b$ : **vrai**, $\mathcal O(n^3)$ une fois puis $\mathcal O(n^2)$ par système. QR pour une valeur propre d'une grande matrice creuse : **faux**. Romberg plus précis que les trapèzes composites : **vrai**.

**Q2 (10). Newton avec Gauss-Seidel** : $(0{,}677;0{,}347;0{,}528)$. → [[4.2 - Systèmes non linéaires#Exemple résolu - Newton avec Gauss-Seidel (janv. 2025)|réponse]]

**Q3 (10). Demi-vie d'un médicament** : 2,35 h. → [[3.1 - Interpolation et régression#Exemple résolu - demi-vie d'un médicament (janv. 2025)|réponse]]

**Q4 (10). Formule pour $f''$ à 4 points** : ordre 2. → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - dérivée seconde avec quatre points (janv. 2025)|réponse]]

## Août 2025

[[2025 - Août - Enoncé.pdf#page=4|août 2025]] · [[2020-2026 - Solutions.pdf#page=5|solutions officielles]]

**Q1. Vrai ou faux.** Variance qui diminue avec un point de plus : **faux** ; pivotage partiel : **vrai** ; Richardson avec de grands pas : **vrai**.

**Q2. Coefficient de Fourier** : $a\approx5{,}07$. → [[6.1 - Intégration numérique#Exemple résolu - données irrégulières et cosinus (août 2025)|réponse]]

**Q3. LU, puissance inverse, décalage** : $\lambda\approx-0{,}21$, $m\approx-0{,}9$. → [[2.1 - Valeurs propres et méthode de la puissance#Puissance inverse et décalage (août 2025)|réponse]]

**Q4. Population** : degré 2, $P''\approx14{,}3$ habitants/an². → [[3.1 - Interpolation et régression#Même exercice, quatre fois depuis 2021|réponse]]

## 2021 à 2024

*Les questions de théorie sont traitées dans la section « Vrai ou faux déjà posés » de chaque note.*

### Août 2024 · [[2024 - Août - Enoncé.pdf#page=3|août 2024]]

- **Q1** $\kappa$ et arrondis : faux ; puissance et matrice creuse : vrai ; overfitting : faux.
- **Q2** simplexe : à sauter.
- **Q3** Newton et point fixe. → [[4.2 - Systèmes non linéaires#Exemple résolu - Newton et point fixe (août 2024)|réponse]]
- **Q4** volume $\approx64{,}8$. → [[6.1 - Intégration numérique#Exemple résolu - Romberg à 5 points (août 2024, janv. 2023)|réponse]]

### Janvier 2024 · [[2024 - Janv - Enoncé.pdf#page=1|janv. 2024]]

- **Q1** bissection en dimension $n$ : impossible, vrai ; un million d'équations : vrai si creuse ; (iii) simplexe, à sauter.
- **Q2** degré 2, $P'(2022)=-8{,}5$ TWh/an. → [[3.1 - Interpolation et régression#Même exercice, quatre fois depuis 2021|réponse]]
- **Q3** volant d'inertie, 3159 W. → [[5.1 - Dérivation numérique et Richardson#Pour t'entraîner|réponse]]
- **Q4** $x=(0{,}1;0{,}2;0)$ → [[1.1 - Méthodes directes et factorisation LU#Exemple résolu - un pivot nul en chemin (janv. 2024)|LU]], borne 0,377 → [[1.2 - Conditionnement et erreurs#Même question en janvier 2024|précision]]

### Août 2023 · [[2023 - Août - Enoncé.pdf#page=1|août 2023]]

- **Q1** Legendre : vrai ; puissance et matrice creuse : vrai ; (iii) simplexe, à sauter.
- **Q2** dérivée seconde du bénéfice : $-10$. → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - dérivée seconde au bord (janv. 2021, août 2021, août 2023)|réponse]]
- **Q3** Gauss-Seidel diverge. → [[1.3 - Méthodes itératives#Un cas qui diverge (août 2023)|réponse]]
- **Q4** simplexe, à sauter, sauf (a) comme exercice de LU : $L=\begin{pmatrix}1&0&0\\2&1&0\\0&1&1\end{pmatrix}$, $U=\begin{pmatrix}1&-1&0\\0&1&1\\0&0&1\end{pmatrix}$.

### Janvier 2023 · [[2023 - Janv - Enoncé.pdf#page=1|janv. 2023]]

- **Q1** (i) simplexe, à sauter ; substitution arrière négligeable : vrai ; quasi-Newton : les deux réponses sont acceptées.
- **Q2** puissance inverse : $\lambda\approx-0{,}264$.
- **Q3** énergie d'un panneau : 2829 Wh. → [[6.1 - Intégration numérique#Exemple résolu - Romberg à 5 points (août 2024, janv. 2023)|réponse]]
- **Q4** ordre $\approx2$. → [[3.1 - Interpolation et régression#Pour t'entraîner|réponse]]

### Août 2022 · [[2022 - Août - Enoncé.pdf#page=1|août 2022]]

- **Q1** LU contre inverse : dépend de la matrice ; variance et degré : vrai ; Romberg = Simpson : vrai.
- **Q2** plus grande valeur singulière : 4,1. → [[2.1 - Valeurs propres et méthode de la puissance#Plus grande valeur singulière (août 2022)|réponse]]
- **Q3** simplexe : à sauter.
- **Q4** $f''(0)\approx1{,}753$. → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - points en progression géométrique (août 2022)|réponse]]

### Janvier 2022 · [[2022 - Janv - Enoncé.pdf#page=1|janv. 2022]]

- **Q1** base orthogonale et nouveau point, degré $2n$, diagonale dominante : trois fois **faux**.
- **Q2** vitesse GPS : 11,008 m/s. → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - vitesse au dernier point (janv. 2022)|réponse]]
- **Q3** simplexe : à sauter.
- **Q4** $L=\begin{pmatrix}1&0&0\\2&1&0\\0&1&1\end{pmatrix}$, $U=\begin{pmatrix}1&2&0\\0&-1&-1\\0&0&1\end{pmatrix}$, puis $z^{(1)}=(1;0;0)$.

### Août 2021 · [[2021 - Août - Enoncé.pdf#page=1|août 2021]]

- **Q1** cinq affirmations, trois au choix. (ii) et (iv) portent sur le simplexe.
- **Q2** LU, Newton, quasi-Newton. → [[4.2 - Systèmes non linéaires#Exemple résolu - Newton puis quasi-Newton (août 2021)|réponse]]
- **Q3** (a) degré 1 sur 4 points, (b) degré 2 sur 5 points, (c) 0,0035 par an². → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - dérivée seconde au bord (janv. 2021, août 2021, août 2023)|réponse]]

### Janvier 2021 · [[2021 - Janv - Enoncé.pdf#page=1|janv. 2021]]

- **Q1** cinq vrai ou faux, sans corrigé officiel : mes réponses sont dans les notes.
- **Q2** puissance inverse, avec LU puis avec Gauss-Seidel : $\lambda\approx0{,}474$ et $0{,}472$.
- **Q3** cas de covid : $-28{,}5$. → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - dérivée seconde au bord (janv. 2021, août 2021, août 2023)|réponse]]

## 2015 à 2019 : réponses pour t'autocorriger

### Janvier 2019

- **Q1** pivotage partiel et complet ; principe de Richardson.
- **Q2** (a) Newton : $(-2;0)$ puis $(-10{,}39;0)$, ça diverge. (b) quasi-Newton : $x^{(2)}=(-2;0)$ et $A^{(2)}=\begin{pmatrix}0{,}432&0\\0&1\end{pmatrix}$. (c) → [[4.2 - Systèmes non linéaires#Exemple résolu - bonne réécriture en point fixe (janv. 2019)|point fixe]].
- **Q3** on intègre $v^3$, **pas** $v$. Romberg avec $h=4,2,1$ : site 1 ≈ 809, site 2 ≈ 1077. Le **site 2** produit le plus.
- **Q4** $\lambda\approx0{,}856$. → [[2.1 - Valeurs propres et méthode de la puissance#Puissance inverse avec LU (janv. 2019)|réponse]]

### Août 2019

- **Q1** coût de Jacobi et de Gauss-Seidel ; 3 plus grandes valeurs propres.
- **Q2** simplexe : à sauter.
- **Q3** degré 2. → [[3.1 - Interpolation et régression#Exemple résolu - quel degré ? (août 2019)|réponse]]
- **Q4** → [[5.1 - Dérivation numérique et Richardson#Exemple résolu - formule, ordre et Richardson (août 2019)|réponse]]

### Janvier 2018

- **Q1** 3 plus grandes valeurs propres ; principe de Romberg.
- **Q2** simplexe (le régime) : à sauter.
- **Q3** variances 7,44 ; 0,22 ; 0,206 ; 0,026. Le degré 2 n'apporte rien, on garde le **degré 1** : $0{,}8+1{,}9\,t$ avec $t$ en périodes de 30 jours, soit $190/30\approx6{,}3$ m³ par jour. (c) Soustraire à chaque hiver sa valeur initiale, puis faire une seule régression sur les deux séries.
- **Q4** $\lvert a\rvert<3$, puis $(1;-\frac13)$ et $(\frac23;-\frac13)$. → [[1.3 - Méthodes itératives#Convergence de Jacobi (janv. 2018)|réponse]]

### Août 2018

- **Q1** itératif et matrices creuses ; résidu et précision.
- **Q2** simplexe : à sauter.
- **Q3** régression sur les logarithmes, pente $a\approx\mathbf{1{,}57}$.
- **Q4** $h=1$ : 1,5 ; $h=3$ : 1,333 ; $q=\frac13$, $k=2$, donc $f'(0)\approx\mathbf{1{,}521}$.

### Janvier 2017

- **Q1** LU contre inverse ; racines de Legendre.
- **Q2** simplexe : à sauter.
- **Q3** (a) $70/3\approx23{,}3$ m/s². (b) polynôme $(t-3)^2(at+b)$ : $200/9\approx22{,}2$ m/s².
- **Q4** $z^{(1)}=(1;\frac23;-\frac23)$, $z^{(2)}=(1;0{,}5625;-0{,}5625)$ ; mauvais départ : $(0;1;1)$.

### Septembre 2017

- **Q1** polynômes orthogonaux ; conditionnement.
- **Q2** $x=(0{,}5;0{,}5;-1{,}5;-0{,}5)$.
- **Q3** Lagrange donne $3-(x-3)^2$, dont l'intégrale de 0 à 5 vaut $\frac{10}3$. On extrapole hors de $[2,4]$ : peu fiable.
- **Q4** → [[4.2 - Systèmes non linéaires#Exemple résolu - quasi-Newton (sept. 2017)|quasi-Newton]].

### Janvier 2016

- **Q1** pivotage partiel ; sommet ⇒ point extrême (simplexe, à sauter).
- **Q2** $U=\begin{pmatrix}1&2&4\\0&-6&-6\\0&0&-1\end{pmatrix}$, puis $(x,y,z)=(-1;0{,}5;2)$.
- **Q3** aire ≈ 0,1175. → [[6.1 - Intégration numérique#Exemple résolu - l'aire entre deux courbes (janv. 2016)|réponse]]
- **Q4** $\lvert\lambda\rvert=\sqrt{2/3}<1$, donc ça converge ; itérés $(-1;\frac23)$ puis $(-\frac13;0)$.

### Août 2016

- **Q1** Newton ou quasi-Newton ; façons de résoudre un système linéaire.
- **Q2** pivot nul, il faut permuter les lignes 2 et 3. Itéré : $(0{,}5;-2{,}5;-2)$.
- **Q3** $h=0{,}4$ : 8,75 ; $h=0{,}1$ : 10 ; $q=\frac14$, $k=2$, donc $f'(0)\approx\mathbf{10{,}08}$. (b) Combiner par Taylor (ou dériver Lagrange) des points autour de 0,2 : 0 ; 0,1 et 0,4.
- **Q4** simplexe : à sauter.

### Janvier 2015

- **Q1** Romberg = Simpson ; Legendre.
- **Q2** variances 1,69 ; 0,175 ; 0,1125 ; 0 : **degré 1**, $y=16-1{,}1x$.
- **Q3** $U=\begin{pmatrix}1&-1&2\\0&1&5\\0&0&1\end{pmatrix}$ ; itérés $(1;1;0)$ puis $(10;7;-1)$, donc $\lambda\approx0{,}11$.
- **Q4** simplexe : à sauter.

### Août 2015

- **Q1** borne sur $\lvert\lambda\rvert$ ; 5 plus grandes valeurs propres : puissance avec déflation, ou QR.
- **Q2** $\dfrac{f(x+2h)-f(x-h)}{3h}$, ordre 1 ; Richardson : $f'(0)\approx\mathbf{-0{,}5}$.
- **Q3** simplexe : à sauter.
- **Q4** $(1;-0{,}5)$ puis $(0{,}901;-0{,}449)$.

## Le formulaire 2026 : ce qu'il ne contient pas

[[2026 - Janv - Enoncé.pdf#page=2|Le voir.]] Il donne Taylor, Lagrange, la variance, les différences centrées, Richardson, Newton-Cotes **simples**, Gauss-Legendre, les normes, $\kappa$, la forme générale des méthodes itératives, $A-\lambda_1v_1v_1^T$, la sécante, Newton, quasi-Newton, Euler, RK2, Adams d'ordre 2 et des polynômes orthogonaux (notés $q_i$, ce sont les $p_i$ des slides).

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
| [[2020-2026 - Solutions.pdf#page=1\|Solutions, août 2021]] Q2(c) | premier élément de la nouvelle matrice : $+1{,}72$, pas $-1{,}72$ |
| [[2020-2026 - Solutions.pdf#page=7\|Solutions, août 2026]] Q2 | $h=1$ ne respecte pas la condition $h<\frac12$ trouvée juste avant |
| Synthèse 2022 | erreur de Simpson composite : $\frac1{180}$, pas $\frac1{90}$ ; puissance : il faut $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert$ **strictement** |
