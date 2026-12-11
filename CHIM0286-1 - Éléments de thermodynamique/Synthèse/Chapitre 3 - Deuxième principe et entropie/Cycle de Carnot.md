# Cycle de Carnot

Machine hypothétique qui fonctionne entre deux réservoirs à $T_h$ et $T_c$ avec quatre évolutions **réversibles** d'un gaz parfait. Elle donne le rendement maximal de toute machine ditherme (voir [[Énoncés du deuxième principe]]).

## Les quatre étapes

| Étape | Évolution | $\Delta U$ | $W$ | $Q$ |
| :-- | :-- | :-- | :-- | :-- |
| 1 → 2 | détente isotherme réversible à $T_h$ | $0$ | $-nRT_h\ln\frac{V_2}{V_1}$ | $Q_h = nRT_h\ln\frac{V_2}{V_1} > 0$ |
| 2 → 3 | détente adiabatique réversible, $T_h \to T_c$ | $nC_V(T_c - T_h)$ | $= \Delta U$ | $0$ |
| 3 → 4 | compression isotherme réversible à $T_c$ | $0$ | $-nRT_c\ln\frac{V_4}{V_3}$ | $Q_c = nRT_c\ln\frac{V_4}{V_3} < 0$ |
| 4 → 1 | compression adiabatique réversible, $T_c \to T_h$ | $nC_V(T_h - T_c)$ | $= \Delta U$ | $0$ |

Les travaux des deux adiabatiques se compensent. Sur le cycle, $\Delta U = W + Q_h + Q_c = 0$ et

$$W = -nR\left(T_h\ln\frac{V_2}{V_1} + T_c\ln\frac{V_4}{V_3}\right)$$

## Calcul du rendement

Les adiabatiques réversibles donnent $T_hV_2^{\gamma-1} = T_cV_3^{\gamma-1}$ et $T_hV_1^{\gamma-1} = T_cV_4^{\gamma-1}$, d'où

$$\frac{V_2}{V_1} = \frac{V_3}{V_4} \qquad\Rightarrow\qquad \frac{Q_h}{T_h} + \frac{Q_c}{T_c} = 0$$

et le rendement de Carnot :

$$\boxed{\eta_{Carnot} = \frac{-W}{Q_h} = 1 - \frac{T_c}{T_h}}$$

C'est le **maximum théorique**. Il augmente si $T_h$ augmente ou si $T_c$ diminue. Pour une machine réelle, $\eta_{réel} < \eta_{Carnot}$.

## Diagramme P-V

Le travail fourni par le gaz est l'aire sous 1-2-3 ; le travail reçu est l'aire sous 3-4-1. Le travail net est donc $W = -(\text{aire du cycle } 1\text{-}2\text{-}3\text{-}4)$, négatif car le cycle est parcouru dans le sens horaire.

## Diagramme T-S

Puisque $\delta Q_{rév} = T\,dS$, la chaleur échangée lors d'une évolution réversible est l'**aire sous la courbe** $T = f(S)$, comme le travail est l'aire sous $P = f(V)$. Pour une isotherme réversible, $Q_{rév} = T\Delta S$.

Dans ce diagramme, le cycle de Carnot est un **rectangle** : deux isothermes horizontales ($T_h$, $T_c$) et deux adiabatiques réversibles verticales (isentropiques, $S$ constant).

$$Q_h = T_h(S_2 - S_1), \qquad Q_c = T_c(S_1 - S_2), \qquad W = -(Q_h + Q_c) = -(T_h - T_c)(S_2 - S_1) < 0$$

et on retrouve $\eta = 1 - T_c/T_h$ immédiatement.

## Généralisation : vers l'entropie

Tout cycle réversible peut être découpé en une infinité de petits cycles de Carnot. Chacun vérifie $\sum Q_{rév,i}/T_i = 0$, d'où, à la limite et **pour toute substance** (pas seulement un gaz parfait) :

$$\oint \frac{\delta Q_{rév}}{T} = 0$$

C'est ce résultat qui définit l'[[Entropie]].

## Pièges

- Les températures sont en **kelvins**.
- $Q_c$ est négatif avec la convention du cours : ne pas écrire $\eta = 1 - Q_c/Q_h$ sans valeur absolue.
- Le cycle inversé (parcouru dans l'autre sens) est un réfrigérateur ou une pompe à chaleur : voir [[Réfrigérateurs et pompes à chaleur]].
