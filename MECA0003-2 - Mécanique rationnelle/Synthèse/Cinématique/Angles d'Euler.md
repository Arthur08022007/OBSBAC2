# Angles d'Euler

Trois angles qui repèrent l'orientation d'un solide dans l'espace, par rapport à un axe de référence $\mathbf e$ lié au solide (son axe de symétrie pour une [[Toupie]]) et à la verticale fixe $\mathbf e_z$.

| Angle | Domaine | Ce qu'il mesure |
| --- | --- | --- |
| Précession $\varphi$ | $[0, 2\pi]$ | angle entre le plan $(\mathbf e_z, \mathbf e)$ et le plan $(\mathbf e_z, \mathbf e_x)$, autrement dit la position de la projection de $\mathbf e$ dans le plan horizontal |
| Nutation $\theta$ | $[0, \pi]$ | inclinaison de $\mathbf e$ par rapport à la verticale $\mathbf e_z$ |
| Rotation propre $\psi$ | $[0, 2\pi]$ | rotation du solide autour de son axe $\mathbf e$ |

La ligne des nœuds est la direction $\mathbf e_z\wedge\mathbf e$, autour de laquelle se fait la nutation.

## Vecteur de Poisson

Les trois rotations s'additionnent (voir [[Vecteur de Poisson]]) :

$$\boldsymbol\omega = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e + \dot\theta\,\frac{\mathbf e_z\wedge\mathbf e}{\Vert\mathbf e_z\wedge\mathbf e\Vert} = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e + \frac{\dot\theta}{\sin\theta}\,(\mathbf e_z\wedge\mathbf e)$$

Le **spin** est la composante selon l'axe : $n = \boldsymbol\omega\cdot\mathbf e = \dot\psi + \dot\varphi\cos\theta$.

Le carré de la norme : $\omega^2 = \dot\varphi^2 + \dot\psi^2 + \dot\theta^2 + 2\dot\varphi\dot\psi\cos\theta$, puisque $\mathbf e_z\cdot\mathbf e = \cos\theta$ et que le troisième vecteur est perpendiculaire aux deux autres.

## Où ça sert

- Énergie cinétique de la [[Toupie]].
- [[Gyroscope et précession gyroscopique]] : la précession uniforme est $\theta$, $\dot\varphi$, $\dot\psi$ constants.

Question de théorie classique : « Définissez les angles d'Euler et exprimez le vecteur de Poisson en fonction de ceux-ci » (voir [[Questions de théorie]]).
