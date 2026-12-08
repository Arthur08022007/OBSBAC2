# Janvier 2019 — Exercice 4 — Points et segments

## Énoncé

### a) Définition des types

Écrire un fragment de code C définissant les deux types structurés suivants :

- un type `point` représentant les coordonnées cartésiennes `(x, y)` d’un point dans le plan, où `x` et `y` sont des valeurs réelles ;
- un type `segment` représentant un segment de droite caractérisé par son origine et sa destination (qui sont des points).

### b) Création d’un segment

Écrire une fonction C prenant en arguments quatre réels `x1`, `y1`, `x2` et `y2` définissant les extrémités `(x1, y1)` et `(x2, y2)` d’un segment de droite, et retournant un pointeur vers une représentation de ce segment, nouvellement allouée.

### c) Libération d’un segment

Écrire une fonction C permettant de libérer une représentation d’un segment créée par la fonction obtenue au point (b).

---

## Résolution

### a) Types `point` et `segment`

Un point est décrit par deux champs réels `x` et `y`. Un segment contient deux champs de type `point` : il faut donc définir `point` avant `segment`.

```c
typedef struct
{
    double x, y;
} point;

typedef struct
{
    point origine, destination;
} segment;
```

### b) Fonction de création

On alloue dynamiquement un bloc de la taille d’un `segment` à l’aide de `malloc`. Si l’allocation échoue, on retourne le pointeur vide. Sinon, on recopie les quatre coordonnées dans les champs de l’origine et de la destination, puis on retourne le pointeur vers le segment.

```c
#include <stdlib.h>

segment *creer_segment(double x1, double y1,
                       double x2, double y2)
{
    segment *p;

    p = malloc(sizeof(segment));
    if (!p)
        return NULL;

    p -> origine.x = x1;
    p -> origine.y = y1;
    p -> destination.x = x2;
    p -> destination.y = y2;

    return p;
}
```

### c) Fonction de libération

La représentation d’un segment tient dans un seul bloc alloué par `malloc` (les deux points sont contenus dans la structure, et non pointés par elle). Il suffit donc d’un seul appel à `free`.

```c
#include <stdlib.h>

void liberer_segment(segment *p)
{
    free(p);
}
```
