# Cercle de Mohr

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Treillis]] · suivant : [[Critères de résistance]]

Outil pour l'**état de contrainte en un point** : connaissant $(\sigma, \tau)$ sur deux facettes perpendiculaires, il donne la contrainte sur **n'importe quelle facette** passant par ce point, ainsi que les contraintes principales. Seul l'**état plan** est au programme (pas le tricercle).

## Tenseur des contraintes

$$\Sigma = \begin{pmatrix} \sigma_{11} & \sigma_{12} \\ \sigma_{21} & \sigma_{22} \end{pmatrix}$$

$\sigma_{ij}$ agit sur la facette de normale $\mathbf e_i$, dans la direction $\mathbf e_j$. Les $\sigma_{ii}$ sont des contraintes **normales** et les $\sigma_{ij}$ ($i \ne j$) des contraintes **tangentielles** $\tau$.

**Réciprocité des contraintes tangentielles** : $\sigma_{12} = \sigma_{21}$, par l'équilibre en rotation de l'élément. Le tenseur est donc symétrique et diagonalisable : il existe deux facettes perpendiculaires sans $\tau$, les **facettes principales**.

## Deux conventions de signe

| | $\sigma$ | $\tau$ |
| --- | --- | --- |
| Mécanique des matériaux (tenseur) | $>0$ en traction | sens des axes |
| **Cercle de Mohr** | $>0$ en traction (sort de la facette) | $>0$ s'il tourne dans le sens **horlogique** autour de l'élément |

Les deux points de départ sont donc $A = (\sigma_{11},\ \sigma_{12})$ et $B = (\sigma_{22},\ -\sigma_{21})$.

## Équations

Pour une facette tournée de $\alpha$ :

$$\sigma = \frac{\sigma_{11}+\sigma_{22}}{2} + \frac{\sigma_{11}-\sigma_{22}}{2}\cos 2\alpha + \sigma_{12}\sin 2\alpha \qquad \tau = -\frac{\sigma_{11}-\sigma_{22}}{2}\sin 2\alpha + \sigma_{12}\cos 2\alpha$$

En éliminant $\alpha$ : $(\sigma - a)^2 + \tau^2 = R^2$, avec

$$a = \frac{\sigma_{11}+\sigma_{22}}{2} \qquad R = \sqrt{\left(\frac{\sigma_{11}-\sigma_{22}}{2}\right)^2 + \sigma_{12}^2}$$

Contraintes principales et cisaillement maximal :

$$\sigma_{1,2} = a \pm R \qquad \tau_{max} = R$$

## Construction graphique

1. Placer $A$ et $B$ (convention Mohr). Le segment $AB$ coupe l'axe $\sigma$ au **centre** $(a, 0)$.
2. Tracer le cercle de rayon $R$.
3. **Centre de rayonnement** (pôle) $R$ : partir de $A$ et tracer une **parallèle à la facette** sur laquelle agit $A$. Elle recoupe le cercle au pôle. Contrôle : la parallèle à la facette de $B$ passant par $B$ arrive au même point.
4. Contrainte sur une facette quelconque : tracer depuis le pôle une **parallèle à cette facette** ; l'autre intersection avec le cercle donne $(\sigma, \tau)$.
5. Facettes principales : droites pôle → $\sigma_1$ et pôle → $\sigma_2$.

> [!warning] Toujours tracer des parallèles **à la facette**, jamais à sa normale (piège relevé dans le corrigé du TP Mohr).

## Cas particulier des poutres

Dans une poutre, on a presque toujours $\sigma_{11} = \sigma$, $\sigma_{22} = 0$ et $\sigma_{12} = \tau$ :

$$\sigma_{1,2} = \frac{\sigma}{2} \pm \frac12\sqrt{\sigma^2 + 4\tau^2}$$

C'est d'où viennent les formes « poutre » de Tresca et de von Mises : voir [[Critères de résistance]].

## Exemples résolus

- [[TP05_Mohr.pdf]] (intitulé « TP04 » dans le document) : ex. 43, 44, 46 du livre d'exercices de Mécanique du Solide (p. II.19 et suivantes).
- Synthèse 2019 p. 25-26 : exemple $A = (30, 20)$, $B = (-10, -20)$.

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=17|Cahier de TP p. 17-22]]
- [[2019 - Synthèse.pdf#page=24|Synthèse 2019 p. 24-26]]
- Livre de Mécanique du Solide p. 2.26
