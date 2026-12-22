# Intégrales premières

> **Chapitre 3** · Livre § 3.3, p. 85 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=62|syllabus p. 62]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

## Définition

Relation tirée des équations du mouvement qui ne contient plus les accélérations, seulement les positions et les vitesses (ou les coordonnées généralisées et leurs dérivées premières). C'est une fonction qui reste **constante le long du mouvement**, et sa valeur est fixée par les conditions initiales.

Un système à $n$ ddl en demande $n$ pour être réduit à des quadratures (2 pour un [[Mouvement guidé]] sur une surface, 2 pour une [[Force centrale]], 3 pour la [[Toupie]]).

## Les trois sources

**1. Une projection nulle.** Si la projection sur un axe fixe $\mathbf e$ de la résultante ou du moment résultant des forces extérieures est nulle :

$$\mathbf e\cdot\mathbf G = 0 \Rightarrow \mathbf e\cdot\mathbf N_O = \text{cte}, \qquad \mathbf e\cdot\mathbf M_O = 0 \Rightarrow \mathbf e\cdot\mathbf H_O = \text{cte}, \qquad \mathbf e\cdot\mathbf M_C = 0 \Rightarrow \mathbf e\cdot\mathbf H_C = \text{cte}$$

**2. L'énergie.** Si les forces sont conservatives ou ne développent pas de puissance :

$$T_O + \mathcal V = E$$

**3. Directement depuis Newton.** Exemple, glissement sans frottement sur une courbe fixe : $m\ddot{\mathbf s} = \mathbf G + \mathbf R$ avec $\mathbf R\perp\dot{\mathbf s}$. On multiplie par $\dot{\mathbf s}$ :

$$m\,\dot{\mathbf s}\cdot\ddot{\mathbf s} = \dot{\mathbf s}\cdot\mathbf G = -\frac{d\mathcal V}{dt} \quad\Rightarrow\quad \frac12 m\Vert\dot{\mathbf s}\Vert^2 + \mathcal V = E$$

Pour une **courbe de guidage mobile**, on multiplie plutôt par la vitesse relative $\delta\mathbf s/\delta t$, perpendiculaire à la réaction. Le terme $\frac{\delta\mathbf s}{\delta t}\cdot\mathbf G$ joue alors le rôle de potentiel et la constante est une « énergie » relative (voir [[Mouvement guidé]]).

## Astuces pour intégrer

- Équation en $\ddot\theta$ et $\sin\theta$, $\cos\theta$ : multiplier par $\dot\theta$, puis intégrer.
- Équation en $\dot\theta^2$ et $\sin\theta$, $\cos\theta$ : la dériver pour retrouver l'équation du mouvement.

## Après l'avoir obtenue

1. Donner sa **signification physique** (conservation de l'énergie, du moment cinétique, du spin…).
2. Déterminer la constante avec les **conditions initiales**.
3. En tirer le [[Diagramme de potentiel]] ou une [[Équilibre et stabilité|étude de stabilité]].
