# Roulement sans glissement

## Contact ponctuel entre deux solides

Deux solides I et II se touchent au point géométrique $K$. Soit $K_1$ le point matériel de I et $K_2$ celui de II qui sont en $K$ à l'instant $t$. La **vitesse de glissement** de II sur I est :

$$\mathbf v_{21} = \dot{\mathbf s}_{K_2} - \dot{\mathbf s}_{K_1}$$

Elle est dans le plan tangent (les solides ne s'interpénètrent pas et ne se décollent pas).

- **Roulement sans glissement** (RSG) : $\mathbf v_{21} = \mathbf 0$, c'est-à-dire $\dot{\mathbf s}_{K_2} = \dot{\mathbf s}_{K_1}$.
- **Roulement avec glissement** (RAG) : $\mathbf v_{21}\neq\mathbf 0$.

La rotation relative $\boldsymbol\Omega = \boldsymbol\Omega_2 - \boldsymbol\Omega_1$ se décompose en **pivotement** (composante selon la normale $\mathbf n$) et **roulement** (composante dans le plan tangent).

## Écrire la condition

On exprime la vitesse d'un point quelconque du solide, puis on l'évalue au point de contact. Exemple : disque de rayon $R$ sur un sol fixe, centre en $x\,\mathbf e_x + R\,\mathbf e_y$, $\boldsymbol\omega = \dot\theta\,\mathbf e_z$, point de contact en $-R\,\mathbf e_y$ par rapport au centre :

$$\dot{\mathbf s}_K = \dot x\,\mathbf e_x + \dot\theta\,\mathbf e_z\wedge(-R\,\mathbf e_y) = (\dot x + R\dot\theta)\,\mathbf e_x = \mathbf 0 \quad\Rightarrow\quad \dot x + R\dot\theta = 0$$

Le signe dépend du sens choisi pour $\theta$. Le RSG lie deux coordonnées généralisées et retire un ddl.

Solide qui roule sur un solide qui tourne à vitesse $\Omega$ : $\theta_{\text{rel}} = \theta_{\text{abs}} - \Omega t$.

## Lien avec le frottement

Les deux régimes se distinguent par la [[Loi de frottement]] :

| | RSG | RAG |
| --- | --- | --- |
| Équation supplémentaire | $\mathbf v_{21} = \mathbf 0$ | $\mathbf T = -\mu\,\vert N\vert\,\dfrac{\mathbf v_{21}}{\Vert\mathbf v_{21}\Vert}$ |
| À vérifier ensuite | $\Vert\mathbf T\Vert\le\mu_s\,\vert N\vert$ | $\Vert\mathbf v_{21}\Vert\neq 0$ |
| Si la vérification échoue | on passe en glissement | on passe en RSG |
| Énergie | pas de dissipation | le frottement dissipe |

Toujours commencer par supposer le RSG, résoudre, puis vérifier l'inégalité. Ne jamais imposer $\Vert\mathbf T\Vert = \mu N$ dès le départ. Exemple complet : [[Boule de bowling]].

Avec RSG, la réaction de contact ne travaille pas (le point de contact a une vitesse nulle), ce qui permet parfois la conservation de l'énergie (voir [[Méthode - solide]]).
