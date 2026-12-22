# Lois de Newton

> **Chapitre 1** · Livre § 1.1, p. 5 · Slides [[Lesson_1.pdf#page=2|Lesson 1, p. 2]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=5|syllabus p. 5]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

## Axiomes de la dynamique newtonienne

1. Le temps est absolu, indépendant du référentiel.
2. Les masses sont des constantes positives (ou nulles) et additives.
3. Les fonctions $\mathbf s(t)$ sont continûment dérivables, et deux fois continûment dérivables par morceaux.
4. **Action et réaction** : deux éléments matériels exercent l'un sur l'autre des forces égales en norme, opposées, et portées par la droite qui les joint.

On suppose aussi que les forces ne dépendent que du temps, des positions et des vitesses, jamais des accélérations.

## Repère inertiel

Repère dans lequel les accélérations d'un système isolé ne viennent que des interactions entre ses éléments. Un corps isolé y est au repos ou en mouvement rectiligne uniforme. Tout repère en translation rectiligne uniforme par rapport à un repère inertiel est inertiel.

## Loi fondamentale

Dans un repère inertiel, la résultante des forces appliquées à un point matériel est égale à la dérivée de sa quantité de mouvement :

$$\mathbf G = \frac{d}{dt}(m\dot{\mathbf s}) = m\,\ddot{\mathbf s}$$

la seconde égalité parce que $m$ est constante. Pour une masse qui varie, voir [[Système à masse variable]]. Dans un repère qui n'est pas inertiel, voir [[Composition des vitesses et accélérations]].

## Comment on l'exploite

On n'utilise presque jamais Newton tel quel. On le multiplie par un vecteur bien choisi pour éliminer les forces inconnues :

| On multiplie par | On obtient | On élimine |
| --- | --- | --- |
| $\cdot\,\dot{\mathbf s}$ | bilan d'énergie, [[Théorème III - énergie cinétique]] | les réactions normales sans frottement |
| $\mathbf s\,\wedge$ | moment cinétique, [[Théorème II - moment cinétique]] | les forces parallèles à $\mathbf s$ ([[Force centrale]]) |
| $\cdot\,\mathbf e$ (axe fixe) | une composante | les forces perpendiculaires à $\mathbf e$ |

Le résultat est souvent une [[Intégrales premières|intégrale première]].

Les théorèmes généraux n'apportent aucune information nouvelle par rapport à Newton. Ils la présentent seulement de façon plus commode pour les systèmes de plusieurs points ou les solides.
