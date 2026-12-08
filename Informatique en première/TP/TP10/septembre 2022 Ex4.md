# Septembre 2022 — Exercice 4 — Ligne de texte en liste liée

## Énoncé

Un traitement de textes représente une ligne de texte sous la forme d’une liste simplement liée de mots. Chaque élément de cette liste contient un pointeur vers une chaîne de caractères représentant un mot, ainsi qu’un pointeur vers l’élément suivant (qui est vide dans le cas du dernier élément).

On considère qu’une ligne de texte est formée par la concaténation de tous les mots qui la composent, chaque paire de mots consécutifs étant séparés par un espace.

Par exemple, la ligne de texte composée des mots `"introduction"`, `"a"`, `"l"` et `"informatique"` est `"introduction a l informatique"`.

### a) Définition du type

Écrire un fragment de code définissant un type structuré pour un élément d’une liste liée représentant une ligne de texte.

### b) Longueur d’une ligne

Écrire une fonction qui prend en argument un pointeur vers le premier élément d’une liste liée représentant une ligne de texte, et qui retourne la longueur de cette ligne, c’est-à-dire son nombre total de caractères.

### c) Construction de la chaîne

Écrire une fonction qui prend en argument un pointeur vers le premier élément d’une liste liée représentant une ligne de texte, et qui retourne une chaîne de caractères nouvellement allouée contenant cette ligne de texte, ou un pointeur vide en cas d’erreur.

**Notes :** Pour résoudre ces problèmes, il est permis d’exploiter les fonctions de la bibliothèque standard vues au cours. Il est évidemment aussi permis d’utiliser au point (c) la fonction obtenue au point (b).

---

## Résolution

### a) Type `struct element_ligne`

```c
struct element_ligne
{
    char *mot;
    struct element_ligne *suivant;
};
```

### b) Fonction de calcul de la longueur

```c
#include <string.h>

unsigned longueur_ligne(struct element_ligne *e)
{
    unsigned l;

    for (l = 0; e; e = e -> suivant)
    {
        l += strlen(e -> mot);
        if (e -> suivant)
            l++;
    }

    return l;
}
```

### c) Fonction de construction de la chaîne

```c
#include <stdlib.h>
#include <string.h>

char *construire_chaine(struct element_ligne *e)
{
    char     *s, *p;
    unsigned l_mot;

    s = malloc(longueur_ligne(e) + 1);
    if (!s)
        return NULL;

    for (p = s; e; e = e -> suivant)
    {
        l_mot = strlen(e -> mot);
        memcpy(p, e -> mot, l_mot);
        p[l_mot] = e -> suivant ? ' ' : '\0';
        p += l_mot + 1;
    }

    return s;
}
```
