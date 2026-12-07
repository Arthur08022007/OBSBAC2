# Composition des vitesses et accélérations

Repère fixe d'origine $O$, repère mobile d'origine $O'$ et de [[Vecteur de Poisson]] $\boldsymbol\omega$. Avec $\mathbf b = \overrightarrow{OO'}$ et $\mathbf r = \overrightarrow{O'P}$ :

$$\mathbf s = \mathbf b + \mathbf r$$

## Vitesses

$$\dot{\mathbf s} = \underbrace{\dot{\mathbf b} + \boldsymbol\omega\wedge\mathbf r}_{\text{entraînement}} + \underbrace{\frac{\delta\mathbf r}{\delta t}}_{\text{relative}}$$

Attention : $\dot{\mathbf r}$ n'est pas la vitesse vue par l'observateur mobile. Celle-ci est $\delta\mathbf r/\delta t$.

## Accélérations

$$\ddot{\mathbf s} = \underbrace{\ddot{\mathbf b} + \dot{\boldsymbol\omega}\wedge\mathbf r + \boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r)}_{\mathbf a_e\ \text{entraînement}} + \underbrace{\frac{\delta^2\mathbf r}{\delta t^2}}_{\mathbf a_r\ \text{relative}} + \underbrace{2\,\boldsymbol\omega\wedge\frac{\delta\mathbf r}{\delta t}}_{\mathbf a_c\ \text{Coriolis}}$$

Le terme $\boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r)$ est l'accélération centripète. Avec la formule du double produit vectoriel, si $\boldsymbol\omega = \Omega\,\mathbf e_z$ : $\boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r) = \boldsymbol\omega(\boldsymbol\omega\cdot\mathbf r) - \Omega^2\mathbf r$.

## Newton dans un repère non inertiel

La [[Lois de Newton|loi de Newton]] ne vaut que dans un repère inertiel. Dans le repère mobile, on la réécrit en faisant passer les termes d'entraînement et de Coriolis à droite, comme des « forces d'inertie » :

$$m\,\frac{\delta^2\mathbf r}{\delta t^2} = \mathbf G - m\,\mathbf a_e - m\,\mathbf a_c$$

C'est la situation du [[Mouvement guidé]] sur une courbe mobile et du [[Pendule simple et pendule tournant|pendule tournant]].

## Cas du solide

Pour un point d'un solide, $\delta\mathbf r/\delta t = 0$ dans des axes liés au solide, et il reste $\dot{\mathbf s} = \dot{\mathbf b} + \boldsymbol\omega\wedge\mathbf r$ (voir [[Cinématique du solide]]).
