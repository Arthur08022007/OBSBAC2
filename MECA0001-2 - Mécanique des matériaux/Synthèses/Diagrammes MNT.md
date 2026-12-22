# Diagrammes MNT

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Statique et réactions d'appui]] · suivant : [[Treillis]]

But : connaître $N(x)$, $T(x)$ et $M(x)$ dans **chaque** section, pour ensuite calculer les contraintes ([[Flexion]], [[Cisaillement et centre de torsion]]…) et les déplacements ([[Calcul de flèches]]).

## Conventions de signe

| Effort | Positif si… |
| --- | --- |
| $N$ | **traction** |
| $T$ | il fait tourner le tronçon dans le sens **horlogique** |
| $M$ | il met la **fibre de référence** en traction |

- Fibre de référence : en général la **fibre inférieure** pour une poutre horizontale. Pour une colonne, la choisir (souvent à droite) et l'indiquer.
- Sur le diagramme des $M$, dessiner les **fourches**. Elles montrent la courbure physique et ne dépendent pas du choix de la fibre de référence.

## Plages

On change de plage à chaque :
- changement d'inclinaison de la poutre ;
- changement de chargement ;
- appui ou charge concentrée.

On écrit une expression de $N$, $T$ et $M$ par plage.

## Relations différentielles

$$\frac{dM}{dx} = T \qquad \frac{dT}{dx} = -p(x)$$

> [!warning] - Contrôles : là où $T = 0$, $M$ est extrémal. $T$ est d'un degré de moins que $M$ (charge uniforme : $T$ linéaire, $M$ parabolique).
- Les diagrammes sont **continus**, sauf sous une force concentrée (saut de $T$ ou de $N$) ou un couple concentré (saut de $M$).
- À un nœud entre deux plages, vérifier l'**équilibre du nœud** : les moments qui y arrivent s'équilibrent, de même que les forces $H$ et $V$.
- $M = 0$ à une rotule et à un appui d'extrémité libre en rotation.

## Diagrammes à connaître par cœur

| Cas | Réactions | $T$ | $M_{max}$ |
| --- | --- | --- | --- |
| Bi-appuyée, $P$ à mi-portée | $P/2$, $P/2$ | $\pm P/2$ | $PL/4$ (milieu) |
| Bi-appuyée, $p$ uniforme | $pL/2$, $pL/2$ | linéaire, $\pm pL/2$ | $pL^2/8$ (milieu) |
| Bi-appuyée, triangle (charge totale $P$) | $P/3$, $2P/3$ | $pL/6$ ; $-pL/3$ | $\dfrac{2PL}{9\sqrt3}$ |
| Bi-appuyée, couple $M$ à une extrémité | $\pm M/L$ | $M/L$ constant | $M$ (sous le couple) |
| Console, $P$ en bout | — | $P$ | $-PL$ (encastrement) |
| Console, $p$ uniforme | — | $pL$ | $-pL^2/2$ (encastrement) |
| Console, couple $M$ en bout | — | $0$ | $M$ constant |

## Méthode (TP02-03)

1. Comprendre l'énoncé, relever les données.
2. SRL, réactions d'appui ([[Statique et réactions d'appui]]). Si la structure a 4 réactions et une rotule : coupe à la rotule.
3. Découper en **plages**, choisir l'origine de $x$ et la fibre de référence de chaque plage.
4. Pour chaque plage : coupe, et équilibre du tronçon le plus simple, ce qui donne $N(x)$, $T(x)$, $M(x)$.
5. Valeurs caractéristiques : extrémités, $M_{max}$ là où $T = 0$.
6. Tracer avec les signes, les valeurs, les unités et les fourches.
7. Vérifier : $T = dM/dx$, équilibre des nœuds, continuité.

> [!tip] Une plage entre deux appuis chargée par une force à mi-portée se reconnaît comme un cas de base : $T = \pm P/2$, $M_{max} = PL/4$ (TP03, ex. 232).

## Exemples résolus

- [[TP02_MNT.pdf]] : ex. 70 (portique), ex. 238 (structure à rotule, Q 2012-2013 S1 Q3).
- [[TP03_MNT.pdf]] : ex. 231 et 232.
- Synthèse 2019 p. 5 : examen 2010-2011 S2 Q1 entièrement corrigé.

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=10|Cahier de TP p. 10-16]] (conventions p. 12, cas de base p. 13)
- [[2019 - Synthèse.pdf#page=3|Synthèse 2019 p. 3-6]]
