# Toupie

> **Chapitre 6** · Livre § 6.4, p. 293 · Slides [[Slides_X_2020.pdf#page=2|X (2020), p. 2-11]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=194|syllabus p. 194]] · [[Chapitre 6 - Mouvement des solides dans l'espace|retour au chapitre]]

Corps axisymétrique avec un **point fixe** $O$ sur son axe, en mouvement dans le champ de la pesanteur. $\mathbf e_3$ est l'axe de révolution, lié au solide, et $\Vert\overrightarrow{OC}\Vert = h$. Les examens notent souvent cet axe $\mathbf e$.

- **ddl** : $6 - 3 = 3$, décrits par les [[Angles d'Euler]] $\varphi$, $\theta$, $\psi$.
- **Forces** : $m\mathbf g$ en $C$, $\mathbf R$ en $O$.

## Les quatre questions classiques

### 1. Tenseur d'inertie en $O$

$\mathbf e_3$ est un axe principal, de moment $\Gamma$. Par symétrie de révolution, tous les axes perpendiculaires à $\mathbf e_3$ passant par $O$ ont le même moment $A$. Avec $\mathbf I = \mathbf e_1\mathbf e_1 + \mathbf e_2\mathbf e_2 + \mathbf e_3\mathbf e_3$ :

$$\mathbf J_O = A\,\mathbf e_1\mathbf e_1 + A\,\mathbf e_2\mathbf e_2 + \Gamma\,\mathbf e_3\mathbf e_3 = A\,\mathbf I + (\Gamma - A)\,\mathbf e_3\mathbf e_3$$

$A$ et $\Gamma$ sont calculés **en $O$**, pas en $C$.

### 2. Angles d'Euler

$\theta$ : **nutation**, entre $\mathbf e_z$ et $\mathbf e_3$. $\varphi$ : **précession**, autour de $\mathbf e_z$. $\psi$ : **rotation propre**, autour de $\mathbf e_3$.

### 3. Vecteur de Poisson

$$\boldsymbol\omega = \dot\varphi\,\mathbf e_z + \dot\psi\,\mathbf e_3 + \dot\theta\,\frac{\mathbf e_z\wedge\mathbf e_3}{\Vert\mathbf e_z\wedge\mathbf e_3\Vert}$$

### 4. Énergie cinétique

$O$ est fixe, donc $T_O = \frac12\boldsymbol\omega\cdot\mathbf J_O\cdot\boldsymbol\omega = \frac12\boldsymbol\omega\cdot\left[A\boldsymbol\omega + (\Gamma - A)\,n\,\mathbf e_3\right]$, avec $n = \boldsymbol\omega\cdot\mathbf e_3$ :

$$T_O = \frac12A\left(\dot\theta^2 + \dot\varphi^2\sin^2\theta\right) + \frac12\Gamma n^2$$

## Trois intégrales premières pour trois inconnues

| Intégrale première | Expression | Pourquoi |
| --- | --- | --- |
| Spin | $n = \omega_3 = \dot\psi + \dot\varphi\cos\theta$ | $\mathbf e_3\cdot\mathbf M_O = 0$ |
| Moment cinétique vertical | $H_z = A\dot\varphi\sin^2\theta + \Gamma n\cos\theta$ | $\mathbf e_z\cdot\mathbf M_O = 0$, $\mathbf e_z$ fixe |
| Énergie | $T_O + \mathcal V_{mg} = E$, avec $\mathcal V_{mg} = mgh\cos\theta$ | $\mathbf R$ agit en un point fixe |

avec $\dot{\mathbf H}_O = \mathbf M_O = h\,\mathbf e_3\wedge m\mathbf g$.

> [!important] Démonstration de la conservation du spin
> $\mathbf H_O = A\boldsymbol\omega + (\Gamma - A)\,\omega_3\,\mathbf e_3$, donc $\dot{\mathbf H}_O = A\dot{\boldsymbol\omega} + (\Gamma - A)\,\dot\omega_3\,\mathbf e_3 + (\Gamma - A)\,\omega_3\,\dot{\mathbf e}_3$.
>
> On projette sur $\mathbf e_3$. D'une part $\mathbf e_3\cdot\dot{\mathbf e}_3 = 0$. D'autre part $\mathbf e_3\cdot\dot{\boldsymbol\omega} = \dot\omega_3$, car $\boldsymbol\omega\cdot\dot{\mathbf e}_3 = \boldsymbol\omega\cdot(\boldsymbol\omega\wedge\mathbf e_3) = 0$. Il reste :
> $$\mathbf e_3\cdot\dot{\mathbf H}_O = \Gamma\,\dot\omega_3 = \mathbf e_3\cdot(h\,\mathbf e_3\wedge m\mathbf g) = 0 \quad\Rightarrow\quad \omega_3 = n = \text{cte}$$
> Attention : $\mathbf e_3$ n'est pas fixe, donc $\mathbf e_3\cdot\mathbf M_O = 0$ ne suffit pas à lui seul. C'est la symétrie de révolution qui permet de conclure.

## Variables adimensionnelles

$$\tau = \sqrt{\frac{2mgh}{A}}\;t, \qquad \alpha = \frac{E - \frac12\Gamma n^2}{mgh}, \qquad \beta = \frac{H_z}{\Gamma n}, \qquad b = \frac\Gamma A, \qquad n_* = \frac{n\sqrt A}{\sqrt{2mgh}}, \qquad u = \cos\theta$$

En notant $\overset{\circ}{(\ )}$ la dérivée par rapport à $\tau$ :

$$\overset{\circ}\psi = n_* - \overset{\circ}\varphi\,u, \qquad \overset{\circ}\varphi = \frac{bn_*(\beta - u)}{1 - u^2}, \qquad \boxed{\overset{\circ}u{}^2 + f(u) = 0}$$

$$f(u) = -(\alpha - u)(1 - u^2) + b^2n_*^2(\beta - u)^2$$

C'est un [[Diagramme de potentiel]] : le mouvement n'est possible que là où $f(u)\le 0$, donc pour $u\in[u_1, u_2]\subset[-1, 1]$. L'inclinaison $\theta$ oscille entre deux valeurs : c'est la **nutation**.

## Types de mouvement

Le signe de $\overset{\circ}\varphi$ est celui de $n\,(\beta - u)$ : tout dépend de la position de $\beta$ par rapport à $[u_1, u_2]$.

| Cas | Mouvement |
| --- | --- |
| $\beta\notin[u_1, u_2]$ | **précession monotone** : $\overset{\circ}\varphi$ garde un signe constant |
| $u_1 < \beta < u_2$ | **précession de signe variable** : $\overset{\circ}\varphi$ change périodiquement de signe (boucles) |
| $\beta = u_2$ | **mouvement avec rebroussement** : cas de la toupie lâchée avec $\overset{\circ}\varphi_0 = \overset{\circ}\theta_0 = 0$ |
| $\beta = u_1$ | impossible, car $f'(\beta) = 1 - \beta^2 > 0$ quand $f(\beta) = 0$ |
| $u_1 = u_2$ | **précession uniforme** : $\theta$, $\dot\varphi$, $\dot\psi$ constants |
| $u_2 = u_3 = 1$ | **mouvement asymptotique** : temps infini pour atteindre la verticale supérieure |
| $u_1 = u_2 = 1$ | **toupie forte** |

En précession uniforme à inclinaison $\theta$ non verticale : $A\dot\varphi^2\cos\theta - \Gamma n\dot\varphi + mgh = 0$. Pour une rotation propre rapide, la précession lente vaut $\dot\varphi\approx\dfrac{mgh}{\Gamma n}$.

## Toupie forte

> [!important] Définition (question de théorie)
> Solide de révolution dont la rotation rapide autour de son axe assure l'**équilibre stable dans la position verticale supérieure**. La toupie reste verticale malgré la pesanteur, qui tend à faire basculer son axe lors de toute perturbation.

En position verticale, $f(1) = 0$ et $f'(1) = 0$ donnent $\beta = 1$ et $\alpha = 1$, d'où

$$f(u) = (1 - u)^2\left[b^2n_*^2 - 1 - u\right], \qquad u_3 = b^2n_*^2 - 1$$

- $u_3 < 1$ : mouvement asymptotique (la toupie s'écarte de la verticale) ;
- $u_3\ge 1$ : **toupie forte**, soit $\boxed{b^2n_*^2\ge 2} \Leftrightarrow \Gamma^2n^2\ge 4A\,mgh$.

## Suite

Une toupie en rotation propre très rapide se comporte comme un [[Gyroscope et précession gyroscopique|gyroscope]].
