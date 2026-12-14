# P3 — Gestion de la mémoire

Retour : [[Projet P3 - Régression symbolique]].

L'algorithme crée et détruit des centaines de milliers d'expressions (P × G ≈ 100 000 enfants avec les valeurs par défaut). Une seule fuite par enfant se voit tout de suite ; un seul accès à une expression libérée fait planter. Contrôle fait : `valgrind --leak-check=full ./symreg mydata.txt -s 1 -p 100 -g 10` ne signale aucune erreur ni fuite.

## Qui possède quoi

| Fonction | Arguments `Expr *` après l'appel | Résultat |
| --- | --- | --- |
| `exprOp(op, l, r)` | `l` et `r` **absorbés** : ne plus les utiliser ni les libérer | nouvelle expression |
| `exprReplace(e, k, sub)` | `e` modifiée et renvoyée, `sub` **absorbée** | `e` |
| `exprSimplify(e)` | `e` **absorbée** : utiliser le résultat | expression simplifiée |
| `exprCopy`, `exprSubtree` | inchangés, restent à l'appelant | nouvelle expression à libérer |
| `exprPrint`, `exprEval`, `exprSize` | inchangés | — |
| `exprPerturbConstants(e, σ)` | `e` modifiée en place | — |
| `srCrossover`, `srMutation`, `srPerturbation`, `srChild` | parents **inchangés** | nouvelle expression à libérer |
| `srRun` | — | meilleure expression, libérée par `main` |

Retenir : trois fonctions « mangent » leur argument (`exprOp`, `exprReplace`, `exprSimplify`), toutes les autres le laissent à l'appelant.

## Les deux niveaux d'allocation

Une expression = une poignée `Expr` + des nœuds `BTNode`. D'où deux sortes de libération :

- `free(poignée)` seul : quand les nœuds ont été rebranchés ailleurs (`exprOp`, fin de `exprReplace`, poignées temporaires de `exprPerturbConstants`) ;
- `FreeNodesRec(nœud)` seul : quand on jette un sous-arbre qui n'a pas de poignée propre (l'ancien sous-arbre dans `exprReplace`, les fils dans `simplifyNode`) ;
- `exprFree(e)` : les deux, pour une expression complète.

## Les chaînes ne sont jamais libérées par `Expr`

Les `name` pointent vers des chaînes possédées par d'autres :

- noms de variables → `Dataset` (libérés par `dsFree`) ;
- noms d'opérateurs → tableau `ops` de `main` (pointeurs dans `opString`, sur la pile de `main`).

Comme `srRun` se termine avant `dsFree`, et que la meilleure expression est affichée puis libérée avant `dsFree`, aucun nom n'est utilisé après sa libération.

## Dans `srRun`

- à chaque génération : P `exprFree` sur l'ancienne population + `free` du tableau ;
- l'élite est une **copie** (`exprCopy`), sinon on libérerait l'expression encore utilisée dans `newPop[0]` ;
- le résultat final est aussi une copie, pour pouvoir libérer toute la dernière population ;
- dans `srChild`, l'enfant trop grand est libéré avant d'être remplacé par une copie du parent.

## Côté Operators

`opRegister` fait un `malloc` par nouvel opérateur ; `opFree` les libère via `dictFreeAll(op, free)`. Les clés du dictionnaire sont des copies faites par `dictInsert` et sont libérées par lui.
