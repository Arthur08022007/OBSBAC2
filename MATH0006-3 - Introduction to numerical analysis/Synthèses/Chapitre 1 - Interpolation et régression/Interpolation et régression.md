# Interpolation et régression

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · suivant : [[Méthodes directes et factorisation LU]]

> [!warning] Tombé à l'examen
> **Janvier 2025** (10 pts) : loi exponentielle linéarisée. Degré optimal par les variances en 2015, 2018 et 2019 ; exposant d'une loi de puissance en août 2018. Le formulaire 2026 donne la variance et une base orthogonale, mais **plus les équations normales**.

## Interpoler ou régresser ?

| | Interpolation | Régression |
| --- | --- | --- |
| la courbe passe | exactement par tous les points | au plus près des points |
| pour | données exactes, peu de points | mesures bruitées, loi physique connue |
| danger | oscillations si le degré est élevé | mauvais choix de modèle |

## Interpolation de Lagrange

Par $n$ points d'abscisses distinctes passe **un seul** polynôme de degré $\le n-1$ :

$$\boxed{P(x)=\sum_{i=1}^n u(x_i)\,l_i(x),\qquad l_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}}$$

$l_i$ vaut 1 en $x_i$ et 0 aux autres points : c'est tout le truc. L'erreur vaut

$$e(x)=\frac{u^{(n)}(\xi)}{n!}(x-x_1)\cdots(x-x_n)$$

Avec beaucoup de points équidistants, le polynôme oscille fortement près des bords et devient très sensible aux perturbations.

**Exemple (TP7).** Points $(0;1),(1;-1),(2;-3),(3;1)$ → $P(x)=x^3-3x^2+1$. Vérification immédiate : $P(2)=8-12+1=-3$ ✓

Lagrange sert surtout à **fabriquer des formules** : on interpole, puis on dérive ([[Dérivation numérique et Richardson]]) ou on intègre ([[Intégration numérique]]).

## Régression linéaire

![[ananum-regression.svg|740]]

On cherche $a$ et $b$ tels que $u(x_i)\approx ax_i+b$, en minimisant $E(a,b):=\sum_{i=1}^ne_i^2$, où $e_i=u(x_i)-(ax_i+b)$. Annuler $\partial E/\partial a$ et $\partial E/\partial b$ donne les **équations normales** :

$$\boxed{\begin{pmatrix}\displaystyle\sum_{i=1}^nx_i^2&\displaystyle\sum_{i=1}^nx_i\\\displaystyle\sum_{i=1}^nx_i&n\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}\displaystyle\sum_{i=1}^nx_iu(x_i)\\\displaystyle\sum_{i=1}^nu(x_i)\end{pmatrix}}$$

**Pourquoi des carrés ?** Les erreurs positives et négatives ne se compensent pas, et $E$ est convexe et dérivable : le minimum s'obtient par un système linéaire. Contrepartie : une valeur aberrante pèse très lourd.

**Cas général**, avec des fonctions de base $\phi_1,\dots,\phi_m$, on cherche $u(x)\approx\sum_{j=1}^ma_j\phi_j(x)$. Avec le produit scalaire $\langle f,g\rangle:=\sum_{i=1}^nf(x_i)g(x_i)$ :

$$\sum_{j=1}^m\langle\phi_k,\phi_j\rangle\,a_j=\langle u,\phi_k\rangle\qquad k=1,\dots,m$$

La régression reste « linéaire » tant que les **coefficients** apparaissent linéairement : $a\ln x+b$ convient très bien.

## Linéariser une loi

| Loi | On trace | Pente | Ordonnée |
| --- | --- | --- | --- |
| $y=Ce^{ax}$ | $\ln(y)$ en fonction de $x$ | $a$ | $b=\ln C$ |
| $y=Cx^a$ | $\ln(y)$ en fonction de $\ln(x)$ | $a$ | $b=\ln C$ |
| $e_{n+1}=Ce_n^p$ | $\ln e_{n+1}$ en fonction de $\ln e_n$ | $p$ (ordre) | $\ln C$ |

Si une donnée est nulle, on décale d'abord, par exemple $\ln(x+1)$.

### Exemple résolu - demi-vie d'un médicament (janv. 2025)

$C(t)=ae^{-\lambda t}$ avec $t=0,1,2,3$ h et $C=12;\ 9;\ 6{,}5;\ 5$ mg/l. On pose $\ln C=A-\lambda t$ :

$$\begin{pmatrix}14&6\\6&4\end{pmatrix}\begin{pmatrix}-\lambda\\A\end{pmatrix}=\begin{pmatrix}10{,}77\\8{,}16\end{pmatrix}\;\Rightarrow\;\lambda=0{,}295\ \mathrm{h^{-1}},\quad a=e^{2{,}484}\approx12{,}0\ \mathrm{mg/l}$$

