# Mouvement guidé

> **Chapitre 3** · Livre § 3.5 à 3.8, p. 119 et 133 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=65|syllabus p. 65]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

Le point est astreint à se déplacer sur une courbe ou une surface, fixe ou mobile. C'est une liaison : elle s'exerce par une réaction (voir [[Forces appliquées et forces de liaison]]).

| Guidage | Liaisons | ddl | Intégrales premières à trouver |
| --- | --- | --- | --- |
| Courbe | 2 ($R_\nu$, $R_\beta$) | 1 (souvent $\theta$) | 1 |
| Surface | 1 ($R_\nu$) | 2 ($r$ et $\theta$, ou $z$ et $\theta$) | 2 |

## Courbe fixe

La réaction (sans frottement) est perpendiculaire à la tangente : $\mathbf R = R_\nu\boldsymbol\nu + R_\beta\boldsymbol\beta$ (voir [[Trièdre de Frenet]]).

1. Forces appliquées et forces de liaison.
2. Newton : $m\ddot{\mathbf s} = \mathbf G + \mathbf R$.
3. Exprimer $\mathbf s$, $\dot{\mathbf s}$, $\ddot{\mathbf s}$ en [[Coordonnées polaires et cylindriques|coordonnées polaires]].
4. **Éliminer les réactions** : multiplier par $\dot{\mathbf s}$, puisque $\dot{\mathbf s}\cdot\mathbf R = 0$. On obtient l'[[Intégrales premières|intégrale première]] de l'énergie.
5. Si on demande les réactions : projeter Newton sur $\boldsymbol\nu$ et $\boldsymbol\beta$.

## Surface

Il faut 2 intégrales premières :

- énergie : multiplier par $\dot{\mathbf s}$ ;
- moment cinétique : multiplier par $\mathbf s\,\wedge$, puis projeter sur $\mathbf e_z$ (si la surface est de révolution d'axe $\mathbf e_z$, $\mathbf e_z\cdot\mathbf M_O = 0$).

En coordonnées cylindriques, on obtient toujours les deux mêmes relations :

$$\dot r^2 + r^2\dot\theta^2 + \dot z^2 + 2gz = 2e, \qquad r^2\dot\theta = h$$

On élimine $\dot\theta$ avec $r^2\dot\theta^2 = h^2/r^2$, puis $r$ (ou $z$) et sa dérivée avec l'équation de la surface.

| Surface | Examen | Intégrale première à une variable |
| --- | --- | --- |
| Cône $z = kr$ | août 2024 | $\frac12(1 + k^2)\,\dot r^2 + \dfrac{h^2}{2r^2} + gkr = e$ |
| Paraboloïde $z = r^2/p$ | janvier 2024 | $\frac12\left(1 + \dfrac{4r^2}{p^2}\right)\dot r^2 + \dfrac{h^2}{2r^2} + \dfrac{gr^2}{p} = e$ |
| Sphère $r^2 + z^2 = a^2$ (**pendule sphérique**) | août 2026 | $\dfrac{a^2\,\dot z^2}{2(a^2 - z^2)} + \dfrac{h^2}{2(a^2 - z^2)} + gz = e$ |

Si $h\neq 0$, le terme $h^2/(2r^2)$ empêche d'atteindre l'axe.

## Courbe de guidage mobile

Quand la courbe tourne (vitesse $\Omega$), une réaction binormale apparaît, et la réaction **travaille** dans le repère absolu : l'énergie absolue n'est pas conservée.

On multiplie Newton par la **vitesse relative** $\delta\mathbf s/\delta t$, qui reste perpendiculaire à la réaction :

$$m\,\frac{\delta\mathbf s}{\delta t}\cdot\frac{d^2\mathbf s}{dt^2} = \frac{\delta\mathbf s}{\delta t}\cdot\mathbf G$$

et on développe $d^2\mathbf s/dt^2$ avec la [[Composition des vitesses et accélérations]] : $\ddot{\mathbf s} = \dfrac{\delta^2\mathbf s}{\delta t^2} + 2\boldsymbol\Omega\wedge\dfrac{\delta\mathbf s}{\delta t} + \boldsymbol\Omega(\boldsymbol\Omega\cdot\mathbf s) - \Omega^2\mathbf s$ (si $\Omega$ est constant et l'origine fixe). Le terme de Coriolis disparaît dans le produit scalaire. On obtient l'intégrale première :

$$\frac12m\left\Vert\frac{\delta\mathbf s}{\delta t}\right\Vert^2 - m\mathbf g\cdot\mathbf s - \frac12m\Vert\boldsymbol\Omega\wedge\mathbf s\Vert^2 = \text{cte}$$

Ce n'est **pas** l'énergie mécanique absolue : le dispositif qui entretient la rotation échange de l'énergie avec le point.

Exemple type : [[Pendule simple et pendule tournant|le pendule tournant]].

## À l'examen

« Courbe de guidage fixe » et « courbe de guidage mobile » sont deux types d'exercices récurrents (voir [[MECA0003-2 - Mécanique rationnelle#Types d'exercices d'examen]]). Méthode générale : [[Méthode - point matériel]].
