# Mouvement guidé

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

## Courbe de guidage mobile

Quand la courbe tourne (vitesse $\Omega$), une réaction binormale apparaît, et la réaction **travaille** dans le repère absolu : l'énergie absolue n'est pas conservée.

On multiplie Newton par la **vitesse relative** $\delta\mathbf s/\delta t$, qui reste perpendiculaire à la réaction :

$$m\,\frac{\delta\mathbf s}{\delta t}\cdot\frac{d^2\mathbf s}{dt^2} = \frac{\delta\mathbf s}{\delta t}\cdot\mathbf G$$

et on développe $d^2\mathbf s/dt^2$ avec la [[Composition des vitesses et accélérations]] : $\ddot{\mathbf s} = \dfrac{\delta^2\mathbf s}{\delta t^2} + 2\boldsymbol\Omega\wedge\dfrac{\delta\mathbf s}{\delta t} + \boldsymbol\Omega(\boldsymbol\Omega\cdot\mathbf s) - \Omega^2\mathbf s$ (si $\Omega$ est constant et l'origine fixe). Le terme de Coriolis disparaît dans le produit scalaire. On obtient une intégrale première de bilan énergétique relatif, avec un potentiel qui contient le terme centrifuge.

Exemple type : [[Pendule simple et pendule tournant|le pendule tournant]].

## À l'examen

« Courbe de guidage fixe » et « courbe de guidage mobile » sont deux types d'exercices récurrents (voir [[MECA0003-2 - Mécanique rationnelle#Types d'exercices d'examen]]). Méthode générale : [[Méthode - point matériel]].
