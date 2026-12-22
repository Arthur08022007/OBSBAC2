# Algo - Guidage sur une courbe fixe

Point qui glisse sur un cercle, une cardioïde, une glissière fixe. Sorti en janvier 2023 (point sur l'extérieur d'un cercle, décollement). Source : TP 4 (cardioïde). Cours : [[Mouvement guidé]].

## Algorithme

1. **ddl** : un point sur une courbe a 3 − 2 = **1 ddl** (souvent l'angle $\theta$).
2. **Forces** : $m\mathbf g$ (appliquée, conservative) ; $R_\nu\,\boldsymbol\nu$ selon la normale principale et $R_\beta\,\boldsymbol\beta$ selon la binormale (liaison, inconnues).
3. **Newton vectoriel** : $m\ddot{\mathbf s} = m\mathbf g + \mathbf R_\nu + \mathbf R_\beta$.
4. **Intégrale première** : multiplier par $\dot{\mathbf s}$. Les réactions sont perpendiculaires à la vitesse :
   $$\frac12 m\Vert\dot{\mathbf s}\Vert^2 - m\mathbf g\cdot\mathbf s = E$$
   C'est la conservation de l'énergie. La justifier : poids conservatif, réactions sans puissance.
5. **Exprimer en polaires** : $\mathbf s = r(\theta)\,\mathbf e_r$, $\dot{\mathbf s} = \dot r\,\mathbf e_r + r\dot\theta\,\mathbf e_\theta$, et éliminer $r$ par l'équation de la courbe. On obtient $f(\theta)\dot\theta^2 + \mathcal V(\theta) = C$.
6. **Constante** avec les conditions initiales.
7. **Diagramme de potentiel** de $\mathcal V(\theta)$ pour discuter le mouvement (zones accessibles, retournements, équilibres). Voir [[Diagramme de potentiel]].
8. **Si on demande la réaction** : projeter Newton sur la normale ($\mathbf e_r$ pour un cercle), et y remplacer $\dot\theta^2$ par l'intégrale première. On obtient $R_\nu(\theta)$.
9. **Liaison unilatérale** (le point est posé sur la courbe) : il faut $R_\nu\ge 0$ dans le bon sens. Le point **décolle** quand $R_\nu$ s'annule.

## Exemple : point sur l'extérieur d'un cercle (janvier 2023)

Cercle de rayon $R$ dans un plan vertical, point posé au sommet avec $v_0$, $\theta$ depuis la verticale supérieure.

- Énergie : $\frac12R^2\dot\theta^2 + gR\cos\theta = \frac12 v_0^2 + gR$.
- Selon $\mathbf e_r$ : $-mR\dot\theta^2 = -mg\cos\theta + R_\nu$, donc $R_\nu = m\left(-\dfrac{v_0^2}{R} - 2g + 3g\cos\theta\right)$.
- Avec $v_0^2 = gR/2$ : $R_\nu = m\left(-\frac{5g}{2} + 3g\cos\theta\right)$, positive au départ, nulle en $\cos\theta = 5/6$. Le point décolle en $\theta = \arccos(5/6)$.

Variante : en projetant directement sur $\mathbf e_\theta$, on a $mR\ddot\theta = mg\sin\theta$, et en multipliant par $\dot\theta$ on retrouve l'intégrale première.

## Pièges

- La condition de décollement se lit sur $R_\nu$, pas sur la vitesse.
- Le signe de $R_\nu$ dépend du sens choisi pour $\mathbf e_r$ : écrire $\mathbf R_\nu = R_\nu\,\mathbf e_r$ et dire quel signe est admissible.
- Sur une cardioïde, vérifier la régularité de la courbe (le point de rebroussement $r = 0$ n'a pas de normale).
