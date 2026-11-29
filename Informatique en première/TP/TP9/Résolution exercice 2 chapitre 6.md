# Exercice 2 — Tableau de pointeurs

Source : [[info-syllabus-2026.pdf#page=222|chapitre 6, § 6.5, exercice 2]] (p. 212, examen de janvier 2019).

## Énoncé

Déterminer l’affichage du fragment suivant et justifier la réponse.

```c
int a[] = { 1, 0 };
int *b[2];
int **c;

b[*a] = a + 1;
c = b;

printf("%d\n", **++c);
```

## Résolution

Dans les schémas, une flèche pleine relie un pointeur à l’objet dont il contient l’adresse. La flèche en pointillés indique la valeur lue par `printf`.

### 1. `b[*a] = a + 1` : ranger une adresse dans `b[1]`

`*a` vaut `a[0]`, soit `1` : la case à remplir est donc `b[1]`. On y range `a + 1`, c’est-à-dire l’adresse `&a[1]`, **pas** l’entier `0` qui s’y trouve.

```mermaid
flowchart LR
    C["c : non initialisé"]
    subgraph B["tableau b"]
        direction TB
        B0["b[0] : non initialisé"]
        B1["b[1] : &amp;a[1]"]
    end
    subgraph A["tableau a"]
        direction TB
        A0["a[0] : 1"]
        A1["a[1] : 0"]
    end
    B1 --> A1
```

### 2. `c = b` : faire pointer `c` vers `b[0]`

Dans cette expression, le tableau `b` se convertit en pointeur vers son premier élément. `c` reçoit donc `&b[0]`, de type `int **`. Prendre l’adresse de `b[0]` ne lit pas son contenu non initialisé.

```mermaid
flowchart LR
    C["c : &amp;b[0]"]
    subgraph B["tableau b"]
        direction TB
        B0["b[0] : non initialisé"]
        B1["b[1] : &amp;a[1]"]
    end
    subgraph A["tableau a"]
        direction TB
        A0["a[0] : 1"]
        A1["a[1] : 0"]
    end
    C --> B0
    B1 --> A1
```

### 3. `++c` : déplacer `c` vers `b[1]`

`**++c` se lit `*(*(++c))`. Le pré-incrément a lieu avant les deux déréférencements : `c` avance d’une case dans `b` et vaut désormais `&b[1]`. La case `b[0]` n’est jamais lue.

```mermaid
flowchart LR
    C["c : &amp;b[1]"]
    subgraph B["tableau b"]
        direction TB
        B0["b[0] : non initialisé"]
        B1["b[1] : &amp;a[1]"]
    end
    subgraph A["tableau a"]
        direction TB
        A0["a[0] : 1"]
        A1["a[1] : 0"]
    end
    C --> B1
    B1 --> A1
```

### 4. `*(*(++c))` : suivre les deux flèches

Une fois `c` avancé, le premier `*` lit `b[1]` et récupère `&a[1]`. Le second `*` lit l’entier à cette adresse, soit `0`. Les deux déréférencements ne déplacent plus `c`.

```mermaid
flowchart LR
    C["c : &amp;b[1]"]
    subgraph B["tableau b"]
        direction TB
        B0["b[0] : non initialisé"]
        B1["b[1] : &amp;a[1]"]
    end
    subgraph A["tableau a"]
        direction TB
        A0["a[0] : 1"]
        A1["a[1] : 0"]
    end
    C --> B1
    B1 --> A1
    A1 -. valeur lue .-> P["printf : 0"]
```

**Affichage :**

```text
0
```

Voir aussi : [[Rappel théorique TP9]] · [[TP9]].
