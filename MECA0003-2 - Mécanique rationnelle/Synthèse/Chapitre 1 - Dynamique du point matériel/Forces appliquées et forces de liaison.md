# Forces appliquées et forces de liaison

> **Chapitre 1** · Livre § 1.2 et 1.5, p. 19 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=6|syllabus p. 6]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

En exercice, on liste toujours les forces en trois catégories, avec leur point d'application (voir [[Méthode - point matériel]] et [[Méthode - solide]]).

## Forces appliquées

Forces « ordinaires », connues en fonction de la position et de la vitesse.

| Force | Expression |
| --- | --- |
| Pesanteur | $m\mathbf g$, appliquée au centre d'inertie |
| [[Force centrale]] (gravitation) | $\mathbf F = -m\mu r^{-2}\,\mathbf e_r = -m\mu\,\dfrac{\mathbf s}{\Vert\mathbf s\Vert^3}$ |
| Ressort | $\mathbf F = -k(l - l_0)\,\mathbf e$ |
| Ressort de torsion | $\mathbf C = -k(\theta - \theta_0)\,\mathbf e$ |
| Lorentz ([[Mouvement dans un champ électromagnétique]]) | $\mathbf F = q(\mathbf E + \dot{\mathbf s}\wedge\mathbf B)$ |
| Poussée ([[Système à masse variable]]) | $\mathbf P = \dfrac{dm}{dt}\,\mathbf w$ |

Pour un ressort, placer l'origine des axes à la longueur naturelle.

## Forces de liaison

Une **liaison** est une restriction imposée à la position ou au mouvement. Elle s'exerce par une **force de liaison**, inconnue a priori. Règle : **un degré de liberté bloqué = une composante de réaction**.

On suppose les liaisons **bilatérales** (elles agissent dans les deux sens) et **tenaces** (pas de dégradation).

- **Réaction normale** $R_\nu\,\boldsymbol\nu$ : selon la normale principale, dans le plan de la courbe.
- **Réaction binormale** $R_\beta\,\boldsymbol\beta$ : perpendiculaire au plan de la courbe. Elle apparaît notamment quand la courbe de guidage tourne.
- **Tension** dans une corde : selon la corde, vers le point d'attache. Elle n'existe que si la corde est tendue.
- **Réaction d'un sol** sur un solide : $\mathbf R = N\,\mathbf e_y + T\,\mathbf e_x$, de direction inconnue, appliquée au point de contact $K$.
- **Distribution surfacique** $\mathbf f(\mathbf s)$ sur une base $\Sigma$ (casier qui glisse) : on ne travaille qu'avec sa résultante $\mathbf R = \int_\Sigma\mathbf f\,d\sigma = N\mathbf e_y + T\mathbf e_x$.

Les forces de cohésion internes d'un solide ne travaillent pas et n'interviennent pas.

## Forces de frottement

Composante tangentielle de la réaction, ou force de résistance d'un fluide. Voir [[Loi de frottement]].

## Ce qu'il faut retenir

Une force de liaison sans frottement est perpendiculaire à la vitesse : elle **ne travaille pas**, mais elle n'est pas pour autant conservative au sens de la définition (voir [[Forces conservatives]]). C'est ce qui permet de l'éliminer en multipliant Newton par $\dot{\mathbf s}$.
