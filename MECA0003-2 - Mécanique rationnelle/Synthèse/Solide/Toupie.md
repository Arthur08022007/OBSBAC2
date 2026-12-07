# Toupie

Solide de révolution d'axe $\mathbf e$, en mouvement autour d'un point fixe $O$ de son axe (son sommet), soumis à la pesanteur. Son centre d'inertie est à la distance $h$ de $O$ sur l'axe. Un point fixe : **3 ddl**, décrits par les [[Angles d'Euler]] $\varphi$, $\theta$, $\psi$.

## Les quatre questions classiques

### 1. Tenseur d'inertie $\mathbf J_O = A\,\mathbf I + (\Gamma - A)\,\mathbf e\mathbf e$

Dans les API en $O$, dont fait partie l'axe de révolution $\mathbf e$ : $\mathbf J_O = J_1\mathbf e_1\mathbf e_1 + J_2\mathbf e_2\mathbf e_2 + \Gamma\,\mathbf e\mathbf e$, où $\mathbf e_1$ et $\mathbf e_2$ sont perpendiculaires à $\mathbf e$. Par symétrie de révolution, le moment d'inertie est le même pour tout axe perpendiculaire à $\mathbf e$ passant par $O$ : $J_1 = J_2 = A$. Avec $\mathbf I = \mathbf e_1\mathbf e_1 + \mathbf e_2\mathbf e_2 + \mathbf e\mathbf e$ :

$$\mathbf J_O = A\,\mathbf e_1\mathbf e_1 + A\,\mathbf e_2\mathbf e_2 + \Gamma\,\mathbf e\mathbf e = A\,\mathbf I + (\Gamma - A)\,\mathbf e\mathbf e$$

### 2. Vecteur de Poisson

$$\boldsymbol\omega = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e + \dot\theta\,\frac{\mathbf e_z\wedge\mathbf e}{\Vert\mathbf e_z\wedge\mathbf e\Vert}$$

### 3. Angles d'Euler

Nutation $\theta$ : angle entre la verticale ascendante et $\mathbf e$. Précession $\varphi$ : angle entre $OX$ et la projection de $\mathbf e$ sur le plan $OXY$. Rotation propre $\psi$ : rotation autour de $\mathbf e$. Voir [[Angles d'Euler]].

### 4. Énergie cinétique absolue

La toupie tourne autour de $O$ fixe, donc $T_O = \frac12\boldsymbol\omega\cdot\mathbf J_O\cdot\boldsymbol\omega$ :

$$T_O = \frac A2\,\omega^2 + \frac{\Gamma - A}{2}(\boldsymbol\omega\cdot\mathbf e)^2 = \frac A2\left(\dot\varphi^2 + \dot\psi^2 + \dot\theta^2 + 2\dot\psi\dot\varphi\cos\theta\right) + \frac{\Gamma - A}{2}\left(\dot\psi + \dot\varphi\cos\theta\right)^2$$

Forme plus parlante, avec le spin $n = \dot\psi + \dot\varphi\cos\theta$ :

$$T_O = \frac A2\left(\dot\theta^2 + \dot\varphi^2\sin^2\theta\right) + \frac\Gamma2\,n^2$$

## Théorème du moment cinétique

Forces : le poids $m\mathbf g$ au centre d'inertie, la réaction $\mathbf R$ en $O$. Avec $\mathbf H_O = \mathbf J_O\cdot\boldsymbol\omega$ :

$$\dot{\mathbf H}_O = \mathbf M_O = h\,\mathbf e\wedge m\mathbf g = -mgh\,\mathbf e\wedge\mathbf e_z$$

## Trois intégrales premières

1. **Énergie** : $T_O + mgh\cos\theta = E$.
2. **Composante verticale du moment cinétique** ($\mathbf e_z\cdot\mathbf M_O = 0$) : $H_z = \mathbf H_O\cdot\mathbf e_z = \Gamma n\cos\theta + A\dot\varphi\sin^2\theta$.
3. **Spin** : $\mathbf e\cdot\mathbf H_O = \Gamma n$ est constant.

Démonstration de la 3e : $\mathbf e\cdot\mathbf M_O = 0$. En dérivant dans les axes liés à la toupie, $\mathbf e\cdot\left(\frac{\delta\mathbf H_O}{\delta t} + \boldsymbol\omega\wedge\mathbf H_O\right) = 0$. Or $\mathbf H_O = A\boldsymbol\omega + (\Gamma - A)n\,\mathbf e$, donc $\boldsymbol\omega\wedge\mathbf H_O = (\Gamma - A)\,n\,\boldsymbol\omega\wedge\mathbf e$, perpendiculaire à $\mathbf e$. Comme $\mathbf e$ est fixe dans ces axes, $\frac{\delta}{\delta t}(\mathbf e\cdot\mathbf H_O) = 0$.

## Mise en équation (en $u = \cos\theta$)

On tire $\dot\varphi$ de $H_z$, on l'injecte dans l'énergie, et on pose $u = \cos\theta$, $\beta = H_z/(\Gamma n)$, $E' = E - \frac12\Gamma n^2$ :

$$\dot u^2 = f(u) = \frac2A\,(E' - mgh\,u)(1 - u^2) - \frac{\Gamma^2n^2}{A^2}\,(\beta - u)^2, \qquad \dot\varphi = \frac{\Gamma n\,(\beta - u)}{A\,(1 - u^2)}$$

$f$ est un polynôme de degré 3. Le mouvement n'est possible que là où $f(u)\ge 0$ : $u$ oscille entre deux racines $u_1 < u_2$ de $[-1, 1]$, et $\theta$ oscille entre les angles correspondants (nutation). C'est un [[Diagramme de potentiel]].

## Types de mouvement

Le signe de $\dot\varphi$ est celui de $\beta - u$ :

| Cas | Mouvement |
| --- | --- |
| $\beta\notin[u_1, u_2]$ | **précession monotone** : $\dot\varphi$ de signe constant |
| $\beta\in\,]u_1, u_2[$ | **précession de signe variable** : la précession change périodiquement de sens (boucles) |
| $\beta = u_2$ | **mouvement avec rebroussement** : $\dot\varphi$ s'annule en haut (cas de la toupie lâchée sans vitesse de précession) |
| $\beta = u_1$ | impossible |
| $u_1 = u_2\neq 1$ | **précession uniforme** : $\theta$, $\dot\varphi$, $\dot\psi$ constants, pas de nutation |
| $u_1\neq u_2 = 1$ | **mouvement asymptotique** vers la verticale (toupie faible) |
| $u_1 = u_2 = 1$ | **toupie forte** : $\theta = 0$ pour tout $t$ |

## Toupie forte

Solide de révolution dont la rotation rapide autour de son axe assure l'**équilibre stable dans la position verticale supérieure**. La toupie reste verticale malgré la pesanteur qui tend à faire basculer son axe lors de toute perturbation.

Critère (toupie verticale, $\beta = 1$) : la verticale est stable si

$$\Gamma^2n^2\ge 4\,A\,mgh$$

Sinon, elle s'écarte de la verticale (toupie faible). Les synthèses l'écrivent $b^2n^{*2}\ge 2$ en variables adimensionnelles, avec $b = \Gamma/A$ et $n^* = n\sqrt{A/(2mgh)}$.

## Suite

Une toupie forte à rotation très rapide est un [[Gyroscope et précession gyroscopique|gyroscope]].
