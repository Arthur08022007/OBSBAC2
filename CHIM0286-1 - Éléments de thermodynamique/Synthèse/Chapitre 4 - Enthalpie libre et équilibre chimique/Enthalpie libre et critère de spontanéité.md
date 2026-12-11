# Enthalpie libre et critère de spontanéité

## Pourquoi une nouvelle fonction

Le critère $\Delta S_{univers} = \Delta S_{syst} + \Delta S_{ext} \ge 0$ demande de connaître l'extérieur. On cherche une fonction d'état du **système seul** qui donne la même information.

Hypothèses : système fermé, évolution à $T$ et $P$ constantes (réversibilité mécanique et thermique avec l'extérieur), réaction chimique irréversible, pas de travail utile ($W_{utile} = 0$, seulement du travail $PdV$).

La chaleur échangée vaut $\delta Q_P = dH_{syst}$, donc le thermostat extérieur a $dS_{ext} = -dH_{syst}/T$ et

$$dS_{univers} = dS_{syst} - \frac{dH_{syst}}{T} \ge 0 \quad\Longleftrightarrow\quad dH_{syst} - T\,dS_{syst} \le 0$$

## Définition

$$\boxed{G = H - TS}$$

$G$ est une fonction d'état **extensive**, $G = f(T,P)$ pour un corps pur et $G = f(T,P,\xi)$ pour un mélange réactionnel. À $T$ constante, $dG = dH - TdS$, d'où le critère :

$$\boxed{dG_{T,P} \le 0} \qquad \begin{cases} < 0 & \text{évolution spontanée à } T, P \text{ constantes} \\ = 0 & \text{équilibre} \end{cases}$$

Pour une transformation finie, $\Delta G_{T,P} = \Delta H - T\Delta S \le 0$, où $\Delta G$, $\Delta H$, $\Delta S$ se rapportent tous au **système**.

| Univers (isolé) | Système fermé à $T$, $P$ | Conclusion |
| :-- | :-- | :-- |
| $\Delta S_{univers} > 0$ | $\Delta G_{syst} < 0$ | spontanée |
| $\Delta S_{univers} = 0$ | $\Delta G_{syst} = 0$ | équilibre, réversible |
| $\Delta S_{univers} < 0$ | $\Delta G_{syst} > 0$ | non spontanée ; possible seulement si on fournit un travail utile (électrolyse) |

## Prévoir le signe de $\Delta G = \Delta H - T\Delta S$

En général, à basse $T$ c'est le signe de $\Delta H$ qui domine, à haute $T$ celui de $-\Delta S$.

| $\Delta H$ | $\Delta S$ | $\Delta G$ | Exemple |
| :-- | :-- | :-- | :-- |
| $< 0$ (exo) | $> 0$ | toujours $< 0$ : spontanée à toute $T$ | $2\text{H}_2\text{O}_2(\ell) \to 2\text{H}_2\text{O}(\ell) + \text{O}_2(g)$ |
| $> 0$ (endo) | $< 0$ | toujours $> 0$ : jamais spontanée | $3\text{O}_2(g) \to 2\text{O}_3(g)$ |
| $> 0$ | $> 0$ | $< 0$ seulement à **haute** $T$ | vaporisation, fusion |
| $< 0$ | $< 0$ | $< 0$ seulement à **basse** $T$ | solidification, condensation |

Dans les deux derniers cas, la température d'inversion est celle où $\Delta G = 0$ :

$$T^* = \frac{\Delta H}{\Delta S}$$

### Exemple : vaporisation de l'eau sous 1 atm

$\text{H}_2\text{O}(\ell, 1\,\text{atm}) \to \text{H}_2\text{O}(g, 1\,\text{atm})$, avec $\Delta H > 0$ et $\Delta S > 0$ :

- $T < T_{éb} = 373$ K : $\Delta G > 0$, impossible ;
- $T = T_{éb}$ : $\Delta G = 0$, équilibre réversible, la tension de vapeur vaut 1 atm ;
- $T > T_{éb}$ : $\Delta G < 0$, spontanée.

Donc $T_{éb,normale} = \Delta_{vap}H^\circ/\Delta_{vap}S^\circ$. De même, $T_{fus,normale} = \Delta_{fus}H^\circ/\Delta_{fus}S^\circ$ pour la solidification ($\Delta H < 0$, $\Delta S < 0$).

**Attention** : « impossible sous 1 atm à 298 K » ne veut pas dire que l'eau ne s'évapore pas à 298 K. L'équilibre $\text{H}_2\text{O}(\ell) \rightleftharpoons \text{H}_2\text{O}(g, 0{,}03\,\text{atm})$ existe : la tension de vapeur de l'eau à 298 K est 0,03 atm.

## Pièges

- Le critère $dG \le 0$ ne vaut qu'à **$T$ et $P$ constantes** et **sans travail utile**. Avec un travail utile, voir [[Enthalpie libre et travail utile]].
- Thermodynamiquement spontané ne veut pas dire rapide : la cinétique peut bloquer la réaction.
- Le signe de $\Delta_rG^\circ$ ne dit que ce qui se passe dans les conditions **standard** ; c'est $\Delta_rG$ qui décide dans des conditions quelconques (voir [[Équilibre chimique et constante d'équilibre]]).
