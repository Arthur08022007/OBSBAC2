# Exercice 3 — Modifier un pointeur via son adresse

Source : [[info-syllabus-2026.pdf#page=222|chapitre 6, § 6.5, exercice 3]] (p. 212–213, examen de juin 2019).

## Énoncé

Déterminer l’affichage du fragment suivant et justifier la réponse.

```c
int t[2] = { 1, 2 };
int *a, **b;

a = t + *t;
b = &a;

printf("%d\n", *--*b);
```

## Résolution

Dans les schémas, une flèche pleine part d’une case qui contient une adresse et arrive sur l’objet qu’elle désigne. La flèche en pointillés de la dernière étape indique une lecture, pas un pointeur supplémentaire.

### 1. `a = t + *t` : faire pointer `a` vers `t[1]`

`*t` désigne `t[0]`, qui vaut `1`. Le calcul `t + 1` donne donc `&t[1]` : `a` pointe vers le deuxième entier du tableau. `b` n’est pas encore initialisé.

```mermaid
flowchart LR
    B["b : non initialisé"]
    A["a : &amp;t[1]"]
    subgraph T["tableau t"]
        direction TB
        T0["t[0] : 1"]
        T1["t[1] : 2"]
    end
    A --> T1
```

### 2. `b = &a` : faire pointer `b` vers `a`

`b` pointe vers la **variable pointeur `a`**, pas directement vers le tableau. L’expression `*b` désigne donc `a` et permet de la modifier.

```mermaid
flowchart LR
    B["b : &amp;a"] --> A["a : &amp;t[1]"]
    subgraph T["tableau t"]
        direction TB
        T0["t[0] : 1"]
        T1["t[1] : 2"]
    end
    A --> T1
```

### 3. `--(*b)` : faire reculer `a` d’une case

`*--*b` se lit `*(--(*b))`. Le pré-décrément s’applique à `*b`, c’est-à-dire à `a`. La flèche qui part de `a` pointe maintenant vers `t[0]` au lieu de `t[1]`. Celle qui part de `b` ne bouge pas.

```mermaid
flowchart LR
    B["b : &amp;a"] --> A["a : &amp;t[0]"]
    subgraph T["tableau t"]
        direction TB
        T0["t[0] : 1"]
        T1["t[1] : 2"]
    end
    A --> T0
```

### 4. `*(--(*b))` : lire la valeur à la nouvelle adresse

Le `*` extérieur déréférence la nouvelle adresse, `&t[0]`, et lit `1`. C’est cette valeur que reçoit `printf`. Aucun pointeur ni entier du tableau n’est modifié par cette lecture.

```mermaid
flowchart LR
    B["b : &amp;a"] --> A["a : &amp;t[0]"]
    subgraph T["tableau t"]
        direction TB
        T0["t[0] : 1"]
        T1["t[1] : 2"]
    end
    A --> T0
    T0 -. valeur lue .-> P["printf : 1"]
```

**Affichage :**

```text
1
```

Dans l’[[Résolution exercice 2 chapitre 6|exercice 2]], `++c` déplace le pointeur vers un autre élément de `b`. Ici, `--(*b)` laisse `b` en place et déplace le pointeur `a` que `b` désigne.

Voir aussi : [[Rappel théorique TP9]] · [[TP9]].
