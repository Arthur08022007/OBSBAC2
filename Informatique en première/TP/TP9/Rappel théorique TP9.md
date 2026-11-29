# Rappel théorique TP9 — Structures et pointeurs en C

Synthèse du [[info-syllabus-2026.pdf#page=187|chapitre 6 du syllabus]], sections 6.1 à 6.4 (p. 177–210). Les trois premières parties donnent les outils nécessaires à la [[Résolution exercice 1 chapitre 6|résolution de l’exercice 1]].

## 1. Structures (§ 6.1)

Une structure regroupe plusieurs données dans une même variable. Contrairement aux éléments d’un tableau, ses **champs** sont identifiés par un nom et peuvent avoir des types différents.

```c
struct mesure {
    int numero;
    double valeur;
};

struct mesure m = {1, 2.5};
m.valeur = 3.5;                /* accès à un champ avec . */
struct mesure copie = m;      /* copie des champs */
```

Une structure peut être affectée, passée à une fonction ou retournée par une fonction. Si un champ est un pointeur, copier la structure copie **l’adresse**, pas l’objet pointé. On peut aussi donner un alias au type avec `typedef struct mesure Mesure;`.

## 2. Adresses et pointeurs (§ 6.2.1–6.2.3)

Un **pointeur** est une variable qui contient une adresse. Les opérateurs `&` et `*` permettent de passer du nom d’un objet à son adresse, puis de l’adresse à l’objet pointé.

```c
int a = 10;
int *p = &a;  /* &a : adresse de a */
*p = 42;      /* *p : objet pointé par p ; a vaut maintenant 42 */
```

- Modifier `p` change l’adresse qu’il contient ; modifier `*p` change la valeur à cette adresse.
- Dans `int a, b, *p;`, seul `p` est un pointeur : le `*` se rapporte à son déclarateur.
- Un pointeur nul (`NULL`), un pointeur non initialisé ou un pointeur vers un objet dont la durée de vie est terminée ne doit pas être déréférencé.

### Modifier une variable de l’appelant

En C, les paramètres sont passés **par valeur**. En passant une adresse, la fonction reçoit une copie du pointeur, mais elle peut modifier l’objet d’origine en le déréférençant.

```c
void incrementer(int *p)
{
    (*p)++;
}

/* Dans la fonction appelante : */
/* int a = 10; incrementer(&a);  a vaut alors 11. */
```

### Accéder à un champ via un pointeur

Si `pm` pointe vers la structure `m`, `pm->valeur` est équivalent à `(*pm).valeur` :

```c
struct mesure *pm = &m;
pm->valeur = 4.5;  /* modifie m.valeur */
```

Un champ peut lui-même contenir une adresse. Si `pm->adr` était un champ de type `int *`, `*(pm->adr)` désignerait l’entier pointé par ce champ.

## 3. Tableaux, déplacements et priorité (§ 6.2.4)

Dans la plupart des expressions, un tableau `tab` se convertit en pointeur vers son premier élément : `int *p = tab;` revient à écrire `int *p = &tab[0];`. Cela ne transforme pas le tableau en variable pointeur.

- `p[i]` veut dire `*(p + i)` ; l’indice est compté à partir de la position actuelle de `p`.
- `p + 1` avance d’un **élément**, pas d’un octet. Le calcul doit rester dans le même tableau ou produire l’adresse juste après son dernier élément. Cette dernière adresse est autorisée, mais on ne peut pas la déréférencer. Former l’adresse juste avant le début est déjà invalide.
- Pour cette règle, un objet isolé est traité comme un tableau d’un seul élément. Deux variables déclarées côte à côte ne constituent pas un tableau.
- En paramètre de fonction, `int tab[]` équivaut à `int *tab` : la longueur doit être fournie séparément si la fonction en a besoin.

Pour lire une expression, commencer par la parenthéser mentalement :

- `*p++` signifie `*(p++)` : on accède à l’objet désigné par l’ancienne adresse, et `p` avance.
- `(*p)++` laisse `p` en place et incrémente la **valeur pointée**.
- `(++p)[0]` désigne l’élément à la **nouvelle** adresse.
- `*p--` signifie `*(p--)` : on utilise l’ancienne adresse, mais le décrément de `p` doit quand même être valide.

> [!tip] Méthode pour les exercices
> Écrire `p = &a` ou `p = &tab[i]` plutôt qu’une adresse numérique. Pour chaque ligne, noter quel objet est lu ou modifié, si le pointeur se déplace et si sa nouvelle position est autorisée.

## 4. Allocation dynamique (§ 6.3)

L’allocation dynamique permet de réserver de la mémoire lorsque la taille n’est connue qu’à l’exécution. Les fonctions suivantes se trouvent dans `<stdlib.h>` :

- `malloc(n * sizeof *p)` réserve de la place pour `n` éléments du type pointé par `p`, si le produit tient dans `size_t`. La mémoire n’est pas initialisée ; il faut vérifier que le résultat n’est pas `NULL`.
- `realloc(p, taille)` redimensionne un bloc, éventuellement en le déplaçant. Pour une taille strictement positive, un échec laisse le bloc original intact : garder le résultat dans un pointeur temporaire avant de remplacer `p`.
- `free(p)` libère le bloc ; on ne doit plus y accéder, même via un autre pointeur qui le désignait.

Dans `<string.h>`, `memcpy` copie un nombre d’octets entre deux blocs qui ne se chevauchent pas ; `memmove` convient aussi si les blocs se chevauchent. Pour un tableau à deux dimensions, on peut allouer un seul bloc contigu (accès `tab[i * colonnes + j]`) ou un tableau de pointeurs vers des lignes allouées séparément (accès `tab[i][j]`).

### Exemple : ajouter une troisième note à un tableau

On réserve d’abord deux cases pour les notes `12` et `15`. Lorsqu’une troisième note arrive, on agrandit le bloc pour y ajouter `17`, puis on libère la mémoire après l’affichage.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int *notes = malloc(2 * sizeof *notes);
    if (notes == NULL)
        return EXIT_FAILURE;

    notes[0] = 12;
    notes[1] = 15;

    int *tmp = realloc(notes, 3 * sizeof *notes);
    if (tmp == NULL) {
        free(notes);  /* En cas d'échec, l'ancien bloc est toujours valide. */
        return EXIT_FAILURE;
    }
    notes = tmp;
    notes[2] = 17;

    printf("%d %d %d\n", notes[0], notes[1], notes[2]);
    free(notes);
    notes = NULL;
    return EXIT_SUCCESS;
}
```

Si les deux allocations réussissent, le programme affiche `12 15 17`. Les schémas suivent ce cas. Une flèche part du pointeur et arrive sur la première case du bloc ; `?` signifie que la case n’a pas encore été initialisée.

#### 1. `malloc` réserve deux cases

`notes` contient l’adresse de la première case. On peut écrire dans les deux cases, mais on ne doit pas encore lire leur contenu.

```mermaid
flowchart LR
    P["notes"] --> N0
    subgraph M["Bloc alloué"]
        N0["[0] : ?"]
        N1["[1] : ?"]
    end
```

#### 2. Les affectations remplissent les deux cases

`notes[0] = 12` et `notes[1] = 15` écrivent dans le bloc. L’adresse contenue dans `notes` ne change pas.

```mermaid
flowchart LR
    P["notes"] --> N0
    subgraph M["Bloc de deux entiers"]
        N0["[0] : 12"]
        N1["[1] : 15"]
    end
```

#### 3. `realloc` agrandit le bloc

Après un `realloc` réussi et l’affectation `notes = tmp`, les deux premières valeurs sont conservées, même si le bloc a changé d’adresse. La case `[2]` n’est pas initialisée par `realloc` : c’est l’affectation `notes[2] = 17` qui lui donne sa valeur.

```mermaid
flowchart LR
    P["notes"] --> N0
    subgraph M["Bloc agrandi, avant l'écriture de 17"]
        N0["[0] : 12"]
        N1["[1] : 15"]
        N2["[2] : ?"]
    end
    W["notes[2] = 17"] -.-> N2
```

#### 4. `free` libère le bloc

`free(notes)` libère les trois cases, mais ne met pas `notes` à `NULL`. C’est l’affectation qui suit qui retire l’adresse de la variable. Les trois cases ne sont plus accessibles.

```mermaid
flowchart LR
    P["notes : NULL"]
    M["Bloc libéré — ne plus y accéder"]
```

