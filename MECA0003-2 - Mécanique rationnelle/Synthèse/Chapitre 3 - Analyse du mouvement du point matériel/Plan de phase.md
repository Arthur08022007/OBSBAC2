# Plan de phase

> **Chapitre 3** · Livre § 3.5.2, p. 95 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=64|syllabus p. 64]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

Le **plan de phase** représente l'état d'un système à 1 ddl par le point $(q, \dot q)$. Chaque condition initiale donne une courbe, la **trajectoire de phase**.

## Lien avec le potentiel

Si $\frac12m\dot q^2 + \mathcal V(q) = E$, les trajectoires de phase sont les courbes de niveau de l'énergie :

$$\dot q = \pm\sqrt{\frac2m\left(E - \mathcal V(q)\right)}$$

On les construit directement sous le [[Diagramme de potentiel]].

## Propriétés

- On parcourt les courbes **vers la droite** pour $\dot q > 0$, **vers la gauche** pour $\dot q < 0$.
- Elles coupent l'axe $\dot q = 0$ à la **verticale**, sauf aux équilibres.
- Deux trajectoires ne se coupent pas (unicité de la solution). Elles ne peuvent se rejoindre qu'à un équilibre, atteint en un temps infini.
- Courbe **fermée** : mouvement périodique.

| Équilibre | Allure voisine |
| --- | --- |
| minimum de $\mathcal V$ (stable) | ellipses : un **centre** |
| maximum de $\mathcal V$ (instable) | hyperboles : un **point de selle** |
| minimum avec amortissement | spirales vers l'équilibre |

## Exemple : pendule simple

Avec $\tau = \omega_0t$ et $\theta' = d\theta/d\tau$ (voir [[Pendule simple et pendule tournant]]) :

$$\frac12\theta'^2 - \cos\theta = e$$

| $e$ | Trajectoire de phase | Mouvement |
| --- | --- | --- |
| $-1$ | le point $(0, 0)$ | équilibre stable |
| $-1 < e < 1$ | courbe fermée autour de $(0, 0)$ | oscillation |
| $1$ | **séparatrice** $\theta' = \pm2\cos\frac\theta2$ | rejoint $\theta = \pm\pi$ en un temps infini |
| $> 1$ | courbe ouverte, $\theta'$ garde son signe | rotation complète |

La séparatrice passe par les points de selle $(\pm\pi, 0)$ et sépare les oscillations des rotations. Pour de petites oscillations, $\frac12(\theta'^2 + \theta^2)\approx e + 1$ : ce sont des cercles.
