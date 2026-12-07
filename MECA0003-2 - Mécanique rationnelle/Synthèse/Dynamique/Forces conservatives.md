# Forces conservatives

## Définition

Une force $\mathbf F$ est **conservative** si elle dérive d'un potentiel, c'est-à-dire s'il existe une fonction $V$ de la position **seulement** telle que

$$\mathbf F = -\nabla V(\mathbf s) = -\left(\frac{\partial V}{\partial x}\mathbf e_x + \frac{\partial V}{\partial y}\mathbf e_y + \frac{\partial V}{\partial z}\mathbf e_z\right)$$

$V$ est l'**énergie potentielle**. Le caractère conservatif dépend de la nature de la force, pas de la situation étudiée.

## Puissance et travail

$$\mathcal P = \mathbf F\cdot\dot{\mathbf s} = -\left(\frac{\partial V}{\partial x}\dot x + \frac{\partial V}{\partial y}\dot y + \frac{\partial V}{\partial z}\dot z\right) = -\frac{dV}{dt}$$

$$W_{A\to B} = \int_C\mathbf F\cdot d\mathbf s = V(\mathbf s_A) - V(\mathbf s_B)$$

Le travail ne dépend pas du chemin suivi. Sur un cycle (état final = état initial), il est nul.

C'est une question de théorie fréquente (voir [[Questions de théorie]]) : donner la définition, puis démontrer $\mathcal P = -dV/dt$.

## Potentiels usuels

| Force | Potentiel |
| --- | --- |
| Pesanteur $m\mathbf g = -mg\,\mathbf e_z$ | $V = mgz$ |
| Ressort $-kx\,\mathbf e$ | $V = \frac12 kx^2$ |
| Gravitation $-\dfrac{\mu m}{r^2}\mathbf e_r$ | $V = -\dfrac{\mu m}{r}$ |

## Les autres forces

- **Forces qui ne travaillent pas** : puissance nulle, car perpendiculaires à la vitesse de leur point d'application (réaction sans frottement, réaction au point de contact en [[Roulement sans glissement]]). Elles n'empêchent pas la conservation de l'énergie.
- **Forces dissipatives** : puissance négative, elles transforment de l'énergie en chaleur. Exemples : résistance d'un fluide, frottement entre solides (voir [[Loi de frottement]]).

## Conséquence

Si toutes les forces qui travaillent sont conservatives, $T + V = E$ est constant : c'est l'[[Intégrales premières|intégrale première]] de l'énergie, point de départ du [[Diagramme de potentiel]]. On ne peut pas l'affirmer : il faut le justifier à chaque fois.
