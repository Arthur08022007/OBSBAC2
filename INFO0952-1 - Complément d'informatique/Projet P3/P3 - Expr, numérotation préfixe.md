# P3 — Expr, numérotation préfixe (exprSubtree, exprReplace)

Retour : [[Projet P3 - Régression symbolique]]. Avant : [[P3 - Expr, représentation et fonctions de base]]. Slides : parcours préfixe 308, complexité des parcours 311.

## La numérotation

Les n nœuds sont numérotés de 0 à n−1 en **ordre préfixe** : la racine, puis tout le sous-arbre gauche, puis tout le sous-arbre droit.

```
          * 0
        /     \
     + 1      sin 4
    /   \       |
  x 2   2 3    y 5
```

Choisir un nœud au hasard revient donc à tirer `randInt(exprSize(e))`. C'est ce que font `srCrossover` et `srMutation`.

## `nodeAtIndex(node, target, &index)` (static)

Parcours préfixe avec un compteur partagé passé par adresse :

1. si `node == NULL` → `NULL` ;
2. si `(*index)++ == target` → on a trouvé ce nœud ;
3. sinon chercher à gauche ; si trouvé, renvoyer ;
4. sinon chercher à droite.

Le compteur est un `int *` pour que les appels récursifs incrémentent **la même** variable : après le sous-arbre gauche, `*index` vaut exactement le numéro du premier nœud du sous-arbre droit.

Complexité : O(k) visites, donc O(n) dans le pire cas. L'énoncé suggère d'essayer O(h) (h = hauteur) : il faudrait connaître la taille de chaque sous-arbre (stockée dans chaque nœud) pour sauter directement à gauche ou à droite. C'est une amélioration facultative, voir [[P3 - Points à vérifier avant la remise]].

## `exprSubtree(e, k)`

1. Vérifie `0 ≤ k < size` (sinon `terminate`).
2. Trouve le nœud k avec `nodeAtIndex`.
3. Renvoie une **nouvelle** expression : `copyNode(node)` et `size = nodeCount(...)`.

`e` n'est pas modifiée ; la copie appartient à l'appelant.

Exemple : `exprSubtree(e, 1)` sur l'arbre ci-dessus donne `(x + 2)`, `exprSubtree(e, 4)` donne `sin(y)`.

## `exprReplace(e, k, sub)`

1. Vérifie `k` et trouve le nœud k.
2. `removedSize = nodeCount(node)` (taille du sous-arbre qui part).
3. Rebranche `sub->root` à la place de `node` :
   - si `node` a un parent, on regarde s'il était son fils gauche ou droit et on remplace ce pointeur ; `sub->root->parent = node->parent` ;
   - sinon (k = 0, c'est la racine) : `e->root = sub->root`, parent à `NULL`.
4. `e->size += sub->size - removedSize`.
5. Libère l'ancien sous-arbre (`FreeNodesRec(node)`) et la poignée `sub` (`free(sub)`, pas ses nœuds).
6. Renvoie `e`.

Le pointeur `parent` est ce qui rend l'étape 3 simple : sans lui, il faudrait retrouver le parent par un second parcours.

Convention mémoire : `sub` est absorbée (ne plus l'utiliser), `e` est modifiée en place et renvoyée. Dans le code, l'appelant écrit toujours `e = exprReplace(e, k, sub);`, ce qui reste correct même si une autre implémentation renvoyait une poignée différente.

Exemple : `exprReplace(e, 4, x * (-1))` transforme `((x + 2) * sin(y))` en `((x + 2) * (x * (-1)))`, taille 6 → 7.
