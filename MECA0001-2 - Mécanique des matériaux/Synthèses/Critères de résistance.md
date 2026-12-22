# Critères de résistance

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Cercle de Mohr]] · suivant : [[Traction-compression et loi de Hooke]]

Une fois $(\sigma_{tot}, \tau_{tot})$ connu en un point ([[Sollicitations composées]]), on forme une **contrainte de comparaison** $\sigma_c$ et on la compare à la limite d'élasticité $R_e$ du matériau.

## Critères de plastification (matériau ductile)

| Critère | Forme générale (contraintes principales) | Forme « poutre » ($\sigma$, $\tau$) | $\tau$ admissible seul |
| --- | --- | --- | --- |
| **Tresca** (cission maximale) | $\sigma_1 - \sigma_2 \le R_e$ | $\sqrt{\sigma^2 + 4\tau^2} \le R_e$ | $R'' = R_e/2$ |
| **Von Mises** | $\frac{1}{\sqrt2}\sqrt{\sigma_1^2+\sigma_2^2+(\sigma_1-\sigma_2)^2} \le R_e$ | $\sqrt{\sigma^2 + 3\tau^2} \le R_e$ | $R'' = R_e/\sqrt3$ |

Von Mises en 3D : $\sigma_c = \frac{1}{\sqrt2}\sqrt{(\sigma_x-\sigma_y)^2+(\sigma_y-\sigma_z)^2+(\sigma_z-\sigma_x)^2+6(\tau_{xy}^2+\tau_{yz}^2+\tau_{zx}^2)}$.

Tresca est plus sévère, donc du côté de la sécurité. Le cours utilise surtout **von Mises**.

## Ductile ou fragile

- **Ductile** (acier doux) : grande déformation plastique avant rupture, avec un palier après $R_e$. On vérifie **Tresca ou von Mises** $\le R_e$.
- **Fragile** (fonte, béton, pierre, verre) : rupture quasi sans déformation plastique. On vérifie la **plus grande contrainte principale de traction** $\sigma_1 \le R_r$ (critère de Mohr). Ces matériaux résistent souvent bien mieux en compression : voir le noyau central dans [[Sollicitations composées]].

## Sécurité

- **Coefficient de sécurité global** $s$ : $\sigma_c \le R_e / s$.
- **Approche semi-probabiliste** (aux états limites) :
  1. valeurs caractéristiques $R_k = R_m - k\,s_R$ et $F_k = F_m \pm k\,s_F$ ;
  2. valeurs de calcul $R^* = R_k/\gamma_M$ et $F^* = \gamma_F F_k$ ;
  3. vérification : $\sigma_c^* \le R^*$.

## États limites ultimes d'une structure

1. Rupture d'une section critique (contrainte trop élevée).
2. Perte d'équilibre (basculement, glissement).
3. Rupture par **fatigue** (chargements répétés au-delà de la limite d'endurance).
4. **Instabilité** : flambement, $N \le N_{cr}$ (voir [[Second ordre et flambement]]).
5. Déformations excessives qui changent la géométrie (poches d'eau sur une toiture…).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=21|Cahier de TP p. 21-22]]
- [[2019 - Synthèse.pdf#page=28|Synthèse 2019 p. 28-30]] (questions de théorie) et p. 35 (ductile/fragile)
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 6 et § 10
- [[Questions de théorie - Mécanique des matériaux|Questions de théorie]]
