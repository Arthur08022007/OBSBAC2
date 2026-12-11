# Algo - Système de plusieurs solides

Deux corps mobiles en interaction : monocycle sur une planche basculante (janvier 2023), disque sur un prisme qui glisse (TP 9, exercice 105), barre sur rotule avec une bille (TP 11, exercice 107). Un seul solide avec deux contacts, comme l'échelle contre un mur (TP 8, exercice 84), se traite de la même façon pour les réactions. Suit le [[Algo - Squelette d'une Q3 solide]].

## Algorithme

1. **Compter les ddl** solide par solide, puis additionner. Monocycle : barre à point fixe (1) + disque en RSG sur la barre (1) = **2 ddl**. Disque sur prisme : prisme sur sol lisse (1) + disque en RSG (1) = 2 ddl.
2. **Coordonnées** : une par ddl, plus les rotations propres liées par le RSG.
3. **RSG entre deux solides mobiles** : vitesse du point du disque en $K$ = vitesse du point de l'autre solide en $K$. Écrire les deux.
4. **Forces** : pour chaque solide, avec leur point d'application. Les forces de contact entre les solides ($\pm\mathbf R_K$) sont **internes** au système total.
5. **Choisir les systèmes à isoler** selon l'inconnue :
   - **système total** : les forces internes disparaissent du Th. I et du Th. II ; en RSG, leur puissance totale est nulle ($\mathbf R_K\cdot\dot{\mathbf s}_K^{(1)} - \mathbf R_K\cdot\dot{\mathbf s}_K^{(2)} = 0$) ;
   - **un solide seul** : pour faire apparaître $\mathbf R_K$, qui devient extérieure.
6. **Chercher les intégrales premières du système total** : Th. I projeté sur une direction sans force extérieure (quantité de mouvement horizontale conservée sur un sol lisse), Th. II autour d'un point fixe, énergie si les réactions extérieures ne travaillent pas.
7. **Écrire autant d'équations indépendantes que d'inconnues** : ddl + composantes de réaction utiles. Typiquement : Th. I du solide mobile (2), Th. II en $C$ du solide mobile (1), Th. II du système total au point fixe (1), RSG (1).
8. **Éliminer** les réactions et les rotations propres : on obtient une équation par ddl.
9. **Exploiter** : équilibre et stabilité avec une perturbation par variable ([[Algo - Équilibre et stabilité]]), ou loi du mouvement.

## Exemple : monocycle sur une planche basculante (janvier 2023)

Disque ($m$, $a$, $\frac12ma^2$) roulant sur une barre ($M$, $\ell$, $\frac1{12}M\ell^2$) qui pivote autour de son centre $O$ fixe. Coordonnées $\theta$ (barre), $x$ (position du disque), $\varphi$ (rotation du disque).

- $\mathbf s_C = x\,\mathbf e_x + a\,\mathbf e_y$, $\dot{\mathbf s}_C = (\dot x - a\dot\theta)\mathbf e_x + x\dot\theta\,\mathbf e_y$.
- RSG : $\dot x - a\dot\theta + a\dot\varphi = 0$.
- Th. I du disque, Th. II du disque en $C$ ($\frac{ma}{2}\ddot\varphi = T$), Th. II du **système total** en $O$ (seul le poids du disque a un moment, les forces internes et la réaction en $O$ disparaissent) :
  $$\frac{M\ell^2}{12}\ddot\theta + \frac{d}{dt}(mx^2\dot\theta) - ma(\ddot x - a\ddot\theta) + \frac{ma^2}{2}\ddot\varphi = -mgx\cos\theta + mga\sin\theta$$
- Énergie conservée : poids conservatifs, $\mathbf R_O$ en un point fixe, puissance interne nulle en RSG.
- Résultat : $\alpha = \frac32$, $\beta = \frac1{12}$, équilibre $\theta = 0$, $x = 0$, **instable**.

## Exemple : disque sur un prisme mobile (TP 9)

Sol lisse : la quantité de mouvement horizontale du système total est conservée (nulle si on part du repos), et l'énergie aussi. Ces deux intégrales premières suffisent pour le mouvement. Pour vérifier le RSG, isoler le disque afin de calculer $T$ et $N$, qui sont ici constants.

## Exemple : échelle contre un mur (TP 8)

Un solide, deux contacts sans frottement : 1 ddl. Énergie pour $\dot\theta^2(\theta)$, Th. I pour les réactions. L'échelle **décolle du mur** quand la réaction du mur s'annule, en $\sin\theta = 2/3$ pour un départ vertical.

## Pièges

- Recompter inconnues et équations indépendantes : avec plusieurs solides, il est facile d'écrire deux fois la même information.
- La réaction en $K$ change de signe selon le solide isolé : $+\mathbf R_K$ sur le disque, $-\mathbf R_K$ sur la barre.
- Écrire le moment cinétique du disque par rapport à $O$ avec le [[Théorème C]] : $\mathbf H_O = m\,\mathbf s_C\wedge\dot{\mathbf s}_C + \mathbf H_C$.
