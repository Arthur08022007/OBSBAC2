# Algo - Guidage sur une surface de révolution

Le type de Q2 le plus fréquent : point sur un paraboloïde (janvier 2024), un cône (août 2024, TP 4), l'intérieur d'une sphère (août 2026). L'algorithme est **identique** à chaque fois, seule l'équation de la surface change. Cours : [[Mouvement guidé]], [[Diagramme de potentiel]].

## Algorithme

1. **Forces** : $m\mathbf g = -mg\,\mathbf e_z$ (appliquée, conservative) ; $\mathbf R$ normale à la surface (liaison, sans frottement). Remarquer que **$\mathbf R\cdot\mathbf e_\theta = 0$** car la surface est de révolution autour de $\mathbf e_z$.
2. **Newton** : $m\ddot{\mathbf s} = m\mathbf g + \mathbf R$. 2 ddl, donc il faut **2 intégrales premières**.
3. **Énergie** : multiplier par $\dot{\mathbf s}$ :
   $$\dot r^2 + r^2\dot\theta^2 + \dot z^2 + 2gz = v_0^2 + 2gz_0$$
4. **Moment cinétique vertical** : projeter Newton sur $\mathbf e_\theta$ avec $\ddot{\mathbf s} = (\ddot r - r\dot\theta^2)\mathbf e_r + \frac1r\frac{d}{dt}(r^2\dot\theta)\mathbf e_\theta + \ddot z\,\mathbf e_z$ :
   $$r^2\dot\theta = h$$
   Variante : multiplier par $\mathbf s\,\wedge$ puis par $\mathbf e_z$. Interprétation : $h = (\mathbf s\wedge\dot{\mathbf s})\cdot\mathbf e_z$.
5. **Conditions initiales** : vitesse horizontale, donc $\dot z_0 = 0$ et, par l'équation de la surface, $\dot r_0 = 0$. Donc $r_0\dot\theta_0 = v_0$ et $h = r_0v_0$.
6. **Réduire à une variable** : éliminer $z$ (et $\dot z$) par l'équation de la surface, et $\dot\theta$ par $h$. On obtient
   $$\dot r^2\,f(r) + \mathcal V(r) = C, \qquad f(r) > 0$$
7. **Diagramme de potentiel** de $\mathcal V(r)$ : limites en $0$ et $+\infty$, zéro de $\mathcal V'$ (un minimum $r^*$).
   - $C = \mathcal V(r^*)$ : trajectoire **circulaire** horizontale à vitesse constante.
   - $C > \mathcal V(r^*)$ : le point **oscille entre deux plans horizontaux** $r_1 < r < r_2$ en tournant autour de l'axe.
8. **Question « monte » ou « ne descend pas »** : $r_0$ est un point de réflexion ($\dot r_0 = 0$). Il est le rebroussement **bas** $r_1$ si $\mathcal V'(r_0) < 0$, le **haut** $r_2$ si $\mathcal V'(r_0) > 0$. Traduire en condition sur $v_0$.

## Résultats des trois examens

| Surface | $\mathcal V(r)$ (à une constante près) | Résultat |
| --- | --- | --- |
| Paraboloïde $z = r^2/p$ (janvier 2024) | $\dfrac{pz_0v_0^2}{r^2} + \dfrac{2gr^2}{p}$, avec $f = 1 + 4r^2/p^2$ | monte au-dessus de $z_0$ si $v_0^2 > 2gz_0$ |
| Cône $z = kr$ (août 2024) | $\dfrac{z_0^2v_0^2}{k^2r^2} + 2gkr$, avec $f = 1 + k^2$ | ne descend jamais sous $z_0$ si $v_0^2\ge gz_0$ |
| Intérieur d'une sphère $r^2 + z^2 = a^2$ (août 2026) | en $\zeta = z/a$, $\tau = v_0t/a$ : $\left(\frac{d\zeta}{d\tau}\right)^2 + (1-\zeta^2)(\beta\zeta - 1) = -1$, $\beta = 2ga/v_0^2$ | pour $\beta = 1$ : oscille entre $z = 0$ et $z = a(1-\sqrt5)/2$ |

Pour la sphère, on élimine $r$ (et non $z$) : $\dot r = -z\dot z/\sqrt{a^2 - z^2}$, puis on multiplie par $a^2 - z^2$. Le potentiel est une **cubique** : la tracer sur tout $\mathbb R$, puis ne garder que $[-1, 1]$.

## Pièges

- Ne pas oublier $\dot r_0 = 0$ : c'est ce qui donne $h = r_0v_0$.
- Le potentiel effectif est toujours « terme centrifuge en $1/r^2$ + terme de pesanteur croissant » : un seul minimum.
- Le cas $h = 0$ (vitesse initiale radiale) est à part : le point passe par l'axe.
- Vérifier, si la liaison est unilatérale, que la réaction reste du bon côté.
