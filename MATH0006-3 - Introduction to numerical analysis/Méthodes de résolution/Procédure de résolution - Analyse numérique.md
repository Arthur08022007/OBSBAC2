# Procédure de résolution - Analyse numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]]

Mode d'emploi : partir du **graphe maître**, qui renvoie vers une fiche (A à I). Chaque fiche contient un graphe à suivre dans l'ordre, les formules utiles, les pièges et un contrôle. Les anciennes questions sont [[#Anciennes questions d'examen|en fin de note]], avec le chemin à suivre et les résultats cachés.

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!info] Ce que couvre cette note
> Toutes les questions des 12 sessions de 2021 à 2026, sauf le **simplexe**, qui ne fait plus partie des slides. L'examen compte 4 questions : la première est un vrai ou faux justifié (9 points sur les derniers examens), les trois autres sont des exercices (10 points chacun).

## Graphe maître

```mermaid
flowchart LR
    Q["Que donne<br/>l'énoncé ?"]
    Q --> M["Une matrice A"]
    Q --> T["Un tableau<br/>de mesures"]
    Q --> N["Des équations<br/>non linéaires"]
    Q --> O["x'(t) = ..."]
    Q --> V["Une affirmation"]

    M -->|"LU, Ax = b,<br/>précision, κ"| A["FICHE A<br/>LU et conditionnement"]
    M -->|"Gauss-Seidel, Jacobi,<br/>convergence"| B["FICHE B<br/>Méthodes itératives"]
    M -->|"valeur propre,<br/>puissance"| C["FICHE C<br/>Valeurs propres"]

    T -->|"degré, loi,<br/>ordre de convergence"| D["FICHE D<br/>Régression"]
    T -->|"vitesse, accélération,<br/>dérivée en un point"| F["FICHE F<br/>Dérivation, Richardson"]
    T -->|"énergie, volume,<br/>total, moyenne"| G["FICHE G<br/>Intégration, Romberg"]

    N --> E["FICHE E<br/>Newton, point fixe"]
    O --> H["FICHE H<br/>Équations différentielles"]
    V --> I["FICHE I<br/>Vrai ou faux"]

    classDef q fill:#fde68a,stroke:#b45309,color:#111
    classDef f fill:#bfdbfe,stroke:#1d4ed8,color:#111
    class Q q
    class A,B,C,D,E,F,G,H,I f
```

**Une question enchaîne souvent plusieurs fiches :**

| Énoncé type                                                   | Chemin                                      |
| ------------------------------------------------------------- | ------------------------------------------- |
| « LU, puis résoudre, puis borne sur la précision »            | A                                           |
| « LU, puis une itération pour la plus petite valeur propre »  | A → C                                       |
| « LU, puis une itération de Newton »                          | A → E                                       |
| « Newton, avec Gauss-Seidel pour le système linéaire »        | E → B                                       |
| « Euler implicite avec une itération de Newton »              | H → E → A                                   |
| « Degré approprié, puis dérivée du polynôme »                 | D (dériver le polynôme, **pas** la fiche F) |
| « Formule, ordre, puis évaluer le plus précisément possible » | F, jusqu'à Richardson                       |
| « Intégrale à partir de mesures irrégulières »                | G (Lagrange d'abord)                        |

> [!tip] Traduire « le plus précisément possible »
> Dérivée : utiliser **tous** les points avec Richardson. Intégrale : Romberg jusqu'à la dernière colonne. S'arrêter à la première valeur calculée fait perdre des points.

## Fiche A - LU, système linéaire et précision

```mermaid
flowchart TD
    A1["Colonne k"] --> A2{"Pivotage demandé,<br/>ou pivot nul ?"}
    A2 -->|"oui"| A3["Échanger les lignes dans U,<br/>dans L (multiplicateurs<br/>déjà écrits) et dans P"]
    A2 -->|"non"| A4
    A3 --> A4["m = élément / pivot<br/>Ligne i − m × ligne k<br/>Écrire +m dans L"]
    A4 --> A5{"U triangulaire ?"}
    A5 -->|"non"| A1
    A5 -->|"oui"| A6["Contrôle : LU = PA"]
    A6 --> A7["Descente : Ly = Pb"]
    A7 --> A8["Remontée : Ux = y"]
    A8 --> A9["Contrôle : Ax = b"]
    A9 --> A10{"Précision<br/>demandée ?"}
    A10 -->|"oui"| A11["κ = ‖A‖ ‖A⁻¹‖<br/>borne = κ ‖δb‖ / ‖b‖"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class A9,A11 ok
```

**Formules** 🔴

$$PA=LU,\quad Ly=Pb,\quad Ux=y\qquad\qquad\frac{\|\delta x\|}{\|x\|}\le\kappa(A)\frac{\|\delta b\|}{\|b\|}$$

**Pivotage partiel** : prendre comme pivot le plus grand élément **en valeur absolue** de la colonne, à partir de la diagonale.

**Trouver $\|\delta b\|_\infty$**

| L'énoncé dit | $\lVert\delta b\rVert_\infty$ |
| --- | --- |
| « connu à $10^{-2}$ près » | $10^{-2}$ |
| « connu avec 2 chiffres significatifs », par exemple $1{,}4$ | une demi-unité du dernier chiffre : $0{,}05$ |

**Raccourcis**

- La même factorisation sert à toute la question : ne jamais la refaire pour un nouveau second membre.
- $\|A\|_\infty$ : plus grande somme de **ligne**. $\|A\|_1$ : plus grande somme de **colonne**. Garder la même norme partout.

**Pièges**

- Permuter $b$ comme $A$, sinon tout le reste est faux.
- Ne jamais calculer $A^{-1}$ : la règle du prof est qu'une inverse calculée est pénalisée.

Cours : [[1.1 - Méthodes directes et factorisation LU|LU]], [[1.2 - Conditionnement et erreurs|conditionnement]].

## Fiche B - Gauss-Seidel et Jacobi

```mermaid
flowchart TD
    B0{"Que demande-t-on ?"}
    B0 -->|"itérer"| B1["Isoler x₁ dans l'équation 1,<br/>x₂ dans l'équation 2, etc."]
    B1 --> B2{"Méthode ?"}
    B2 -->|"Gauss-Seidel"| B3["Utiliser tout de suite<br/>les nouvelles valeurs"]
    B2 -->|"Jacobi"| B4["Utiliser seulement<br/>les anciennes valeurs"]
    B3 --> B5["Test d'arrêt : norme de la<br/>différence de 2 itérés"]
    B4 --> B5

    B0 -->|"convergence"| B6{"Diagonale strictement<br/>dominante ?"}
    B6 -->|"oui, et pas de<br/>paramètre à trouver"| B7["Converge"]
    B6 -->|"non, ou paramètre"| B8["Valeurs propres de I − Q⁻¹A"]
    B8 --> B9{"Tous les |λ| #lt; 1 ?"}
    B9 -->|"oui"| B7
    B9 -->|"non"| B10["Ne converge pas<br/>en général"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class B7,B5 ok
    class B10 ko
```

**Formules** 🔴, avec $A=L+D+U$ (rien à voir avec la factorisation)

- Jacobi : $Q=D$. Gauss-Seidel : $Q=L+D$.
- Équation des valeurs propres **sans inverser** $Q$ : $\det\big((\lambda-1)Q+A\big)=0$. Pour Gauss-Seidel, cela revient à multiplier par $\lambda$ la diagonale et tout ce qui est en dessous, puis à annuler le déterminant.

**Raccourci pour une matrice $2\times2$** *(complément, se déduit de la ligne précédente)* : avec $r=\dfrac{a_{12}a_{21}}{a_{11}a_{22}}$, les valeurs propres sont $0$ et $r$ pour Gauss-Seidel, et $\pm\sqrt r$ pour Jacobi. Les deux convergent si et seulement si $\boxed{\lvert r\rvert<1}$.

Exemple d'août 2026 : $A=\begin{pmatrix}4&-1\\-1&a\end{pmatrix}$ donne $\lvert r\rvert=\dfrac1{4\lvert a\rvert}<1$, soit $\lvert a\rvert>\dfrac14$.

**Pièges**

- La diagonale dominante est **suffisante seulement** : si elle échoue, on ne conclut rien. Pour « déterminer **les** valeurs de $a$ », il faut les valeurs propres.
- Ne pas inverser de matrice pour itérer : 2 points perdus en 2025.
- Lire la norme demandée pour le test d'arrêt (norme 1 en août 2023, norme $\infty$ en janvier 2021).

Cours : [[1.3 - Méthodes itératives|méthodes itératives]].

## Fiche C - Valeurs propres

```mermaid
flowchart LR
    C0{"Quelle valeur<br/>propre ?"}
    C0 -->|"plus grand module"| C1["w = Az"]
    C0 -->|"plus petit module"| C2["A = LU une fois,<br/>puis Aw = z"]
    C0 -->|"plus proche de m"| C3["LU de A − mI, puis<br/>(A − mI)w = z"]
    C0 -->|"plus grande valeur<br/>singulière σ"| C4["w = Aᵀ(Az)"]
    C0 -->|"2e valeur propre,<br/>A symétrique"| C5["w = Az − λ₁v₁(v₁ᵀz)<br/>avec ‖v₁‖₂ = 1"]
    C1 --> C6
    C2 --> C6
    C3 --> C6
    C4 --> C6
    C5 --> C6["z = w / ‖w‖,<br/>puis itération<br/>suivante"]
    C6 -->|"à la fin"| C8["λ ≈ wᵀAw / wᵀw<br/>(A de départ)<br/>σ ≈ ‖Aw‖₂ / ‖w‖₂"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class C8 ok
```

**Formules** 🔴

- $\lambda\approx\dfrac{w^TAw}{w^Tw}$ donne directement la valeur propre de $A$, **même** en puissance inverse : pas d'inverse à prendre.
- Vitesse de convergence : $\left\lvert\dfrac{\lambda_2}{\lambda_1}\right\rvert$, à rendre le plus petit possible.

**Accélérer par décalage** ($A+mI$, août 2025) : les valeurs propres deviennent $\lambda_i+m$.

1. Placer les $\lambda_i$ sur un axe et repérer celle qu'on vise, à une extrémité.
2. Centrer les autres autour de 0 : $m=-\dfrac{\lambda_{\min}+\lambda_{\max}}2$, le minimum et le maximum étant pris parmi **les autres**.
3. Vérifier que le nouveau rapport est plus petit que l'ancien.

**Raccourci** : en puissance inverse, $Aw=z$ est déjà connu, donc $\lambda\approx\dfrac{w^Tz}{w^Tw}$, sans nouveau produit par $A$.

**Pièges**

- Le vecteur de départ n'est en général pas normalisé : suivre l'énoncé.
- « Plus petite valeur propre » veut dire plus petit **module** : le résultat peut être négatif.

Cours : [[2.1 - Valeurs propres et méthode de la puissance|valeurs propres]] (QR et déflation comprises).

## Fiche D - Régression, loi et ordre de convergence

```mermaid
flowchart TD
    D0{"Que cherche-t-on ?"}
    D0 -->|"le degré d'un<br/>polynôme"| D1["Changer de variable :<br/>t = (x − x₀) / Δx"]
    D1 --> D2["⟨u, qₖ⟩ avec le tableau<br/>du formulaire"]
    D2 --> D3["Variances σ₀² à σ₃²"]
    D3 --> D4["Garder le degré après<br/>lequel σ² ne baisse<br/>plus nettement"]
    D4 --> D5["aₖ = ⟨u, qₖ⟩ / ⟨qₖ, qₖ⟩<br/>P = Σ aₖ qₖ(t)"]
    D5 --> D6["Contrôle : P(0) proche<br/>de la première mesure"]
    D6 --> D7{"Dérivée<br/>demandée ?"}
    D7 -->|"oui"| D8["P'(x) = P'(t) / Δx<br/>P''(x) = P''(t) / Δx²"]

    D0 -->|"une loi donnée<br/>(exponentielle, puissance)"| D9["Prendre les logarithmes :<br/>on obtient une droite"]
    D0 -->|"un ordre de<br/>convergence p"| D10["Erreurs eₙ = |xₙ − limite|<br/>Points (ln eₙ, ln eₙ₊₁)"]
    D9 --> D11["Équations normales :<br/>pente et ordonnée"]
    D10 --> D11
    D11 --> D12["Revenir aux paramètres :<br/>C = exp(ordonnée)<br/>p = pente"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class D5,D8,D12 ok
```

**Formules**

$$\sigma_k^2=\sigma_{k-1}^2-\frac1n\frac{\langle u,q_k\rangle^2}{\langle q_k,q_k\rangle}\qquad\qquad\text{🔴}\ \begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}\sum x_iu_i\\\sum u_i\end{pmatrix}$$

| Loi 🔴 | Abscisse | Ordonnée | Pente |
| --- | :-: | :-: | :-: |
| $y=Ce^{ax}$ | $x$ | $\ln y$ | $a$ |
| $y=Cx^a$ | $\ln x$ | $\ln y$ | $a$ |
| $e_{n+1}=Ce_n^p$ | $\ln e_n$ | $\ln e_{n+1}$ | $p$ |

**Raccourci au degré 2 avec 5 points** *(on développe $a_0q_0+a_1q_1+a_2q_2$)* :

$$P(t)=(a_0-2a_1+2a_2)+(a_1-4a_2)\,t+a_2\,t^2$$

**Demi-vie** : $t_{1/2}=\dfrac{\ln2}\lambda$, avec son unité.

**Pièges**

- Toujours calculer jusqu'à $\sigma_3^2$ : en janvier 2024 et en août 2026, le degré 1 n'apporte presque rien, mais le degré 2 change tout.
- Le tableau du formulaire exige **5 points équidistants**. Avec 4 points, il faut une autre base (celle du formulaire d'août 2021, ou Gram-Schmidt).
- $N+1$ itérés ne donnent que $N$ points pour l'ordre de convergence.
- La régression prédit mal loin des données : le dire si on demande de juger le modèle.

Cours : [[3.1 - Interpolation et régression|interpolation et régression]].

## Fiche E - Équations non linéaires

```mermaid
flowchart TD
    E0["Tout passer à gauche :<br/>F(x) = 0"] --> E1{"Quelle méthode ?"}
    E1 -->|"Newton"| E2["Matrice des dérivées<br/>∂F/∂x, évaluée en xₖ"]
    E1 -->|"quasi-Newton"| E3["Prendre la matrice Aₖ<br/>fournie"]
    E2 --> E4{"Matrice<br/>singulière ?"}
    E4 -->|"oui"| E5["Départ impossible :<br/>en changer"]
    E4 -->|"non"| E6
    E3 --> E6["(matrice) Δ = −F(xₖ)<br/>par LU ou Gauss-Seidel"]
    E6 --> E7["xₖ₊₁ = xₖ + Δ"]
    E7 --> E8["Newton : refaire F, ∂F/∂x<br/>Quasi-Newton : corriger A"]

    E1 -->|"point fixe"| E9["Isoler chaque variable :<br/>x = G(x)"]
    E9 --> E10["Matrice J : dérivées<br/>de G au point fixe"]
    E10 --> E11{"Somme des |J| #lt; 1<br/>sur chaque ligne ?"}
    E11 -->|"oui"| E12["Converge si on part<br/>assez près"]
    E11 -->|"non"| E13["Pas de garantie : essayer<br/>d'autres réécritures"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class E7,E12 ok
    class E5,E13 ko
```

**Mise à jour de quasi-Newton**, avec $d=x_{k}-x_{k-1}$ et $y=F(x_{k})-F(x_{k-1})$ :

$$A_{k}=A_{k-1}+\frac{(y-A_{k-1}d)\,d^T}{d^Td}\qquad\text{contrôle : }A_{k}\,d=y$$

**Autres demandes possibles**

| Demande | Méthode |
| --- | --- |
| une seule équation | Newton ou sécante (formulaire), bissection si $f$ change de signe |
| nombre d'itérations de la bissection 🔴 | $k\ge\ln\left(\frac{b-a}{2\epsilon}\right)/\ln2$ |
| minimum d'une fonction 🔴 | Newton sur $\nabla F=0$ (la matrice est la hessienne), puis vérifier que ses valeurs propres sont positives |
| descente du gradient 🔴 | $x^{(n+1)}=x^{(n)}-d_n\nabla F(x^{(n)})$ |

> [!warning] Le signe, quand Gauss-Seidel est imposé
> Les slides résolvent avec $+F$ puis soustraient ; les corrigés résolvent avec $-F$ puis additionnent. Avec LU, c'est équivalent. Avec un nombre fixé d'itérations de Gauss-Seidel et un départ non nul, le résultat **change**. Suivre la convention du corrigé ($-F$, puis $+\Delta$) et l'écrire sur la copie.

**Pièges**

- Le départ donné pour Gauss-Seidel concerne $\Delta$, **pas** $x$ : 2 points perdus en janvier 2025.
- À la deuxième itération de Newton, recalculer $F$ **et** la matrice, mais reprendre le même départ pour Gauss-Seidel si l'énoncé le demande.
- Calculatrice en **radians** pour les sinus et cosinus.

Cours : [[4.1 - Équations non linéaires|une équation]], [[4.2 - Systèmes non linéaires|systèmes et optimisation]].

## Fiche F - Dérivation et Richardson

```mermaid
flowchart TD
    F0{"Des points symétriques<br/>autour de x ?"}
    F0 -->|"oui"| F1["Formule centrée<br/>du formulaire, ordre 2"]
    F0 -->|"non, ou points<br/>imposés"| F2["Taylor pour chaque point,<br/>coefficients inconnus"]
    F2 --> F3["Annuler les dérivées<br/>non voulues, de la plus<br/>basse à la plus haute"]
    F3 --> F4["Isoler la dérivée voulue ;<br/>diviser aussi le reste"]
    F4 --> F5["Ordre p = puissance de h<br/>du premier terme restant"]
    F1 --> F6
    F5 --> F6["Contrôle : somme des<br/>coefficients nulle,<br/>test sur x²"]
    F6 --> F7["Appliquer au grand pas,<br/>puis au petit pas"]
    F7 --> F8["q = petit pas / grand pas"]
    F8 --> F9["Richardson :<br/>éliminer le terme en hᵖ"]
    F9 --> F10["Réponse avec unité<br/>et interprétation"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class F10 ok
```

**La formule à utiliser pour éliminer $h^p$** *(c'est celle du formulaire avec $kj=p$)* :

$$\boxed{G=\frac{g_{\text{petit}}-q^p\,g_{\text{grand}}}{1-q^p}}$$

| Formule de départ | $p$ à éliminer, dans l'ordre | $G$ si $q=\frac12$ |
| --- | :-: | :-: |
| centrée, $f'$ ou $f''$ | 2, puis 4, puis 6 | $\frac{4g_{h/2}-g_h}3$ |
| d'un seul côté, ordre 1 | 1, puis 2, puis 3 | $2g_{h/2}-g_h$ |
| d'un seul côté, ordre 2 | 2, puis 3, puis 4 | $\frac{4g_{h/2}-g_h}3$ |

**Formules au dernier point mesuré** 🔴

$$f'(x)=\frac{3f(x)-4f(x-h)+f(x-2h)}{2h}+\mathcal O(h^2)\qquad f''(x)=\frac{f(x)-2f(x-h)+f(x-2h)}{h^2}+\mathcal O(h)$$

**Pièges**

- $f''$ d'un seul côté ressemble à la formule centrée, mais elle est d'ordre **1** en $x$.
- Lire $q$ dans les pas réellement utilisés : avec $h=0{,}4$ et $0{,}1$, $q=\frac14$.
- Calculer d'abord la bonne grandeur : le bénéfice (volume × marge), la puissance ($P=I\omega\,\omega'$)…
- Garder au moins 4 décimales : on soustrait des nombres proches.

Cours : [[5.1 - Dérivation numérique et Richardson|dérivation et Richardson]].

## Fiche G - Intégration

```mermaid
flowchart TD
    G0["Fonction à intégrer<br/>et bornes"] --> G1["Ajouter les valeurs du<br/>texte (zéros au bord)"]
    G1 --> G2{"Peut-on choisir<br/>les points ?"}
    G2 -->|"oui"| G3["Gauss-Legendre,<br/>avec changement<br/>d'intervalle"]
    G2 -->|"non"| G4{"Équidistants,<br/>bornes comprises ?"}
    G4 -->|"oui"| G5["3 points : Simpson<br/>4 points : Simpson 3/8<br/>5 ou 9 : Romberg complet"]
    G4 -->|"non"| G9{"Produit par une<br/>fonction connue ?"}
    G9 -->|"non"| G10["Morceaux réguliers,<br/>sinon Lagrange,<br/>intégré exactement"]
    G9 -->|"oui (cosinus...)"| G11["Lagrange sur la<br/>mesure seule, puis<br/>Romberg sur le produit"]
    G3 --> G12
    G5 --> G12
    G10 --> G12
    G11 --> G12["Constantes (π, 2/5...)<br/>et unité"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class G12 ok
```

**Romberg avec 5 points** (pas $h$, valeurs $f_0$ à $f_4$) :

| Pas | Trapèzes 🔴 | Colonne 1 | Colonne 2 |
| :-: | --- | :-: | :-: |
| $4h$ | $T_1=4h\,\frac{f_0+f_4}2$ | | |
| $2h$ | $T_2=2h\left[\frac{f_0+f_4}2+f_2\right]$ | $S_1=\frac{4T_2-T_1}3$ | |
| $h$ | $T_3=h\left[\frac{f_0+f_4}2+f_1+f_2+f_3\right]$ | $S_2=\frac{4T_3-T_2}3$ | $\frac{16S_2-S_1}{15}$ |

Si le pas est divisé par autre chose que 2 : $\dfrac{T_{\text{petit}}-q^2\,T_{\text{grand}}}{1-q^2}$.

**Gauss-Legendre sur $[a,b]$** 🔴 : $x_i=\dfrac{b-a}2r_i+\dfrac{a+b}2$, puis $\displaystyle\int_a^bf\,dx\approx\frac{b-a}2\sum a_if(x_i)$. Avec $N$ points : exact jusqu'au degré $2N-1$.

**Pièges**

- Intégrer la grandeur demandée : $f^2$ pour un volume de révolution, rayonnement × sinus pour l'énergie.
- Ne jamais déplacer une mesure pour rendre le pas régulier : 2 points perdus en janvier 2026.
- Calculatrice en degrés ou en radians selon l'énoncé.
- Une moyenne est l'intégrale **divisée** par la longueur de l'intervalle.

Cours : [[6.1 - Intégration numérique|intégration numérique]].

## Fiche H - Équations différentielles

```mermaid
flowchart TD
    H0["Écrire x' = f(x, t)"] --> H1{"Dérivée d'ordre 2<br/>ou plus ?"}
    H1 -->|"oui"| H2["Poser y₀ = x, y₁ = x' :<br/>système d'ordre 1"]
    H1 -->|"non"| H3
    H2 --> H3{"Que demande-t-on ?"}

    H3 -->|"stabilité"| H4["J = dérivées de f<br/>par rapport à x (pas à t)"]
    H4 --> H5{"Équation : J #lt; 0 ?<br/>Système : Re(λ) #lt; 0 ?"}
    H5 -->|"non"| H6["Instable"]
    H5 -->|"oui"| H7["Stable"]
    H7 --> H8["Euler explicite : h #lt; 2/|J|,<br/>ou |1 + hλ| #lt; 1 pour tout λ<br/>Euler implicite : tout h"]

    H3 -->|"un pas explicite"| H9["x + h f(x, t), avec les<br/>anciennes valeurs partout"]
    H3 -->|"un pas implicite"| H10["F(x) = x − x₀ − h f(x, t₁)<br/>Matrice : I − hJ"]
    H10 --> H11["Une itération de Newton<br/>depuis x₀ : fiche E"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    classDef ko fill:#fecaca,stroke:#b91c1c,color:#111
    class H7,H8,H9,H11 ok
    class H6 ko
```

**Formules**

- Dans le formulaire : Euler explicite et implicite, Runge-Kutta 2, Adams d'ordre 2.
- 🔴 À savoir : Runge-Kutta 4, les conditions de stabilité, le passage à l'ordre 1.
- Adams a besoin de deux valeurs : calculer $\bar x_1$ avec Runge-Kutta 2.

**Pièges**

- **Deux matrices différentes** : $J$ (dérivées de $f$) pour la stabilité, $I-hJ$ pour Newton.
- La stabilité dépend du point : la vérifier là où on se trouve, et contrôler qu'on y reste après chaque pas.
- Choisir un pas **conforme** à la condition trouvée. En août 2026, le corrigé prend $h=1$ alors que la condition est $h<\frac12$.
- Pour deux pas, ne pas oublier d'avancer aussi $t$.

Cours : [[7.1 - Équations différentielles|équations différentielles]], [[7.2 - Méthodes multipas, systèmes et raideur|multipas, systèmes, raideur]].

## Fiche I - Vrai ou faux

```mermaid
flowchart LR
    I0["Lire<br/>l'affirmation"] --> I1{"Un mot absolu ?<br/>toujours, seulement,<br/>il faut, disparaît"}
    I1 -->|"oui"| I2["Chercher un<br/>contre-exemple"]
    I1 -->|"non"| I3["Chercher la formule<br/>qui tranche"]
    I2 --> I4["Écrire : vrai ou faux,<br/>la formule, une phrase<br/>de conclusion"]
    I3 --> I4
    I4 --> I5["Dépend d'une hypothèse ?<br/>La dire (pleine ou creuse,<br/>bien conditionnée...)"]

    classDef ok fill:#bbf7d0,stroke:#15803d,color:#111
    class I4,I5 ok
```

**L'argument qui tranche, par thème**

| L'affirmation parle de | Argument |
| --- | --- |
| temps de calcul, LU ou $A^{-1}$ | LU $\frac23n^3$, puis $\mathcal O(n^2)$ par second membre. Distinguer matrice pleine et creuse |
| résidu, erreur, $\kappa$ | $\frac{\lVert\delta x\rVert}{\lVert x\rVert}\le\kappa\frac{\lVert r\rVert}{\lVert b\rVert}$ : $\kappa$ mesure une **sensibilité**, pas l'arrondi |
| pivotage | multiplicateurs $\le1$ en module, surcoût $\mathcal O(n^2)$ |
| convergence de Gauss-Seidel | valeurs propres de $I-Q^{-1}A$ ; diagonale dominante seulement suffisante |
| vitesse de la puissance | seul le rapport $\lvert\lambda_2/\lambda_1\rvert$ compte |
| matrice creuse | une itération coûte moins, mais leur **nombre** ne change pas |
| QR | toutes les valeurs propres, remplit une matrice creuse |
| variance, overfitting | $\sigma^2$ baisse avec le **degré**, pas en ajoutant un point ; overfitting : erreur trop **petite** |
| base orthogonale | ajouter un degré est gratuit, ajouter un point oblige à tout refaire |
| quasi-Newton | évite les dérivées, **pas** le système linéaire |
| Richardson, arrondi | élimine la troncature, jamais l'arrondi ; donc partir de grands pas |
| meilleure formule à 3 points | Gauss-Legendre (degré 5) devant Simpson (degré 3) |
| Romberg | trapèzes + une extrapolation = Simpson composite |

Toutes les affirmations déjà posées, avec leur réponse, sont dans la section « Vrai ou faux » de chaque note de cours.

## Anciennes questions d'examen

Faire l'exercice en suivant le chemin, puis ouvrir les résultats. Les questions 1 (vrai ou faux) relèvent toutes de la fiche I.

| Session | Question 2 | Question 3 | Question 4 |
| --- | --- | --- | --- |
| [[2021 - Janv - Enoncé.pdf#page=2\|janv. 2021]] | A → C, puis B | F | |
| [[2021 - Août - Enoncé.pdf#page=2\|août 2021]] | A → E | D, puis F | |
| [[2022 - Janv - Enoncé.pdf#page=2\|janv. 2022]] | F | *simplexe* | A → C |
| [[2022 - Août - Enoncé.pdf#page=2\|août 2022]] | C | *simplexe* | F |
| [[2023 - Janv - Enoncé.pdf#page=1\|janv. 2023]] | A → C | G | D (ordre) |
| [[2023 - Août - Enoncé.pdf#page=1\|août 2023]] | F | B | A (a), *simplexe* (b) |
| [[2024 - Janv - Enoncé.pdf#page=1\|janv. 2024]] | D | F | A |
| [[2024 - Août - Enoncé.pdf#page=3\|août 2024]] | *simplexe* | E | G |
| [[2025 - Janv - Enoncé.pdf#page=4\|janv. 2025]] | E → B | D (loi) | F |
| [[2025 - Août - Enoncé.pdf#page=4\|août 2025]] | G | A → C | D |
| [[2026 - Janv - Enoncé.pdf#page=4\|janv. 2026]] | H → E | G | A |
| [[2026 - Août - Enoncé.pdf#page=4\|août 2026]] | H | B, puis E → B | D |

> [!success]- Résultats attendus
> - **Janv. 2021** : Q2 $w=(1{,}667;-2{,}333;2;-0{,}667)$, $\lambda\approx0{,}474$ avec LU et $0{,}472$ avec Gauss-Seidel ; Q3 ordre 1, $f''\approx-28{,}5$.
> - **Août 2021** : Q2 $(\frac12;-\frac12;0)$ avec les deux méthodes ; Q3 degré 1 avec 4 points, degré 2 avec 5 points, $f''\approx0{,}35$ par décennie², soit $0{,}0035$ par an².
> - **Janv. 2022** : Q2 $11{,}008$ m/s ; Q4 $z=(1;0;0)$.
> - **Août 2022** : Q2 $\sigma_{\max}\approx4{,}1$ ; Q4 $f''(0)\approx1{,}753$.
> - **Janv. 2023** : Q2 $\lambda\approx-0{,}2635$ ; Q3 $2829$ Wh ; Q4 $p\approx2{,}005$.
> - **Août 2023** : Q2 $f''\approx-10$ ; Q3 $(1;2;-1)$ puis $(3;5;-2{,}5)$, différence $6{,}5$ en norme 1, plus grand $\lvert\lambda\rvert=1{,}5$ : pas de convergence.
> - **Janv. 2024** : Q2 degré 2, $P'(2022)=-8{,}5$ TWh/an ; Q3 $\omega'\approx-0{,}3167$, $P\approx3159$ W ; Q4 $x=(0{,}1;0{,}2;0)$, borne $0{,}377$.
> - **Août 2024** : Q3 $(2{,}5;0;1)$, $\lVert J\rVert_\infty\approx5{,}4$ avec la réécriture du corrigé ; Q4 $V\approx64{,}79$.
> - **Janv. 2025** : Q2 $(0{,}571;0{,}679;0{,}625)$ puis $(0{,}677;0{,}347;0{,}528)$ ; Q3 $\lambda\approx0{,}295\ \mathrm{h^{-1}}$, demi-vie $2{,}35$ h ; Q4 ordre 2, $f''\approx\frac{4f(x-2h)-10f(x)+5f(x+h)+f(x+3h)}{15h^2}$.
> - **Août 2025** : Q2 $a\approx5{,}07$ ; Q3 $w=(-3;3;-1)$, $\lambda\approx-0{,}21$, $m\approx-0{,}85$ ; Q4 degré 2, $P''\approx14{,}3$ habitants/an².
> - **Janv. 2026** : Q2 explicite $(0{,}2;1{,}054)$, implicite $(0{,}182;1{,}036)$, stable ; Q3 $8{,}42$ kWh en heures pleines, $21{,}75$ kWh en heures creuses ; Q4 $x=(0{,}025;0{,}275;0{,}8)$, $\kappa_\infty=15$, borne $0{,}54$.
> - **Août 2026** : Q2 stable si $x<0$, $h<\frac12$ en $x_0=-1$ (avec $h=\frac14$ : $-0{,}5$ puis $-0{,}3125$) ; Q3 $\lvert a\rvert>\frac14$, puis $(1{,}25;2{,}125)$ ; Q4 degré 2, $h(t)\approx-4{,}86t^2+9{,}51t+2{,}17$.

Corrigés : [[2020-2026 - Solutions.pdf|solutions officielles]]. Fréquences, errata et détails : [[Questions d'examen - Analyse numérique]].

## Avant de rendre la copie

- [ ] LU : une ligne de $LU$ remultipliée, et $x$ remis dans **une** équation de départ.
- [ ] Mode de la calculatrice : radians ou degrés.
- [ ] « Le plus précisément possible » : tous les points de mesure ont servi.
- [ ] Changement de variable : revenu à $x$, y compris dans les dérivées.
- [ ] Unités et phrase de conclusion.
- [ ] Vrai ou faux : une justification à chaque sous-question.
