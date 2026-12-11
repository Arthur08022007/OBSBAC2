# Chapitre 3 - Deuxième principe et entropie

Le premier principe dit que l'énergie se conserve, mais il ne dit rien du **sens** dans lequel une transformation se fait. Le deuxième principe comble ce manque : il interdit de convertir intégralement de la chaleur en travail, il fixe un rendement maximal aux machines thermiques et il introduit une nouvelle fonction d'état, l'**entropie** $S$, dont la variation pour l'univers permet de prévoir si une transformation est spontanée. Retour au cours : [[CHIM0286-1 - Éléments de thermodynamique]].

## Notes

1. [[Énoncés du deuxième principe]] (Kelvin-Planck, Clausius, Carnot, mouvement perpétuel)
2. [[Cycle de Carnot]] (rendement maximal, diagrammes P-V et T-S)
3. [[Réfrigérateurs et pompes à chaleur]] (coefficients de performance)
4. [[Entropie]] (définition, inégalité de Clausius, interprétation statistique)
5. [[Calcul de la variation d'entropie]] (processus particuliers, transformations réelles)
6. [[Entropie de l'univers et création d'entropie]] (critère de spontanéité)
7. [[Troisième principe et entropie absolue]] (entropie standard de réaction)

## Conventions

Comme dans tout le cours, $W$ et $Q$ sont comptés **positivement quand ils sont reçus par le système** : $\Delta U = Q + W$. Une machine motrice a donc $W < 0$. Les indices $h$ (hot) et $c$ (cold) désignent la source chaude et la source froide ; le syllabus écrit aussi $Q_L = Q_c$ et $T_L = T_c$.

## Les idées à retenir

- On ne peut pas transformer de la chaleur en travail avec une seule source : il faut une source chaude **et** une source froide.
- Le rendement de toute machine ditherme est borné par celui de Carnot : $\eta \le 1 - \dfrac{T_c}{T_h}$.
- $dS = \dfrac{\delta Q_{rév}}{T}$ ; pour une transformation quelconque, $dS \ge \dfrac{\delta Q}{T}$.
- Une transformation est spontanée si et seulement si $\Delta S_{univers} = \delta_i S > 0$. L'entropie du système seul peut diminuer.
- Pour calculer $\Delta S$ d'une transformation irréversible, on la remplace par un chemin réversible entre les mêmes états ($S$ est une fonction d'état).

## Où relire

| Notion | Slides ([[Thermo_3.pdf\|Thermo_3]]) | Syllabus ([[Syllabus_Thermo(1).pdf\|syllabus]]) |
| :-- | :-- | :-- |
| Machines thermiques, Kelvin-Planck, Clausius | slides 2 à 11 | p. 72 |
| Cycle de Carnot, rendement, principes de Carnot | slides 12 à 17 | p. 73-75, annexe II-(a) p. 106 |
| Définition de l'entropie, inégalité de Clausius | slides 18 à 22 | p. 60-64 |
| $\Delta S$ dans des cas particuliers | slides 23 à 27 | p. 67-69 |
| Interprétation statistique, désordre | slides 28 à 34 | p. 54-59 |
| $\Delta S$ d'une transformation réelle | slides 35 à 38 | p. 68-69 |
| Univers, milieu extérieur, création d'entropie | slides 39 à 43 | p. 60-65 |
| 3e principe, entropie absolue, $\Delta_r S^\circ$ | slides 44 à 50 | p. 66-71 |
| Diagrammes T-S, réfrigérateur, pompe à chaleur | slides 51 à 55 | p. 73-75 |

Les pages du syllabus sont les numéros imprimés en bas de page ; dans le PDF, il faut ajouter 6 (la page 72 est la page 78 du PDF).
