# Mouvement plan du solide

> **Chapitre 5** · Livre § 5.1, p. 229 · Slides [[Slides_8_2020.pdf#page=2|8 (2020), p. 2-4]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=136|syllabus p. 136]] · [[Chapitre 5 - Solides en mouvement plan|retour au chapitre]]

Le cas le plus fréquent en exercice (« solide qui roule » : Q3 de presque tous les examens).

## Mise en place

- **Système** : ce qu'on étudie, éventuellement plusieurs solides.
- **Dessin** : points, forces, axes, angles.
- **Axes** : absolus en $O$, axes parallèles en $C$, API du solide. Pour chacun, dire où il est centré et donner son [[Vecteur de Poisson]]. Garder le même 3e axe $\mathbf E_z$ dans tous les repères. Si un angle est compté dans le sens horlogique, faire pointer $\mathbf E_z$ dans la feuille.
- **ddl** : un solide en mouvement plan en a au plus 3 (2 translations, 1 rotation autour d'un axe perpendiculaire au plan). Retirer les liaisons : point fixe (2), contact avec un plan (1), [[Roulement sans glissement]] (1).
- **Forces** : appliquées, de liaison, de frottement, avec leur point d'application (voir [[Forces appliquées et forces de liaison]]).

## Définition et conditions

Un solide est en mouvement plan lorsque 3 de ses points non alignés se déplacent à chaque instant dans un même plan, de normale $\mathbf k$ : $\dot{\mathbf s}\cdot\mathbf k = 0$ pour tout point. Alors $\dot{\mathbf c}\cdot\mathbf k = 0$ et $\boldsymbol\omega = \omega\,\mathbf k$.

**Conditions nécessaires** : la résultante des forces est dans le plan ($\mathbf G\cdot\mathbf k = 0$) et le moment résultant en $C$ lui est perpendiculaire ($\mathbf M_C\parallel\mathbf k$).

**Hypothèse du mouvement plan** : on ne garde que 3 ddl au plus, et on ignore les forces (y compris de liaison) qui s'exercent en dehors du plan du mouvement.

## Les équations disponibles

- **Théorème I** ([[Théorème I - quantité de mouvement]]), axes absolus : $\dot{\mathbf N}_O = \mathbf G$ avec $\mathbf N_O = m\dot{\mathbf c}$. Projeté sur $\mathbf E_x$ et $\mathbf E_y$ : 2 équations.
- **Théorème II en O** ([[Théorème II - moment cinétique]]), si $O$ est un point fixe : $\dot{\mathbf H}_O = \mathbf M_O$ avec $\mathbf H_O = \mathbf J_O\cdot\boldsymbol\omega$ quand $O$ appartient au solide. Projeté sur $\mathbf E_z$ : 1 équation.
- **Théorème II en C** : $\dot{\mathbf H}_C = \mathbf M_C$ avec $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$. 1 équation.
- **Théorème III en O** ([[Théorème III - énergie cinétique]]) : $\dot T_O = \mathcal P_O$ avec $T_O = \frac12 m\Vert\dot{\mathbf c}\Vert^2 + \frac12\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega$. 1 équation.
- **Théorème III en C** : 1 équation, rarement utile.

Moment : toujours **(vecteur position depuis le point) ∧ force**. Plusieurs solides : on somme les $\mathbf N$, $\mathbf H$ et $T$ de chacun.

**Jamais de théorème en un point mobile quelconque** : seulement en un point fixe ou en $C$.

## Choisir la méthode

**Méthode 1 (énergie).** Si l'énergie est conservée et qu'on ne veut que le mouvement :
1. Justifier la conservation (forces appliquées conservatives, forces de liaison sans puissance).
2. Théorème III : $T_O + \mathcal V = E$, 1 équation pour le ddl.
3. Théorème I projeté : les réactions en fonction de la coordonnée.

Impossible s'il y a du glissement avec frottement.

**Méthode 2 (fonctionne toujours).**
1. Théorème I sur $\mathbf E_x$ et $\mathbf E_y$.
2. Théorème II en $C$ (ou en $O$ fixe) sur $\mathbf E_z$.
3. La 4e équation : condition de RSG, ou loi de frottement en cas de glissement.

Système plus lourd, mais valable même sans conservation de l'énergie.

## Pièges

- Le RSG s'**hypothétise** puis se **vérifie** : $\vert T\vert\le\mu_s\vert N\vert$. Vérifier aussi que les conditions initiales sont compatibles avec le RSG.
- En glissement entre deux solides, la force de I sur II est $\mathbf G_{12}^{/\!/} = -\mu\,\Vert\mathbf G_{12}^\perp\Vert\,\dfrac{\mathbf v_{21}}{\Vert\mathbf v_{21}\Vert}$, avec $\mathbf v_{21} = \mathbf v_{K_2} - \mathbf v_{K_1}$ (voir [[Contact entre deux solides et liaisons]]). Le glissement s'arrête quand la vitesse de glissement s'annule.
- « Tourne sans frottement » autour d'un axe : aucun couple n'y intervient.
- Pour étudier un équilibre, éliminer d'abord les forces de liaison.

Exemples : [[Pendule plan et centre de percussion]], [[Boule de bowling]]. Méthode pas à pas : [[Méthode - solide]].
