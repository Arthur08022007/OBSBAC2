# Algo - Équilibre et stabilité

Sous-question en fin d'exercice : « déterminez les positions d'équilibre et étudiez leur stabilité ». Sorti en janvier 2023 (monocycle sur planche, 2 ddl), août 2025 (demi-disque lesté). Source : TP 4 (exercice hors livre), TP 11. Cours : [[Équilibre et stabilité]], [[Diagramme de potentiel]], [[Bifurcation]].

## Algorithme à 1 ddl

1. **Équation du mouvement sans réaction**, de la forme $\ddot x + f(x) = 0$ (ou $f(x)\dot x^2$ en plus).
2. **Équilibres** : poser $\ddot x = \dot x = 0$ (et annuler aussi les forces qui dépendent de $\dot x$). Résoudre $f(x_e) = 0$.
3. **Vérifier l'existence physique** : la solution constante satisfait-elle l'équation exacte ? Est-elle dans le domaine (contact maintenu, liaison unilatérale, $r > 0$) ?
4. **Perturber** : $x = x_e + \eta$, développer $f(x_e + \eta)$.
5. **Linéariser** : $\ddot\eta + k\eta = 0$ avec $k = f'(x_e)$.
   - $k > 0$ : oscillations bornées, **marginalement stable**. Pulsation des petites oscillations $\sqrt k$.
   - $k < 0$ : exponentielle croissante, **instable**.
   - $k = 0$ : la linéarisation ne conclut pas.
6. **Si $k = 0$** : garder le premier terme non nul, $\ddot\eta + \mu\eta^p = 0$. Multiplier par $\dot\eta$ : $\frac12\dot\eta^2 + \frac{\mu}{p+1}\eta^{p+1} = C$. Stable si $p$ est impair et $\mu > 0$, sinon instable.
7. **Contrôle par le potentiel** si on en a un : minimum stable, maximum instable.

## Algorithme à plusieurs ddl

1. **Équations indépendantes** du mouvement, sans réaction (une par ddl).
2. **Configuration d'équilibre** : annuler toutes les dérivées dans toutes les équations. Rejeter les solutions non réalisables.
3. **Une perturbation par variable** : $\theta = \theta_e + \eta$, $x = x_e + \varepsilon$.
4. **Linéariser** chaque équation (produits de perturbations négligés).
5. **Éliminer** pour obtenir une seule EDO (souvent d'ordre 4), ou chercher des solutions en $e^{zt}$ dans le système.
6. **Polynôme caractéristique** $L(z)$. Souvent **bicarré** : étudier les racines en $z^2$ par leur somme et leur produit.
   - Une racine $z^2 > 0$ réelle donne un $z > 0$ : **instable**.
   - Toutes les $z^2 < 0$ et distinctes : oscillations bornées, stable au sens linéaire.
7. **Conclure** en distinguant conclusion linéaire et système exact.

## Exemple : monocycle sur planche basculante (janvier 2023)

Équations : $\alpha(a\ddot\theta - \ddot x) + x\dot\theta^2 = g\sin\theta$ et $(\beta M\ell^2 + \alpha ma^2)\ddot\theta - \alpha ma\ddot x + \frac{d}{dt}(mx^2\dot\theta) = -mgx\cos\theta + mga\sin\theta$.

- Équilibre : $\sin\theta = 0$, et $\theta = \pi$ est irréalisable (liaison unilatérale), donc $\theta = 0$, puis $x = 0$.
- Linéarisé : $\alpha(a\ddot\eta - \ddot\varepsilon) = g\eta$ et $(\beta M\ell^2 + \alpha ma^2)\ddot\eta - \alpha ma\ddot\varepsilon = -mg\varepsilon + mga\eta$, d'où $\beta M\ell^2\ddot\eta = -mg\varepsilon$.
- En dérivant deux fois et en éliminant $\varepsilon$ : $\beta M\ell^2\eta^{(4)} + mga\ddot\eta - \frac{mg^2}{\alpha}\eta = 0$.
- Produit des racines en $z^2$ : $-mg^2/(\alpha\beta M\ell^2) < 0$, donc une racine $z^2 > 0$ : **instable**.

## Exemple : demi-disque lesté (août 2025)

Centre d'inertie à $h$ **sous** le centre $A$ : $\ddot\theta + \dfrac{gh}{(a-h)^2 + J_C/m}\theta = 0$, stable. S'il est **au-dessus**, on remplace $h$ par $-h$ : le coefficient devient négatif, **instable**.

## Pièges

- Un équilibre relatif (repère mobile) se cherche dans les équations écrites dans ce repère.
- Des modes oscillants ne prouvent pas la stabilité du système non linéaire ; un seul mode croissant prouve l'instabilité.
- Pour des oscillations autour de $\theta = 0$ à partir d'une intégrale première, **dériver** l'intégrale première avant de linéariser, puis négliger les termes en $\dot\theta^2$.
