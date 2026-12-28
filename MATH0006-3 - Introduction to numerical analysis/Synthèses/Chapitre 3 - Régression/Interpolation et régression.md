# Interpolation et régression

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Valeurs propres et méthode de la puissance]] · suivant : [[Équations non linéaires]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2025** (10 pts) : loi exponentielle linéarisée. Degré optimal par les variances en 2015, 2018 et 2019 ; exposant d'une loi de puissance en août 2018. Le formulaire 2026 donne la variance et une base orthogonale, mais **pas les équations normales**.

## Interpoler ou régresser ?

| | Interpolation | Régression |
| --- | --- | --- |
| la courbe passe | exactement par tous les points | au plus près des points |
| pour | données exactes, peu de points | mesures bruitées, loi physique connue |
| deux mesures au même $x$ | impossible | aucun problème |
| hors de l'intervalle | aucun sens | possible si le modèle est bon |
| danger | oscillations, *overfitting* | mauvais choix de modèle |

Les splines oscillent moins, mais restent trop dépendantes de chaque mesure et ne prédisent rien hors de l'intervalle.

## Rappel : interpolation polynomiale

Par $n$ points d'abscisses distinctes passe **un seul** polynôme de degré $\le n-1$. La formule de Lagrange (formulaire, pas dans ces slides) :

$$P(x)=\sum_{i=1}^n u(x_i)\,l_i(x),\qquad l_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}$$

$l_i$ vaut 1 en $x_i$ et 0 aux autres points. Avec beaucoup de points équidistants, le polynôme oscille fortement près des bords et devient très sensible aux perturbations.

**Exemple (TP7).** $(0;1),(1;-1),(2;-3),(3;1)$ → $P(x)=x^3-3x^2+1$. Contrôle : $P(2)=8-12+1=-3$ ✓

Lagrange sert surtout à **fabriquer des formules** : on interpole, puis on dérive ([[Dérivation numérique et Richardson]]) ou on intègre ([[Intégration numérique]]).

## Régression linéaire

![[ananum-regression.svg|740]]

On cherche $a$ et $b$ tels que $u(x_i)\approx ax_i+b$, en minimisant $E(a,b):=\sum_{i=1}^ne_i^2$ avec $e_i=u(x_i)-(ax_i+b)$. Annuler $\partial E/\partial a$ et $\partial E/\partial b$ donne les **équations normales** :

> [!danger] 🔴 Pas dans le formulaire 2026
> $$\boxed{\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}\sum x_iu(x_i)\\\sum u(x_i)\end{pmatrix}}$$

**Exemple (TP1, figure ci-dessus).** Pluie $Q=0,10,20,30$ et débit $D=2,4,5,7$ :

$$\begin{pmatrix}1400&60\\60&4\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}350\\18\end{pmatrix}\Rightarrow D=0{,}16\,Q+2{,}1$$

**Pourquoi des carrés ?** (slide 8)

1. Les erreurs positives et négatives ne se compensent pas.
2. $E$ est convexe et continûment dérivable : le minimum s'obtient par un simple système linéaire.
3. Contrepartie discutable : les grandes erreurs, donc les valeurs aberrantes, pèsent très lourd.

> [!note] Corrélation n'est pas causalité
> Une régression réussie montre que deux grandeurs évoluent ensemble, pas que l'une cause l'autre (slide 12).

## D'autres fonctions de base

On peut combiner **linéairement** des fonctions non linéaires, par exemple $u(x_i)\approx a\ln x_i+b$. On remplace juste $x_i$ par $\ln x_i$ dans les équations normales. En général, pour $u(x)\approx\sum_{j=1}^ma_j\phi_j(x)$ :

> [!danger] 🔴 Pas dans le formulaire 2026
> $$\sum_{j=1}^m\langle\phi_k,\phi_j\rangle\,a_j=\langle u,\phi_k\rangle,\quad k=1,\dots,m\qquad\text{avec}\quad\langle f,g\rangle:=\sum_{i=1}^nf(x_i)g(x_i)$$

La régression reste « linéaire » tant que les **coefficients** apparaissent linéairement. Exemple du cours, la taille d'un enfant : $11{,}7\ln(\text{âge}+1)+52$.

