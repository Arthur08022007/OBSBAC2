# Statique et réactions d'appui

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Hypothèses et notion de poutre]] · suivant : [[Diagrammes MNT]]

Première étape de **tout** exercice : trouver les réactions d'appui, puis les efforts internes par la coupe.

## Équilibre

$$\sum \vec F = \vec 0 \qquad \sum \vec M = \vec 0$$

6 équations en 3D, **3 en 2D** (horizontal, vertical, rotation). Sens positif des moments au choix (règle de la main droite) : le choisir et s'y tenir.

## Types d'appuis (2D)

Chaque point a 3 ddl : $u$, $v$, $\theta$. Chaque ddl bloqué donne une réaction.

| Appui                       | ddl bloqués    | Réactions        |
| --------------------------- | -------------- | ---------------- |
| Encastrement                | $u, v, \theta$ | $H, V, M$        |
| Appui simple (rotulé, fixe) | $u, v$         | $H, V$           |
| Appui à rouleau             | 1 translation  | 1 réaction ($V$) |
| Encastrement mobile         | $u, \theta$    | $H, M$           |

## Charges réparties équivalentes

| Charge | Résultante | Position (depuis l'extrémité « 0 ») |
| --- | --- | --- |
| Uniforme $p$ | $P = pL$ (aire du rectangle) | $L/2$ |
| Triangulaire de 0 à $p_{max}$ | $P = p_{max}L/2$ | $2L/3$ depuis l'extrémité où $p = 0$ (donc à $L/3$ du côté de $p_{max}$) |
| Trapèze | uniforme $p_{min}$ + triangle $(p_{max}-p_{min})$ | $L/2$ et $2L/3$ |

> [!warning] Les résultantes servent **uniquement** pour les réactions et pour les moments d'une portion entière. Pour $M(x)$ dans une plage, refaire la résultante de la **partie coupée**.

## Isostaticité

- **Extérieurement** : nb de réactions = nb d'équations (3) → isostatique ; > → hyperstatique ; < → hypostatique (mécanisme).
- Une **rotule** interne ajoute une équation ($M = 0$ en ce point) : 4 réactions + 1 rotule restent résolubles. On coupe à la rotule et on écrit l'équilibre des 2 corps (2 × 3 équations).
- Le cours ne traite que des structures **isostatiques**.

## Principe de la coupe

On coupe la structure en deux corps I et II, chacun en équilibre :
- les efforts internes de part et d'autre sont **égaux et opposés** ;
- les efforts internes d'un côté équilibrent **toutes** les forces extérieures de ce côté (réactions incluses).

> [!warning] Convention de signe (voir [[Diagrammes MNT]]) : $N>0$ en traction, $T>0$ s'il fait tourner le tronçon dans le sens horlogique, $M>0$ s'il tend la fibre de référence.

## Éléments particuliers

- **Rotule** : $M = 0$ ; ce n'est pas forcément un appui.
- **Barre** bi-articulée non chargée entre ses nœuds : uniquement $N$ (traction ou compression), dirigé selon son axe.
- **Câble** : uniquement $N$ de **traction**.

## Méthode (TP01)

1. Relever toutes les données (unités !).
2. Identifier les appuis et les ddl bloqués, faire le **schéma rendu libre (SRL)**. Le sens des réactions est arbitraire : un résultat négatif indique simplement que le sens choisi était le mauvais.
3. Écrire les 3 équilibres. Prendre les moments autour d'un point qui élimine le plus d'inconnues.
4. Plus d'inconnues que d'équations ? Couper à la **rotule** (ou dans le câble) et écrire l'équilibre de chaque corps.
5. Faire la coupe demandée, projeter **selon l'axe de la poutre** ($N$ le long de l'axe, $T$ perpendiculaire) et résoudre.

## Exemples résolus

- [[TP01_Statique.pdf]] : ex. 14b (poutre inclinée, projection selon $\alpha$), ex. 21a (rotule, 4 réactions), ex. 47 (câble + rotule).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=3|Cahier de TP p. 3-9]]
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 2 (calculabilité)
