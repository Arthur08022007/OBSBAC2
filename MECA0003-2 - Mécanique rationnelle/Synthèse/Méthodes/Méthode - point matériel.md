# Méthode - point matériel

Procédure à dérouler au début de tout exercice sur un point matériel. Elle vient de la méthode de résolution de 2017 ([[2017 - Méthode de résolution.pdf]]).

## 1. Lire et découper en phases

Lire l'énoncé et le dessin. Découper le mouvement en **phases** : on change de phase quand les forces extérieures changent. Exemples : la fusée coupe ses moteurs ($\mathbf P = 0$), le train déraille ($R_\nu = 0$), on ferme un circuit ($\mathbf B\neq 0$), la masse change de sens sur un sol rugueux.

## 2. Lister les données

Tout ce qui n'est ni une force ni une accélération : masse, positions et vitesses initiales, intermédiaires et finales, durées, forme de la trajectoire.

## 3. Nommer le mouvement et lister les forces

Type de mouvement : [[Chute libre et projectile|chute libre]], [[Mouvement guidé|mouvement guidé]], [[Force centrale|force centrale]], particule chargée, [[Système à masse variable|masse variable]], [[Oscillateurs|oscillateur]].

Forces en trois catégories (voir [[Forces appliquées et forces de liaison]] et [[Loi de frottement]]) :

- **appliquées** : $m\mathbf g$, force centrale, ressort, Lorentz, poussée ;
- **de liaison** : tension, $R_\nu$, $R_\beta$. Un ddl bloqué, une réaction ;
- **de frottement** : fluide $-c\dot{\mathbf s}$, sec $-\mu N\,\dot{\mathbf s}/\Vert\dot{\mathbf s}\Vert$.

## 4. Écrire Newton

$$m\ddot{\mathbf s} = \sum\mathbf F^{\text{ext}}$$

Dans un repère non inertiel : $m\,\dfrac{\delta^2\mathbf r}{\delta t^2} = \mathbf G - m\mathbf a_e - m\mathbf a_c$ (voir [[Composition des vitesses et accélérations]]). Choisir les axes : absolus, liés à l'objet mobile, liés au point (souvent [[Coordonnées polaires et cylindriques|polaires ou cylindriques]]), chacun avec son [[Vecteur de Poisson]].

## 5. Faire le dessin

Trajectoire avec le mobile en un point quelconque, toutes les forces et l'accélération, la vitesse, les positions initiale et finale de la phase.

## 6. Selon la question

| La question… | Que faire |
| --- | --- |
| L'équation est linéaire à coefficients constants | la résoudre (voir le rappel dans [[Chute libre et projectile]]) |
| On cherche un angle, un sinus | projeter Newton sur la trajectoire et sa perpendiculaire |
| Il y a un terme en $\dot z^2$ | $\ddot z = \frac12\frac{d}{dz}(\dot z^2)$, résoudre pour $v^2(z)$ |
| Le système oscille | [[Oscillateurs]] : amorti, frottement sec, couplés |
| L'équation n'est pas linéaire, ou le mouvement est guidé | chercher une [[Intégrales premières\|intégrale première]] : $\cdot\,\dot{\mathbf s}$, $\mathbf s\,\wedge$, ou $\cdot\,\delta\mathbf s/\delta t$ si la courbe bouge |
| On demande la trajectoire | éliminer $t$ (projectile) ou formule de Binet ([[Force centrale]]) |
| On demande les équilibres et leur stabilité | [[Équilibre et stabilité]], puis [[Diagramme de potentiel]] |

## Rappels

- Tension dans une corde : selon la corde, du point vers l'attache.
- Linéariser : méthode des perturbations infinitésimales, ou des petites perturbations si la première ne conclut pas.
- Toujours fixer les constantes avec les conditions initiales et donner le sens physique de chaque intégrale première.
