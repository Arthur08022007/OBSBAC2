# Méthodes multipas, systèmes et raideur

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Équations différentielles]] · suivant : [[Questions d'examen - Analyse numérique]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> **Janvier 2026** : stabilité d'un système par les valeurs propres. Adams d'ordre 2 est dans le formulaire, mais n'est pas encore tombé aux sessions dont on a l'énoncé.

## Choisir le pas : méthodes adaptatives

On calcule $\bar x_{i+1}$ de **deux façons** et on compare. Avec RK4 : une fois avec un pas $h$ ($\bar x^{[1]}$), une fois avec deux pas $\frac h2$ ($\bar x^{[2]}$).

- $\lvert\bar x^{[2]}-\bar x^{[1]}\rvert$ petit : le pas suffit ;
- sinon : on réduit le pas et on recommence.

Coût : **11 évaluations** de $f$ (4 + 8, moins la première, commune aux deux).

**Runge-Kutta-Fehlberg** fait la même chose avec seulement **6 évaluations** : les mêmes $K_1,\dots,K_6$ se combinent de deux manières, à l'ordre 4 et à l'ordre 5, et $\lvert\bar x^{[5]}-\bar x^{[4]}\rvert$ estime l'erreur. Retiens l'idée ; les coefficients sont à la [[7.ode.pdf#page=21|slide 21]].

## Méthodes multipas

- **À un pas** (Euler, Runge-Kutta) : on repart de zéro à chaque itération, en oubliant le passé.
- **Multipas** (Adams) : on réutilise les $f(\bar x_{i-j},t_{i-j})$ déjà calculés, donc moins de travail par pas.

> [!danger] 🔴 Forme générale
> $$\bar x_{i+1}=\bar x_i+h\sum_{j=-1}^n\beta_jf(\bar x_{i-j},t_{i-j})\qquad\begin{cases}\beta_{-1}=0&\text{explicite}\\\beta_{-1}\ne0&\text{implicite}\end{cases}$$

**D'où viennent les $\beta_j$ ?** On écrit $x(t_{i+1})=x(t_i)+\int_{t_i}^{t_{i+1}}f(x(s),s)ds$, on remplace $f$ par son polynôme d'interpolation aux instants connus, et on intègre.

| Méthode | $\bar x_{i+1}=\bar x_i+\dots$ | Type |
| --- | --- | --- |
| Adams-Bashforth 2 | $\frac h2\left(-f_{i-1}+3f_i\right)$ | explicite |
| 🔴 Adams-Bashforth 3 | $\frac h{12}\left(5f_{i-2}-16f_{i-1}+23f_i\right)$ | explicite |
| Adams-Moulton 2 | $\frac h2\left(f_i+f_{i+1}\right)$ | implicite |
| 🔴 Adams-Moulton 3 | $\frac h{12}\left(-f_{i-1}+8f_i+5f_{i+1}\right)$ | implicite |

avec $f_i:=f(\bar x_i,t_i)$. Adams-Moulton 2 n'est rien d'autre que la formule du **trapèze**.

> [!tip] Vérifier les coefficients
> Leur somme doit valoir **1** : pour $x'=1$, on doit avancer exactement de $h$. $\frac{-1+3}2=1$ ✓ $\frac{5-16+23}{12}=1$ ✓ $\frac{-1+8+5}{12}=1$ ✓
>
> C'est aussi comme ça qu'on voit que le facteur d'Adams-Moulton 3 est $\frac h{12}$, alors que le bas de la slide 24 est coupé et semble montrer $\frac h2$.

> [!example]- Retrouver Adams-Bashforth 2
> La droite par $(t_{i-1},f_{i-1})$ et $(t_i,f_i)$ s'écrit, avec $s=t-t_i$ : $f_i+\frac{f_i-f_{i-1}}hs$. On intègre de $0$ à $h$ : $hf_i+\frac h2(f_i-f_{i-1})=\frac h2(3f_i-f_{i-1})$.

**Démarrage** *(complément)* : au premier pas, $f_{-1}$ n'existe pas. On calcule $\bar x_1$ avec une méthode à un pas, par exemple RK2.

## Prédicteur-correcteur

Pour profiter d'une méthode implicite **sans résoudre d'équation** :

1. **Prédicteur**, explicite : $\bar x_{i+1}^{[1]}=\bar x_i+\frac h2\left(-f(\bar x_{i-1},t_{i-1})+3f(\bar x_i,t_i)\right)$
2. **Correcteur**, implicite, où on injecte la prédiction : $\bar x_{i+1}=\bar x_i+\frac h2\left(f(\bar x_i,t_i)+f(\bar x_{i+1}^{[1]},t_{i+1})\right)$

On peut répéter la correction, mais le plus efficace est en général de ne la faire **qu'une fois**. L'écart entre les deux valeurs indique aussi si le pas est adapté.

**Exemple**, suite de $x'=-x^2+t$, $x(0)=2$, $h=0{,}1$, avec $\bar x_1=1{,}677$ obtenu par [[Équations différentielles#Exemple résolu - un pas avec chaque méthode|RK2]] :

- $f_0=-4$ et $f_1=-1{,}677^2+0{,}1=-2{,}7123$
- prédicteur : $1{,}677+0{,}05\,(4-8{,}1370)=1{,}4702$
- correcteur : $f(1{,}4702;0{,}2)=-1{,}9613$, donc $1{,}677+0{,}05\,(-2{,}7123-1{,}9613)=\mathbf{1{,}4433}$

La valeur exacte est 1,4450 : la correction ramène l'erreur de 0,025 à 0,002.

## Systèmes d'équations

Rien ne change : on applique les mêmes formules à des **vecteurs**, par exemple $\underline{\bar x}_{i+1}=\underline{\bar x}_i+hf(\underline{\bar x}_i,t_i)$. Toutes les composantes se calculent avec les **anciennes** valeurs.

## Équations d'ordre supérieur

Une équation d'ordre $n$ devient un système de $n$ équations d'ordre 1, avec $n$ conditions initiales.

> [!danger] 🔴 Pas dans le formulaire
> Pour $x^{[n]}=f(x,x',\dots,x^{[n-1]},t)$, on pose $y_0:=x,\ y_1:=x',\ \dots,\ y_{n-1}:=x^{[n-1]}$ :
> $$\frac d{dt}\begin{pmatrix}y_0\\\vdots\\y_{n-2}\\y_{n-1}\end{pmatrix}=\begin{pmatrix}y_1\\\vdots\\y_{n-1}\\f(y_0,\dots,y_{n-1},t)\end{pmatrix}$$

**Exemple** *(complément)* : $x''+2x'+10x=0$, $x(0)=1$, $x'(0)=0$. Avec $y_0=x$ et $y_1=x'$ :

$$\begin{pmatrix}y_0\\y_1\end{pmatrix}'=\begin{pmatrix}y_1\\-10y_0-2y_1\end{pmatrix}$$

Un pas d'Euler explicite avec $h=0{,}1$ : $(1;0)+0{,}1\,(0;-10)=(1;-1)$.

## Stabilité d'un système

On calcule les valeurs propres $\lambda_j$ de la jacobienne $J=\left(\frac{\partial f_i}{\partial x_j}\right)$ :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{\operatorname{Re}(\lambda_j)<0\ \text{pour toutes : stable}}\qquad\operatorname{Re}(\lambda_j)>0\ \text{pour une seule : instable}$$

Sur l'exemple précédent, $J=\begin{pmatrix}0&1\\-10&-2\end{pmatrix}$ donne $\lambda=-1\pm3i$, de partie réelle $-1$ : stable.

Pour Euler explicite, la condition sur le pas doit valoir pour **chaque** $\lambda_j$ : $\lvert1+h\lambda_j\rvert<1$, soit $h<2/\lvert\lambda_j\rvert$ si $\lambda_j$ est réelle et négative.

## Problèmes raides (*stiff*)

Un système est **raide** s'il est stable, mais que certaines valeurs propres ont un très grand module.

**Exemple du cours** :

$$\begin{cases}x'=-20x-19y\\y'=-19x-20y\end{cases}\quad\begin{aligned}x(0)&=2\\y(0)&=0\end{aligned}\qquad\Rightarrow\qquad\begin{aligned}x(t)&=e^{-39t}+e^{-t}\\y(t)&=e^{-39t}-e^{-t}\end{aligned}$$

Valeurs propres : $-39$ et $-1$. Euler explicite exige $h<\frac2{39}\approx0{,}051$ **et** $h<2$, donc $h<\frac2{39}$.

**Le problème** : $e^{-39t}$ devient négligeable presque tout de suite, mais c'est ce terme invisible qui impose un pas minuscule pendant **tout** le calcul. Après 20 pas avec $h=0{,}06$, à peine trop grand, Euler explicite donne $x\approx349$ au lieu de $0{,}30$.

> [!tip] La solution
> Une méthode **implicite** : Euler implicite est stable pour tout $h$ quand l'équation est stable. On choisit alors le pas pour la précision, plus pour la stabilité.

## Quelle méthode choisir ?

| Méthode | Ordre 🔴 | Évaluations de $f$ par pas | Pour |
| --- | :-: | :-: | --- |
| Euler explicite | 1 | 1 | comprendre, calculer vite |
| Euler implicite | 1 | plus une équation à résoudre | problèmes **raides** |
| RK2 | 2 | 2 | bon compromis à la main |
| RK4 | 4 | 4 | précision sans dériver |
| RK-Fehlberg | 4 et 5 | 6 | pas adaptatif |
| Adams-Bashforth | 2, 3 | **1** nouvelle | $f$ chère à évaluer |
| prédicteur-correcteur | 2 | 2 | presque implicite, sans équation à résoudre |

## Où relire

- pas adaptatif : [[7.ode.pdf#page=20|slides 20]], [[7.ode.pdf#page=21|21]] ; multipas : [[7.ode.pdf#page=22|22 à 24]] ; prédicteur-correcteur : [[7.ode.pdf#page=25|25]]
- systèmes : [[7.ode.pdf#page=26|26]] ; ordre supérieur : [[7.ode.pdf#page=27|27]] ; stabilité et raideur : [[7.ode.pdf#page=28|28]], [[7.ode.pdf#page=29|29]]
