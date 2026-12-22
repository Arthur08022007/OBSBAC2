# Analyse dimensionnelle et théorème Pi

> **Chapitre 3** · Livre § 3.1 et 3.2, p. 77 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=61|syllabus p. 61]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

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

## Comment adimensionnaliser

1. Choisir une échelle de longueur $L_*$ et une échelle de temps $t_*$ formées avec les **paramètres du problème**.
2. Poser $q = L_*\,Q$ et $t = t_*\,\tau$.
3. Transformer les dérivées : $\dfrac{d}{dt} = \dfrac1{t_*}\dfrac{d}{d\tau}$ et $\dfrac{d^2}{dt^2} = \dfrac1{t_*^2}\dfrac{d^2}{d\tau^2}$.
4. Remplacer et diviser pour rendre un coefficient égal à 1. Les paramètres restants sont sans dimension.

| Examen | Variables | Paramètre restant |
| --- | --- | --- |
| Août 2026, sphère | $\zeta = z/a$, $\tau = v_0t/a$ | $\beta = 2ga/v_0^2$ |
| Novembre 2026, fusée | $\rho = r/b$, $\tau = v_0t/b$ | $k$ |

## Trois façons d'exploiter les équations du mouvement

- **Solution analytique exacte** : la loi du mouvement, parfois sous forme implicite.
- **Solution approchée** : développement autour d'un petit paramètre, valable tant que les termes négligés restent petits (voir [[Équilibre et stabilité]]).
- **Intégration numérique** : on réécrit $\ddot q = f(q, \dot q, t)$ comme un système du premier ordre, $\dot q = u$ et $\dot u = f(q, u, t)$.
