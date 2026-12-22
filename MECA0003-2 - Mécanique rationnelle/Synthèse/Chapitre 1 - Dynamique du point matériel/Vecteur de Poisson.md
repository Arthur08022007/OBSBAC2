# Vecteur de Poisson

> **Chapitre 1** · Livre § 1.8.3 et 1.8.4 · Slides [[Lesson_1.pdf#page=6|Lesson 1, p. 6-11]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=11|syllabus p. 11]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

## Dérivée relative

Soit un repère fixe $O, \mathbf E_i$ et un repère mobile $O', \mathbf e_i$. La dérivée d'un vecteur dépend des vecteurs qu'on garde fixes en dérivant. On note :

- $\dfrac{d}{dt}$ : la dérivée **absolue**, dans la base $\mathbf E_i$ ;
- $\dfrac{\delta}{\delta t}$ : la dérivée **relative**, dans la base mobile $\mathbf e_i$ (on dérive les composantes, les $\mathbf e_i$ sont considérés fixes).

## Formule de Poisson

On décompose $\dot{\mathbf e}_i = \sum_j\Omega_{ij}\,\mathbf e_j$. En dérivant $\mathbf e_i\cdot\mathbf e_k = \delta_{ik}$, on trouve $\Omega_{ik} + \Omega_{ki} = 0$ : le tenseur est **antisymétrique**, il n'a que 3 composantes non nulles, donc un seul vecteur $\boldsymbol\omega$ suffit pour les trois $\mathbf e_i$ :

$$\frac{d\mathbf e_i}{dt} = \boldsymbol\omega\wedge\mathbf e_i$$

$\boldsymbol\omega$ est le **vecteur de Poisson** : c'est la vitesse de rotation du repère mobile par rapport au repère fixe. Pour un vecteur $\mathbf u$ quelconque :

$$\frac{d\mathbf u}{dt} = \frac{\delta\mathbf u}{\delta t} + \boldsymbol\omega\wedge\mathbf u$$

Cas particuliers : $\dot{\boldsymbol\omega} = \dfrac{\delta\boldsymbol\omega}{\delta t}$, puisque $\boldsymbol\omega\wedge\boldsymbol\omega = \mathbf 0$ ; et pour un **scalaire**, $\dot\alpha = \dfrac{\delta\alpha}{\delta t}$.

## Le trouver en pratique

$$\boldsymbol\omega = (\text{dérivée de l'angle de rotation}) \times (\text{axe de rotation})$$

- Base polaire qui tourne d'un angle $\theta$ autour de $\mathbf e_z$ : $\boldsymbol\omega = \dot\theta\,\mathbf e_z$, d'où $\dot{\mathbf e}_r = \dot\theta\,\mathbf e_\theta$.
- Plusieurs rotations successives : les vecteurs de Poisson s'additionnent. C'est le cas des [[Angles d'Euler]] : $\boldsymbol\omega = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e + \dot\theta\,\dfrac{\mathbf e_z\wedge\mathbf e}{\Vert\mathbf e_z\wedge\mathbf e\Vert}$.

Toujours écrire le vecteur de Poisson de chaque repère introduit dans un exercice (voir [[Méthode - solide]]).

## Suite

- [[Composition des vitesses et accélérations]] applique la formule à la position.
- En [[Cinématique du solide]], $\boldsymbol\omega$ est la vitesse de rotation du solide.
