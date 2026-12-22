# Repère inertiel et forces fictives d'inertie

> **Chapitre 1** · Livre § 1.9, p. 48 · Slides [[Lesson_1.pdf#page=13|Lesson 1, p. 13-14]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=11|syllabus p. 11]] · [[Chapitre 1 - Dynamique du point matériel|retour au chapitre]]

## Newton dans un repère quelconque

La [[Lois de Newton|loi de Newton]] $m\mathbf a_a = \mathbf F$ ne vaut que dans un **repère inertiel**. Avec la [[Composition des vitesses et accélérations|décomposition]] $\mathbf a_a = \mathbf a_e + \mathbf a_r + \mathbf a_c$, on écrit dans un repère mobile d'origine $B$ :

$$m\,\mathbf a_r = \mathbf F - m\,\mathbf a_e - m\,\mathbf a_c$$

$$\mathbf a_e = \ddot{\mathbf b} + \dot{\boldsymbol\omega}\wedge\mathbf r + \boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r), \qquad \mathbf a_c = 2\,\boldsymbol\omega\wedge\mathbf v_r$$

$-m\mathbf a_e$ et $-m\mathbf a_c$ sont les **forces fictives d'inertie** : elles ne viennent d'aucune interaction, elles compensent le mouvement du repère.

| Force fictive | Expression | Remarque |
| --- | --- | --- |
| Translation accélérée | $-m\ddot{\mathbf b}$ | on est « tiré » vers l'arrière au démarrage |
| Rotation non uniforme | $-m\,\dot{\boldsymbol\omega}\wedge\mathbf r$ | nulle si $\boldsymbol\omega$ est constant |
| **Centrifuge** | $-m\,\boldsymbol\omega\wedge(\boldsymbol\omega\wedge\mathbf r) = m\omega^2\mathbf d$ | $\mathbf d$ : vecteur de l'axe vers le point, perpendiculaire à l'axe |
| **Coriolis** | $-2m\,\boldsymbol\omega\wedge\mathbf v_r$ | perpendiculaire à $\mathbf v_r$ : puissance nulle dans le repère mobile |

Pour $\boldsymbol\omega$ constant, la force centrifuge dérive du potentiel $-\frac12m\Vert\boldsymbol\omega\wedge\mathbf r\Vert^2$. C'est ce qui donne l'intégrale première du [[Mouvement guidé]] sur une courbe mobile.

**Tous les repères inertiels** sont en translation rectiligne uniforme les uns par rapport aux autres : $\ddot{\mathbf b} = \mathbf 0$ et $\boldsymbol\omega = \mathbf 0$, donc $\mathbf a_a = \mathbf a_r$.

## La Terre est-elle un repère inertiel ?

Non, elle tourne à $\Omega_T = 7{,}29\cdot10^{-5}$ rad/s. Pour un point immobile par rapport au sol, il n'y a pas de Coriolis, et la force centrifuge est incluse dans le poids mesuré :

$$\mathbf g = \mathbf g_{\text{grav}} - \boldsymbol\Omega_T\wedge(\boldsymbol\Omega_T\wedge\mathbf r)$$

À l'équateur, ce terme vaut $\Omega_T^2R\approx0{,}034$ m/s², soit $0{,}35\,\%$ de $g$. La verticale du fil à plomb n'est donc pas exactement radiale.

Au voisinage du sol, il ne reste que Coriolis : $\ddot{\mathbf r} = \mathbf g + \mathbf F/m - 2\,\boldsymbol\Omega_T\wedge\dot{\mathbf r}$. On le néglige pour les mouvements courts et peu rapides. Dans l'hémisphère nord, il dévie vers la **droite**.

## Pendule de Foucault

Point suspendu à un long fil de longueur $\ell$, petites oscillations, à la latitude $\lambda$. Axes : $x$ vers l'est, $y$ vers le nord, et $\omega_0^2 = g/\ell$. Seule la composante verticale $\Omega_T\sin\lambda$ agit sur le mouvement horizontal :

$$\begin{cases}\ddot x + \omega_0^2x = 2\,\Omega_T\sin\lambda\,\dot y\\ \ddot y + \omega_0^2y = -2\,\Omega_T\sin\lambda\,\dot x\end{cases}$$

Dans des axes qui tournent à $-\Omega_T\sin\lambda$ autour de la verticale, le terme de Coriolis disparaît et on retrouve un oscillateur harmonique, aux termes en $\Omega_T^2$ près. Le **plan d'oscillation tourne** donc à la vitesse $\Omega_T\vert\sin\lambda\vert$, dans le sens horlogique dans l'hémisphère nord.

Un tour complet prend $\dfrac{2\pi}{\Omega_T\vert\sin\lambda\vert}$ : environ 24 h au pôle, 31 h à Liège ($\lambda\approx50{,}6°$), et le plan ne tourne pas à l'équateur.
