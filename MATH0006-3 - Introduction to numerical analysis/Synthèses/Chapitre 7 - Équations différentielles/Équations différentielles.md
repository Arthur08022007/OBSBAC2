# Équations différentielles

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Intégration numérique]] · suivant : [[Méthodes multipas, systèmes et raideur]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2026** (10 pts) : Euler explicite, Euler implicite avec Newton, stabilité. Aucun TP disponible ne couvre ce chapitre : refais bien les exemples ci-dessous.

## Le problème

On cherche la fonction $x(t)$ telle que

$$x'(t)=f(x(t),t),\qquad x(t_0)=x_0$$

Sans condition initiale, la solution n'est déterminée qu'à une constante près. On avance par pas de $h=t_{i+1}-t_i$ et on calcule $\bar x_i\approx x(t_i)$. Ici, la barre désigne la valeur **approchée**.

## L'équation est-elle stable ?

Que devient un petit écart sur la condition initiale ?

![[ananum-edo-stabilite.svg|740]]

C'est crucial, parce que chaque pas de calcul introduit une petite erreur, exactement comme si on repartait d'une condition initiale fausse. Si l'équation est instable, cette erreur est amplifiée à tous les pas suivants.

> [!danger] 🔴 Pas dans le formulaire
> On regarde $J(x,t)=\dfrac{\partial f}{\partial x}(x,t)$ au point considéré :
> $$\boxed{J<0\ \Rightarrow\ \text{stable}\qquad J>0\ \Rightarrow\ \text{instable}}$$
> Un écart initial $\epsilon$ devient $e(t)\approx\epsilon\exp\left(\int_{t_0}^tJ(x(s),s)\,ds\right)$.

**Exemple du cours** : $x'=-2tx$ a $J=-2t$. Instable pour $t<0$, stable pour $t>0$ : la stabilité dépend du **point**.

## Euler explicite

On coupe le développement de Taylor $x(t_{i+1})=x(t_i)+hx'(t_i)+\frac{h^2}2x''(t_i)+\cdots$ au premier ordre, avec $x'(t_i)=f(x(t_i),t_i)$ :

$$\boxed{\bar x_{i+1}=\bar x_i+hf(\bar x_i,t_i)}$$

On suit la tangente pendant un pas.

### L'erreur

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{EG_i=(1+hJ_i)\,EG_{i-1}+EL_i},\qquad EL_i=-\frac{h^2}2x''(\xi_i)$$

- $EL$, l'erreur **locale**, est celle commise pendant un seul pas ($\mathcal O(h^2)$).
- $EG$, l'erreur **globale**, est l'écart total avec la vraie solution. L'ancienne erreur est transportée, multipliée par $1+hJ_i$.

*(Complément)* Il faut environ $1/h$ pas pour parcourir une durée fixée : l'erreur globale est donc en $\mathcal O(h)$, et Euler est **d'ordre 1**.

### La méthode est-elle stable ?

Il faut $\lvert1+hJ_i\rvert<1$ :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{-2<hJ_i<0\quad\text{pour tout }i}\qquad\text{soit}\quad h<\frac2{\lvert J_i\rvert}$$

- L'équation est instable ($J>0$) : la méthode ne l'est **jamais** non plus.
- L'équation est **très** stable ($J$ très négatif) : le pas doit être **très petit**. C'est le paradoxe à retenir.

## Euler implicite

On prend $f$ à l'**arrivée** au lieu du départ :

$$\boxed{\bar x_{i+1}=\bar x_i+hf(\bar x_{i+1},t_{i+1})}$$

$\bar x_{i+1}$ est des deux côtés : il faut résoudre une équation non linéaire à chaque pas (Newton, [[Systèmes non linéaires]]). En échange :

> [!danger] 🔴 Pas dans le formulaire
> $$\text{stable si}\quad\left\lvert\frac1{1-hJ_i}\right\rvert<1,\quad\text{donc pour tout pas }h\text{ si l’équation est stable}$$

![[ananum-euler.svg|740]]

Ici $J=-10$, donc la limite de l'explicite est $h=0{,}2$. Au-delà, il oscille et explose alors que la vraie solution tend vers 0.

## Méthodes de Taylor d'ordre supérieur

On garde plus de termes. Il faut alors $x''$, qui s'obtient par dérivation en chaîne :

> [!danger] 🔴 Pas dans le formulaire
> $$x''=\frac{\partial f}{\partial x}f+\frac{\partial f}{\partial t}\qquad\Rightarrow\qquad\bar x_{i+1}=\bar x_i+hf+\frac{h^2}2\left(\frac{\partial f}{\partial x}f+\frac{\partial f}{\partial t}\right)$$
> où tout est évalué en $(\bar x_i,t_i)$.

À l'ordre 3, l'expression contient déjà six termes de dérivées (slide 16). En pratique, on n'utilise que l'ordre 1 : les dérivées sont trop lourdes.

## Runge-Kutta

**Idée** : atteindre la précision de Taylor **sans dériver** $f$, en l'évaluant à plusieurs endroits.

**Ordre 2** (formulaire) : la moyenne entre la pente au départ et la pente à l'arrivée prédite par Euler.

$$\boxed{\bar x_{i+1}=\bar x_i+\frac h2f(\bar x_i,t_i)+\frac h2f\big(\bar x_i+hf(\bar x_i,t_i),\,t_{i+1}\big)}$$

**Ordre 4**, le classique :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{\bar x_{i+1}=\bar x_i+\frac16(K_1+2K_2+2K_3+K_4)}\qquad\begin{aligned}K_1&=hf(\bar x_i,t_i)\\K_2&=hf(\bar x_i+\tfrac12K_1,\ t_i+\tfrac12h)\\K_3&=hf(\bar x_i+\tfrac12K_2,\ t_i+\tfrac12h)\\K_4&=hf(\bar x_i+K_3,\ t_i+h)\end{aligned}$$

Il reproduit Taylor jusqu'à l'ordre 4 : erreur locale en $\mathcal O(h^5)$, pour 4 évaluations de $f$ par pas. Attention, ici $h$ est **inclus** dans les $K_i$.

### Exemple résolu - un pas avec chaque méthode

L'équation de la slide 11 : $x'=-x^2+t$, $x(0)=2$, avec $h=0{,}1$.

- **Euler** : $f(2;0)=-4$, donc $\bar x_1=2-0{,}4=\mathbf{1{,}6}$
- **Taylor 2** : $\frac{\partial f}{\partial x}f+\frac{\partial f}{\partial t}=(-4)(-4)+1=17$, donc $\bar x_1=1{,}6+0{,}005\cdot17=\mathbf{1{,}685}$
- **RK2** : $f(1{,}6;0{,}1)=-2{,}46$, donc $\bar x_1=2+0{,}05(-4-2{,}46)=\mathbf{1{,}677}$
- **RK4** : $K=(-0{,}4;\ -0{,}319;\ -0{,}3337;\ -0{,}2676)$, donc $\bar x_1=\mathbf{1{,}67115}$

| | Euler | Taylor 2 | RK2 | RK4 | exact |
| --- | :-: | :-: | :-: | :-: | :-: |
| $x(0{,}1)$ | 1,6 | 1,685 | 1,677 | 1,67115 | 1,67113 |
| erreur | 0,071 | 0,014 | 0,006 | 0,00001 | |

## Exemple résolu - janvier 2026, question 2

$$x'=-xy+2,\qquad y'=\cos(x+y),\qquad(x_0,y_0)=(0;1),\quad h=0{,}1$$

**(i) Euler explicite.** Calculatrice en **radians** :

$$\begin{pmatrix}x_1\\y_1\end{pmatrix}=\begin{pmatrix}0\\1\end{pmatrix}+0{,}1\begin{pmatrix}2\\\cos1\end{pmatrix}=\begin{pmatrix}\mathbf{0{,}2}\\\mathbf{1{,}054}\end{pmatrix}$$

**(ii) Euler implicite.** On met le système sous la forme $F=0$ :

$$F(\underline x)=\begin{pmatrix}x-0{,}1(-xy+2)\\y-1-0{,}1\cos(x+y)\end{pmatrix}=0,\qquad\frac{\partial F(\underline x)}{\partial\underline x}=\begin{pmatrix}1+0{,}1y&0{,}1x\\0{,}1\sin(x+y)&1+0{,}1\sin(x+y)\end{pmatrix}$$

Une itération de Newton depuis $(0;1)$ :

$$\begin{pmatrix}1{,}1&0\\0{,}084&1{,}084\end{pmatrix}\begin{pmatrix}\Delta_x\\\Delta_y\end{pmatrix}=\begin{pmatrix}-0{,}2\\-0{,}054\end{pmatrix}\Rightarrow\underline\Delta=\begin{pmatrix}-0{,}1818\\-0{,}0357\end{pmatrix}\Rightarrow\boxed{(x_1,y_1)\approx(0{,}182;\ 1{,}036)}$$

**(iii) Stabilité en $(0;1)$.** On prend la jacobienne de $f$, le **second membre** (critère des systèmes : [[Méthodes multipas, systèmes et raideur#Stabilité d'un système|note suivante]]) :

$$\frac{\partial f}{\partial\underline x}=\begin{pmatrix}-y&-x\\-\sin(x+y)&-\sin(x+y)\end{pmatrix}_{(0;1)}=\begin{pmatrix}-1&0\\-0{,}841&-0{,}841\end{pmatrix}$$

Matrice triangulaire : $\lambda=-1$ et $\lambda=-0{,}841$. Toutes deux négatives, donc **stable**.

> [!warning] Deux jacobiennes différentes
> Newton utilise celle de $F(\underline x)=\underline x-\underline x_0-hf(\underline x)$. La stabilité utilise celle de $f$. Elles sont liées par $\frac{\partial F}{\partial\underline x}=I-h\frac{\partial f}{\partial\underline x}$, ce qui permet de vérifier l'une avec l'autre.

## Où relire

- problème : [[7.ode.pdf#page=2|slides 2]], [[7.ode.pdf#page=3|3]] ; stabilité de l'équation : [[7.ode.pdf#page=4|4 à 8]]
- Euler explicite : [[7.ode.pdf#page=10|10]], [[7.ode.pdf#page=11|11]] ; erreur et stabilité : [[7.ode.pdf#page=12|12 à 14]] ; Taylor : [[7.ode.pdf#page=15|15]], [[7.ode.pdf#page=16|16]] ; implicite : [[7.ode.pdf#page=17|17]] ; Runge-Kutta : [[7.ode.pdf#page=18|18]], [[7.ode.pdf#page=19|19]]
- examen : [[2026 - Janv - Solution_Jean Putters.pdf#page=9|énoncé de janvier 2026]], [[2026 - Janv - Solution_Jean Putters.pdf#page=13|copie, question 2]]
