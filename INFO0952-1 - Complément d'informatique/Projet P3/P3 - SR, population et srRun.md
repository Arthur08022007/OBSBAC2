# P3 — SR, population et srRun

Retour : [[Projet P3 - Régression symbolique]]. Avant : [[P3 - SR, fitness et opérateurs génétiques]].

## `srInitPopulation(varNames, nbVars, ops, nbOps, params)`

`malloc` d'un tableau de P pointeurs `Expr *`, puis pour i = 0 … P−1 :

```c
pop[i] = exprRandom(1 + (i % params->initialDepth), varNames, nbVars, ops, nbOps);
```

Avec D = 4, les profondeurs maximales cyclent 1, 2, 3, 4, 1, 2, … : la population de départ mélange des formules courtes et longues. Le tableau et les expressions appartiennent à l'appelant.

`params` est passé par pointeur (`SRParams *`) : pas de copie de la structure, et `->` pour lire les champs.

## `srChild(pop, fitness, varNames, nbVars, ops, nbOps, params)`

Crée **un** élément de la génération suivante :

1. `parent1 = pop[srTournament(fitness, P, k)]`.
2. Tirage `r` dans [0, 1] :
   - `r < p_c` (0,7) → second parent par tournoi, `child = srCrossover(parent1, parent2)` ;
   - `r < p_c + p_m` (0,9) → `child = srMutation(parent1, …)` ;
   - sinon (0,1) → `child = srPerturbation(parent1)`.
3. Si `exprSize(child) > maxSize` (40) : `exprFree(child)` puis `child = exprCopy(parent1)`. Ça empêche le **bloat** (croissance sans fin des arbres par croisement).
4. Renvoie `child`.

Un seul tirage `r` suffit pour choisir entre trois issues : on découpe [0, 1] en intervalles de longueurs 0,7, 0,2 et 0,1.

Les parents ne sont jamais modifiés : ce sont des pointeurs vers les expressions de la population courante, qui sera libérée en bloc après la construction de la nouvelle.

> [!warning] Tirage avec `rand()`
> Le code tire `r = (double)rand() / RAND_MAX` au lieu de `randUniform()`. Voir [[P3 - Points à vérifier avant la remise]].

## `srRun(ds, ops, nbOps, p)`

Paramètres reçus **par valeur** (`SRParams p`) ; on passe `&p` aux fonctions qui attendent un pointeur.

```
varNames = dsInputNames(ds) ; variance = srOutputVariance(ds)
pop = srInitPopulation(...)
fitness[i] = srFitness(pop[i])           pour tout i
répéter G fois :
    newPop = malloc(P)
    newPop[0] = exprCopy(pop[srBestIndex(fitness)])     ← élitisme
    newPop[i] = srChild(pop, fitness, ...)  pour i = 1..P−1
    exprFree(pop[i]) pour tout i ; free(pop)
    pop = newPop
    fitness[i] = srFitness(pop[i])       pour tout i
best = exprCopy(pop[srBestIndex(fitness)])
libérer pop, le tableau, fitness
return best
```

Correspondance avec l'énoncé (g = 0 … G) : l'évaluation initiale joue le rôle de l'étape (a) pour g = 0 ; chaque tour de boucle fait (c), (d) puis (a) de la génération suivante ; la sortie de boucle correspond à (b) pour g = G. On obtient bien G + 1 évaluations et G remplacements de population.

Pourquoi deux tableaux `pop` et `newPop` : `srChild` lit la population courante et ses fitness pendant toute la construction de la suivante. Écrire dans le même tableau ferait choisir des parents déjà remplacés.

Pourquoi l'élitisme garantit la monotonie : la case 0 est une copie de la meilleure ; sa fitness est identique à la génération suivante, donc la meilleure fitness ne peut jamais augmenter.

Coût : à chaque génération, P évaluations de fitness, chacune en O(N · maxSize). Au total O(G · P · N · maxSize), soit environ 100 × 1000 × 100 × 40 opérations élémentaires pour `trig.txt`, ce qui explique les quelques secondes d'exécution.

> [!warning] Simplification manquante
> L'énoncé demande de renvoyer la meilleure expression **simplifiée** : `return exprSimplify(best);`. Voir [[P3 - Points à vérifier avant la remise]].

## Expériences du rapport

- `trig.txt` (`z = y sin(x) + cos(y)`, opérateurs `+,-,*,/,sin,cos`, graines 1 à 10) : succès 2/10 pour P = 100, 2/10 pour 300, 7/10 pour 1000, 9/10 pour 3000. Plus la population est grande, plus la diversité est grande et moins la recherche reste bloquée sur une mauvaise forme.
- `mydata.txt` (`z = x² + y²`, grille 5 × 5) : formule retrouvée avec MSE nul.
- Formules équivalentes : `sin(y − 1,57074) = −cos(y)` car 1,57 ≈ π/2, d'où une formule correcte « à un réarrangement près ».
