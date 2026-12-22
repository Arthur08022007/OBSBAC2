# Statique et expressions intégrales des théorèmes

> **Chapitre 2** · Livre § 2.7 et 2.8, p. 75 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=47|syllabus p. 47]] · [[Chapitre 2 - Système de points matériels|retour au chapitre]]

## Statique

Un système au repos dans un repère inertiel vérifie, d'après les [[Théorème I - quantité de mouvement|théorèmes I]] et [[Théorème II - moment cinétique|II]] :

$$\mathbf G^{ext} = \mathbf 0, \qquad \mathbf M_O^{ext} = \mathbf 0$$

- Si $\mathbf G^{ext} = \mathbf 0$, le moment est le même en tout point : on choisit le point qui élimine le plus d'inconnues.
- Pour un **solide**, ces 6 équations suffisent (3 si les forces sont planes). Pour un système de plusieurs éléments mobiles, elles sont nécessaires mais pas suffisantes : il faut les écrire pour **chaque élément**.
- S'il y a plus d'inconnues de liaison que d'équations, le système est **hyperstatique** : le modèle indéformable ne permet pas de toutes les déterminer.
- Frottement en statique : $\vert T\vert\le\mu_s\,\vert N\vert$ (voir [[Loi de frottement]]). $T$ se déduit de l'équilibre, on ne pose pas $T = \mu_sN$ sauf à la limite du glissement.

La stabilité est une question distincte : [[Équilibre et stabilité]].

## Théorèmes sous forme intégrale

On intègre les trois théorèmes entre $t_1$ et $t_2$ :

| Théorème | Forme intégrale | Nom du second membre |
| --- | --- | --- |
| I | $\mathbf N_O(t_2) - \mathbf N_O(t_1) = \displaystyle\int_{t_1}^{t_2}\mathbf G^{ext}\,dt$ | impulsion |
| II | $\mathbf H_O(t_2) - \mathbf H_O(t_1) = \displaystyle\int_{t_1}^{t_2}\mathbf M_O^{ext}\,dt$ | impulsion angulaire |
| III | $T_O(t_2) - T_O(t_1) = \displaystyle\int_{t_1}^{t_2}\mathcal P_O\,dt$ | travail |

Dans III, toutes les forces comptent, intérieures comprises.

## Application : les chocs

Pendant un choc très bref, les forces de contact sont très grandes et leur impulsion est finie. On suppose que :

- les **positions** n'ont pas le temps de changer ;
- l'impulsion des forces finies (poids, ressort) est **négligeable** ;
- les **vitesses** sautent d'une valeur à une autre.

Si l'impulsion extérieure est nulle dans une direction, $\mathbf N_O$ est conservé dans cette direction. Si elle passe par un point fixe $A$, $\mathbf H_A$ est conservé. L'énergie cinétique n'est conservée que si le choc est **élastique**.

Voir [[Algo - Choc et centre de percussion]] et [[Pendule plan et centre de percussion]].
