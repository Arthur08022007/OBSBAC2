# Théorème C

> **Chapitre 4** · Livre § 4.4, p. 202 · Slides [[Slides_7_2020.pdf#page=2|7 (2020), p. 2-3]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=113|syllabus p. 113]] · [[Chapitre 4 - Dynamique du solide indéformable|retour au chapitre]]

## Énoncé

Chacune des résultantes, calculée dans le système d'axes de centre $O$, est égale à la même résultante, calculée dans le système d'axes **parallèles** de centre $C$ (le **repère de König**), augmentée de la résultante correspondante du centre d'inertie considéré comme un point matériel affecté de la masse totale du système et soumis à la résultante des forces.

## Les formules

Avec $\mathbf s = \mathbf c + \boldsymbol\sigma$, où $\boldsymbol\sigma$ est la position par rapport à $C$ :

$$\begin{cases}\mathbf Q_O = m\,\mathbf c + \mathbf Q_C\\ \mathbf N_O = m\,\dot{\mathbf c} + \mathbf N_C\\ \mathbf H_O = m\,\mathbf c\wedge\dot{\mathbf c} + \mathbf H_C\\ T_O = \frac12 m\Vert\dot{\mathbf c}\Vert^2 + T_C\end{cases} \qquad \begin{cases}\mathbf M_O = \mathbf c\wedge\mathbf G + \mathbf M_C\\ \mathcal P_O = \dot{\mathbf c}\cdot\mathbf G + \mathcal P_C\end{cases}$$

Par définition de $C$, $\mathbf Q_C = \int\boldsymbol\sigma\,dm = \mathbf 0$, donc aussi $\mathbf N_C = \mathbf 0$. C'est ce qui fait disparaître les termes croisés.

Le théorème vaut pour tout système de masse constante, pas seulement pour un solide.

## Pour un solide

Dans des axes liés au solide, $\delta\boldsymbol\sigma/\delta t = \mathbf 0$, donc $\dot{\boldsymbol\sigma} = \boldsymbol\omega\wedge\boldsymbol\sigma$ et :

$$\mathbf H_C = \int\boldsymbol\sigma\wedge(\boldsymbol\omega\wedge\boldsymbol\sigma)\,dm = \int\left[\Vert\boldsymbol\sigma\Vert^2\boldsymbol\omega - \boldsymbol\sigma(\boldsymbol\sigma\cdot\boldsymbol\omega)\right]dm = \mathbf J_C\cdot\boldsymbol\omega$$

$$T_C = \frac12\int(\boldsymbol\omega\wedge\boldsymbol\sigma)\cdot(\boldsymbol\omega\wedge\boldsymbol\sigma)\,dm = \frac12\,\boldsymbol\omega\cdot\mathbf H_C = \frac12\,\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega$$

$$T_O = \underbrace{\tfrac12 m\Vert\dot{\mathbf c}\Vert^2}_{\text{translation}} + \underbrace{\tfrac12\,\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega}_{\text{rotation}}$$

avec $\mathbf J_C$ le [[Tenseur d'inertie]] central.

## Conséquences

- Les théorèmes II et III valent **sans correction** dans des axes placés au centre d'inertie et gardant une orientation constante : $\dot{\mathbf H}_C = \mathbf M_C$ et $\dot T_C = \mathcal P_C$ (voir [[Théorème II - moment cinétique]] et [[Théorème III - énergie cinétique]]).
- La même décomposition, appliquée au tenseur d'inertie, donne le théorème de transport : $\mathbf J_O = m\left(\Vert\mathbf c\Vert^2\,\mathbf I - \mathbf c\mathbf c\right) + \mathbf J_C$.
