# P3 — SR, fitness et opérateurs génétiques

Retour : [[Projet P3 - Régression symbolique]]. Fichier : `SymbolicRegression.c`. Suite : [[P3 - SR, population et srRun]].

Règle générale de cette partie (en-tête) : les fonctions de sélection et de variation **ne modifient jamais leurs arguments** ; elles renvoient une nouvelle expression que l'appelant devra libérer.

## `srDefaultParams(void)`

Remplit et renvoie **par valeur** une `SRParams` (structure non opaque) :

| Champ | Symbole | Valeur |
| --- | --- | --- |
| `populationSize` | P | 1000 |
| `nbGenerations` | G | 100 |
| `initialDepth` | D | 4 |
| `maxSize` | | 40 |
| `tournamentSize` | k | 5 |
| `crossoverRate` | p_c | 0,7 |
| `mutationRate` | p_m | 0,2 |
| `parsimony` | λ | 0,001 |

`main` part de ces valeurs puis écrase G, P selon `-g` et `-p`.

## `srMSE(e, ds)`

Pour chaque échantillon i : `values = dsInputs(ds, i)`, prédiction `exprEval(e, values)`, on ajoute `(prédiction − dsOutput(ds, i))²`. Renvoie la somme divisée par N. Coût : O(N · taille(e)).

## Fonctions `static` ajoutées

### `srOutputVariance(ds)`
Calcule la moyenne de y, puis la variance `1/N Σ (yᵢ − ȳ)²`. Renvoie **1** si elle vaut 0 (sortie constante), pour éviter une division par zéro dans la fitness. Calculée une seule fois par `srRun`.

### `srFitness(e, ds, variance, λ)`
`srMSE(e, ds) / variance + λ · exprSize(e)`. Plus petit = meilleur.

### `srBestIndex(fitness, n)`
Recherche linéaire de l'indice de la plus petite fitness. En cas d'égalité, le premier indice gagne.

## `srTournament(fitness, n, k)`

Tire k indices **avec remise** (`randInt(n)`) et garde celui de plus petite fitness. Le premier tirage initialise le meilleur, les k−1 suivants le challengent. Renvoie l'indice (pas l'expression).

Plus k est grand, plus la sélection favorise les meilleurs (pression de sélection forte) ; k = 1 serait un tirage purement aléatoire.

## `srCrossover(p1, p2)`

1. `k1 = randInt(size(p1))`, `k2 = randInt(size(p2))`.
2. `copy1 = exprCopy(p1)`, `sub2 = exprSubtree(p2, k2)` (déjà une copie).
3. `return exprReplace(copy1, k1, sub2)`.

`p1` et `p2` restent intacts ; `sub2` est absorbée par `exprReplace`. Exemple de l'énoncé : `(x + 2) * sin(y)` croisé avec `y − x*x` peut donner `(x + 2) * (x * x)`.

## `srMutation(p, varNames, nbVars, ops, nbOps)`

Comme le croisement, mais le sous-arbre de remplacement est neuf : `exprRandom(2, …)`. On remplace un nœud tiré au hasard dans une copie de `p`.

## `srPerturbation(p)`

Copie `p`, tire σ uniformément parmi {1 ; 0,1 ; 0,01 ; 0,001} avec `randInt(4)`, appelle `exprPerturbConstants(copie, σ)`, renvoie la copie. Les grands σ déplacent fortement les constantes, les petits les ajustent finement : c'est ce qui permet d'approcher 8,314 ou 9,81.

## Ordre des tirages

Pour la reproductibilité, l'ordre des appels aléatoires compte. Dans `srCrossover` : `k1`, `k2`, puis aucun autre tirage. Dans `srMutation` : `k`, puis les tirages d'`exprRandom`. Changer cet ordre change les résultats pour une graine donnée, sans rendre le code faux.
