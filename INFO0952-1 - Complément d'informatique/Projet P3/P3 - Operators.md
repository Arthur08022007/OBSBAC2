# P3 — Operators

Retour : [[Projet P3 - Régression symbolique]]. Fichier : `Operators.c`. Slides : objet abstrait 172, `static` 181-182, pointeurs de fonctions 191-193.

## L'idée

Un opérateur est connu **par son nom** (`"+"`, `"sin"`…). Le module associe à chaque nom une arité (1 ou 2) et une fonction de calcul. Il n'exporte aucun type : les autres modules ne voient que des chaînes et les six fonctions de `Operators.h`. Comme il n'existe qu'une table dans tout le programme, elle vit dans une variable globale `static` : c'est un **objet abstrait** (slide 172), pas un type abstrait.

## Structure de données

```c
typedef struct {
    int arity;
    double (*func)(double, double);
} Operator;

static Dict *op = NULL;
```

Le dictionnaire `op` (table de hachage fournie) associe chaque nom à un `Operator *` alloué avec `malloc`. `dictSearch` renvoie un `void *`, converti implicitement en `Operator *` à l'affectation.

Toutes les fonctions de calcul ont la même signature `double f(double a, double b)`. Les opérateurs unaires ignorent `b` avec `(void)b;`, ce qui évite l'avertissement « unused parameter » de `-Wextra`.

## Les opérateurs prédéfinis (protégés)

Ils renvoient toujours une valeur finie, pour que des formules absurdes comme `x / (y - y)` ne cassent pas la recherche.

| Nom | Fonction `static` | Comportement |
| --- | --- | --- |
| `+` `-` `*` | `addition`, `soustraction`, `multiplication` | calcul direct |
| `/` | `division` | renvoie **1** si `b == 0`, sinon `a / b` |
| `sqrt` | `racine` | `sqrt(|a|)` (si `a < 0` on prend `sqrt(-a)`) |
| `exp` | `expon` | `exp(min(a, 50))`, pour éviter l'infini |
| `sin` `cos` | `sinus`, `cosinus` | calcul direct, déjà bornés |

`main.c` ajoute un 9ᵉ opérateur, `log`, protégé de la même manière (`log|a|`, 0 si `a = 0`).

## Fonctions

### `opInit(void)`
Crée le dictionnaire (`dictCreate(8)`, 8 alvéoles) puis enregistre les 8 opérateurs avec `opRegister`. Doit être appelée avant toute autre fonction du module.

### `opFree(void)`
`dictFreeAll(op, free)` : libère les clés copiées par le dictionnaire, les nœuds de la table **et** chaque `Operator` (le `free` passé en pointeur de fonction est appelé sur chaque valeur). Remet `op` à `NULL`.

### `opExists(name)`
Renvoie `dictContains(op, name)`, donc 1 ou 0. `main.c` s'en sert pour refuser un opérateur inconnu passé avec `-o`.

### `opArity(name)` et `opApply(name, a, b)`
Cherchent l'`Operator` dans le dictionnaire, puis renvoient `o->arity` ou appellent `o->func(a, b)`. L'appel par pointeur s'écrit comme un appel de fonction ordinaire (slide 192). Coût : un hachage de la chaîne et un parcours de liste, O(longueur du nom) en moyenne.

> [!warning] Nom inconnu
> L'en-tête promet « exits with an error message » si l'opérateur n'existe pas. Le code actuel déréférence `o` sans tester `NULL` : on obtient un segfault. Voir [[P3 - Points à vérifier avant la remise]].

### `opRegister(name, arity, eval)`
- Si le nom existe déjà : on remplace `arity` et `func` dans la structure existante (pas de nouvelle allocation).
- Sinon : `malloc` d'un `Operator`, remplissage, `dictInsert`. Si `malloc` échoue, `terminate` affiche un message et quitte.

Le nom n'a pas besoin d'être copié par le module : `dictInsert` copie déjà la clé.

## À savoir expliquer

- Pourquoi un `static` global plutôt qu'un type `Operators *` passé partout : une seule table existe, et `static` la rend invisible hors du fichier (slide 181).
- Pourquoi une signature unique à deux arguments : pour que tous les opérateurs tiennent dans le même champ `func` et s'appellent de la même façon dans `exprEval`.
- Pourquoi protéger : la recherche génère sans arrêt des divisions par zéro et des racines de négatifs ; un `NaN` ou un `inf` rendrait la fitness inutilisable pour le tournoi.
