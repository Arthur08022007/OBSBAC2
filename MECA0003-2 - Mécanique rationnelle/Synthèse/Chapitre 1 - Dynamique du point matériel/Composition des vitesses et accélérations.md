# Composition des vitesses et accélérations

> **Chapitre 1** · Livre § 1.8.5 · Slides [[Lesson_1.pdf#page=12|Lesson 1, p. 12-14]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=11|syllabus p. 11]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

Repère fixe d'origine $O$, repère mobile d'origine $O'$ et de [[Vecteur de Poisson]] $\boldsymbol\omega$. Avec $\mathbf b = \overrightarrow{OO'}$ et $\mathbf r = \overrightarrow{O'P}$ :

$$\mathbf s = \mathbf b + \mathbf r$$

## Vitesses

$$\dot{\mathbf s} = \underbrace{\dot{\mathbf b} + \boldsymbol\omega\wedge\mathbf r}_{\text{entraînement}} + \underbrace{\frac{\delta\mathbf r}{\delta t}}_{\text{relative}}$$

Attention : $\dot{\mathbf r}$ n'est pas la vitesse vue par l'observateur mobile. Celle-ci est $\delta\mathbf r/\delta t$.

## Accélérations

$$\ddot{\mathbf s} = \underbrace{\ddot{\mathbf b} + \dot{\boldsymbol\omega}\wedge\mathbf r + \boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r)}_{\mathbf a_e\ \text{entraînement}} + \underbrace{\frac{\delta^2\mathbf r}{\delta t^2}}_{\mathbf a_r\ \text{relative}} + \underbrace{2\,\boldsymbol\omega\wedge\frac{\delta\mathbf r}{\delta t}}_{\mathbf a_c\ \text{Coriolis}}$$

Le terme $\boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r)$ est l'accélération centripète. Avec la formule du double produit vectoriel, si $\boldsymbol\omega = \Omega\,\mathbf e_z$ : $\boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r) = \boldsymbol\omega(\boldsymbol\omega\cdot\mathbf r) - \Omega^2\mathbf r$.

En résumé : $\mathbf v_a = \mathbf v_e + \mathbf v_r$ et $\mathbf a_a = \mathbf a_e + \mathbf a_r + \mathbf a_c$. Il n'y a pas de terme de Coriolis dans les vitesses.

## Newton dans un repère non inertiel

La [[Lois de Newton|loi de Newton]] ne vaut que dans un repère inertiel. Dans le repère mobile, les termes $-m\mathbf a_e$ et $-m\mathbf a_c$ passent à droite comme des forces fictives : voir [[Repère inertiel et forces fictives d'inertie]]. C'est la situation du [[Mouvement guidé]] sur une courbe mobile.

## Cas du solide

Pour un point d'un solide, $\delta\mathbf r/\delta t = 0$ dans des axes liés au solide, et il reste $\dot{\mathbf s} = \dot{\mathbf b} + \boldsymbol\omega\wedge\mathbf r$ (voir [[Cinématique du solide]]).
