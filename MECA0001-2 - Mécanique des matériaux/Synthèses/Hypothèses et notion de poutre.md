# Hypothèses et notion de poutre

Retour à [[MECA0001-2 - Mécanique des matériaux]] · suivant : [[Statique et réactions d'appui]]

## Notion de poutre

> Une poutre est le solide engendré par une aire plane $A$ (la **section droite**) dont le centre de gravité $G$ parcourt une ligne $\mathcal L$ (l'**axe** de la poutre), l'aire restant toujours normale à cette ligne.

- La plus grande dimension de la section est de l'ordre de **1/10 de la portée** (longueur / épaisseur $\geq 10$).
- Une coupe dans une poutre 3D libère **6 efforts internes** : $N$, $T_y$, $T_z$ (forces) et $M_t$, $M_y$, $M_z$ (moments). Voir [[Diagrammes MNT]].
- Dans le plan, il n'en reste que 3 : $N$, $T$, $M$.

## Hypothèses du cours

| Hypothèse | Ce qu'elle permet |
| --- | --- |
| Milieu continu, homogène, isotrope | intégrer les contraintes sur la section |
| Matériau **élastique linéaire** ($\sigma \le R_e$) | [[Traction-compression et loi de Hooke\|loi de Hooke]], superposition |
| **Petites déformations** (1er ordre) | équilibre écrit sur la structure non déformée |
| **Bernoulli** : les sections planes restent planes (et normales à la fibre déformée) | $\varepsilon$ linéaire dans la section, [[Flexion\|formule de Navier]] |
| **Saint-Venant** : loin des singularités (charge concentrée, trou, appui), seule la résultante compte | $\sigma = N/A$ uniforme |
| Structures **isostatiques** uniquement | efforts internes par la seule statique |

Le 1er ordre néglige le flambement ; on le réintroduit au [[Second ordre et flambement|second ordre]].

## La chaîne du cours

1. **Statique** : réactions d'appui ([[Statique et réactions d'appui]], [[Treillis]]).
2. **Efforts internes** dans chaque section ([[Diagrammes MNT]]).
3. **Contraintes** en chaque point d'une section : $N$, $M$ donnent des $\sigma$ ; $M_t$, $T$ donnent des $\tau$ ([[Traction-compression et loi de Hooke]], [[Flexion]], [[Torsion]], [[Cisaillement et centre de torsion]], [[Sollicitations composées]]).
4. **Résistance** : contrainte de comparaison $\le R_e$ ([[Critères de résistance]], [[Cercle de Mohr]]).
5. **Déformations / déplacements** ([[Calcul de flèches]]) puis **stabilité** ([[Second ordre et flambement]]).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=10|Cahier de TP p. 10]] (notion de poutre)
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], § 1 (hypothèses)
