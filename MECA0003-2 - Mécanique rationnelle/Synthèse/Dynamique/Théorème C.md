# Théorème C

## Énoncé

Chacune des grandeurs résultantes, calculée dans des axes de centre $O$, est égale à la même grandeur calculée dans des axes parallèles de centre $C$ (le **repère de König**), augmentée de la grandeur correspondante du centre d'inertie considéré comme un point matériel de masse $m$ soumis à la résultante des forces.

## Les formules

Avec $\mathbf s = \mathbf c + \mathbf r$ :

$$\begin{cases}\mathbf N_O = m\,\dot{\mathbf c}\\ \mathbf H_O = m\,\mathbf c\wedge\dot{\mathbf c} + \mathbf H_C\\ T_O = \frac12 m\Vert\dot{\mathbf c}\Vert^2 + T_C\end{cases} \qquad \begin{cases}\mathbf M_O = \mathbf c\wedge\mathbf G + \mathbf M_C\\ \mathcal P_O = \dot{\mathbf c}\cdot\mathbf G + \mathcal P_C\end{cases}$$

Les termes croisés disparaissent parce que $\sum m_i\mathbf r_i = 0$ dans le repère de König (c'est la définition de $C$).

Pour le tenseur d'inertie, la même idée donne :

$$\mathbf J_O = \mathbf J_C + m\left(c^2\,\mathbf I - \mathbf c\mathbf c\right)$$

dont le [[Tenseur d'inertie|théorème de transport]] $J_O^{d_1} = J_C^{d_2} + m\,d^2$ est la version pour un axe.

## Conséquences

- Les théorèmes II et III valent sans correction en $C$ : $\dot{\mathbf H}_C = \mathbf M_C$ et $\dot T_C = \mathcal P_C$ (voir [[Théorème II - moment cinétique]], [[Théorème III - énergie cinétique]]).
- Pour un solide, $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$ et $T_C = \frac12\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega$, donc :

$$T_O = \underbrace{\tfrac12 m\Vert\dot{\mathbf c}\Vert^2}_{\text{translation}} + \underbrace{\tfrac12\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega}_{\text{rotation}}$$

## Démonstration pour le solide

$\mathbf H_C = \int\mathbf r\wedge(\boldsymbol\omega\wedge\mathbf r)\,dm = \int\left[\boldsymbol\omega\,r^2 - \mathbf r(\boldsymbol\omega\cdot\mathbf r)\right]dm = \mathbf J_C\cdot\boldsymbol\omega$, par le double produit vectoriel et parce que $\delta\mathbf r/\delta t = 0$ dans des axes liés au solide.

$T_C = \frac12\int(\boldsymbol\omega\wedge\mathbf r)\cdot(\boldsymbol\omega\wedge\mathbf r)\,dm = \frac12\boldsymbol\omega\cdot\mathbf H_C$.
