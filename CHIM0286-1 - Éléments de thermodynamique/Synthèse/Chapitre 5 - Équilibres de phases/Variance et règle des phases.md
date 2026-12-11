# Variance et règle des phases

## Variance

La **variance** $v$ (ou nombre de degrés de liberté) est le nombre de variables **intensives** indépendantes qu'il faut fixer pour définir complètement l'état thermodynamique d'un système à l'équilibre. Ce sont les variables, parmi $T$, $P$ et les fractions molaires $x_i$ dans chaque phase, que l'on peut choisir arbitrairement, les autres étant alors automatiquement fixées.

La variance ne dit rien des quantités (masse, proportion de chaque phase) : seulement de l'état intensif.

## Règle des phases de Gibbs

$$\boxed{v = C_{ind} + 2 - \varphi}$$

- $\varphi$ : nombre de **phases** (il peut y avoir plusieurs phases solides ou plusieurs phases liquides non miscibles) ;
- $C_{ind}$ : nombre de **constituants indépendants**. Si $N$ constituants sont présents, liés par $k$ équilibres chimiques indépendants et $r$ conditions supplémentaires (stœchiométrie imposée, électroneutralité...) :

$$C_{ind} = N - k - r$$

- le « 2 » correspond à $T$ et $P$.

## Corps pur ($C_{ind} = 1$)

| Phases | $v$ | Dans le diagramme P-T |
| :-- | :-- | :-- |
| 1 (solide, liquide ou gaz) | 2 | une **surface** : $T$ et $P$ libres |
| 2 en équilibre (L-V, S-L, S-V) | 1 | une **courbe** : fixer $T$ impose $P_{sat}$ |
| 3 (point triple) | 0 | un **point** : eau, $T = 0{,}01\,°C$, $P = 0{,}61$ kPa |

Pour un mélange liquide-vapeur d'un corps pur, la « qualité » (proportion de vapeur) n'est pas fixée par la variance, car ce n'est pas une variable intensive au sens de la règle.

## Mélange binaire ($C_{ind} = 2$)

- Liquide-vapeur : $v = 2 + 2 - 2 = 2$. Les 6 variables intensives $T, P, x_{1\ell}, x_{2\ell}, x_{1V}, x_{2V}$ sont liées par 4 relations ($x_{1\ell} + x_{2\ell} = 1$, $x_{1V} + x_{2V} = 1$, $\mu_{1\ell} = \mu_{1V}$, $\mu_{2\ell} = \mu_{2V}$). En choisissant $T$ et $P$, les compositions sont fixées : $x_{2\ell} = f(T,P)$ et $x_{2V} = g(T,P)$.
- On représente donc les binaires à $P$ fixée (diagramme **isobare**) ou à $T$ fixée (diagramme **isotherme**), voir [[Équilibres liquide-vapeur des mélanges binaires]].

## Piège

Dans un diagramme binaire isobare, on a déjà fixé $P$ : la variance « restante » vaut $v - 1$. Au point eutectique (trois phases), $v = 2 + 2 - 3 = 1$, donc $0$ à $P$ fixée : la température de l'eutectique est fixe.
