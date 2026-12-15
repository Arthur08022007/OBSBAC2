# P3 — Expr, aléatoire, perturbation, simplification

Retour : [[Projet P3 - Régression symbolique]]. Avant : [[P3 - Expr, numérotation préfixe]].

Tous les tirages passent par `Random.h` : `randUniform()` dans [0, 1[, `randInt(n)` dans {0, …, n−1}, `randNormal()` ~ N(0, 1). L'énoncé l'impose, pour que deux exécutions avec la même graine `-s` donnent le même résultat.

## `exprRandom(maxDepth, varNames, nbVars, ops, nbOps)`

Génère un arbre de profondeur ≤ `maxDepth` (une feuille a profondeur 0). Trois fonctions `static` s'appellent mutuellement :

### `subRandom(d, …)`
- si `d == 0` → feuille ;
- sinon, avec probabilité 0,3 (`randInt(10) < 3`) → feuille ;
- sinon → nœud opérateur (`randomOp`).

### `randomSheet(varNames, nbVars)` — une feuille
- probabilité 0,6 (`randInt(10) < 6`) : une variable tirée parmi les `nbVars` noms ;
- sinon une constante :
  - probabilité 0,5 : entier uniforme dans {−5, …, 5} (`randInt(11) - 5`) ;
  - sinon : réel uniforme dans [−5, 5[ (`(randUniform() - 0.5) * 10`).

Les constantes entières aident à retrouver des formules exactes (`x*x + 3`, etc.).

### `randomOp(d, …)` — un nœud interne
Tire un opérateur parmi `ops`, crée le nœud, puis génère le fils gauche avec `subRandom(d − 1)` et, si l'opérateur est binaire, le fils droit de même. Les `parent` sont mis à jour.

`exprRandom` crée la poignée, lance `subRandom(maxDepth)` et fixe `size = nodeCount(root)`. Les `e->size++` faits dans `randomOp` sont écrasés par ce `nodeCount` final : ils ne servent à rien mais ne sont pas faux.

Utilisations : population initiale (profondeur 1 à 4) et mutation (profondeur ≤ 2).

## `exprPerturbConstants(e, sigma)`

Ajoute `randNormal() * sigma` à **chaque constante** de l'arbre (un tirage par constante), laisse les variables et opérateurs intacts. Modifie `e` en place.

Implémentation récursive sur la poignée : si la racine est une constante, on la modifie ; si c'est un opérateur, on emballe temporairement chaque fils dans une poignée allouée (`exprCreate`), on appelle récursivement, puis on libère la poignée (pas le nœud). Ça fonctionne et ne fuit pas, mais coûte un `malloc`/`free` par nœud interne ; une fonction récursive directement sur `BTNode *` serait plus simple.

Ordre de visite : préfixe (gauche avant droite). Il compte pour la reproductibilité, puisque chaque constante consomme des tirages dans cet ordre.

## `exprSimplify(e)` (bonus)

Implémente le minimum demandé : remplacer chaque sous-arbre **sans variable** par la constante égale à sa valeur, par exemple `(x * (1 + 2))` → `(x * 3)`.

`simplifyNode(node)` renvoie 1 si le sous-arbre contient une variable :

- constante → 0 ; variable → 1 ;
- opérateur → simplifie d'abord les fils (récursion postfixe). Si l'un contient une variable → 1. Sinon les fils sont déjà des constantes : on calcule `opApply(name, gauche.value, droite.value)`, on libère les fils et on **transforme le nœud lui-même** en constante (type 0, `name = NULL`, fils `NULL`). Renvoie 0.

`exprSimplify` appelle `simplifyNode(e->root)`, recalcule `size` et renvoie `e`. Le calcul passe par `opApply`, donc par les opérateurs protégés : `(2 / 0)` devient bien 1, la valeur de l'expression ne change pas.

Non fait (facultatif) : `x * 0 → 0`, `x + 0 → x`, `x - x → 0`. Chaque règle doit rester vraie **avec les opérateurs protégés** (note 2 de l'énoncé). Par exemple `x / x → 1` est valable ici, puisque la division protégée renvoie aussi 1 quand x = 0 ; en revanche `sqrt(x * x) → x` est faux pour x < 0 (le résultat est |x|).

> [!warning] Pas appelée par `srRun`
> L'énoncé demande que `srRun` renvoie la meilleure expression **simplifiée avec `exprSimplify`**. Voir [[P3 - Points à vérifier avant la remise]].
