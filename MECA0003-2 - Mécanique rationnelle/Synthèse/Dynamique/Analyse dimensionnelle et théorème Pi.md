# Analyse dimensionnelle et théorème Pi

## Dimensions

En mécanique, tout s'exprime avec trois grandeurs fondamentales : longueur $L$, masse $M$, temps $T$.

| Grandeur | Dimension | Grandeur | Dimension |
| --- | --- | --- | --- |
| Vitesse | $LT^{-1}$ | Force | $MLT^{-2}$ |
| Accélération | $LT^{-2}$ | Travail, énergie | $ML^2T^{-2}$ |
| Angle | $1$ | Puissance | $ML^2T^{-3}$ |
| Vitesse angulaire | $T^{-1}$ | Quantité de mouvement | $MLT^{-1}$ |
| Moment d'inertie | $ML^2$ | Moment cinétique | $ML^2T^{-1}$ |

Une grandeur $X$ est **adimensionnelle** si $[X] = 1$.

## Théorème Pi (Vaschy-Buckingham)

Le nombre de produits sans dimension indépendants qu'on peut construire avec $n$ grandeurs physiques est $n - N$, où $N$ est le nombre de grandeurs fondamentales qui interviennent dans leur mesure.

## Pourquoi on adimensionnalise

Passer en variables sans dimension réduit le nombre de paramètres à discuter. Exemples du cours :

- [[Pendule simple et pendule tournant]] : $\tau = \omega t$, $e = E/(mga)$, $n = \Omega^2/\omega^2$. Toute la discussion ne dépend plus que de $e$ ou de $n$.
- [[Toupie]] : $u = \cos\theta$, $\tau$, $\alpha$, $\beta$, $b$, $n^*$.
- [[Oscillateurs]] : $\zeta = c/(2\sqrt{km})$.

Toujours vérifier l'homogénéité d'un résultat final : c'est le contrôle le plus rapide à l'examen.
