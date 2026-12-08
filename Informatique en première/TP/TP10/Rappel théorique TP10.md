# Rappel théorique TP10 — Types structurés, allocation dynamique et listes liées

Synthèse des notions du syllabus utilisées par les trois exercices d’examen de ce TP : les [[info-syllabus-2026.pdf#page=161|chaînes de caractères (§ 5.4)]], les [[info-syllabus-2026.pdf#page=187|données structurées (§ 6.1)]], les [[info-syllabus-2026.pdf#page=200|pointeurs vers des données structurées (§ 6.2.3)]] et l’[[info-syllabus-2026.pdf#page=205|allocation dynamique (§ 6.3)]]. Les bases sur les pointeurs se trouvent dans le [[Rappel théorique TP9|rappel théorique du TP9]].

| Exercice | Notions utilisées |
| --- | --- |
| [[janvier 2019 Ex4]] | parties 1, 2 et 3 |
| [[juin 2019 Ex4]] | parties 1, 2 et 4 |
| [[septembre 2022 Ex4]] | parties 2, 3, 4 et 5 |

## 1. Définir un type structuré (§ 6.1)

Une structure regroupe plusieurs **champs** nommés, de types éventuellement différents. Il existe deux façons de nommer le type obtenu.

```c
struct point            /* étiquette : le type s'appelle « struct point » */
{
    double x, y;
};

typedef struct          /* alias : le type s'appelle « point » */
{
    double x, y;
} point;
```

- Avec `typedef type id;`, `id` devient un synonyme de `type` : on écrit ensuite `point p;` sans répéter `struct`.
- Un champ peut lui-même être une structure. On enchaîne alors les accès : `s.origine.x`.
- Un champ peut être un tableau, par exemple une chaîne de caractères de taille fixe (`char nom[21];`).

```c
typedef struct
{
    point origine, destination;   /* le type point doit déjà être défini */
} segment;
```

> [!warning] Structure qui se référence elle-même
> Un alias défini par `typedef struct { ... } nom;` n’existe qu’à la fin de la définition. Pour qu’un champ pointe vers un élément du même type (liste liée), il faut une étiquette : `struct element *suivant;`.

## 2. Pointeurs vers des structures (§ 6.2.3)

Les structures sont passées aux fonctions **par valeur** : tous les champs sont copiés. On passe donc le plus souvent un pointeur, ce qui évite la copie et permet de modifier l’original.

Si `p` pointe vers une structure, `p -> champ` est équivalent à `(*p).champ`. Les parenthèses sont nécessaires dans la seconde forme, car `.` est prioritaire sur `*`.

```c
segment s, *p = &s;

p -> origine.x = 1.0;        /* -> pour suivre le pointeur, puis . pour le champ imbriqué */
(*p).origine.y = 2.0;        /* écriture équivalente */
```

On choisit donc l’opérateur d’après ce qui se trouve à sa gauche : `.` après une structure, `->` après un pointeur vers une structure.

## 3. Allouer et libérer une structure (§ 6.3.1)

Une variable locale disparaît à la fin de la fonction qui la définit : une fonction ne peut pas retourner l’adresse de l’une d’elles. Pour retourner un pointeur vers une donnée « nouvellement allouée », on utilise `malloc` (dans `<stdlib.h>`), qui réserve un bloc dont la durée de vie ne dépend pas de la fonction.

```c
#include <stdlib.h>

point *creer_point(double x, double y)
{
    point *p;

    p = malloc(sizeof(point));   /* taille du type, en octets */
    if (!p)                      /* échec : malloc retourne le pointeur vide */
        return NULL;

    p -> x = x;                  /* le bloc n'est pas initialisé par malloc */
    p -> y = y;

    return p;
}
```

Le schéma est toujours le même : **allouer**, **tester** le résultat, **initialiser** tous les champs, **retourner** le pointeur.

- `free(p)` libère un bloc obtenu par `malloc`. Après cet appel, on ne peut plus accéder au bloc.
- Chaque bloc alloué doit être libéré exactement une fois. Si une structure contient des pointeurs vers d’autres blocs alloués, ceux-ci doivent être libérés **avant** la structure elle-même.
- Une fonction qui alloue est normalement accompagnée d’une fonction qui libère (`creer_...` / `liberer_...`).

## 4. Chaînes de caractères (§ 5.4)

Une chaîne est un vecteur de `char` dont le dernier caractère est suivi du **terminateur** `'\0'`, de valeur numérique nulle.

- Une chaîne d’au plus `n` caractères demande un tableau de `n + 1` éléments : `char nom[21];` pour 20 caractères.
- Pour allouer dynamiquement une chaîne de longueur `l`, il faut `malloc(l + 1)`.
- Une chaîne construite à la main n’est valide que si l’on écrit soi-même le terminateur.

### Parcourir une chaîne

On avance jusqu’au terminateur, soit avec un indice, soit avec un pointeur.

```c
unsigned longueur(char *s)
{
    unsigned n;

    for (n = 0; *s; s++)    /* *s est faux quand on atteint '\0' */
        n++;

    return n;
}
```

Pour comparer deux chaînes, on les parcourt en parallèle. La condition `*s1 || *s2` ne s’arrête que lorsque les **deux** chaînes sont terminées : si l’une est plus courte, son `'\0'` est comparé à un caractère non nul de l’autre, ce qui révèle la différence.

### Casse des lettres

Dans le code ASCII, les lettres majuscules sont consécutives, de même que les minuscules, et l’écart entre une majuscule et la minuscule correspondante est constant : `'a' - 'A'`.

```c
if (c >= 'A' && c <= 'Z')     /* c est une majuscule */
    c = c + 'a' - 'A';        /* minuscule correspondante */
```

Il ne faut appliquer cette conversion qu’aux lettres : les autres caractères (espace, tiret, chiffres) doivent rester inchangés.

### Fonctions de la bibliothèque standard

Ces fonctions sont déclarées dans `<string.h>`. Elles ne peuvent être utilisées que si l’énoncé l’autorise.

- `strlen(s)` retourne le nombre de caractères de `s`, **terminateur non compris**.
- `memcpy(dest, src, n)` copie `n` octets de `src` vers `dest` ([[info-syllabus-2026.pdf#page=207|§ 6.3.2]]). Elle ne s’occupe pas du terminateur : copier `strlen(s)` octets recopie les caractères, mais pas le `'\0'`.

## 5. Listes simplement liées (§ 6.3.3)

Une [[info-syllabus-2026.pdf#page=208|liste simplement liée]] est une suite d’éléments alloués séparément. Chaque élément contient une valeur et un pointeur vers l’élément suivant ; le pointeur du dernier élément est vide. On accède à la liste par un pointeur vers son premier élément, la **tête**. Une liste vide est représentée par un pointeur vide.

```c
struct element_liste
{
    int valeur;
    struct element_liste *suivant;
};
```

```mermaid
flowchart LR
    L["liste"] --> E1
    E1["2 | suivant"] --> E2["4 | suivant"]
    E2 --> E3["1 | suivant"]
    E3 --> N["NULL"]
```

### Parcourir une liste

```c
for (e = liste; e; e = e -> suivant)
    printf(" %d", e -> valeur);
```

- La condition `e` est fausse lorsque `e` est le pointeur vide : la boucle traite chaque élément une fois, et aucun si la liste est vide.
- `e -> suivant` est vide uniquement pour le dernier élément. Ce test permet de traiter différemment le dernier élément (par exemple pour ne placer un séparateur qu’**entre** deux éléments consécutifs).

### Ajouter un élément en tête

```c
nouveau = malloc(sizeof(struct element_liste));
if (!nouveau)
    return NULL;

nouveau -> valeur = v;
nouveau -> suivant = liste;   /* le nouvel élément précède l'ancienne tête */
liste = nouveau;              /* il devient la nouvelle tête */
```

### Libérer une liste

Il faut lire le champ `suivant` **avant** de libérer l’élément, car on ne peut plus accéder à un bloc après `free`.

```c
for (e = liste; e; e = e_suivant)
{
    e_suivant = e -> suivant;
    free(e);
}
```

> [!tip] Méthode pour les exercices
> 1. Écrire d’abord le type : quels champs, de quels types, et faut-il une étiquette (type qui se référence lui-même) ?
> 2. Pour chaque fonction, décider si elle reçoit une structure ou un pointeur, puis utiliser `.` ou `->` en conséquence.
> 3. Pour chaque `malloc` : calculer la taille (ne pas oublier le `+ 1` d’une chaîne), tester le résultat, initialiser tout le bloc.
> 4. Vérifier les cas limites : liste vide, chaîne vide, dernier élément, chaînes de longueurs différentes.
