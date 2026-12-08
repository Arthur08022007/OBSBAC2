# Juin 2019 — Exercice 4 — Comparaison de deux personnes

## Énoncé

### a) Définition du type

Écrire un fragment de code C définissant un type structuré capable de retenir le nom et le prénom d’une personne, tous deux représentés sur au plus 20 caractères.

### b) Fonction de comparaison

Écrire une fonction C prenant en argument des pointeurs vers deux instances du type obtenu à la question précédente, et retournant une valeur booléenne qui indique si les deux personnes concernées possèdent le même nom et le même prénom.

La comparaison doit tenir compte des caractères non alphabétiques, mais pas de la casse (majuscule ou minuscule) des lettres ; par exemple, les noms “le petit” et “Le Petit” sont considérés égaux, mais différents de “Lepetit”.

Il est permis de définir des fonctions auxiliaires de votre choix, mais pas de faire appel à des fonctions issues d’une bibliothèque.

---

## Résolution

### a) Type `personne`

```c
typedef struct
{
    char nom[21];
    char prenom[21];
} personne;
```

### b) Fonctions de comparaison

```c
int chaines_egales(char *s1, char *s2)
{
    for (; *s1 || *s2; s1++, s2++)
    {
        if (*s1 == *s2)
            continue;

        if (*s1 >= 'A' && *s1 <= 'Z' &&
            *s1 + 'a' - 'A' == *s2)
            continue;

        if (*s2 >= 'A' && *s2 <= 'Z' &&
            *s2 + 'a' - 'A' == *s1)
            continue;

        return 0;
    }

    return 1;
}

int personnes_egales(personne *p1, personne *p2)
{
    return chaines_egales(p1 -> nom, p2 -> nom) &&
           chaines_egales(p1 -> prenom, p2 -> prenom);
}
```
