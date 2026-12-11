# Équilibres liquide-vapeur des mélanges binaires

Mélange de deux constituants A1 et A2 ; on suppose A2 le **plus volatil** ($P_2^* > P_1^*$, $T_2^* < T_1^*$). La variance vaut 2 (voir [[Variance et règle des phases]]) : on trace des diagrammes à $T$ fixée (isothermes) ou à $P$ fixée (isobares).

## Loi de Raoult

À l'équilibre, $\mu_{i\ell} = \mu_{iV}$ avec une solution idéale et une vapeur parfaite :

$$\mu^\circ_{i\ell}(T) + RT\ln x_{i\ell} = \mu^\circ_{iV}(T) + RT\ln\frac{P_i}{P^\circ}$$

Pour $A_i$ pur ($x_{i\ell} = 1$), la pression vaut la pression de vapeur saturante $P_i^*$. En soustrayant :

$$\boxed{P_i = x_{i\ell}\,P_i^*} \quad (\text{Raoult})$$

Combinée à la loi de **Dalton** $P_i = x_{iV}\,P$, avec $P = \sum P_i$.

## Diagramme isotherme (P en fonction de la composition)

**Courbe d'ébullition** (composition du liquide), une **droite** :

$$P = x_{1\ell}P_1^* + x_{2\ell}P_2^* = P_1^* + x_{2\ell}(P_2^* - P_1^*)$$

**Courbe de rosée** (composition de la vapeur), par Dalton + Raoult, $x_{2V} = x_{2\ell}\,P_2^*/P$ :

$$x_{2V} = \frac{P_2^*}{P}\cdot\frac{P - P_1^*}{P_2^* - P_1^*} \qquad\Longleftrightarrow\qquad \frac{1}{P} = \frac{x_{1V}}{P_1^*} + \frac{x_{2V}}{P_2^*}$$

Le liquide est stable **au-dessus** de la courbe d'ébullition (haute pression), la vapeur **en dessous** de la courbe de rosée, le fuseau entre les deux est la zone diphasique.

## Diagramme isobare (T en fonction de la composition)

Il est en général fourni par l'expérience. Les domaines sont **inversés** par rapport à l'isotherme : la vapeur est en haut (haute $T$), le liquide en bas. La courbe d'ébullition (bas du fuseau) donne la composition du liquide, la courbe de rosée (haut du fuseau) celle de la vapeur.

## Règle essentielle

> La vapeur est toujours plus riche que le liquide en constituant le **plus volatil**.

Une **conode** (segment horizontal dans le fuseau) relie le liquide et la vapeur en équilibre ; leurs quantités se lisent avec le [[Théorème des moments chimiques]].

## Distillation

En chauffant un liquide de composition $x_0$ (isobare) : à la courbe d'ébullition apparaît une vapeur plus riche en A2 ; on la condense, on la revaporise, etc. Chaque cycle vaporisation-condensation est un **plateau théorique**. Une colonne de distillation (labo ou industrie) enchaîne ces plateaux : le distillat s'enrichit en constituant le plus volatil, le résidu en le moins volatil.

## Écarts à l'idéalité

Pour une solution réelle, $\mu_i = \mu_i^\circ(T) + RT\ln a_i$ (**activité**). Les diagrammes peuvent présenter un **azéotrope** : un extremum commun aux courbes de rosée et d'ébullition, où liquide et vapeur ont la même composition. Un mélange azéotropique bout comme un corps pur et ne peut pas être séparé par distillation simple (exemple classique : eau-éthanol à 95,6 % massique).

## Pièges

- Ne pas confondre $x_{i\ell}$ (liquide) et $x_{iV}$ (vapeur) ; préciser toujours la phase.
- Dans l'isotherme, la courbe d'ébullition est au-dessus ; dans l'isobare, elle est en dessous.
