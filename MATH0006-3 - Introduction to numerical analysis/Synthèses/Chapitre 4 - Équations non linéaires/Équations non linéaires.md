# Équations non linéaires

Retour à [[MATH0006-3 - Introduction to numerical analysis]] · précédent : [[Interpolation et régression]] · suivant : [[Systèmes non linéaires]]

*Repère : 🔴 = absent du formulaire de janvier 2026, à connaître par cœur.*

> [!warning] Tombé à l'examen
> Surtout sous forme de **systèmes** (note suivante). Les idées d'ici, ordre de convergence et condition du point fixe, servent partout.

On cherche $\bar x$ tel que $f(\bar x)=0$. Il y a rarement une solution analytique, donc on construit une suite $x_k\to\bar x$. Exemple suivi dans les slides : $f(x)=x^3+x-1$, de racine $\bar x\approx0{,}682328$.

## Ordre de convergence

> [!danger] 🔴 Pas dans le formulaire
> La suite converge à l'ordre $p$ si $\boxed{\lvert x_k-\bar x\rvert\le c_0\,\lvert x_{k-1}-\bar x\rvert^p}$ (avec $c_0<1$ si $p=1$).

À l'ordre 1, on gagne un nombre fixe de décimales par itération. À l'ordre 2, le nombre de décimales correctes **double** environ à chaque itération.

| Méthode | Itération | Ordre 🔴 | À savoir |
| --- | --- | :-: | --- |
| Bissection | on garde la moitié où $f$ change de signe | 1 | converge toujours si $f$ est continue et $f(a)f(b)<0$ |
| 🔴 Point fixe | $x_{k+1}=g(x_k)$ | 1 | exige $\lvert g'\rvert<1$ près de la racine |
| Sécante | $x_{i+1}=x_i-\dfrac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$ | 1,618 | pas de dérivée, deux points de départ |
| Müller | parabole par les 3 derniers itérés | 1,84 | peut trouver des racines complexes |
| Newton-Raphson | $x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$ | 2 | exige $f'$ et un bon départ |

## Bissection (dichotomie)

À l'itération $k$, l'intervalle mesure $\frac{b-a}{2^k}$. En prenant son milieu :

> [!danger] 🔴 Pas dans le formulaire
> $$\lvert x_k-\bar x\rvert\le\frac12\,\frac{b-a}{2^k}\le\epsilon\qquad\Rightarrow\qquad\boxed{k\ge\frac{\ln\left(\frac{b-a}{2\epsilon}\right)}{\ln2}}$$

**Exemple** : 8 décimales correctes ($\epsilon=0{,}5\cdot10^{-7}$ dans la slide) avec $b-a=1$ demandent **24 itérations**. Lent, mais sûr.

## Point fixe

On réécrit $f(x)=0$ sous la forme $x=g(x)$, puis on itère $x_{k+1}=g(x_k)$ depuis $x_1$. Il y a beaucoup de réécritures possibles, et elles **ne se valent pas** :

![[ananum-point-fixe.svg|760]]

| Réécriture de $x^3+x-1=0$ | $g'(\bar x)$ | Résultat |
| --- | :-: | --- |
| $x=\frac1{x^2+1}$ | −0,64 | converge |
| $x=\sqrt[3]{1-x}$ | −0,72 | converge **parfois** : depuis $x_1=1$, on boucle entre 0 et 1 |
| $x=1-x^3$ | −1,40 | cycle $0\leftrightarrow1$ |
| $x=x^3+2x-1$ | 3,40 | diverge |

Les deux dernières sont repoussées par la racine, puisque $\lvert g'(\bar x)\rvert>1$.

> [!danger] 🔴 Condition suffisante de convergence
> Soit $I=\{x\mid\lvert x-\bar x\rvert\le r\}$. Si $g$ est lipschitzienne sur $I$,
> $$\boxed{\lvert g(x)-g(\bar x)\rvert\le L\lvert x-\bar x\rvert\ \text{ avec }0<L<1}$$
> alors l'itération converge vers $\bar x$ pour **tout** départ $x_1\in I$. C'est le cas si $\lvert g'(x)\rvert\le C<1$ sur tout $I$.

