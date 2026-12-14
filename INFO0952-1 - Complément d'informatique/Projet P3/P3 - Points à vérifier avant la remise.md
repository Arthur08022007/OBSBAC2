# P3 — Points à vérifier avant la remise

Retour : [[Projet P3 - Régression symbolique]].

Relevé en comparant le code (état du 14/12/2026) à l'énoncé et aux en-têtes. Compilation avec les options du `Makefile` (`-std=c99 -Wall -Wextra -pedantic -O2`) : **aucun avertissement**. Valgrind : aucune fuite ni erreur.

## À corriger (écarts avec l'énoncé)

### 1. `exprPrint` met toutes les constantes entre parenthèses
Énoncé, section 2.3 : « Les constantes sont affichées avec le format `%g` et entourées de parenthèses **si elles sont négatives** ». Attendu `((x + 2) * sin(y))` et `(x - (-1))` ; le code affiche `((x + (2)) * sin(y))`. Si les tests automatiques comparent l'affichage, ça peut coûter des points. Dans `nodePrint`, distinguer `value < 0` (avec parenthèses) du reste (sans).
→ [[P3 - Expr, représentation et fonctions de base]]

### 2. `srRun` ne simplifie pas le résultat
Énoncé, section 2.4 : `srRun` « renvoie la meilleure expression trouvée, simplifiée à l'aide de `exprSimplify` ». `exprSimplify` est implémentée mais jamais appelée. Il suffit de renvoyer `exprSimplify(bestExpr)`.
→ [[P3 - SR, population et srRun]]

### 3. `srChild` utilise `rand()` directement
Énoncé, section 2.1 : « Vous devez impérativement utiliser ces fonctions [de `Random.h`] pour générer tous les nombres aléatoires ». Le code fait `(double)rand() / RAND_MAX`, qui peut en plus valoir exactement 1. `randUniform()` est le remplacement direct.
→ [[P3 - SR, population et srRun]]

### 4. Opérateur inconnu : segfault au lieu d'un message
`Operators.h` : `opArity` et `opApply` « exits with an error message if there is no such operator », et `exprOp` aussi via `Expr.h`. Le code déréférence le résultat de `dictSearch` sans tester `NULL`. `main` vérifie `opExists` avant, donc le programme ne plante pas en usage normal, mais un test unitaire sur un nom inconnu échouerait. Tester `o == NULL` et appeler `terminate`.
→ [[P3 - Operators]]

## Facultatif

- **`nodeAtIndex` en O(n)** : l'énoncé invite à viser O(h) pour `exprSubtree`/`exprReplace` (« Essayez »). Il faudrait stocker la taille de chaque sous-arbre dans le nœud et la maintenir dans `exprOp`, `exprReplace`, `exprSimplify`.
- **Simplifications supplémentaires** (`x * 0`, `x + 0`, `1 * x`…) : à vérifier une par une avec les opérateurs protégés.
- **Nettoyage** : les `e->size++` de `randomOp` sont inutiles (écrasés par `nodeCount`) ; le `"0"` passé comme nom aux constantes dans `randomSheet` est ignoré ; `exprPerturbConstants` pourrait travailler directement sur les `BTNode` sans poignées temporaires.
- **`malloc` non testés** dans `exprCreate`/`createNode` (appelants), `srInitPopulation` et `srRun`.

## Rapport

- Section « Commentaires » : « les racines utilisée sont à chaque fois [1,10] » → il s'agit des **graines** (seeds), pas des racines.
- L'énoncé demande une brève description des **extensions** implémentées : `exprSimplify` (repliement des constantes) en est une, à mentionner (une fois branchée dans `srRun`).
- Le résultat de `mydata.txt` cité dans le rapport (`((x * x) - (((0) - y) * y))`) peut changer après les corrections 1 à 3 : relancer `./symreg mydata.txt -s 1` et recopier la sortie exacte.
- Après les corrections, relancer aussi les 40 essais sur `trig.txt`, puisque le changement de `rand()` en `randUniform()` peut modifier les résultats pour une graine donnée.
