# Bifurcation

> **Chapitre 3** · Livre § 3.6.7, p. 118 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=65|syllabus p. 65]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

## Définition

Changement qualitatif du comportement d'un système quand un paramètre franchit une valeur critique. Par exemple : deux positions d'équilibre si $\beta\ge 1$ et aucune si $\beta < 1$.

## Exemple type : le pendule tournant

Pour le [[Pendule simple et pendule tournant|pendule tournant]], de paramètre $n = \Omega^2/\omega^2$ :

- pour $n < n^* = 1$, la position basse $\theta = 0$ est le seul équilibre stable ;
- en $n = 1$, l'origine cesse d'être stable ;
- pour $n > 1$, elle devient instable, et deux nouvelles positions d'équilibre stables apparaissent, symétriques : $\theta = \pm\arccos(1/n)$.

C'est une **bifurcation surcritique** (en fourche). On la représente par un diagramme : positions d'équilibre $\theta$ en fonction de $n$, en trait plein pour les stables et en pointillé pour les instables.

```
 θ
 |            stable
 |          /
 |---------•- - - - - -  instable
 |  stable  \
 |            stable
 +---------n*-----------> n
```

## À l'examen

Question de théorie : définir une bifurcation et l'illustrer sur un diagramme (voir [[Questions de théorie]]). La stabilité de chaque branche se justifie avec [[Équilibre et stabilité]].
