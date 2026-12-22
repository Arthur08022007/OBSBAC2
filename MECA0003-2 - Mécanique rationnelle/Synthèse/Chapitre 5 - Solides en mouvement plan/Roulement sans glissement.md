# Roulement sans glissement

> **Chapitre 5** · Livre § 5.3, p. 241 · Slides [[Slides_7_2020.pdf#page=8|7 (2020), p. 8]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=137|syllabus p. 137]] · [[Chapitre 5 - Solides en mouvement plan|retour au chapitre]]

## Définition

Deux solides I et II se touchent au point géométrique $K$. On note $K_1$ et $K_2$ les points matériels de I et de II qui s'y trouvent à l'instant $t$ (voir [[Contact entre deux solides et liaisons]]).

| Situation | Condition sur $\mathbf v_{21} = \mathbf v_{K_2} - \mathbf v_{K_1}$ |
| --- | --- |
| Pas d'interpénétration | $\mathbf v_{21}\cdot\mathbf n_{12}\ge 0$ |
| Roulement (avec glissement, RAG) | $\mathbf v_{21}\cdot\mathbf n_{12} = 0$ |
| **Roulement sans glissement** (RSG, « r.s.gl. » dans les slides) | $\mathbf v_{21} = \mathbf 0$, soit $\mathbf v_{K_2} = \mathbf v_{K_1}$ |

## Écrire la condition

On écrit la vitesse d'un point quelconque $P$ du solide, **puis** on l'évalue en $K$. Disque de rayon $R$ sur un plan fixe :

$$\mathbf s_P = x\,\mathbf e_x + R\,\mathbf e_y + R\,\mathbf e_r, \qquad \dot{\mathbf s}_P = \dot x\,\mathbf e_x + R\dot\theta\,\mathbf e_z\wedge\mathbf e_r = \dot x\,\mathbf e_x + R\dot\theta\,\mathbf e_\theta$$

En $K$, $\mathbf e_r = -\mathbf e_y$ et $\mathbf e_\theta = \mathbf e_x$, donc :

$$\dot{\mathbf s}_K^{\text{disque}} = (\dot x + R\dot\theta)\,\mathbf e_x = \dot{\mathbf s}_K^{\text{plan}} = \mathbf 0 \quad\Rightarrow\quad \boxed{\dot x + R\dot\theta = 0}$$

Cette condition s'intègre ($x + R\theta = \text{cte}$) et retire un ddl. Le signe dépend du sens choisi pour $\theta$.

> [!warning] Support mobile
> On égale les vitesses des deux points matériels : $\dot{\mathbf s}_K^{\text{solide}} = \dot{\mathbf s}_K^{\text{support}}$, qui n'est **pas** nulle. Disque sur une barre qui tourne à la vitesse $\Omega$ (janvier 2026) : $\dot x - a\Omega + a\dot\varphi = 0$.

| Solide de rayon $a$ qui roule… | Condition |
| --- | --- |
| sur un plan fixe | $\dot x + a\dot\varphi = 0$ |
| à l'extérieur d'un cylindre fixe de rayon $R$ | $(R + a)\dot\theta - a\dot\varphi = 0$ |
| à l'intérieur d'un cylindre fixe de rayon $R$ | $(R - a)\dot\theta + a\dot\varphi = 0$ |

## Avec ou sans glissement ?

Les deux régimes se distinguent par la [[Loi de frottement]] :

| | RSG | RAG |
| --- | --- | --- |
| Équation supplémentaire | $\mathbf v_K = \mathbf 0$ | $\mathbf T = -\mu\,\vert N\vert\,\dfrac{\mathbf v_K}{\Vert\mathbf v_K\Vert}$ |
| À vérifier ensuite | $\Vert\mathbf T\Vert\le\mu_s\,\vert N\vert$ | $\Vert\mathbf v_K\Vert\neq 0$ |
| Si la vérification échoue | phase avec glissement | phase sans glissement |
| Énergie | pas de dissipation | le frottement dissipe |

On vérifie d'abord que les conditions initiales sont compatibles avec le RSG. Si oui, on le suppose, on résout, puis on vérifie l'inégalité. Ne jamais imposer $\vert T\vert = \mu N$ en RSG : $T$ y est une inconnue. Exemple complet : [[Boule de bowling]].

Avec RSG sur un support **fixe**, la réaction ne travaille pas ($\mathbf R\cdot\dot{\mathbf s}_K = 0$), ce qui permet la conservation de l'énergie. Sur un support mobile, sa puissance est en général non nulle.

## Descente d'un plan incliné

Solide circulaire de rayon $a$, $J_C = \kappa ma^2$, lâché au repos sur un plan d'inclinaison $\alpha$, $N = mg\cos\alpha$ :

| Régime | Accélération | Condition |
| --- | --- | --- |
| RSG | $\ddot x = \dfrac{g\sin\alpha}{1 + \kappa}$, $\ \vert T\vert = \dfrac{\kappa}{1+\kappa}\,mg\sin\alpha$ | $\tan\alpha\le\mu_s\,\dfrac{1+\kappa}{\kappa}$ |
| RAG | $\ddot x = g(\sin\alpha - \mu\cos\alpha)$ | sinon |

Disque : $\kappa = \frac12$, seuil $3\mu_s$. Cerceau : $\kappa = 1$, seuil $2\mu_s$. Boule : $\kappa = \frac25$, seuil $\frac72\mu_s$. En RSG, le plus petit $\kappa$ arrive premier.

## La grande boucle

Le solide roule à l'intérieur d'une boucle verticale de rayon $R$, donc $C$ décrit un cercle de rayon $R - a$. Deux conditions **différentes** :

1. **Énergie** (RSG) : $\frac12 m(1 + \kappa)\Vert\dot{\mathbf c}\Vert^2 + mgz_C = E$.
2. **Contact** au sommet : $N = m\dfrac{\Vert\dot{\mathbf c}\Vert^2}{R - a} - mg\ge 0$, soit $\Vert\dot{\mathbf c}\Vert^2\ge g(R - a)$.

En partant du repos, il faut lâcher $C$ à une hauteur au moins égale à $\dfrac{5 + \kappa}{2}(R - a)$ au-dessus de sa position la plus basse, soit $2{,}7\,(R-a)$ pour une boule. L'adhérence doit être vérifiée en plus.
