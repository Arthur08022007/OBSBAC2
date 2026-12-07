# Vecteur de Poisson

## Dérivée relative

Soit un repère fixe $O, \mathbf E_i$ et un repère mobile $O', \mathbf e_i$. La dérivée d'un vecteur dépend des vecteurs qu'on garde fixes en dérivant. On note :

- $\dfrac{d}{dt}$ : la dérivée **absolue**, dans la base $\mathbf E_i$ ;
- $\dfrac{\delta}{\delta t}$ : la dérivée **relative**, dans la base mobile $\mathbf e_i$ (on dérive les composantes, les $\mathbf e_i$ sont considérés fixes).

## Formule de Poisson

Les vecteurs $\mathbf e_i$ sont unitaires. Leur dérivée est donc perpendiculaire à eux-mêmes, et un seul vecteur $\boldsymbol\omega$ suffit pour les trois :

$$\frac{d\mathbf e_i}{dt} = \boldsymbol\omega\wedge\mathbf e_i$$

$\boldsymbol\omega$ est le **vecteur de Poisson** : c'est la vitesse de rotation du repère mobile par rapport au repère fixe. Pour un vecteur $\mathbf u$ quelconque :

$$\frac{d\mathbf u}{dt} = \frac{\delta\mathbf u}{\delta t} + \boldsymbol\omega\wedge\mathbf u$$

Conséquence utile : $\dot{\boldsymbol\omega} = \dfrac{\delta\boldsymbol\omega}{\delta t}$, puisque $\boldsymbol\omega\wedge\boldsymbol\omega = 0$.

## Le trouver en pratique

$$\boldsymbol\omega = (\text{dérivée de l'angle de rotation}) \times (\text{axe de rotation})$$

- Base polaire qui tourne d'un angle $\theta$ autour de $\mathbf e_z$ : $\boldsymbol\omega = \dot\theta\,\mathbf e_z$, d'où $\dot{\mathbf e}_r = \dot\theta\,\mathbf e_\theta$.
- Plusieurs rotations successives : les vecteurs de Poisson s'additionnent. C'est le cas des [[Angles d'Euler]] : $\boldsymbol\omega = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e + \dot\theta\,\dfrac{\mathbf e_z\wedge\mathbf e}{\Vert\mathbf e_z\wedge\mathbf e\Vert}$.

Toujours écrire le vecteur de Poisson de chaque repère introduit dans un exercice (voir [[Méthode - solide]]).

## Suite

- [[Composition des vitesses et accélérations]] applique la formule à la position.
- En [[Cinématique du solide]], $\boldsymbol\omega$ est la vitesse de rotation du solide.
