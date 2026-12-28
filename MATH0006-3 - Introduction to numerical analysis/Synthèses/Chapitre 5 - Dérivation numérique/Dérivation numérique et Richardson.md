# Dérivation numérique et Richardson

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Systèmes non linéaires]] · suivant : [[Intégration numérique]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2025** (10 pts) : construire une formule pour $f''$ et donner son ordre. **Janvier 2026** (3 pts) : Richardson et les arrondis. Presque toujours le même schéma : **formule, ordre, Richardson**.

La dérivation symbolique est très efficace, mais elle suppose une formule. Avec des mesures ou une fonction implicite, il faut dériver numériquement : les formules sont simples, mais les **arrondis** sont énormes.

## Les formules de base

| Formule $F_h$ | Approxime | Ordre 🔴 |
| --- | :-: | :-: |
| 🔴 $\dfrac{f(x+h)-f(x)}h$ (méthode naïve) | $f'$ | 1 |
| $\dfrac{f(x+h)-f(x-h)}{2h}$ (centrée) | $f'$ | **2** |
| 🔴 $\dfrac{-3f(x)+4f(x+h)-f(x+2h)}{2h}$ (d'un seul côté) | $f'$ | 2 |
| $\dfrac{f(x-2h)-8f(x-h)+8f(x+h)-f(x+2h)}{12h}$ | $f'$ | 4 |
| $\dfrac{f(x+h)-2f(x)+f(x-h)}{h^2}$ | $f''$ | 2 |

🔴 **Ordre $k$** : l'erreur $E(h):=F_h-f'(x)$ est en $\mathcal O(h^k)$. Diviser $h$ par 2 divise l'erreur par $2^k$. Pour la méthode naïve, $\lvert E(h)\rvert\le\frac C2h$, où $C$ borne $\lvert f''\rvert$. La symétrie des formules centrées annule les puissances impaires, d'où l'ordre gagné.

## Construire une formule

1. Développer chaque valeur en Taylor autour de $x$ : $f(x+a)=f+af'+\frac{a^2}2f''+\frac{a^3}6f'''+\dots$
2. Chercher la combinaison linéaire qui **élimine** le plus de termes possible, sauf ceux qu'on veut. Au besoin, résoudre un système pour les coefficients.
3. Isoler la dérivée voulue, en divisant **aussi** le reste : un reste en $\mathcal O(h^4)$ divisé par $h^2$ donne l'ordre 2.

**Exemple, d'un seul côté** : $4f(x+h)-f(x+2h)=3f(x)+2hf'(x)+\mathcal O(h^3)$, car les $f''$ s'annulent ($\frac42-\frac42=0$). On divise par $2h$ : ordre 2.

> [!tip] Contrôle en 5 secondes
> La somme des coefficients doit être **nulle** (la dérivée d'une constante vaut 0). Teste ensuite avec $f=x^2$ en $x=0$.

### Exemple résolu - dérivée seconde avec quatre points (janv. 2025)

Points $x$, $x-2h$, $x+h$, $x+3h$. On cherche $a\,f(x-2h)+b\,f(x+h)+c\,f(x+3h)$ sans $f'$ ni $f'''$ :

$$\begin{cases}-2a+b+3c=0&(f')\\-8a+b+27c=0&(f''')\end{cases}\Rightarrow a=4,\ b=5,\ c=1$$

La combinaison vaut $10f(x)+15h^2f''(x)+\mathcal O(h^4)$, d'où

$$\boxed{f''(x)=\frac{4f(x-2h)+5f(x+h)+f(x+3h)-10f(x)}{15h^2}+\mathcal O(h^2)}$$

**Ordre 2.** Contrôles : $4+5+1-10=0$ ✓ ; avec $f=x^2$ en 0, $(16+5+9)h^2/15h^2=2$ ✓

### Exemple résolu - force centrifuge (TP7)

Positions en $t=0,1,3$ s, donc $f(t-h),f(t),f(t+2h)$ avec $h=1$ :

$$f''(t)\approx\frac{2f(t-h)-3f(t)+f(t+2h)}{3h^2}$$

Pour $x=0,10,70$ et $y=0,40,70$ : $a_x=\frac{40}3$ et $a_y=-\frac{50}3$, donc $\|a\|=21{,}3$ m/s², soit **2,2 g**.

## Pourquoi ne pas prendre $h$ minuscule ?

![[ananum-erreur-h.svg|740]]

Diminuer $h$ réduit l'erreur de **troncature**, mais on soustrait deux nombres presque égaux puis on divise par $h$ : l'erreur d'**arrondi** grandit en $1/h$. Pour $f(x)=x^4$ en 1, le cours obtient au mieux 8 chiffres corrects avec la formule naïve et 11 avec la centrée.

*(Complément)* 🔴 Pour la formule centrée, avec $\lvert f\rvert\le C$ et $\lvert f'''\rvert\le D$ : $\lvert E(h)\rvert\approx\dfrac{C\epsilon_M}h+\dfrac D6h^2$, minimal pour $h=\sqrt[3]{3C\epsilon_M/D}$, de l'ordre de $10^{-5}$ en double précision.

## Extrapolation de Richardson

**Idée** : on connaît la **forme** de l'erreur. Deux approximations avec des pas différents suffisent donc pour éliminer son terme principal, sans prendre $h$ minuscule.

Si $g_h=g+c_1h+c_2h^2+c_3h^3+\cdots$ converge linéairement vers $g$, alors 🔴 $2g_{\frac h2}-g_h$ converge **quadratiquement**. La slide 8 donne aussi une version « divisée par 10 » : le bon coefficient est $\frac{10g_{h/10}-g_h}9$.

On note $G_{i,j}$ l'approximation débarrassée des termes jusqu'à l'ordre $j$. Avec des pas divisés par 2 :

$$G_{i,j}=\frac{G_{i,j-1}-\frac1{2^j}G_{i-1,j-1}}{1-\frac1{2^j}}\qquad\begin{array}{c|lllll}h&G_{0,0}\\&&\searrow\\\frac h2&G_{1,0}&\to&G_{1,1}\\&&\searrow&&\searrow\\\frac h4&G_{2,0}&\to&G_{2,1}&\to&G_{2,2}\\\hline&\mathcal O(h)&&\mathcal O(h^2)&&\mathcal O(h^3)\end{array}$$

**Version générale du formulaire**, avec des pas $h,qh,q^2h,\dots$ :

$$\boxed{G_{i,j}=\frac{G_{i,j-1}-q^{kj}\,G_{i-1,j-1}}{1-q^{kj}}}$$

- $q$ est le **rapport** entre un pas et le précédent.
- 🔴 $k=1$ si l'erreur contient toutes les puissances ($h,h^2,h^3\dots$), $k=2$ si elles sont paires ($h^2,h^4\dots$), comme pour les **formules centrées** et les trapèzes.

**Cas le plus courant**, la formule centrée ($q=\frac12$, $k=2$) : $\dfrac{g_{\frac h2}-\frac14g_h}{\frac34}$ converge en $\mathcal O(h^4)$.

> [!warning] Choisir $q$ et $k$
> - Lis $q$ dans **tes** pas : avec $h=0{,}4$ et $0{,}1$, $q=\frac14$, pas $\frac12$.
> - Une formule non symétrique d'ordre 1 a $k=1$.
> - Si l'erreur est en $h^{1/2}$ (TP7, question 8), refais l'élimination à la main : $\dfrac{\sqrt2\,g_{\frac h2}-g_h}{\sqrt2-1}$.

**Exemple du cours** : dérivée de $e^x$ en 0, formule centrée.

| $h$ | $G_{i,0}$ | $G_{i,1}$ | $G_{i,2}$ |
| :-: | :-: | :-: | :-: |
| $2^{-1}$ | 1,0421906 | | |
| $2^{-2}$ | 1,0104493 | 0,9998688 | |
| $2^{-3}$ | 1,0026062 | 0,9999918 | **1,00000005** |

Avec $h=\frac18$ seulement, on a déjà 7 décimales. Avec deux lignes de plus, le cours atteint 14 décimales.

> [!note] Vrai ou faux (janv. 2026) : « Richardson fait disparaître les erreurs d'arrondi »
> **Faux.** Il élimine des termes de **troncature**. Les arrondis déjà présents dans $g_h$ et $g_{\frac h2}$ passent dans la combinaison. La slide 7 dit pourtant « *we get rid of the roundoff errors* » : comprends qu'on **évite** les $h$ minuscules où ils dominent.

### Exemple résolu - la voiture de course (TP7)

Positions $-160,-80,10,110,200$ m en $t=0,\dots,4$ s. Vitesse en $t=2$ ?

- $h=2$ : $G_{0,0}=\dfrac{200+160}4=90$ ; $h=1$ : $G_{1,0}=\dfrac{110+80}2=95$
- $q=\frac12$, $k=2$ : $G_{1,1}=\dfrac{4\cdot95-90}3=\mathbf{96{,}7}$ **m/s**

### Exemple résolu - formule, ordre et Richardson (août 2019)

$f$ connue en $x$, $x+h$, $x+3h$. Avec $f(x+3h)-3f(x+h)=-2f(x)+3h^2f''(x)+\mathcal O(h^3)$ :

$$f''(x)\approx g_h=\frac{f(x+3h)-3f(x+h)+2f(x)}{3h^2}\qquad\text{ordre 1}$$

Les points $1;\ 1{,}1;\ 1{,}3;\ 1{,}9$ donnent $h=0{,}3$ (avec 1 ; 1,3 ; 1,9) et $h=0{,}1$ (avec 1 ; 1,1 ; 1,3). Donc $q=\frac13$, $k=1$ :

$$f''(1)\approx G_{1,1}=\frac{g_{0{,}1}-\frac13g_{0{,}3}}{1-\frac13}=\frac{3g_{0{,}1}-g_{0{,}3}}2\qquad\text{ordre 2}$$

## Où relire

- méthode naïve : [[5.derivatives_2023.pdf#page=3|slides 3]], [[5.derivatives_2023.pdf#page=4|4]] ; centrée : [[5.derivatives_2023.pdf#page=5|5]] ; construire une formule : [[5.derivatives_2023.pdf#page=6|6]]
- Richardson : [[5.derivatives_2023.pdf#page=7|7 à 9]] ; tableau : [[5.derivatives_2023.pdf#page=10|10]], [[5.derivatives_2023.pdf#page=11|11]]
- exercices : [[2017 - TP7 - Enoncé.pdf#page=1|TP7]] et son [[2016 - TP7 - Solution.pdf#page=1|corrigé]]
