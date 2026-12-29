# À connaître par cœur - Analyse numérique

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · voir aussi : [[Formulaire - Analyse numérique]], [[Questions d'examen - Analyse numérique]]

Les formules importantes **absentes du formulaire d'examen de 2026** ([[2026 - Août - Enoncé.pdf#page=2|voir ce formulaire]], identique en janvier et en août). Celles qui y sont déjà ne sont pas répétées ici.

*Repère : ⭐ = a déjà servi à un examen de 2021 à 2026, exercice ou vrai ou faux. À apprendre en premier.*

## 1. Systèmes linéaires

→ [[1.1 - Méthodes directes et factorisation LU|LU]], [[1.2 - Conditionnement et erreurs|conditionnement]], [[1.3 - Méthodes itératives|méthodes itératives]]

**⭐ Résoudre avec LU**

$$m_{ik}=\frac{a_{ik}}{a_{kk}},\quad R_i\leftarrow R_i-m_{ik}R_k\qquad\qquad\boxed{PA=LU\;\Rightarrow\;Ly=Pb,\ \text{puis}\ Ux=y}$$

$L$ contient les $m_{ik}$, avec des 1 sur la diagonale. Pivotage partiel : on amène en pivot le plus grand $\lvert a_{ik}\rvert$ de la colonne.

**⭐ Coûts**

| Opération | Coût |
| --- | --- |
| élimination de Gauss, ou LU | $\approx\frac23n^3$ |
| descente ou remontée | $\mathcal O(n^2)$ |
| produit $Ax$, ou une itération de Jacobi ou de Gauss-Seidel | $\approx2n^2$, ou $\approx2\times$ le nombre de non-nuls si $A$ est creuse |

**⭐ Bornes sur l'erreur**

$$\text{erreur sur }b:\ \boxed{\frac{\|\delta x\|}{\|x\|}\le\kappa(A)\frac{\|\delta b\|}{\|b\|}}\qquad\text{erreur sur }A:\ \frac{\|\delta x\|}{\|x+\delta x\|}\le\kappa(A)\frac{\|\delta A\|}{\|A\|}$$

Avec le résidu $r=b-A\bar x$ : remplacer $\delta b$ par $r$ dans la première.

**⭐ Gauss-Seidel** ($Q=L+D$) : on utilise tout de suite les nouvelles valeurs.

$$\boxed{x_i^{(k+1)}=\frac1{a_{ii}}\left(b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}\right)}$$

**Jacobi** ($Q=D$) : la même formule, avec seulement les anciennes valeurs $x_j^{(k)}$.

**Relaxation**, où $g$ est le pas de Gauss-Seidel : $x^{(k+1)}=(1-\omega)x^{(k)}+\omega\,g(x^{(k)})$

**⭐ Convergence**

$$e^{(k)}=(I-Q^{-1}A)\,e^{(k-1)}\qquad\boxed{\text{converge depuis tout départ}\iff\text{tous les }\lvert\lambda_i(I-Q^{-1}A)\rvert<1}$$

- Gauss-Seidel : $I-Q^{-1}A=-(L+D)^{-1}U$ ; Jacobi : $I-D^{-1}A$.
- Condition **suffisante seulement** : $\sum_{j\ne i}\lvert a_{ij}\rvert<\lvert a_{ii}\rvert$ pour toute ligne $i$.

## 2. Valeurs propres

→ [[2.1 - Valeurs propres et méthode de la puissance|valeurs propres]]

**⭐ Méthode de la puissance**

$$\boxed{w^{(k+1)}=Az^{(k)},\qquad z^{(k+1)}=\frac{w^{(k+1)}}{\|w^{(k+1)}\|}}\qquad\boxed{\lambda\approx\frac{v^TAv}{v^Tv}}\qquad\text{taux}\ \left\lvert\frac{\lambda_2}{\lambda_1}\right\rvert$$

| On cherche $\lambda$ | Puissance sur | On récupère |
| --- | --- | --- |
| ⭐ de plus grand module | $A$ | $\lambda$ |
| ⭐ de plus petit module | $A^{-1}$ : résoudre $Aw^{(k+1)}=z^{(k)}$ par LU | $1/\lambda$ |
| la plus éloignée de $m$ | $A-mI$ | $\lambda-m$ |
| la plus proche de $m$ | $(A-mI)^{-1}$ | $1/(\lambda-m)$ |

Le quotient $\frac{v^TAv}{v^Tv}$, calculé avec la matrice **$A$ de départ**, donne directement $\lambda$ dans les quatre cas.

- ⭐ **Valeurs singulières** : $\sigma_i=\sqrt{\lambda_i(A^TA)}$
- **Contrôles gratuits** : $\sum\lambda_i=\operatorname{tr}A$ et $\prod\lambda_i=\det A$
- **Déflation** (dans le formulaire) : seulement si $A$ est **symétrique** et $\|v^{(1)}\|_2=1$
- **QR** : $A_k=Q_kR_k$, puis $A_{k+1}=R_kQ_k$. Donne toutes les valeurs propres, mais remplit les matrices creuses ⭐

## 3. Régression

→ [[3.1 - Interpolation et régression|régression]]

**⭐ Droite $y=ax+b$**

$$\boxed{\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}\sum x_iu_i\\\sum u_i\end{pmatrix}}$$

