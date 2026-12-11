# Algo - Solide qui oscille en roulant

Solide à base circulaire qui bascule en roulant sans glisser sur un plan : cheval à bascule (janvier 2024), demi-disque lesté (août 2025). On demande l'intégrale première, la période des petites oscillations, puis la validité du RSG ou la stabilité. Suit le [[Algo - Squelette d'une Q3 solide]].

## Algorithme

1. **1 ddl.** Coordonnées : $x$ (déplacement horizontal du centre $O'$ de l'arc de rayon $a$) et $\theta$ (inclinaison), liées par le RSG.
2. **Positions** : $\mathbf s_{O'} = x\,\mathbf E_x$ ; $\mathbf s_C = x\,\mathbf E_x + d\,\mathbf e_r$ où $d$ est la distance $O'C$ et $\mathbf e_r$ tourne avec le solide ($\boldsymbol\omega = \dot\theta\,\mathbf E_z$). Un point du pourtour : $x\,\mathbf E_x + a\,\mathbf e_r$.
3. **RSG** : au contact $\mathbf e_r = -\mathbf E_y$, $\mathbf e_\theta = \mathbf E_x$, donc $\dot x + a\dot\theta = 0$.
4. **Énergie** : poids conservatif, $\mathbf R\cdot\dot{\mathbf s}_K = 0$, donc $T_O + V = E$ avec
   $$\Vert\dot{\mathbf s}_C\Vert^2 = \dot x^2 + d^2\dot\theta^2 + 2d\dot x\dot\theta\cos\theta, \qquad V = -mgd\cos\theta$$
5. **Éliminer $\dot x$** par le RSG :
   $$\frac m2\left(a^2 + d^2 - 2ad\cos\theta + \frac{J_C}{m}\right)\dot\theta^2 - mgd\cos\theta = E$$
6. **Petites oscillations** : **dériver** l'intégrale première par rapport au temps, diviser par $\dot\theta$, puis linéariser ($\sin\theta\approx\theta$, $\cos\theta\approx 1$, termes en $\dot\theta^2$ négligés) :
   $$\left[(a - d)^2 + \frac{J_C}{m}\right]\ddot\theta + gd\,\theta = 0, \qquad \mathcal T = 2\pi\sqrt{\frac{m(a - d)^2 + J_C}{mgd}}$$
7. **Validité du RSG** sur les petites oscillations : du Th. I, $T\approx m(d - a)\ddot\theta$ et $N\approx mg$. Remplacer $\ddot\theta$ par l'équation linéarisée : $\vert T\vert$ est maximal en $\theta_0$. Condition $\vert T\vert\le\mu N$ :
   $$\vert\theta_0\vert\le\mu\,\frac{m(a - d)^2 + J_C}{m(a - d)\,d}$$
8. **Stabilité** : si $C$ est **au-dessus** du centre de l'arc, remplacer $d$ par $-d$. Le coefficient de $\theta$ devient négatif : la position verticale est **instable**.

## Exemples

| Examen | $d$ | Remarque |
| --- | --- | --- |
| Cheval à bascule (janvier 2024) | $d = O'C$, $C$ sous $O'$ | période $2\pi\sqrt{(m(a-d)^2 + J_C)/(mgd)}$, puis choc : [[Algo - Choc et centre de percussion]] |
| Demi-disque lesté (août 2025) | $d = h$, $C$ sous le centre $A$ | même période avec $h$ ; condition sur $\theta_0$ ; instable si $C$ est au-dessus de $A$ |

## Interprétation

$(a - d)$ est la distance entre le point de contact et $C$ à l'équilibre. $m(a - d)^2 + J_C$ est donc le moment d'inertie autour du point de contact : le solide oscille comme un pendule composé autour de $K$ (voir [[Pendule plan et centre de percussion]]).

## Pièges

- Ne pas linéariser l'intégrale première directement : le terme $\cos\theta$ devant $\dot\theta^2$ doit être traité après dérivation.
- Le terme $2d\dot x\dot\theta\cos\theta$ vient de $\mathbf E_x\cdot\mathbf e_\theta = \cos\theta$.