## Linéariser une loi

> [!danger] 🔴 Pas dans le formulaire
> | Loi | On trace | Pente | Ordonnée |
> | --- | --- | --- | --- |
> | $y=Cx^a$ | $\ln y$ en fonction de $\ln x$ | $a$ | $b=\ln C$ |
> | $y=Ce^{ax}$ | $\ln y$ en fonction de $x$ | $a$ | $b=\ln C$ |
> | $e_{n+1}=Ce_n^p$ | $\ln e_{n+1}$ en fonction de $\ln e_n$ | $p$ (ordre) | $\ln C$ |

C'est la solution quand la croissance est plus lente qu'une droite (puissance de $x$ inférieure à 1). Si une donnée est nulle, on décale : la slide 30 utilise $\ln(x+1)$ et trouve $53{,}3\,(\text{âge}+1)^{0{,}16}$.

### Exemple résolu - demi-vie d'un médicament (janv. 2025)

$C(t)=ae^{-\lambda t}$ avec $t=0,1,2,3$ h et $C=12;\ 9;\ 6{,}5;\ 5$ mg/l. On pose $\ln C=A-\lambda t$ :

$$\begin{pmatrix}14&6\\6&4\end{pmatrix}\begin{pmatrix}-\lambda\\A\end{pmatrix}=\begin{pmatrix}10{,}77\\8{,}16\end{pmatrix}\;\Rightarrow\;\lambda=0{,}295\ \mathrm{h^{-1}},\quad a=e^{2{,}484}\approx12{,}0\ \mathrm{mg/l}$$

