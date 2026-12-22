# Équilibre et stabilité

> **Chapitre 3** · Livre § 3.6, p. 106 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=64|syllabus p. 64]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

## Positions d'équilibre

On annule toutes les dérivées temporelles dans l'équation du mouvement : $\ddot x = \dot x = 0$. Si on a un potentiel, ce sont les zéros de $\mathcal V'(x)$.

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

Avec un potentiel : $m\ddot\eta + \mathcal V'(x_{eq} + \eta) = 0$, et $\mu = \dfrac{\mathcal V^{(k+1)}(x_{eq})}{m\,k!}$.

## Règle pratique avec le potentiel

- $\mathcal V''(x_{eq}) > 0$ : minimum, **stable**.
- $\mathcal V''(x_{eq}) < 0$ : maximum, **instable**.
- $\mathcal V''(x_{eq}) = 0$ : on dérive encore. Si la première dérivée non nulle est d'ordre pair, c'est un extremum (minimum si elle est positive). Si elle est d'ordre impair, c'est un point d'inflexion à tangente horizontale : instable.

## Exemples

- [[Pendule simple et pendule tournant]] : le cas $n = 1$ est faiblement instable en linéaire mais stable avec les petites perturbations.
- [[Mouvement d'Euler-Poinsot]] : stabilité d'une rotation autour d'un axe principal.
- Quand un paramètre change la stabilité : [[Bifurcation]].

## Définitions précises

- **Stable** (au sens de Lyapunov) : une perturbation assez petite reste petite pour tout $t$. **Asymptotiquement stable** : en plus, le système revient vers l'équilibre. Un oscillateur sans frottement est stable, mais pas asymptotiquement.
- S'annuler à un instant ne suffit pas : à un point de réflexion, $\dot x = 0$ mais $\ddot x\neq 0$. Ce n'est pas un équilibre.

## Avec une masse qui dépend de la position

Si l'intégrale première s'écrit $\frac12M(q)\,\dot q^2 + \mathcal V(q) = E$ avec $M(q) > 0$, les équilibres restent les zéros de $\mathcal V'$, et la pulsation des petites oscillations autour d'un minimum vaut $\omega_e^2 = \dfrac{\mathcal V''(q_e)}{M(q_e)}$.

> [!warning] Ne pas diviser avant de chercher les équilibres
> Si on divise l'intégrale première par une fonction de $q$, on change les zéros de la dérivée. La fonction obtenue sert à lire les positions accessibles pour cette valeur de $E$, pas à trouver les équilibres (cardioïde mobile du TP 5).
