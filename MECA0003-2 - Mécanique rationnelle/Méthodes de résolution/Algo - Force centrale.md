# Algo - Force centrale

Point soumis à une force dirigée vers un point fixe $O$, en $r^{-n}$ quelconque. Sorti en août 2025 ($r^{-3}$) et janvier 2026 ($r^{-1}$), et en Q2 de nombreux examens plus anciens. Source : TP 6 (exercices 53 et 56). Cours : [[Force centrale]], [[Lois de Kepler et orbites]].

## Algorithme

1. **Newton** : $m\ddot{\mathbf s} = \mathbf F = m\,\varphi(r)\,\mathbf e_r$, puis diviser par $m$.
2. **Mouvement plan** : multiplier par $\mathbf s\,\wedge$ :
   $$\mathbf s\wedge\ddot{\mathbf s} = \frac{d}{dt}(\mathbf s\wedge\dot{\mathbf s}) = 0 \Rightarrow \mathbf s\wedge\dot{\mathbf s} = \mathbf h, \qquad \mathbf s\cdot\mathbf h = 0$$
   Le mouvement reste dans le plan passant par $O$ perpendiculaire à $\mathbf h$.
3. **Polaires dans ce plan**, projeter sur $\mathbf e_r$ et $\mathbf e_\theta$ :
   $$\ddot r - r\dot\theta^2 = \varphi(r), \qquad \frac1r\frac{d}{dt}(r^2\dot\theta) = 0$$
4. **1re intégrale première** : $r^2\dot\theta = h$ (moment cinétique par unité de masse). Avec une vitesse initiale perpendiculaire à $\mathbf e_r$ : $\dot r_0 = 0$ et $h = r_0v_0$.
5. **Éliminer $\dot\theta$** dans l'équation radiale : $\ddot r - h^2r^{-3} = \varphi(r)$.
6. **2e intégrale première** : multiplier par $\dot r$, intégrer :
   $$\frac12\dot r^2 + \mathcal V(r) = e, \qquad \mathcal V(r) = \frac{h^2}{2r^2} - \int\varphi(r)\,dr$$
   C'est l'énergie par unité de masse. Constante par les conditions initiales.
7. **Diagramme de potentiel** de $\mathcal V(r)$ : limites en $0^+$ et $+\infty$, signe de $\mathcal V'$, minimum éventuel $r^*$. Lire : orbite circulaire ($e = \mathcal V(r^*)$), bornée entre deux cercles, ou non bornée. $r_0$ est un point de réflexion si $\dot r_0 = 0$.
8. **Trajectoire** : changer de variable, $\dot r = \dfrac{dr}{d\theta}\dfrac{h}{r^2}$, et substituer dans l'intégrale première. On obtient une EDO du 1er ordre en $r(\theta)$. Pour vérifier une trajectoire proposée, la substituer et montrer que l'équation est identiquement vérifiée.
9. **Orbite circulaire** : $r = r^*$ constant, $\dot\theta = h/r^{*2}$, période $2\pi r^{*2}/\vert h\vert$.

## Exemple : force en $r^{-3}$ (août 2025)

$\mathbf F = -m\mu r^{-3}\,\mathbf e_r$, départ en $r_0$ avec $v_0\perp\mathbf e_r$. On trouve $\dot r^2 + (r_0^2v_0^2 - \mu)\,r^{-2} = v_0^2 - \mu r_0^{-2}$. Le potentiel est monotone, donc pas d'orbite bornée générique :

- $r_0^2v_0^2 > \mu$ : $\mathcal V$ décroît, le point s'éloigne à l'infini ;
- $r_0^2v_0^2 < \mu$ : $\mathcal V$ croît, le point tombe vers $O$ ;
- égalité : cercle de rayon $r_0$.

Trajectoire : $\left(\frac{dr}{d\theta}\right)^2 + \left(1 - \frac{\mu}{r_0^2v_0^2}\right)r^2 - \frac{r^4}{r_0^2} = 0$. Pour $\mu = 2r_0^2v_0^2$, $r = r_0/\mathrm{ch}\,\theta$ : spirale vers $O$, cohérente avec le cas borné.

## Exemple : force en $r^{-1}$ (janvier 2026)

$\mathbf F = -\mu m\,\mathbf s/\Vert\mathbf s\Vert^2$. $\mathcal V(r) = \dfrac{h^2}{2r^2} + \mu\ln\dfrac{r}{r_0}$ tend vers $+\infty$ aux deux bornes : **toutes les orbites sont liées**, on ne pourrait pas s'échapper. Minimum en $r^* = \vert h\vert/\sqrt\mu$. Période d'une orbite circulaire $T = 2\pi r^*/\sqrt\mu$ : elle serait **proportionnelle au rayon** (3e loi de Kepler modifiée). La loi des aires reste vraie : elle ne dépend que de $h$ constant.

## Variante : deux masses reliées par une corde (TP 6, exercice 56)

Une masse tourne sur une table, la corde passe par un trou et retient une masse pendante. La tension est une force centrale inconnue. On écrit le moment cinétique de la masse sur la table, la liaison $r + z = L$, puis l'énergie **du système des deux masses**. Le potentiel effectif a la même forme $Ar + B/r^2$ que pour le cône ([[Algo - Guidage sur une surface de révolution]]).

## Pièges

- Toujours démontrer la planéité, même si elle semble évidente : c'est une question à points.
- La seconde intégrale première vient de la multiplication par $\dot r$, après avoir éliminé $\dot\theta$.
- Pour la loi de Kepler « alternative », partir de $h = r^{*2}\cdot 2\pi/T$ et de la condition d'orbite circulaire $\mathcal V'(r^*) = 0$.
