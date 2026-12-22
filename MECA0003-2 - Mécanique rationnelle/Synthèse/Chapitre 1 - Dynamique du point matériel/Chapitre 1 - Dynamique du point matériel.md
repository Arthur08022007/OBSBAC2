# Chapitre 1 - Dynamique du point matériel

Retour à [[MECA0003-2 - Mécanique rationnelle]] · suivant : [[Chapitre 2 - Système de points matériels]]

Établir l'équation du mouvement d'un point : quel repère, quelles forces, quelles coordonnées.

## Notes

1. [[Référentiel et point matériel]] : repère inertiel, hypothèse du point matériel, ddl
2. [[Lois de Newton]] : les trois lois et leurs conditions de validité
3. [[Forces appliquées et forces de liaison]] : forces données et réactions inconnues
4. [[Loi de frottement]] : modèle de Coulomb, $\mu$, $\mu_s$, $\mu_\Omega$
5. [[Chute libre et projectile]] : sans et avec résistance de l'air
6. [[Mouvement dans un champ électromagnétique]] : hélice, dérive, résonance
7. [[Oscillateurs]] : libre, amorti, forcé, frottement sec, couplés
8. [[Trièdre de Frenet]] : $\boldsymbol\tau$, $\boldsymbol\nu$, $\boldsymbol\beta$, accélérations tangentielle et normale
9. [[Vecteur de Poisson]] : dérivée dans des axes mobiles
10. [[Composition des vitesses et accélérations]] : entraînement, relative, Coriolis
11. [[Coordonnées polaires et cylindriques]] : cylindriques et sphériques
12. [[Repère inertiel et forces fictives d'inertie]] : centrifuge, Coriolis, Terre, pendule de Foucault

## Les idées à retenir

- $m\ddot{\mathbf s} = \mathbf F$ ne vaut que dans un **repère inertiel**. Ailleurs, on ajoute les forces fictives $-m\mathbf a_e - m\mathbf a_c$.
- Dérivée dans des axes mobiles : $\dfrac{d\boldsymbol\alpha}{dt} = \dfrac{\delta\boldsymbol\alpha}{\delta t} + \boldsymbol\omega\wedge\boldsymbol\alpha$. Toute la cinématique en découle.
- $\mathbf v_a = \mathbf v_e + \mathbf v_r$, mais $\mathbf a_a = \mathbf a_e + \mathbf a_r + \mathbf a_c$ avec $\mathbf a_c = 2\,\boldsymbol\omega\wedge\mathbf v_r$.
- Une force de **liaison** est une inconnue. On l'élimine en projetant perpendiculairement à elle.
- Oscillateur : $\ddot x + 2\zeta\omega_0\dot x + \omega_0^2x = \dfrac{F(t)}{m}$.

## S'entraîner

- [[Algo - Mouvement libre du point]]
- [[Algo - Oscillateur]]

## Où relire

| Note | Livre 2025 | Slides | Syllabus |
| --- | --- | --- | --- |
| [[Référentiel et point matériel]] | § 1.1, p. 5 | [[Lesson_1.pdf#page=2\|Lesson 1, p. 2-4]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=5\|p. 5]] |
| [[Lois de Newton]] | § 1.1, p. 5 | [[Lesson_1.pdf#page=2\|Lesson 1, p. 2]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=5\|p. 5]] |
| [[Forces appliquées et forces de liaison]] | § 1.2 et 1.5, p. 19 | — | [[Syllabus_Mecanique_rationnelle-1.pdf#page=6\|p. 6]] |
| [[Loi de frottement]] | § 1.5 et 4.11, p. 220 | [[Slides_7_2020.pdf#page=10\|7 (2020), p. 10-12]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=115\|p. 115]] |
| [[Chute libre et projectile]] | § 1.3 | — | [[Syllabus_Mecanique_rationnelle-1.pdf#page=7\|p. 7]] |
| [[Mouvement dans un champ électromagnétique]] | § 1.4, p. 14 | — | [[Syllabus_Mecanique_rationnelle-1.pdf#page=8\|p. 8]] |
| [[Oscillateurs]] | § 1.6 et 1.7, p. 22 et 32 | — | [[Syllabus_Mecanique_rationnelle-1.pdf#page=8\|p. 8]] |
| [[Trièdre de Frenet]] | § 1.8.2 | [[Lesson_1.pdf#page=5\|Lesson 1, p. 5]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=10\|p. 10]] |
| [[Vecteur de Poisson]] | § 1.8.3 et 1.8.4 | [[Lesson_1.pdf#page=6\|Lesson 1, p. 6-11]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=11\|p. 11]] |
| [[Composition des vitesses et accélérations]] | § 1.8.5 | [[Lesson_1.pdf#page=12\|Lesson 1, p. 12-14]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=11\|p. 11]] |
| [[Coordonnées polaires et cylindriques]] | § 1.8.6 | [[Lesson_1.pdf#page=15\|Lesson 1, p. 15-17]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=11\|p. 11]] |
| [[Repère inertiel et forces fictives d'inertie]] | § 1.9, p. 48 | [[Lesson_1.pdf#page=13\|Lesson 1, p. 13-14]] | [[Syllabus_Mecanique_rationnelle-1.pdf#page=11\|p. 11]] |
