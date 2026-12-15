# P3 — Expr, représentation et fonctions de base

Retour : [[Projet P3 - Régression symbolique]]. Fichier : `Expr.c`. Suite : [[P3 - Expr, numérotation préfixe]], [[P3 - Expr, aléatoire, perturbation, simplification]].

Slides : arbre binaire par structure liée 299-304, type opaque 183-186.

## La structure

```c
typedef struct BTNode {
    int type;            // 0 constante, 1 variable, 2 opérateur
    double value;        // utilisé si constante
    const char *name;    // nom de variable ou d'opérateur
    struct BTNode *left, *right, *parent;
} BTNode;

struct Expr_t {
    BTNode *root;
    int size;            // nombre de nœuds, tenu à jour
};
```

Deux niveaux :

- `BTNode` : un nœud de l'arbre. Le pointeur `parent` sert à `exprReplace` pour rebrancher un sous-arbre.
- `Expr` (= `struct Expr_t`, type opaque déclaré dans `Expr.h`) : une « poignée » qui contient la racine et la taille. Garder `size` dans la poignée rend `exprSize` en O(1), ce qui compte car `srChild` et `srCrossover` l'appellent à chaque enfant.

Un opérateur unaire a son argument à **gauche** et `right == NULL`.

Les `name` ne sont **jamais copiés** : ils pointent vers les noms renvoyés par `dsInputNames` ou vers les chaînes du tableau `ops` de `main`, qui restent valides jusqu'à la fin.

Exemple de l'énoncé, `(x + 2) * sin(y)` :

```c
Expr *e = exprOp("*", exprOp("+", exprVar("x"), exprConst(2)),
                      exprOp("sin", exprVar("y"), NULL));
```

## Fonctions auxiliaires (`static`)

| Fonction | Rôle |
| --- | --- |
| `createNode(type, name, value)` | `malloc` d'un `BTNode`, fils et parent à `NULL` |
| `exprCreate()` | `malloc` d'une poignée vide (`root = NULL`, `size = 0`) |
| `FreeNodesRec(n)` | libère récursivement un sous-arbre (parcours postfixe : fils puis nœud) |
| `copyNode(n)` | copie récursive d'un sous-arbre, en recâblant les `parent` des copies |
| `nodeCount(n)` | `1 + nodeCount(left) + nodeCount(right)` ; sert à recalculer `size` |
| `nodePrint`, `nodeEval` | versions récursives sur les nœuds de `exprPrint` et `exprEval` |

## Fonctions de l'interface

### `exprConst(value)` / `exprVar(name)`
Créent une poignée contenant une seule feuille (type 0 ou 1). `size = 1`.

### `exprOp(op, left, right)`
1. Lit l'arité avec `opArity(op)`.
2. Crée un nœud opérateur, branche `left->root` à gauche et, si l'arité vaut 2, `right->root` à droite ; met à jour les `parent`.
3. `size = 1 + left->size (+ right->size)`.
4. **Libère les poignées** `left` et `right` (pas leurs nœuds, qui font maintenant partie du nouvel arbre).

C'est la convention de l'en-tête : les arguments de `exprOp` sont « absorbés », l'appelant ne doit plus les utiliser.

### `exprFree(e)`
`FreeNodesRec(e->root)` puis `free(e)`. O(n).

### `exprCopy(e)`
Nouvelle poignée, même `size`, `root = copyNode(e->root)`. Copie profonde : les deux expressions ne partagent aucun nœud (les `name` restent partagés, mais ils ne sont jamais libérés par `Expr`). O(n).

### `exprSize(e)`
Renvoie `e->size`. O(1).

### `exprPrint(e, fp)`
Parcours récursif (`nodePrint`) :

- constante → `(%g)` ;
- variable → son nom ;
- unaire → `nom(` fils `)` ;
- binaire → `(` gauche ` op ` droite `)`.

Exemple produit : `((x + (2)) * sin(y))`.

> [!warning] Format des constantes
> L'énoncé demande d'entourer les constantes de parenthèses **seulement si elles sont négatives** : attendu `((x + 2) * sin(y))`. Voir [[P3 - Points à vérifier avant la remise]].

### `exprEval(e, values)`
Récursif (`nodeEval`) :

- constante → `value` ;
- variable → `*(double *)dictSearch(values, name)` (le dictionnaire stocke des `void *`, slide 194) ;
- opérateur → `opApply(name, eval(gauche), eval(droite) ou 0)`.

Le dictionnaire `values` est celui que renvoie `dsInputs(ds, i)` pour l'échantillon i. O(n) par évaluation, appelé N fois par `srMSE`.
