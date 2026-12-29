# MECA0001-2 - Mécanique des matériaux

Synthèse du cours du Pr J.-P. Jaspart (TP : cahier de 15 séances). Une note par notion dans le dossier `Synthèses/`, dans l'ordre du [[Cahier de TP - 15 seances.pdf|cahier de TP]]. Les méthodes et les pièges viennent des corrigés des TP. Les synthèses d'anciens étudiants ([[2019 - Synthèse.pdf|2019]], [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|2021]]) et le [[2016 - Formulaire.pdf|formulaire 2016]] complètent. Retour au [[Cours du Q1]].

> [!tip] Pour résoudre un exercice
> [[Procédure de résolution - Mécanique des matériaux]] : un graphe maître et une fiche par type de question d'examen (dossier `Méthodes de résolution/`).

## Le fil du cours

**Statique** → **efforts internes** (MNT) → **contraintes** dans la section → **résistance** ($\sigma_c \le R_e$) → **déplacements** → **stabilité**.

## Notes

1. [[Hypothèses et notion de poutre]] : poutre, Bernoulli, Saint-Venant, petites déformations
2. [[Statique et réactions d'appui]] : appuis, SRL, charges équivalentes, isostaticité, rotules, câbles
3. [[Diagrammes MNT]] : conventions, plages, $dM/dx = T$, cas de base
4. [[Treillis]] : $2n = b + r$, barres à effort nul, nœuds, Ritter
5. [[Cercle de Mohr]] : tenseur, conventions, pôle, contraintes principales
6. [[Critères de résistance]] : Tresca, von Mises, ductile ou fragile, sécurité, états limites
7. [[Traction-compression et loi de Hooke]] : $N/A$, $\Delta L$, Hooke 3D, Poisson, chaudières
8. [[Caractéristiques des sections]] : CG, Steiner, API, moment statique, $W$, $i$
9. [[Flexion]] : Navier, bi-flexion, axe neutre
10. [[Sections composées de deux matériaux]] : section homogénéisée
11. [[Torsion]] : tableau des sections, Bredt, parois minces ouvertes
12. [[Cisaillement et centre de torsion]] : $\tau = TS_n/(eI)$, effort rasant, centre de torsion
13. [[Sollicitations composées]] : superposition, von Mises, excentricité, noyau central
14. [[Calcul de flèches]] : élastique, cas de base, décomposition en tronçons
15. [[Second ordre et flambement]] : amplification, Euler, $L_{fl}$, élancement
16. [[Questions de théorie - Mécanique des matériaux|Questions de théorie]] : anciennes questions d'examen

## Tableau récapitulatif

| Effort | Contrainte | Déformation | Rigidité | Note |
| --- | --- | --- | --- | --- |
| $N$ | $\sigma = N/A$ | $\varepsilon = N/(EA)$ | $EA$ | [[Traction-compression et loi de Hooke]] |
| $M_y$, $M_z$ | $\sigma = My/I$ (API) | $\chi = M/(EI)$ | $EI$ | [[Flexion]] |
| $M_t$ | $\tau$ selon la section | $\theta = M_t/(GI_t)$ | $GI_t$ | [[Torsion]] |
| $T_y$, $T_z$ | $\tau = TS_n/(eI)$ | $\gamma = T/(GA')$ | $GA'$ | [[Cisaillement et centre de torsion]] |

Puis $\sqrt{\sigma_{tot}^2 + 3\tau_{tot}^2} \le R_e$ ([[Critères de résistance]]).

## Conventions

| Grandeur | Positif si… |
| --- | --- |
| $N$ | traction |
| $T$ | fait tourner le tronçon dans le sens horlogique |
| $M$ | tend la fibre de référence (en général la fibre inférieure) |
| $\sigma$ | traction |
| $\tau$ (cercle de Mohr seulement) | horlogique autour de l'élément |

## Où relire

| Note | Cahier de TP | TP résolu | Synthèse 2019 |
| --- | --- | --- | --- |
| [[Statique et réactions d'appui]] | [[Cahier de TP - 15 seances.pdf#page=3\|p. 3]] | [[TP01_Statique.pdf\|TP01]] | — |
| [[Diagrammes MNT]] | [[Cahier de TP - 15 seances.pdf#page=10\|p. 10]] | [[TP02_MNT.pdf\|TP02]], [[TP03_MNT.pdf\|TP03]] | [[2019 - Synthèse.pdf#page=3\|p. 3]] |
| [[Cercle de Mohr]] | [[Cahier de TP - 15 seances.pdf#page=17\|p. 17]] | [[TP05_Mohr.pdf\|Mohr]] | [[2019 - Synthèse.pdf#page=24\|p. 24]] |
| [[Traction-compression et loi de Hooke]] | [[Cahier de TP - 15 seances.pdf#page=23\|p. 23]] | [[TP06_Hooke.pdf\|Hooke]] | [[2019 - Synthèse.pdf#page=13\|p. 13]] |
| [[Caractéristiques des sections]] | [[Cahier de TP - 15 seances.pdf#page=28\|p. 28]] | [[TP07_Inertie.pdf\|Inertie]] | [[2019 - Synthèse.pdf#page=22\|p. 22]] |
| [[Treillis]] | [[Cahier de TP - 15 seances.pdf#page=32\|p. 32]] | [[TP04_Treillis.pdf\|Treillis]] | [[2019 - Synthèse.pdf#page=2\|p. 2]] |
| [[Flexion]] | [[Cahier de TP - 15 seances.pdf#page=35\|p. 35]] | [[TP08_Flexion_(ex_241_190_204).pdf\|TP08]] | [[2019 - Synthèse.pdf#page=14\|p. 14]] |
| [[Sections composées de deux matériaux]] | [[Cahier de TP - 15 seances.pdf#page=39\|p. 39]] | [[TP08_Flexion_(ex_241_190_204).pdf\|TP08]] (ex. 204) | [[2019 - Synthèse.pdf#page=10\|p. 10]] |
| [[Torsion]] | [[Cahier de TP - 15 seances.pdf#page=41\|p. 41]] | [[TP09_Torsion.pdf\|TP09]] | [[2019 - Synthèse.pdf#page=15\|p. 15]] |
| [[Cisaillement et centre de torsion]] | [[Cahier de TP - 15 seances.pdf#page=45\|p. 45]] | [[TP10_cisaillement.pdf\|TP10]] | [[2019 - Synthèse.pdf#page=17\|p. 17]] |
| [[Sollicitations composées]] | [[Cahier de TP - 15 seances.pdf#page=53\|p. 53]] | [[TP11_soll.combinées.pdf\|TP11]], [[TP12_soll_combinees.pdf\|TP12]] | [[2019 - Synthèse.pdf#page=21\|p. 21]] |
| [[Calcul de flèches]] | [[Cahier de TP - 15 seances.pdf#page=57\|p. 57]] | [[TP13_Flèches_(ex_104_182_211).pdf\|TP13]], [[TP14_Flèche.pdf\|TP14]] | [[2019 - Synthèse.pdf#page=7\|p. 7]] |
| [[Second ordre et flambement]] | [[Cahier de TP - 15 seances.pdf#page=64\|p. 64]] | [[TP15_Flambement.pdf\|TP15]] | [[2019 - Synthèse.pdf#page=10\|p. 10]] |

> [!info] Numérotation des TPs
> Les fichiers portent les noms d'eCampus, qui ne suivent pas l'ordre des séances du cahier. Le fichier `TP04_Treillis` est intitulé « TP07 » dans le document, `TP05_Mohr` « TP04 », `TP06_Hooke` « TP05 » et `TP07_Inertie` « TP06 ».

## Sources

- `support de cours/Cahier de TPs/` : cahier de TP (énoncés + rappels théoriques)
- `support de cours/TPs/` : corrigés des 15 TPs
- `support de cours/synthèses/` : synthèses 2019 (G. Roumache) et 2021 (T. Bertrand), formulaire 2016