Demi-vie : $t_{1/2}=\ln2/\lambda\approx\mathbf{2{,}35}$ **h**. (Le corrigé donne 2,31 h avec $\lambda$ arrondi à 0,3. Oublier l'unité coûte 1 point.)

### Exemple résolu - ordre de convergence (TP1)

Itérés $0{,}5034;\ 1{,}3679;\ 0{,}7981;\ 1{,}1003$, limite 1. Erreurs $e_n=\lvert x_n-\bar x\rvert$ : $0{,}4966;\ 0{,}3679;\ 0{,}2019;\ 0{,}1003$, soit **trois** couples $(\ln e_n,\ln e_{n+1})$. La pente donne $p\approx1{,}40$ : mieux que linéaire, moins bien que quadratique.

## Polynômes orthogonaux

La base $1,x,x^2,\dots$ est souvent un mauvais choix numérique : sur $[0,1]$, ces fonctions se ressemblent trop.

🔴 **Produit scalaire** $\langle f,g\rangle$ : (i) symétrique ; (ii) $\langle f,f\rangle\ge0$, nul seulement si $f=0$ ; (iii) $\langle af,g\rangle=a\langle f,g\rangle$ ; (iv) $\langle f,g+h\rangle=\langle f,g\rangle+\langle f,h\rangle$. Exemples : $\int_a^bw(x)f(x)g(x)dx$ avec $w\ge0$ (les polynômes de Tchebychev correspondent à $w=1/\sqrt{1-x^2}$ sur $[-1,1]$), ou la somme sur les points $\sum f(x_i)g(x_i)$.

> [!warning] Précaution avec la somme
> La propriété (ii) exige un degré $\le n-1$ : un polynôme de degré $n$ peut s'annuler aux $n$ points sans être nul.

La famille $(p_0,\dots,p_k)$ est **orthogonale** si $\langle p_i,p_j\rangle=0$ pour tout $i\ne j$. La matrice des équations normales devient diagonale :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{q_k(x)=\sum_{i=0}^ka_ip_i(x),\qquad a_i=\frac{\langle u,p_i\rangle}{\langle p_i,p_i\rangle}}$$

Trois avantages, à citer si on demande « pourquoi » (sept. 2017) :

1. plus de système à résoudre, et c'est plus stable ;
2. $a_i$ ne dépend pas du nombre de polynômes : augmenter le degré **ne change pas** les coefficients déjà calculés ;
3. la variance se met à jour en un seul terme.

> [!warning] Le piège du vrai ou faux (janv. 2022)
> Ajouter un **degré** est gratuit. Ajouter un **point** change le produit scalaire, donc toute la base : il faut recommencer.

🔴 **Construire la base** *(complément, Gram-Schmidt)* : $p_0=1$, puis $p_i=x^i-\sum_{j<i}\dfrac{\langle x^i,p_j\rangle}{\langle p_j,p_j\rangle}p_j$.

## Choisir le degré

🔴 Variance de la régression de degré $k$ : $\sigma_k^2=\frac1n\sum_{i=1}^n\left(u(x_i)-q_k(x_i)\right)^2$. Une base orthogonale simplifie le calcul :

$$\boxed{\sigma_k^2=\frac1n\left(\langle u,u\rangle-\sum_{i=0}^k\frac{\langle p_i,u\rangle^2}{\langle p_i,p_i\rangle}\right)}\qquad\text{🔴 donc}\quad\sigma_k^2=\sigma_{k-1}^2-\frac1n\frac{\langle p_k,u\rangle^2}{\langle p_k,p_k\rangle}$$

La variance ne peut que diminuer, jusqu'à $\sigma_{n-1}^2=0$ (c'est l'interpolation). Le **degré optimal** est celui après lequel elle **ne diminue plus nettement**.

**Exemple du cours**, la taille d'un enfant (slides 23 à 28) :

| Degré | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| Variance | 8711 | 509,5 | 77,8 | **3,4** | 1,8 | 1 |

On s'arrête au degré 3. La courbe de degré 5 passe encore plus près des points, mais elle **redescend** après 23 mois : l'enfant rétrécirait. Dans ce cas, la loi de puissance est un meilleur modèle.

> [!tip] Le changement de variable
> Le tableau du formulaire vaut pour les abscisses 0, 1, 2, 3, 4. Si $x=0,5,10,15,20$, pose $t=x/5$, puis reviens à $x$ à la fin. Le formulaire note les polynômes orthogonaux $q_i$ ; dans les slides, ce sont les $p_i$, et $q_k$ désigne la régression.

### Exemple résolu - quel degré ? (août 2019)

$x=0,5,10,15,20$ ; $u(x)=0{,}5;\ 2;\ 2;\ 1;\ -1$. Avec $t=x/5$ et $\langle u,u\rangle=10{,}25$ :

| $k$ | $\langle u,p_k\rangle$ | $\langle p_k,p_k\rangle$ | $a_k$ | $\sigma_k^2$ |
| :-: | :-: | :-: | :-: | :-: |
| 0 | 4,5 | 5 | 0,9 | 1,24 |
| 1 | −4 | 10 | −0,4 | 0,92 |
| 2 | −8 | 14 | −0,571 | **0,0057** |
| 3 | 0,6 | 14,4 | 0,042 | 0,0007 |

La variance s'effondre au degré 2, puis stagne : **degré 2**.

$$q_2(x)=0{,}9-0{,}4(t-2)-\tfrac47(t^2-4t+2)=0{,}557+0{,}377x-0{,}0229x^2$$

![[ananum-degre.svg|740]]

## Où relire

- interpolation : [[3.Regression_2025.pdf#page=2|slides 2]], [[3.Regression_2025.pdf#page=3|3]], [[3.Regression_2025.pdf#page=6|6]] ; moindres carrés : [[3.Regression_2025.pdf#page=7|7 à 9]] ; autres fonctions : [[3.Regression_2025.pdf#page=14|14]]
- polynômes orthogonaux : [[3.Regression_2025.pdf#page=16|16 à 21]] ; variance : [[3.Regression_2025.pdf#page=22|22]] ; loi de puissance : [[3.Regression_2025.pdf#page=29|29]], [[3.Regression_2025.pdf#page=30|30]]
- exercices : [[2017 - TP1 - Enoncé.pdf#page=1|TP1]] (pas de corrigé). Question 3, pour t'autocorriger : variances 2,8 ; 1,52 ; 0,091 ; 0,071, donc **degré 2**, $0{,}571-0{,}8x+0{,}714x^2$.

*Les numéros sont ceux des pages du PDF : les animations y sont dépliées.*
