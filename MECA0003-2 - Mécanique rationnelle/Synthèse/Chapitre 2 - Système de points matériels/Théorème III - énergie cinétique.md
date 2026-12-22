# Théorème III - énergie cinétique

> **Chapitre 2** · Livre § 2.4 · Slides [[Slides_7_2020.pdf#page=5|7 (2020), p. 5-6]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=47|syllabus p. 47]] · [[Chapitre 2 - Système de points matériels|retour au chapitre]]

## Énoncé

Dans un repère inertiel, la dérivée de l'énergie cinétique est égale à la puissance développée par **toutes** les forces, intérieures **et** extérieures :

$$\dot T_O = \mathcal P_O^{\text{ext}+\text{int}}$$

C'est le seul théorème général où les forces intérieures comptent : leurs puissances ne s'annulent pas en général. Pour un solide indéformable, la puissance des forces de cohésion est nulle (démonstration dans [[Théorèmes généraux du solide]]).

## Démonstration

$$\dot T_O = \sum_i m_i\,\dot{\mathbf s}_i\cdot\ddot{\mathbf s}_i = \sum_i\dot{\mathbf s}_i\cdot\mathbf F_i = \mathcal P_O$$

en utilisant $\dot{\mathbf s}\cdot\ddot{\mathbf s} = \frac12\frac{d}{dt}(\dot{\mathbf s}\cdot\dot{\mathbf s})$.

## Au centre d'inertie

Valable sans correction dans le repère de König : $\dot T_C = \mathcal P_C$. Démonstration : $\dot T_O = m\,\dot{\mathbf c}\cdot\ddot{\mathbf c} + \dot T_C = \dot{\mathbf c}\cdot\mathbf G + \dot T_C$ et $\mathcal P_O = \dot{\mathbf c}\cdot\mathbf G + \mathcal P_C$. Rarement utilisé en exercice.

## Conservation de l'énergie

Si les forces qui travaillent sont [[Forces conservatives|conservatives]] et que les autres ne développent pas de puissance :

$$\dot T_O = \mathcal P_O = -\frac{d\mathcal V}{dt} \quad\Rightarrow\quad T_O + \mathcal V = E$$

Voir [[Intégrales premières]] et [[Diagramme de potentiel]].

## Énergie cinétique d'un solide

$$T_O = \frac12 m\Vert\dot{\mathbf c}\Vert^2 + \frac12\,\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega$$

par le [[Théorème C]] et le [[Tenseur d'inertie]]. Pour un solide, le théorème III en $C$ est une conséquence du théorème II en $C$, multiplié scalairement par $\boldsymbol\omega$ (voir [[Théorèmes généraux du solide]]).

## Usage

Une seule équation scalaire, sans les forces de liaison qui ne travaillent pas. C'est la méthode 1 de [[Méthode - solide]] : idéale quand on ne veut que le mouvement. Il faut toujours **justifier** la conservation de l'énergie.
