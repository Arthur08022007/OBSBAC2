# Forces conservatives

> **Chapitre 2** · Livre § 2.4 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=47|syllabus p. 47]] · [[Chapitre 2 - Système de points matériels|retour au chapitre]]

## Définition

Une force $\mathbf F$ est **conservative** si elle dérive d'un potentiel, c'est-à-dire s'il existe une fonction $\mathcal V$ de la position **seulement** telle que

$$\mathbf F = -\nabla \mathcal V(\mathbf s) = -\left(\frac{\partial \mathcal V}{\partial x}\mathbf e_x + \frac{\partial \mathcal V}{\partial y}\mathbf e_y + \frac{\partial \mathcal V}{\partial z}\mathbf e_z\right)$$

$\mathcal V$ est l'**énergie potentielle**. Le caractère conservatif dépend de la nature de la force, pas de la situation étudiée.

## Puissance et travail

$$\mathcal P = \mathbf F\cdot\dot{\mathbf s} = -\left(\frac{\partial \mathcal V}{\partial x}\dot x + \frac{\partial \mathcal V}{\partial y}\dot y + \frac{\partial \mathcal V}{\partial z}\dot z\right) = -\frac{d\mathcal V}{dt}$$

$$W_{A\to B} = \int_C\mathbf F\cdot d\mathbf s = \mathcal V(\mathbf s_A) - \mathcal V(\mathbf s_B)$$

Le travail ne dépend pas du chemin suivi. Sur un cycle (état final = état initial), il est nul.

C'est une question de théorie fréquente (voir [[Questions de théorie]]) : donner la définition, puis démontrer $\mathcal P = -d\mathcal V/dt$.

## Potentiels usuels

| Force | Potentiel |
| --- | --- |
| Pesanteur $m\mathbf g = -mg\,\mathbf e_z$ | $\mathcal V = mgz$ |
| Ressort $-kx\,\mathbf e$ | $\mathcal V = \frac12 kx^2$ |
| Gravitation $-\dfrac{\mu m}{r^2}\mathbf e_r$ | $\mathcal V = -\dfrac{\mu m}{r}$ |

## Les autres forces

- **Forces qui ne travaillent pas** : puissance nulle, car perpendiculaires à la vitesse de leur point d'application (réaction sans frottement, réaction au point de contact en [[Roulement sans glissement]]). Elles n'empêchent pas la conservation de l'énergie.
- **Forces dissipatives** : puissance négative, elles transforment de l'énergie en chaleur. Exemples : résistance d'un fluide, frottement entre solides (voir [[Loi de frottement]]).

## Conséquence

Si toutes les forces qui travaillent sont conservatives, $T_O + \mathcal V = E$ est constant : c'est l'[[Intégrales premières|intégrale première]] de l'énergie, point de départ du [[Diagramme de potentiel]]. On ne peut pas l'affirmer : il faut le justifier à chaque fois.
