# Théorèmes généraux du solide

> **Chapitre 4** · Livre § 4.7 à 4.10, p. 215 · Slides [[Slides_7_2020.pdf#page=4|7 (2020), p. 4-6]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=114|syllabus p. 114]] · [[Chapitre 4 - Dynamique du solide indéformable|retour au chapitre]]

## Description du mouvement

Un solide libre a 6 ddl : 3 de translation, $\mathbf c(t)$, et 3 de rotation, donnés par $\boldsymbol\omega(t)$. Pour tout point du solide :

$$\mathbf s = \mathbf c + \boldsymbol\sigma, \qquad \dot{\mathbf s} = \dot{\mathbf c} + \boldsymbol\omega\wedge\boldsymbol\sigma$$

## Les théorèmes, en $O$ et en $C$

| | En $O$ fixe | En $C$ (axes d'orientation constante) |
| --- | --- | --- |
| I | $\dot{\mathbf N}_O = m\ddot{\mathbf c} = \mathbf G^{ext}$ | |
| II | $\dot{\mathbf H}_O = \mathbf M_O^{ext}$ | $\dot{\mathbf H}_C = \mathbf M_C^{ext}$, avec $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$ |
| III | $\dot T_O = \mathcal P_O$ | $\dot T_C = \mathcal P_C$, avec $T_C = \frac12\,\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega$ |

Les théorèmes II et III restent valables **sans correction** en $C$, même si $C$ accélère. C'est une conséquence du [[Théorème C]] :

$$\dot{\mathbf H}_O = m\,\mathbf c\wedge\ddot{\mathbf c} + \dot{\mathbf H}_C \quad\text{et}\quad \mathbf M_O^{ext} = \mathbf c\wedge\mathbf G^{ext} + \mathbf M_C^{ext} \quad\Rightarrow\quad \dot{\mathbf H}_C = \mathbf M_C^{ext}$$

## Seulement 6 équations indépendantes

I, II$_O$, II$_C$, III$_O$ et III$_C$ donnent $3 + 3 + 3 + 1 + 1 = 11$ équations pour 6 ddl. Elles sont liées par :

- II$_C$ = II$_O$ − $\mathbf c\,\wedge$ I
- III$_C$ = III$_O$ − $\dot{\mathbf c}\,\cdot$ I
- III$_C$ = $\boldsymbol\omega\,\cdot$ II$_C$

On utilise donc **I et II$_C$** pour tout déterminer. Le théorème III peut **remplacer** une de ces équations, souvent la plus pénible à intégrer, mais n'en ajoute pas.

*Démonstration du dernier point* : $\mathcal P_C = \int(\boldsymbol\omega\wedge\boldsymbol\sigma)\cdot d\mathbf F = \boldsymbol\omega\cdot\int\boldsymbol\sigma\wedge d\mathbf F = \boldsymbol\omega\cdot\mathbf M_C$, et $\boldsymbol\omega\cdot\dot{\mathbf H}_C = \boldsymbol\omega\cdot\mathbf J_C\cdot\dot{\boldsymbol\omega} = \dot T_C$, car $\boldsymbol\omega\cdot\left(\boldsymbol\omega\wedge\mathbf H_C\right) = 0$.

## Solide avec un point fixe

Si $O$ est un point du solide fixe dans l'espace, il ne reste que 3 ddl :

$$\mathbf H_O = \mathbf J_O\cdot\boldsymbol\omega, \qquad T_O = \frac12\,\boldsymbol\omega\cdot\mathbf J_O\cdot\boldsymbol\omega, \qquad \dot{\mathbf H}_O = \mathbf M_O^{ext}$$

Une réaction appliquée en $O$ n'a ni moment en $O$ ni puissance : c'est le point de départ de la [[Toupie]]. Le théorème I sert ensuite à la calculer.

## Point $A$ mobile

Avec $\mathbf H_A = \int(\mathbf s - \mathbf a)\wedge\dot{\mathbf s}\,dm$ :

$$\dot{\mathbf H}_A = \mathbf M_A^{ext} - \dot{\mathbf a}\wedge m\dot{\mathbf c}$$

La correction disparaît si $A$ est fixe, si $A = C$, ou si $\dot{\mathbf a}\parallel\dot{\mathbf c}$. Dans le doute, prendre $C$.

## Résultantes des forces

**Forces de cohésion.** On suppose $\mathbf f_{ij} = -\mathbf f_{ji} = \lambda_{ij}(\mathbf s_j - \mathbf s_i)$. Leur résultante et leur moment sont nuls, et leur puissance aussi :

$$\mathcal P = \dot{\mathbf s}_i\cdot\mathbf f_{ji} + \dot{\mathbf s}_j\cdot\mathbf f_{ij} = \lambda_{ij}(\mathbf s_j - \mathbf s_i)\cdot(\dot{\mathbf s}_j - \dot{\mathbf s}_i) = \frac{\lambda_{ij}}2\,\frac{d}{dt}\Vert\mathbf s_j - \mathbf s_i\Vert^2 = 0$$

car les distances sont constantes dans un solide **indéformable**.

**Pesanteur uniforme.** Elle équivaut, pour toutes les résultantes, à une force unique $m\mathbf g$ appliquée en $C$ :

$$\mathbf G = m\mathbf g, \qquad \mathbf M_O = \mathbf c\wedge m\mathbf g, \qquad \mathbf M_C = \mathbf 0, \qquad \mathcal P_O = m\mathbf g\cdot\dot{\mathbf c}$$

**Forces quelconques**, avec $A$ un point du solide : $\mathcal P_O = \mathbf G\cdot\dot{\mathbf a} + \mathbf M_A\cdot\boldsymbol\omega$. Un **couple** pur a une résultante nulle et un moment indépendant du point choisi.

Forces de contact : [[Contact entre deux solides et liaisons]].
