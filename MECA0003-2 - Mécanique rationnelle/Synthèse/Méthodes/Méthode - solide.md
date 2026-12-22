# Méthode - solide

Procédure pour un exercice de dynamique du solide, d'après [[2017 - Méthode de résolution.pdf]] et les synthèses 2017 et 2022. Le cas plan est détaillé dans [[Mouvement plan du solide]].

## A. Centre d'inertie et tenseur d'inertie

1. Préciser le système : forme, dimensions, masse, homogénéité. Exemple : « disque de rayon $R$, de masse $m$, d'épaisseur négligeable ».
2. [[Centre d'inertie]] : sur les axes de symétrie ; sinon superposition ($m\mathbf c = m_1\mathbf c_1\pm m_2\mathbf c_2$), Guldin, ou intégrale $m\mathbf c = \int\mathbf s\,dm$.
3. [[Tenseur d'inertie]] dans les axes principaux (éléments de symétrie), en $C$ ou au point fixe $O$ : $\mathbf J_C = \mathrm{diag}(J_1, J_2, J_3)$.
4. Changer de point avec le théorème C ($\mathbf J_O = m(\Vert\mathbf c\Vert^2\mathbf I - \mathbf c\mathbf c) + \mathbf J_C$) ou le transport ($J_{d'} = m\ell^2 + J_d$). Moment autour d'une droite : $\mathbf e\cdot\mathbf J\cdot\mathbf e$.
5. Cas particuliers : solide rectiligne (un seul moment à calculer), solide plan ($J_z = J_x + J_y$).

Intégrer en coordonnées cylindriques, même pour une sphère.

## B. Étude du mouvement

1. **Système** : forme, dimensions, masse.
2. **Mouvement et ddl** : mouvement plan ou spatial, ddl de translation et de rotation, liaisons. Écrire la condition de [[Roulement sans glissement]] s'il y en a.
3. **Axes** : absolus $O, \mathbf E_x, \mathbf E_y, \mathbf E_z$ ; si rotation, un repère $\mathbf e_r$ (vers le centre d'inertie de l'objet qui tourne), $\mathbf e_\theta$, même $\mathbf E_z$ ; API du solide. Donner le [[Vecteur de Poisson]] de chacun. Choisir des angles absolus.
4. **Coordonnées généralisées** : par exemple $x$ pour la translation de $C$, $\theta$ pour la rotation.
5. **Forces** : appliquées, de liaison, de frottement ; conservatives ou non ; puissance ; point d'application.
6. **Inconnues** : les lister.
7. **Choisir la méthode** :

```
Conservation de l'énergie ?
├── oui → Méthode 1 : Th. III en O (T_O + 𝒱 = E), puis Th. I pour les réactions
└── non → Méthode 2 : Th. I en O + Th. II en O ou en C
          Roulement sans glissement ?
          ├── oui → v_K = 0, puis vérifier |T| ≤ µs|N|
          └── non → T = −µ|N| v_K/|v_K|, puis vérifier |v_K| ≠ 0
```

Un solide a au plus 6 ddl. Équations disponibles : Th. I (3), Th. II en $O$ (3), Th. II en $C$ (3), Th. III en $O$ (1), Th. III en $C$ (1). Toutes ne sont pas indépendantes : on choisit celles qui éliminent les inconnues dont on n'a pas besoin.

## Exemple : examen de janvier 2017, Q3

Deux roues identiques de rayon $a$ reliées par un axe de rayon $b < a$, masse totale $m$, moment central $\Gamma$, sur un plan incliné d'angle $\alpha$ avec frottement $\mu$. Une corde enroulée sur l'axe tire avec une force $F$ parallèle au plan. On roule sans glisser.

- **ddl** : mouvement plan (3), contact et RSG (2 liaisons) : **1 ddl**. Coordonnées $x$ (position de $C$) et $\theta$.
- **Forces** : $m\mathbf g$ en $C$ (conservative), $\mathbf R = N\mathbf E_y + T\mathbf E_x$ en $K$ (direction inconnue), $\mathbf F$ au bout de la corde.
- **Méthode 2**, car il y a du frottement et une force $F$ quelconque : pas de conservation de l'énergie.
- Th. I : $m\ddot x = -mg\sin\alpha + F + T$ et $0 = -mg\cos\alpha + N$.
- Th. II en $C$ : $\Gamma\ddot\theta = aT - bF$.
- RSG : $\dot{\mathbf s}_K = \dot x\,\mathbf E_x + \dot\theta\,\mathbf E_z\wedge(-a\mathbf E_y) = (\dot x + a\dot\theta)\,\mathbf E_x = 0$, donc $\dot x + a\dot\theta = 0$.

Résultats : force pour rester au repos $F_0 = \dfrac{mga\sin\alpha}{a+b}$, acceptable si $\tan\alpha\le\dfrac{a+b}{b}\mu$. Accélération $\ddot x = \dfrac{Fa(a+b) - mga^2\sin\alpha}{\Gamma + ma^2}$. Avec $b = \Gamma/(ma)$, le frottement ne dépend plus de $F$, et le RSG tient pour toute accélération si $\tan\alpha\le\mu\left(1 + \dfrac{ma^2}{\Gamma}\right)$.
