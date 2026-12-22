# Sections composées de deux matériaux

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Flexion]] · suivant : [[Torsion]]

Exemples : poutre acier-béton, bois renforcé d'acier. Les deux matériaux sont **solidaires**, donc les **déformations sont continues** ; mais comme $E$ change, les **contraintes sont discontinues** à l'interface.

## Traction-compression

Même allongement dans les deux matériaux : $\varepsilon_a = \varepsilon_b = \varepsilon$.

$$\varepsilon = \frac{N}{E_aA_a + E_bA_b} \qquad N_a = N\frac{E_aA_a}{E_aA_a+E_bA_b} \qquad \sigma_a = E_a\varepsilon$$

Chaque matériau reprend l'effort au prorata de sa **rigidité axiale** $EA$.

## Flexion : méthode de la section homogénéisée

On remplace un matériau (par exemple le béton) par un **matériau fictif** (l'acier) qui reprend le même effort avec la même déformation. Les **largeurs** parallèles à l'axe neutre sont modifiées, jamais les hauteurs :

$$b_{fictif} = b_{réel}\,\frac{E_{réel}}{E_{fictif}}$$

1. Section réelle → section fictive d'un seul matériau (on change $b$, pas $h$).
2. CG et inertie $I^*$ de la section **fictive**.
3. Contraintes fictives par Navier : $\sigma^* = \dfrac{M\,y}{I^*}$.
4. Retour aux contraintes **réelles** dans le matériau remplacé :
$$\sigma_{réel} = \sigma^*\,\frac{E_{réel}}{E_{fictif}}$$
   Dans le matériau non remplacé, $\sigma = \sigma^*$.

> [!warning] Les contraintes calculées à l'étape 3 sont celles de l'acier **fictif**. Il faut toujours repasser aux contraintes réelles (piège noté dans le TP08). Le béton étant moins raide, sa contrainte réelle est **plus faible** que la contrainte fictive.

## Torsion

Même principe avec $G$ : on modifie l'**épaisseur**, $e_b = e_a\,G_b/G_a$, et $\tau_b = \tau_a\,G_b/G_a$.

## Exemples résolus

- [[TP08_Flexion_(ex_241_190_204).pdf]] : ex. 204, section acier-béton.
- Examen janvier 2016-2017 Q3 (cité dans la synthèse 2019).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=39|Cahier de TP p. 39-40]]
- [[2019 - Synthèse.pdf#page=10|Synthèse 2019 p. 10]]
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 7