Demi-vie : $t_{1/2}=\ln2/\lambda\approx\mathbf{2{,}35}$ **h**. (Le corrigé donne 2,31 h avec $\lambda$ arrondi à 0,3. Oublier l'unité coûte 1 point.)

### Exemple résolu - ordre de convergence (TP1)

Itérés $0{,}5034;\ 1{,}3679;\ 0{,}7981;\ 1{,}1003$, limite 1. Les erreurs $e_n:=\lvert x_n-\bar x\rvert$ sont $0{,}4966;\ 0{,}3679;\ 0{,}2019;\ 0{,}1003$, soit **trois** couples $(\ln e_n,\ln e_{n+1})$. La régression donne $p\approx1{,}40$ : convergence superlinéaire.

## Polynômes orthogonaux

La base $1,x,x^2,\dots$ est un mauvais choix : sur $[0,1]$ ces fonctions se ressemblent, et le système est mal conditionné. Avec une famille **orthogonale** $(p_0,\dots,p_k)$, c'est-à-dire $\langle p_i,p_j\rangle=0$ pour tout $i\ne j$, la matrice devient diagonale :

$$\boxed{a_i=\frac{\langle u,p_i\rangle}{\langle p_i,p_i\rangle}}$$

Trois avantages, à citer si on demande « pourquoi » (sept. 2017) :

1. plus aucun système à résoudre, donc plus stable ;
2. augmenter le degré **ne change pas** les coefficients déjà calculés ;
3. la variance se met à jour en un seul terme.

> [!warning] Le piège du vrai ou faux (janv. 2022)
> Ajouter un **degré** est gratuit. Ajouter un **point** change le produit scalaire, donc toute la base : il faut tout recommencer.

**Construire la base** (Gram-Schmidt) : $p_i=x^i-\sum_{j<i}\dfrac{\langle x^i,p_j\rangle}{\langle p_j,p_j\rangle}p_j$, avec $p_0=1$.

Un produit scalaire est symétrique, linéaire, et vérifie $\langle f,f\rangle\ge0$ avec égalité seulement si $f=0$. Pour une somme sur $n$ points, cette dernière propriété exige un degré $\le n-1$.

## Choisir le degré

On note $q_k$ le polynôme de **régression** de degré $k$, $q_k=\sum_{i=0}^ka_ip_i$. Sa variance est

$$\sigma_k^2=\frac1n\sum_{i=1}^n\left(u(x_i)-q_k(x_i)\right)^2$$

Une base orthogonale simplifie le calcul :

$$\boxed{\sigma_k^2=\frac1n\left(\langle u,u\rangle-\sum_{i=0}^k\frac{\langle p_i,u\rangle^2}{\langle p_i,p_i\rangle}\right)=\sigma_{k-1}^2-\frac1n\frac{\langle p_k,u\rangle^2}{\langle p_k,p_k\rangle}}$$

On a $\sigma_0^2>\sigma_1^2>\dots>\sigma_{n-1}^2=0$. On s'arrête au degré après lequel elle **ne diminue plus nettement** : au-delà, on ajuste le bruit (*overfitting*).

> [!tip] Le changement de variable
> Le tableau du formulaire vaut pour les abscisses 0, 1, 2, 3, 4. Si $x=0,5,10,15,20$, pose $t=x/5$, puis reviens à $x$ à la fin. Le formulaire note les polynômes orthogonaux $q_i$ ; ici, comme dans les slides, ce sont les $p_i$, et $q_k$ désigne la régression.

### Exemple résolu - quel degré ? (août 2019)

$x=0,5,10,15,20$ ; $u(x)=0{,}5;\ 2;\ 2;\ 1;\ -1$. Avec $t=x/5$ :

| $k$ | $\langle u,p_k\rangle$ | $\langle p_k,p_k\rangle$ | $a_k$ | $\sigma_k^2$ |
| :-: | :-: | :-: | :-: | :-: |
| 0 | 4,5 | 5 | 0,9 | 1,24 |
| 1 | −4 | 10 | −0,4 | 0,92 |
| 2 | −8 | 14 | −0,571 | **0,0057** |
| 3 | 0,6 | 14,4 | 0,042 | 0,0007 |

La variance s'effondre au degré 2, puis stagne : **degré 2**.

$$q_2(x)=0{,}9-0{,}4(t-2)-\tfrac47(t^2-4t+2)=0{,}557+0{,}377x-0{,}0229x^2$$

![[ananum-degre-aout-2019.svg|740]]

La droite rate la forme en cloche des mesures. La parabole passe à 0,13 au plus de chaque point. Le degré 3 se confond presque avec elle : il ajoute un coefficient sans rien apprendre de plus.

## Où relire

- interpolation : [[2017 - 1.Introduction.pdf#page=15|slide 1-15]], [[2017 - 1.Introduction.pdf#page=16|slide 1-16]] ; moindres carrés : [[2017 - 1.Introduction.pdf#page=19|slide 1-19]] à [[2017 - 1.Introduction.pdf#page=21|1-21]] ; non linéaire : [[2017 - 1.Introduction.pdf#page=24|slide 1-24]]
- polynômes orthogonaux : [[2017 - 1.Introduction.pdf#page=28|slide 1-28]] à [[2017 - 1.Introduction.pdf#page=30|1-30]] ; variance : [[2017 - 1.Introduction.pdf#page=31|slide 1-31]] ; loi de puissance : [[2017 - 1.Introduction.pdf#page=33|slide 1-33]]
- exercices : [[2017 - TP1 - Enoncé.pdf#page=1|TP1]] (pas de corrigé disponible)