**Fonctions de base quelconques** : $\sum_j\langle\phi_k,\phi_j\rangle a_j=\langle u,\phi_k\rangle$, avec $\langle f,g\rangle=\sum_if(x_i)g(x_i)$

**⭐ Avec la base orthogonale du formulaire** (5 points équidistants)

$$\boxed{P_k=\sum_{i=0}^ka_iq_i,\qquad a_i=\frac{\langle u,q_i\rangle}{\langle q_i,q_i\rangle}}\qquad\sigma_k^2=\sigma_{k-1}^2-\frac1n\frac{\langle u,q_k\rangle^2}{\langle q_k,q_k\rangle}$$

- Changement de variable : $t=\dfrac{x-x_0}{\Delta x}$, où $\Delta x$ est l'écart entre deux points. Pour dériver : $\dfrac{dP}{dx}=\dfrac1{\Delta x}\dfrac{dP}{dt}$ et $\dfrac{d^2P}{dx^2}=\dfrac1{\Delta x^2}\dfrac{d^2P}{dt^2}$.
- Degré à garder : celui après lequel $\sigma_k^2$ ne diminue presque plus. Calculer jusqu'au degré 3 au moins.

**⭐ Linéariser**

| Loi | Droite | Pente | Ordonnée |
| --- | --- | :-: | :-: |
| $y=Cx^a$ | $\ln y$ selon $\ln x$ | $a$ | $\ln C$ |
| ⭐ $y=Ce^{ax}$ | $\ln y$ selon $x$ | $a$ | $\ln C$ |
| ⭐ $e_{n+1}=Ce_n^p$ | $\ln e_{n+1}$ selon $\ln e_n$ | $p$ (ordre) | $\ln C$ |

⭐ Demi-vie, pour $y=Ce^{-\lambda t}$ : $t_{1/2}=\dfrac{\ln2}\lambda$

## 4. Équations non linéaires

→ [[4.1 - Équations non linéaires|une équation]], [[4.2 - Systèmes non linéaires|systèmes]]

**Ordre $p$** : $\lvert x_k-\bar x\rvert\le c\,\lvert x_{k-1}-\bar x\rvert^p$ (avec $c<1$ si $p=1$)

| Méthode | Ordre |
| --- | :-: |
| bissection, point fixe | 1 |
| sécante | 1,618 |
| Müller | 1,84 |
| Newton, si $f'(\bar x)\ne0$ | 2 |

**Bissection**, nombre d'itérations pour une précision $\epsilon$ : $k\ge\log_2\dfrac{b-a}{2\epsilon}$

**Point fixe** $x_{k+1}=g(x_k)$ : converge si on part assez près et si

$$\lvert g'(\bar x)\rvert<1\qquad\text{⭐ système :}\quad\boxed{\sum_i\left\lvert\frac{\partial G_j}{\partial x_i}\right\rvert<1\ \text{ pour chaque ligne }j}\quad\text{(suffisant)}$$

