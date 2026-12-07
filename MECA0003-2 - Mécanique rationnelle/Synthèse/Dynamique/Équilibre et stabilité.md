# Équilibre et stabilité

## Positions d'équilibre

On annule toutes les dérivées temporelles dans l'équation du mouvement : $\ddot x = \dot x = 0$. Si on a un potentiel, ce sont les zéros de $V'(x)$.

Pour étudier ensuite la stabilité, il faut une équation **sans forces de liaison** : on utilise les théorèmes qui les éliminent ([[Théorème III - énergie cinétique|énergie]], ou [[Théorème II - moment cinétique|moment]] en un point bien choisi). Si possible, choisir les variables pour qu'elles valent 0 à l'équilibre.

Un équilibre par rapport à un repère mobile est un **équilibre relatif**. Avec plusieurs variables, on parle de **configuration d'équilibre** et on met une perturbation différente par variable.

## Méthode des perturbations infinitésimales

On pose $x = x_{eq} + \eta$ dans $\ddot x + F(x) = 0$, et on linéarise (Taylor d'ordre 1) :

$$\ddot\eta + F'(x_{eq})\,\eta = 0$$

| Équation caractéristique | Solution | Équilibre |
| --- | --- | --- |
| $z^2 + \alpha^2 = 0$, $F' > 0$ | $C_1\sin\alpha t + C_2\cos\alpha t$ | **marginalement stable** |
| $z^2 - \alpha^2 = 0$, $F' < 0$ | $C_1\,\mathrm{sh}\,\alpha t + C_2\,\mathrm{ch}\,\alpha t$ | **instable** |
| $z^2 = 0$, $F' = 0$ | $At + B$ | **faiblement instable** (au sens linéaire) |

Cas général d'une équation linéaire à coefficients constants, de racines $z_k = a_k + i b_k$ : stable si toutes les $a_k < 0$ ; instable si une $a_k > 0$ ; marginalement stable si une racine simple a $a_k = 0$ ; faiblement instable si une racine multiple a $a_k = 0$.

Le cas $F' = 0$ ne permet pas de conclure : il faut la méthode suivante.

## Méthode des petites perturbations

On pousse le développement de Taylor jusqu'au **premier terme non nul** :

$$\ddot\eta + \mu\,\eta^k = 0$$

On multiplie par $\dot\eta$ et on intègre :

$$\frac12\dot\eta^2 + \frac{\mu}{k+1}\,\eta^{k+1} = \text{cte}$$

| | Conclusion |
| --- | --- |
| $k$ impair et $\mu > 0$ | **stable** ($\eta$ reste borné) |
| $k$ impair et $\mu < 0$ | instable |
| $k$ pair | instable |

Avec un potentiel : $m\ddot\eta + V'(x_{eq} + \eta) = 0$, et $\mu = \dfrac{V^{(k+1)}(x_{eq})}{m\,k!}$.

## Règle pratique avec le potentiel

- $V''(x_{eq}) > 0$ : minimum, **stable**.
- $V''(x_{eq}) < 0$ : maximum, **instable**.
- $V''(x_{eq}) = 0$ : on dérive encore. Si la première dérivée non nulle est d'ordre pair, c'est un extremum (minimum si elle est positive). Si elle est d'ordre impair, c'est un point d'inflexion à tangente horizontale : instable.

## Exemples

- [[Pendule simple et pendule tournant]] : le cas $n = 1$ est faiblement instable en linéaire mais stable avec les petites perturbations.
- [[Mouvement d'Euler-Poinsot]] : stabilité d'une rotation autour d'un axe principal.
- Quand un paramètre change la stabilité : [[Bifurcation]].
