# Équations différentielles

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Intégration numérique]] · suivant : [[Questions d'examen - Analyse numérique]]

> [!warning] Tombé à l'examen
> **Janvier 2026** (10 pts) : Euler explicite, Euler implicite avec Newton, stabilité.

> [!question] Chapitre à compléter
> Ni les slides de 2017 ni les TP ne couvrent cette matière. Cette note s'appuie sur l'examen et le formulaire de janvier 2026, sur la synthèse 2025, et sur des **compléments de ma part**, signalés par *(complément)*. Compare avec tes slides de cette année. Les notations sont donc celles du **formulaire 2026**, et celles des slides pour Newton.

## Le problème

On cherche $x(t)$ tel que $x'=f(x,t)$ avec $x(t_0)=x_0$. $x$ peut être un vecteur. On avance par pas de $h$ : $\bar x_i\approx x(t_0+ih)$.

*(Complément)* Une équation d'ordre 2 se ramène à un système d'ordre 1 : pour $y''=g(y,y',t)$, on pose $v=y'$, d'où $y'=v$ et $v'=g(y,v,t)$.

## Les méthodes du formulaire

| Méthode | Formule | Ordre | Type |
| --- | --- | :-: | --- |
| Euler explicite | $\bar x_{i+1}=\bar x_i+hf(\bar x_i,t_i)$ | 1 | explicite |
| Euler implicite | $\bar x_{i+1}=\bar x_i+hf(\bar x_{i+1},t_{i+1})$ | 1 | **implicite** |
| Runge-Kutta 2 | $\bar x_{i+1}=\bar x_i+\frac h2f(\bar x_i,t_i)+\frac h2f(\bar x_i+hf(\bar x_i,t_i),t_{i+1})$ | 2 | explicite |
| Adams-Bashforth 2 | $\bar x_{i+1}=\bar x_i+\frac h2\left[3f(\bar x_i,t_i)-f(\bar x_{i-1},t_{i-1})\right]$ | 2 | explicite, 2 pas |
| Adams-Moulton 2 | $\bar x_{i+1}=\bar x_i+\frac h2\left[f(\bar x_i,t_i)+f(\bar x_{i+1},t_{i+1})\right]$ | 2 | **implicite** |

**Lien avec l'intégration** *(complément)* : $x(t_{i+1})=x(t_i)+\int f\,dt$. Euler prend un rectangle, Adams-Moulton 2 un trapèze, et RK2 un trapèze dont le bout droit est prédit par Euler.

**Runge-Kutta 4** *(formule en complément, citée sans formule dans la synthèse 2025)* : ordre 4, 4 évaluations par pas.

$$\bar x_{i+1}=\bar x_i+\frac h6(k_1+2k_2+2k_3+k_4),\quad\begin{aligned}k_1&=f(\bar x_i,t_i)&k_2&=f(\bar x_i+\tfrac h2k_1,t_i+\tfrac h2)\\k_3&=f(\bar x_i+\tfrac h2k_2,t_i+\tfrac h2)&k_4&=f(\bar x_i+hk_3,t_i+h)\end{aligned}$$

**Que choisir ?**

- **Explicite** : un simple calcul par pas, mais instable si $h$ est trop grand.
- **Implicite** : l'inconnue est des deux côtés, il faut résoudre une équation à chaque pas (Newton si $f$ est non linéaire). En échange, bien plus stable, donc adapté aux problèmes **raides**.
- **Multipas (Adams)** : une seule nouvelle évaluation de $f$ par pas, mais il faut une autre méthode pour démarrer.

**Comparaison sur $x'=-2x$, $x(0)=1$, $h=0{,}1$** (valeur exacte $e^{-0{,}2}=0{,}8187$) :

| Méthode | $\bar x_1$ | Erreur |
| --- | :-: | :-: |
| Euler explicite | $1-0{,}2=0{,}8$ | 0,019 |
| Euler implicite | $1/1{,}2=0{,}8333$ | 0,015 |
| RK2 | $1-0{,}1-0{,}08=0{,}82$ | 0,0013 |
| Adams-Moulton 2 | $0{,}9/1{,}1=0{,}8182$ | 0,0005 |

## Stabilité

Deux notions à ne pas confondre.

### 1. L'équation est-elle stable ?

On regarde les valeurs propres de la jacobienne de $f$ au point considéré :

$$\boxed{\operatorname{Re}(\lambda_i)<0\ \text{pour toutes : stable}}\qquad\operatorname{Re}(\lambda_i)>0\ \text{pour une seule : instable}$$

Localement, les écarts se comportent comme $e^{\lambda t}$.

### 2. La méthode est-elle stable ? *(complément)*

On teste sur $x'=\lambda x$ avec $\lambda<0$. Chaque pas multiplie par un facteur constant, qui doit rester inférieur à 1 en valeur absolue :

| Méthode | Facteur | Stable si |
| --- | :-: | --- |
| Euler explicite | $1+h\lambda$ | $h<2/\lvert\lambda\rvert$ |
| Euler implicite | $\dfrac1{1-h\lambda}$ | toujours |
| Adams-Moulton 2 | $\dfrac{1+h\lambda/2}{1-h\lambda/2}$ | toujours |

![[ananum-euler.svg|740]]

Ici $\lambda=-10$ : la limite est $h=0{,}2$. Au-delà, Euler explicite oscille et explose alors que la vraie solution tend vers 0.

## Exemple résolu - janvier 2026, question 2

$$x'=-xy+2,\qquad y'=\cos(x+y),\qquad(x_0,y_0)=(0;1),\quad h=0{,}1$$

**(i) Euler explicite.** Calculatrice en **radians** :

$$\begin{pmatrix}x_1\\y_1\end{pmatrix}=\begin{pmatrix}0\\1\end{pmatrix}+0{,}1\begin{pmatrix}2\\\cos1\end{pmatrix}=\begin{pmatrix}\mathbf{0{,}2}\\\mathbf{1{,}054}\end{pmatrix}$$

**(ii) Euler implicite.** On écrit le système, puis on le met sous la forme $F=0$ :

$$F(\underline x)=\begin{pmatrix}x-0{,}1(-xy+2)\\y-1-0{,}1\cos(x+y)\end{pmatrix}=0,\qquad\frac{\partial F(\underline x)}{\partial\underline x}=\begin{pmatrix}1+0{,}1y&0{,}1x\\0{,}1\sin(x+y)&1+0{,}1\sin(x+y)\end{pmatrix}$$

Une itération de Newton depuis $(0;1)$, avec la convention des slides ($\frac{\partial F}{\partial\underline x}\underline\Delta=F$, puis on soustrait) :

$$\begin{pmatrix}1{,}1&0\\0{,}084&1{,}084\end{pmatrix}\begin{pmatrix}\Delta_x\\\Delta_y\end{pmatrix}=\begin{pmatrix}-0{,}2\\-0{,}054\end{pmatrix}\Rightarrow\underline\Delta=\begin{pmatrix}-0{,}1818\\-0{,}0357\end{pmatrix}\Rightarrow\boxed{(x_1,y_1)\approx(0{,}182;\ 1{,}036)}$$

**(iii) Stabilité en $(0;1)$.** On prend la jacobienne de $f$, le **second membre** :

$$\frac{\partial f}{\partial\underline x}=\begin{pmatrix}-y&-x\\-\sin(x+y)&-\sin(x+y)\end{pmatrix}_{(0;1)}=\begin{pmatrix}-1&0\\-0{,}841&-0{,}841\end{pmatrix}$$

Matrice triangulaire : $\lambda=-1$ et $\lambda=-0{,}841$. Toutes deux négatives, donc **stable**.

> [!warning] Deux jacobiennes différentes
> Newton utilise celle de $F(\underline x)=\underline x-\underline x_0-hf(\underline x)$. La stabilité utilise celle de $f$. Elles sont liées par $\frac{\partial F}{\partial\underline x}=I-h\frac{\partial f}{\partial\underline x}$, ce qui permet de vérifier l'une avec l'autre.

## Où relire

- énoncé de janvier 2026 : [[2026 - Janv - Solution_Jean Putters.pdf#page=9|en français]] ; formulaire : [[2026 - Janv - Solution_Jean Putters.pdf#page=8|page 2 du questionnaire]] ; copie : [[2026 - Janv - Solution_Jean Putters.pdf#page=13|question 2]]
- comparaison des méthodes : [[2025 - Synthèse_méthodes.pdf#page=3|synthèse 2025]]