> [!example]- Démonstration (slides 9 à 12), à savoir refaire
> 1. **Les itérés restent dans $I$** (récurrence) : si $x_{n-1}\in I$, alors $\lvert x_n-\bar x\rvert=\lvert g(x_{n-1})-g(\bar x)\rvert\le L\lvert x_{n-1}-\bar x\rvert\le r$.
> 2. **La racine est unique dans $I$** : avec deux racines $\bar x\ne\bar y$, $\lvert\bar x-\bar y\rvert=\lvert g(\bar x)-g(\bar y)\rvert\le L\lvert\bar x-\bar y\rvert<\lvert\bar x-\bar y\rvert$, contradiction.
> 3. **Convergence** : $\lvert x_n-\bar x\rvert\le L\lvert x_{n-1}-\bar x\rvert\le\dots\le L^{n-1}\lvert x_1-\bar x\rvert\to0$.
>
> **Cas dérivable** : le théorème des accroissements finis donne $\lvert g(x)-g(\bar x)\rvert=\lvert g'(\xi)\rvert\lvert x-\bar x\rvert\le C\lvert x-\bar x\rvert$.

La convergence est **linéaire**, et d'autant plus rapide que $L$ est petit. (Le titre de la slide 12 écrit $\lvert g'(\bar x)\rvert\le1$ : il faut une inégalité **stricte**, comme dans la proposition en dessous.)

## Sécante et Newton-Raphson

![[ananum-newton-secante.svg|760]]

**Sécante** : on remplace $f$ par la corde entre les deux derniers points. L'erreur suit $e_{n+1}\approx Ke_ne_{n-1}$, d'où l'ordre $\frac{1+\sqrt5}2\approx1{,}618$, solution de $z^2=z+1$. Un seul nouvel appel à $f$ par itération : garde $f(x_{i-1})$ en mémoire.

**Newton** : on remplace $f$ par sa tangente, $f(x)\approx f(x_n)+(x-x_n)f'(x_n)$, et on cherche où elle s'annule.

**Comparaison** sur $x^3+x-1=0$, sécante et bissection depuis $0$ et $1$ (slide 15), Newton depuis $1$ :

| Itéré | Bissection | Sécante | Newton |
| :-: | :-: | :-: | :-: |
| $x_3$ | 0,500000 | 0,500000 | 0,686047 |
| $x_4$ | 0,750000 | 0,636364 | 0,682340 |
| $x_5$ | 0,625000 | 0,690052 | **0,682328** |
| $x_6$ | 0,687500 | 0,682020 | |
| $x_8$ | 0,671875 | **0,682328** | |
| $x_{10}$ | 0,683594 | | |

### Ce que Newton garantit, et ce qu'il ne garantit pas

> [!danger] 🔴 Théorème
> Si $f'(\bar x)\ne0$, Newton converge **quadratiquement** dans un **voisinage** de $\bar x$ : $\lvert x_n-\bar x\rvert\le C\lvert x_{n-1}-\bar x\rvert^2$.

- Aucune garantie de convergence **globale** : loin de la racine, il peut diverger, cycler, ou être projeté très loin par une dérivée presque nulle.
- **Racine multiple** : la convergence devient linéaire. 🔴 Si on connaît la multiplicité $m$, $x_{n+1}=x_n-m\dfrac{f(x_n)}{f'(x_n)}$ redevient quadratique.

**Newton est un point fixe** avec $g(x)=x-\frac{f(x)}{f'(x)}$. En $\bar x$ :

$$g'(\bar x)=\frac{f(\bar x)f''(\bar x)}{f'(\bar x)^2}=0$$

C'est le meilleur $g$ possible, ce qui explique l'ordre 2. **La sécante est un Newton** où la dérivée est approchée par un quotient : l'ordre baisse à 1,618.

## Newton pour l'optimisation

Un minimum ou un maximum de $f$ est une racine de $f'$. On applique donc Newton à $f'$ :

> [!danger] 🔴 Pas dans le formulaire
> $$\boxed{x_{n+1}=x_n-\frac{f'(x_n)}{f''(x_n)}}$$

**Exemple** *(complément)* : minimiser $\frac{x^4}4+\frac{x^2}2-x$ revient à résoudre $x^3+x-1=0$, donc $\bar x\approx0{,}682$. Comme $f''=3x^2+1>0$, c'est bien un minimum. Newton seul ne fait pas la différence : vérifie toujours le signe de $f''$.

## Où relire

- ordre : [[4.NonLinearEq_2026.pdf#page=2|slide 2]] ; bissection : [[4.NonLinearEq_2026.pdf#page=4|4]] ; point fixe : [[4.NonLinearEq_2026.pdf#page=5|5 à 8]] ; démonstration : [[4.NonLinearEq_2026.pdf#page=9|9 à 13]]
- sécante : [[4.NonLinearEq_2026.pdf#page=14|14 à 16]] ; Müller : [[4.NonLinearEq_2026.pdf#page=17|17]] ; Newton : [[4.NonLinearEq_2026.pdf#page=18|18 à 22]] ; optimisation : [[4.NonLinearEq_2026.pdf#page=23|23]]
