# Exercice 1 — Structures et pointeurs

Source : [[info-syllabus-2026.pdf#page=220|chapitre 6, § 6.5, exercice 1]] (p. 210 pour (a), [[info-syllabus-2026.pdf#page=222|p. 212]] pour (b) et (c)).

## Énoncé

Déterminer ce qui sera affiché par chacun des trois fragments C. Les fragments sont indépendants.

## Résolution

### (a) Pré-incrémenter un pointeur dans un tableau

```c
int x[2] = { 0, 0 };
int *y;

y = x;
(++y)[0] = 1;
printf("%d %d\n", x[0], x[1]);
```

1. `y = x` fait pointer `y` vers `x[0]`.
2. `++y` le fait avancer vers `x[1]` et donne la **nouvelle** adresse.
3. L’indice `[0]` est relatif à cette adresse : `(++y)[0] = 1` écrit donc `1` dans `x[1]`. `x[0]` reste à `0`.

**Affichage :**

```text
0 1
```

### (b) Post-décrémenter un pointeur vers une variable isolée

```c
int a, b, *c;

a = 1;
b = 2;
c = &a;
a += *c;
c = &b;
*c-- = 3;
printf("%d %d\n", a, b);
```

1. Quand `c` vaut `&a`, `*c` vaut `1`. L’instruction `a += *c` donne `a = 2`.
2. Après `c = &b`, `c` pointe vers `b`. Dans `*c-- = 3`, le `--` postfixé est prioritaire sur `*` : l’expression se lit `*(c--) = 3`. L’ancienne adresse est celle de `b`, donc **l’écriture visée** est `b = 3`.
3. Mais le décrément calcule aussi un pointeur situé juste avant `b`. `b` est un objet isolé, traité pour ce calcul comme un tableau d’un seul élément : former un pointeur juste avant son début n’est pas autorisé, même si ce pointeur n’est jamais utilisé ensuite.

> [!warning] Aucun affichage n’est garanti en C standard
> La lecture qui ne tient compte que de l’écriture via l’ancienne adresse mène à `2 3`, mais le fragment original a un **comportement indéfini**. Si on remplace `*c-- = 3;` par `*c = 3;`, l’affichage est bien `2 3`.

### (c) Déréférencer un champ pointeur

```c
struct
{
    int val, *adr;
} x, *y;

x.adr = &x.val;
y = &x;
x.val = 41;
y -> val = 42;
printf("%d\n", *(y -> adr));
```

1. `x.adr = &x.val` enregistre l’**adresse** du champ `val`, pas sa valeur. À ce stade, il n’est pas nécessaire que `x.val` soit déjà initialisé : on prend son adresse sans le lire.
2. `y = &x` fait pointer `y` vers la même structure `x`.
3. `x.val` reçoit `41`, puis `y->val = 42` remplace cette valeur par `42` dans le **même** champ.
4. `y->adr` vaut toujours `&x.val`. En le déréférençant, `*(y->adr)` lit la valeur actuelle de `x.val`, soit `42`.

**Affichage :**

```text
42
```

Voir aussi : [[Rappel théorique TP9]] · [[TP9]].
