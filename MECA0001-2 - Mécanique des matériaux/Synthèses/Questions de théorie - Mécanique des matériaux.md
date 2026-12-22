# Questions de théorie - Mécanique des matériaux

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Second ordre et flambement]]

Questions posées aux anciens examens, telles que reprises dans la [[2019 - Synthèse.pdf#page=27|synthèse 2019 (p. 27-38)]], avec les éléments de réponse attendus et un lien vers la note détaillée.

## 1. Essai de traction sur l'acier

Dessiner la courbe $\sigma$-$\varepsilon$ et en expliquer les points : partie linéaire de pente $E$, limite d'élasticité $R_e$, palier plastique, écrouissage, $R_r$ (contrainte maximale, appelée « de rupture » bien que la rupture ait lieu plus loin), striction et rupture. Ajouter l'effet Poisson : $\varepsilon_{lat} = -\nu\sigma/E$.
→ [[Traction-compression et loi de Hooke]]

## 2. Courbes de comportement caractéristiques

Dessiner : élastique linéaire, élastique non linéaire, élastique-parfaitement plastique, élastique-plastique avec écrouissage. Définir le **fluage** (déformation qui croît dans le temps sous charge constante) et la **relaxation**.
→ [[Traction-compression et loi de Hooke]]

## 3. Résistance d'une structure

Définir physiquement la limite de résistance, puis donner le critère dans le cas plan, sécurité comprise : $\sqrt{\sigma^2 + 3\tau^2} \le R_e/s$ (von Mises) ou $\sqrt{\sigma^2 + 4\tau^2}$ (Tresca). Citer les **états limites ultimes** (rupture d'une section, perte d'équilibre, fatigue, instabilité, déformations excessives) et l'**approche semi-probabiliste** ($R_k$, $F_k$, $\gamma_M$, $\gamma_F$).
→ [[Critères de résistance]]

## 4. Tableau efforts → contraintes → déformations

Pour chacun des 6 efforts internes ($N$, $M_y$, $M_z$, $T_y$, $T_z$, $M_t$) : contrainte, déformation, rigidité, variables, **hypothèses et limites d'emploi**.
- Traction : contrainte et allongement uniformes, loin des singularités (Saint-Venant).
- Flexion : sections planes (Bernoulli), courbure constante sous $M$ constant, **axes principaux**.
- Torsion (section circulaire) : les sections tournent autour de leur centre et restent planes, les rayons restent droits, l'angle entre deux rayons ne change pas.
- Cisaillement : on suppose les sections planes (faux en réalité : gauchissement) ; paroi mince.

→ [[Sollicitations composées]] (tableau)

## 5. Flambement

Critère de résistance de la section (Mohr) et charge critique $\pi^2EI/L_{fl}^2$. **Est-ce la vraie charge maximale ?** Non : une poutre réelle est imparfaite, et c'est la vérification au **2e ordre** qui fait foi.
→ [[Second ordre et flambement]]

## 6. Noyau central

Définition, démonstration et dessin pour un rectangle $b\times h$ : losange de diagonales $b/3$ et $h/3$ (règle du tiers central).
→ [[Sollicitations composées]]

## 7. Variation brusque de section

Concentration de contraintes : $\sigma_{max} = k\,\sigma_{moyen}$, avec $k$ (coefficient de concentration) donné par des abaques. Saint-Venant ne s'applique plus près d'un trou ou d'un congé.
→ [[Hypothèses et notion de poutre]]

## 8. Ductile ou fragile

Ductilité : capacité à se déformer plastiquement sans rompre, c'est-à-dire à résister à la propagation d'un défaut. Diagrammes comparés. Conséquence sur le critère : **ductile** → Tresca ou von Mises sur $R_e$ ; **fragile** → plus grande contrainte principale de traction sur $R_r$.
→ [[Critères de résistance]]

## 9. Poutre encastrée-libre (compression + flexion)

Exemple de la synthèse 2019 (p. 36-37) : $N = -P$, $M = -M_c$, $T = 0$. On a $\sigma_A = -\dfrac{P}{a^2} + \dfrac{M_c\,a/2}{a^4/12}$ et $\tau_A = 0$. Cercle de Mohr réduit à un point sur l'axe $\sigma$, puis von Mises.
→ [[Cercle de Mohr]], [[Sollicitations composées]]

## 10. Stabilité en flexion

Déversement : une poutre fléchie autour de son axe fort peut être instable latéralement (synthèse 2019 p. 38).
→ [[Second ordre et flambement]]