**⭐ Newton sans inverser**

$$\boxed{\frac{\partial F(\underline x_k)}{\partial\underline x}\,\underline\Delta_k=F(\underline x_k),\qquad\underline x_{k+1}=\underline x_k-\underline\Delta_k}$$

**⭐ Quasi-Newton** : ce que veulent dire $\underline d$ et $\underline y$ dans le formulaire

$$\underline d_{k-1}=\underline x_k-\underline x_{k-1},\qquad\underline y_{k-1}=F(\underline x_k)-F(\underline x_{k-1})\qquad\text{contrôle : }A_k\underline d_{k-1}=\underline y_{k-1}$$

**Racine de multiplicité $m$** : $x_{n+1}=x_n-m\dfrac{f(x_n)}{f'(x_n)}$

**Optimisation**

- Newton : $x_{n+1}=x_n-\dfrac{f'(x_n)}{f''(x_n)}$
- descente du gradient : $\underline x^{(n+1)}=\underline x^{(n)}-d_n\nabla F(\underline x^{(n)})$
- minimum local : $\nabla F=\underline0$ et valeurs propres de la hessienne $\ge0$ (nécessaire), $>0$ (suffisant)

## 5. Dérivation

→ [[5.1 - Dérivation numérique et Richardson|dérivation et Richardson]]

| Formule | Approxime | Ordre |
| --- | :-: | :-: |
| $\dfrac{f(x+h)-f(x)}h$ | $f'$ | 1 |
| $\dfrac{-3f(x)+4f(x+h)-f(x+2h)}{2h}$ | $f'$ | 2 |
| ⭐ $\dfrac{3f(x)-4f(x-h)+f(x-2h)}{2h}$ | $f'$ | 2 |
| ⭐ $\dfrac{f(x)-2f(x-h)+f(x-2h)}{h^2}$ | $f''$ | **1** |

Ordre des formules **centrées** du formulaire : $f'$ à 2 points, ordre 2 ; $f'$ à 4 points, ordre 4 ; $f''$, ordre 2.

**⭐ Construire une formule** : écrire $f(x+a)=f+af'+\frac{a^2}2f''+\frac{a^3}6f'''+\dots$ pour chaque point, éliminer les termes gênants, diviser. Contrôle : la somme des coefficients est nulle.

**⭐ Richardson, le cas simple à retenir** : si l'erreur commence en $h^p$,

$$\boxed{G=\frac{g_{qh}-q^p\,g_h}{1-q^p}}\qquad\text{avec}\quad q=\frac{\text{petit pas}}{\text{grand pas}}$$

| Pas divisé par 2 | $p=1$ | $p=2$ |
| --- | :-: | :-: |
| $G$ | $2g_{\frac h2}-g_h$ | $\dfrac{4g_{\frac h2}-g_h}3$ |

⭐ Dans le $q^{kj}$ du formulaire : $k=1$ si l'erreur contient $h,h^2,h^3\dots$ ; $k=2$ si elle contient $h^2,h^4,h^6\dots$ (formules centrées, trapèzes).

## 6. Intégration

→ [[6.1 - Intégration numérique|intégration]]

**⭐ Trapèzes composites**

$$\boxed{T_h=h\left[\frac{f(a)+f(b)}2+\sum f(\text{points intérieurs})\right]}\qquad I-T_h=-\frac{b-a}{12}h^2f''(\xi)$$

**Simpson composite** (nombre pair d'intervalles) : $S_h=\frac h3\left[f_0+4f_1+2f_2+4f_3+\dots+4f_{n-1}+f_n\right]$, ordre 4

**⭐ Romberg**, avec des pas $h,\frac h2,\frac h4$

$$\boxed{I_{i,1}=\frac{4I_{i,0}-I_{i-1,0}}3\ \text{(Simpson)}\qquad I_{i,2}=\frac{16I_{i,1}-I_{i-1,1}}{15}\ \text{(Boole)}}$$

Erreurs : $\mathcal O(h^2)$, puis $\mathcal O(h^4)$, puis $\mathcal O(h^6)$. Pour affiner : $T_{\frac h2}=\frac12T_h+\frac h2\sum f(\text{nouveaux points})$.

**⭐ Exacte jusqu'au degré**

| Trapèze | Simpson | Simpson 3/8 | Gauss-Legendre à $N$ points |
| :-: | :-: | :-: | :-: |
| 1 | 3 | 3 | $\mathbf{2N-1}$ |

> [!warning] Le $n$ du formulaire
> Pour Gauss-Legendre, il y a $n+1$ points : « $n=2$ » veut dire **3 points**, donc degré $2n+1=5$.

**Gauss-Legendre sur $[a,b]$** (le formulaire donne les racines $r_i$ et les poids $w_i$ sur $[-1,1]$)

$$\boxed{\int_a^bf\,dx\approx\frac{b-a}2\sum_iw_i\,f\!\left(\frac{b-a}2r_i+\frac{a+b}2\right)}$$

## 7. Équations différentielles

→ [[7.1 - Équations différentielles|Euler, Runge-Kutta]], [[7.2 - Méthodes multipas, systèmes et raideur|multipas, systèmes]]

Pour $x'=f(x,t)$, on pose $J=\dfrac{\partial f}{\partial x}$.

**⭐ Stabilité**

| | Une équation | Un système |
| --- | --- | --- |
| ⭐ l'équation est stable | $J<0$ | $\operatorname{Re}(\lambda_j)<0$ pour **toutes** les valeurs propres de la jacobienne |
| ⭐ Euler explicite est stable | $-2<hJ<0$, soit $h<\frac2{\lvert J\rvert}$ | $\lvert1+h\lambda_j\rvert<1$ pour toutes |
| Euler implicite est stable | tout $h>0$ si $J<0$ | tout $h>0$ si tous les $\operatorname{Re}(\lambda_j)<0$ |

**Erreur globale d'Euler explicite** : $EG_i=(1+hJ_i)EG_{i-1}+EL_i$, avec $EL_i=-\frac{h^2}2x''(\xi_i)$

**⭐ Euler implicite avec Newton** : on résout $F(\underline x)=\underline x-\underline x_i-hf(\underline x,t_{i+1})=\underline0$, de jacobienne $I-h\dfrac{\partial f}{\partial\underline x}$

**Taylor d'ordre 2** : $\bar x_{i+1}=\bar x_i+hf+\dfrac{h^2}2\left(\dfrac{\partial f}{\partial x}f+\dfrac{\partial f}{\partial t}\right)$

**Runge-Kutta 4**

$$\bar x_{i+1}=\bar x_i+\tfrac16(K_1+2K_2+2K_3+K_4)\qquad\begin{aligned}K_1&=hf(\bar x_i,t_i)\\K_2&=hf(\bar x_i+\tfrac12K_1,\ t_i+\tfrac h2)\\K_3&=hf(\bar x_i+\tfrac12K_2,\ t_i+\tfrac h2)\\K_4&=hf(\bar x_i+K_3,\ t_i+h)\end{aligned}$$

**Ordre 3, multipas**, avec $f_i=f(\bar x_i,t_i)$

- Adams-Bashforth : $\bar x_{i+1}=\bar x_i+\frac h{12}\left(23f_i-16f_{i-1}+5f_{i-2}\right)$
- Adams-Moulton : $\bar x_{i+1}=\bar x_i+\frac h{12}\left(5f_{i+1}+8f_i-f_{i-1}\right)$

**Prédicteur-correcteur** : on prédit $\bar x_{i+1}$ avec Adams-Bashforth 2, puis on l'injecte à droite dans Adams-Moulton 2 (les deux sont dans le formulaire).

**Équation d'ordre $n$** : poser $y_0=x,\ y_1=x',\dots$ Par exemple $x''=f(x,x',t)$ devient $y_0'=y_1$ et $y_1'=f(y_0,y_1,t)$.

**Ordres** : Euler 1 ; Taylor 2, RK2 et Adams 2 : 2 ; RK4 : 4.
