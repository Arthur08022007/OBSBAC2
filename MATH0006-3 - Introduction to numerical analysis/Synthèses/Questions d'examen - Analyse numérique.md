# Questions d'examen - Analyse numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Équations différentielles]]

Douze examens avec énoncé : 2015 à 2019 (janvier et août/septembre), janvier 2025, janvier 2026. Quatre questions par examen, la première étant de la théorie. Les réponses ci-dessous sont **recalculées** ; seuls 2025 et 2026 ont un barème officiel.

> [!warning] Le style a changé
> En 2025 et 2026, la question 1 est un **vrai ou faux justifié en 5 lignes maximum**, le simplexe a disparu, et les équations différentielles sont apparues. Commence par ces deux examens, puis utilise les plus anciens comme exercices.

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
| simplexe | 8 | | | [[Optimisation linéaire et simplexe\|simplexe]] |
| équations différentielles | 0 | | ✓ | [[Équations différentielles\|Euler]] |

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
- **Q2** sommet $x=(2;0;2;1)$, dégénéré car $x_2$ est en base et vaut 0. Les autres bases du même sommet remplacent $x_2$ par $s_1$ ou par $s_4$.
- **Q3** degré 2. → [[Interpolation et régression#Exemple résolu - quel degré ? (août 2019)|réponse]]
- **Q4** → [[Dérivation numérique et Richardson#Exemple résolu - formule, ordre et Richardson (août 2019)|réponse]]

### Janvier 2018 · [[2018 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** 3 plus grandes valeurs propres ; principe de Romberg.
- **Q2** le régime. → [[Optimisation linéaire et simplexe#Exemple résolu - le régime (janv. 2018)|réponse]]
- **Q3** variances 7,44 ; 0,22 ; 0,206 ; 0,026. Le degré 2 n'apporte rien, on garde le **degré 1** : $0{,}8+1{,}9\,t$ avec $t$ en périodes de 30 jours, soit $190/30\approx6{,}3$ m³ par jour. (c) Soustraire à chaque hiver sa valeur initiale, puis faire une seule régression sur les deux séries.
- **Q4** $\lvert a\rvert<3$, puis $(1;-\frac13)$ et $(\frac23;-\frac13)$. → [[Méthodes itératives#Convergence de Jacobi (janv. 2018)|réponse]]

### Août 2018 · [[2018 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** itératif et matrices creuses ; résidu et précision.
- **Q2** base $x_1$ à $x_4$ : $x=(3;0;1;0)$. $s_1$ entre (coût réduit $+1{,}5$ pour le max), $x_2$ sort avec un quotient nul.
- **Q3** régression sur les logarithmes, pente $a\approx\mathbf{1{,}57}$.
- **Q4** $h=1$ : 1,5 ; $h=3$ : 1,333 ; $q=\frac13$, $k=2$, donc $f'(0)\approx\mathbf{1{,}521}$.

### Janvier 2017 · [[2017 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** LU contre inverse ; racines de Legendre.
- **Q2** $x=(1;1;0;0;0)$, objectif 5. Coûts réduits du max : $-5$ pour $x_4$ et $+3$ pour $x_5$. $x_5$ entre, $x_3$ sort, et $x$ ne change pas (dégénéré).
- **Q3** (a) $70/3\approx23{,}3$ m/s². (b) polynôme $(t-3)^2(at+b)$ : $200/9\approx22{,}2$ m/s².
- **Q4** $z^{(1)}=(1;\frac23;-\frac23)$, $z^{(2)}=(1;0{,}5625;-0{,}5625)$ ; mauvais départ : $(0;1;1)$.

### Septembre 2017 · [[2017 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** polynômes orthogonaux ; conditionnement.
- **Q2** $x=(0{,}5;0{,}5;-1{,}5;-0{,}5)$.
- **Q3** Lagrange donne $3-(x-3)^2$, dont l'intégrale de 0 à 5 vaut $\frac{10}3$. On extrapole hors de $[2,4]$ : peu fiable.
- **Q4** → [[Systèmes non linéaires#Exemple résolu - quasi-Newton (sept. 2017)|quasi-Newton]].

### Janvier 2016 · [[2016 - Janv - Enoncé.pdf#page=1|énoncé]] · [[2016 - Janv - Solution - 2.pdf#page=1|copie]]

- **Q1** pivotage partiel ; sommet ⇒ point extrême.
- **Q2** $U=\begin{pmatrix}1&2&4\\0&-6&-6\\0&0&-1\end{pmatrix}$, puis $(x,y,z)=(-1;0{,}5;2)$.
- **Q3** aire ≈ 0,1175. → [[Intégration numérique#Exemple résolu - l'aire entre deux courbes (janv. 2016)|réponse]]
- **Q4** $\lvert\lambda\rvert=\sqrt{2/3}<1$, donc ça converge ; itérés $(-1;\frac23)$ puis $(-\frac13;0)$.

### Août 2016 · [[2016 - Sept - Enoncé.pdf#page=1|énoncé]]

- **Q1** Newton ou quasi-Newton ; façons de résoudre un système linéaire.
- **Q2** pivot nul, il faut permuter les lignes 2 et 3. Itéré : $(0{,}5;-2{,}5;-2)$.
- **Q3** $h=0{,}4$ : 8,75 ; $h=0{,}1$ : 10 ; $q=\frac14$, $k=2$, donc $f'(0)\approx\mathbf{10{,}08}$. (b) Combiner par Taylor (ou dériver Lagrange) des points autour de 0,2 : 0 ; 0,1 et 0,4.
- **Q4** optimum $x=(1{,}8;0)$, valeur **12,6**.

### Janvier 2015 · [[2015 - Janv - Enoncé.pdf#page=1|énoncé]]

- **Q1** Romberg = Simpson ; Legendre.
- **Q2** variances 1,69 ; 0,175 ; 0,1125 ; 0 : **degré 1**, $y=16-1{,}1x$.
- **Q3** $U=\begin{pmatrix}1&-1&2\\0&1&5\\0&0&1\end{pmatrix}$ ; itérés $(1;1;0)$ puis $(10;7;-1)$, donc $\lambda\approx0{,}11$.
- **Q4** optimum $x=(0{,}5;1{,}5)$, valeur **2,5**.

### Août 2015 · [[2015 - Sept - Enoncé.pdf#page=1|énoncé]] · [[2015 - Sept - Solution.pdf#page=1|copie]]

- **Q1** borne sur $\lvert\lambda\rvert$ ; 5 plus grandes valeurs propres : puissance avec déflation, ou QR.
- **Q2** $\dfrac{f(x+2h)-f(x-h)}{3h}$, ordre 1 ; Richardson : $f'(0)\approx\mathbf{-0{,}5}$.
- **Q3** base $(x_1,x_2,s_3)=(0{,}8;0{,}6;0{,}6)$ ; problème **non borné**.
- **Q4** $(1;-0{,}5)$ puis $(0{,}901;-0{,}449)$.

## Le formulaire 2026 : ce qu'il ne contient pas

[[2026 - Janv - Solution_Jean Putters.pdf#page=8|Le voir.]] Il donne Taylor, Lagrange, la variance, les différences centrées, Richardson, Newton-Cotes **simples**, Gauss-Legendre, les normes, $\kappa$, la forme générale des méthodes itératives, $A-\lambda_1v^{(1)}v^{(1)T}$, la sécante, Newton, Broyden, Euler, RK2, Adams et des polynômes orthogonaux (notés $q_i$, ce sont les $p_i$ des slides).

**À connaître par cœur :**

- les **équations normales** (elles étaient encore données en 2025)
- la borne $\frac{\|\delta x\|}{\|x\|}\le\kappa\frac{\|\delta b\|}{\|b\|}$
- $Q=D$ pour Jacobi, $Q=L+D$ pour Gauss-Seidel, et leurs conditions de convergence
- $\lambda\approx\frac{v^TAv}{v^Tv}$ et la puissance inverse
- les formules **composites**, et $k=2$ pour les trapèzes et les formules centrées
- l'erreur des trapèzes, $-\frac{b-a}{12}h^2f''(\xi)$
- la condition du point fixe, et le degré exact $2n+1$ de Gauss-Legendre
- le changement de variable de $[-1,1]$ vers $[a,b]$
- la stabilité par les valeurs propres de la jacobienne

## Erreurs repérées dans les documents

| Document | Problème |
| --- | --- |
| Slides 7 et synthèse 2022 | erreur de Simpson composite : $\frac1{180}$, pas $\frac1{90}$ |
| [[2016 - Janv - Solution - 1.pdf#page=1\|Janvier 2016, solution 1]] | $F_1(1;1;1)$ vaut $1+2-4=-1$, pas $-2$ ; la solution 2 est juste |
| Slide 2-31 | surrelaxation : $Q=L+\frac1\omega D$, pas $L+\omega D$ |
| Slide 5, p. 45 du PDF | point fixe : $\lVert J(x)\rVert<1$, pas $\le1$ |
| Synthèse 2022, puissance | il faut $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert$ **strictement** |
| Copie de janvier 2026, Q3 | 20 h remplacé par 21 h : 8,42 kWh, pas 8,67 |

## Autres corrections disponibles

Le dossier « Correction Dawid » couvre 2012 à 2022, mais **sans énoncés** pour 2012-2014 et 2020-2022. Les thèmes sont les mêmes ; janvier 2022 contient encore du simplexe (phase I prouvant qu'un problème est irréalisable).
