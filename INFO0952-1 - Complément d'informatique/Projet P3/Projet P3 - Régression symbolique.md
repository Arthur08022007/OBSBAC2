# Projet P3 — Régression symbolique

Synthèse du fonctionnement de chaque fonction à implémenter pour la remise du projet 3 ([[p3-2026-2027.pdf|énoncé]], code dans `~/Documents/Unif/BAC2/CompInfo/fichiers-p3-2026-2027/`).

Le programme reçoit des mesures (par exemple `m v E`) et cherche une formule `E = f(m, v)` qui les explique. Une formule est un **arbre binaire** ; un **algorithme génétique** fait évoluer une population de formules pendant G générations et garde la meilleure.

Les slides sont [[slides-info0952-2026-2027.pdf]]. Les numéros cités sont ceux imprimés en bas des transparents.

## Ce qui est remis sur Gradescope

| Fichier | Rôle | Note |
| --- | --- | --- |
| `Operators.c` | table des opérateurs (objet abstrait) | [[P3 - Operators]] |
| `Expr.c` | arbres d'expressions | [[P3 - Expr, représentation et fonctions de base]], [[P3 - Expr, numérotation préfixe]], [[P3 - Expr, aléatoire, perturbation, simplification]] |
| `SymbolicRegression.c` | algorithme génétique | [[P3 - SR, fitness et opérateurs génétiques]], [[P3 - SR, population et srRun]] |
| `mydata.txt` | jeu de données perso (`z = x² + y²`, 25 points) | — |
| `rapport.txt` | contributions, expériences, extensions | — |

Les fichiers `Dict`, `List`, `Dataset`, `Random`, `main.c` et le `Makefile` sont fournis et ne doivent pas être modifiés.

Deux notes transversales :

- [[P3 - Gestion de la mémoire]] : qui possède quelle expression, qui libère quoi.
- [[P3 - Points à vérifier avant la remise]] : les écarts entre le code actuel et l'énoncé.

## Qui appelle qui

```
main
 ├─ opInit, opRegister("log"), opExists
 ├─ dsLoad
 ├─ srRun ───────────────┬─ srInitPopulation ── exprRandom
 │                       ├─ srFitness ── srMSE ── exprEval ── opApply
 │                       ├─ srBestIndex
 │                       └─ srChild ─┬─ srTournament
 │                                   ├─ srCrossover ── exprCopy, exprSubtree, exprReplace
 │                                   ├─ srMutation ─── exprCopy, exprRandom, exprReplace
 │                                   └─ srPerturbation ─ exprCopy, exprPerturbConstants
 ├─ exprPrint, srMSE
 └─ exprFree, dsFree, opFree
```

Les trois modules s'empilent : `Operators` ne dépend que de `Dict`, `Expr` dépend de `Operators` et `Random`, `SymbolicRegression` dépend de `Expr`, `Dataset` et `Random`. C'est l'ordre de développement conseillé par l'énoncé (section 3) et l'ordre de lecture des notes.

## L'algorithme en une page

Fitness à **minimiser** : `fitness(f) = MSE(f) / Var(y) + λ · taille(f)`, avec λ = 0,001 et Var(y) remplacée par 1 si elle est nulle. Diviser par la variance rend l'erreur indépendante de l'échelle de y ; le terme λ·taille favorise les formules courtes.

1. Population initiale de P expressions aléatoires, l'expression i de profondeur ≤ 1 + (i mod D).
2. À chaque génération :
   - calculer toutes les fitness et repérer la meilleure ;
   - nouvelle population : case 0 = copie de la meilleure (**élitisme**), cases 1 à P−1 = un enfant chacune (`srChild`) ;
   - un enfant : parent choisi par **tournoi** (k = 5), puis **croisement** (p = 0,7), **mutation** (p = 0,2) ou **perturbation des constantes** (p = 0,1) ; s'il dépasse 40 nœuds, on garde une copie du parent.
3. Après G générations, renvoyer la meilleure expression.

## Lien avec le cours

| Notion du projet | Slides |
| --- | --- |
| table d'opérateurs en variable `static` = objet abstrait | 172 (objet abstrait), 181-182 (`static`) |
| pointeur `double (*)(double, double)` | 191-193 |
| `Dict` stocke des `void *` | 194 (pointeur sur `void`), 332-340 (table de hachage) |
| `Expr` est un type opaque | 183-186, voir [[Types opaques]] |
| arbre binaire par structure liée, `createNode` | 299-304 |
| numérotation préfixe des nœuds | 306-311 (parcours, O(n)) |
