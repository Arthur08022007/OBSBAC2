# Calcul de l'enthalpie libre de réaction

## $\Delta G$ est extensive et liée à l'écriture

$\Delta G$ dépend de la façon d'écrire la réaction :

$$\text{C}(gr) + \tfrac12\text{O}_2(g) \to \text{CO}(g) \;:\; \Delta G_1 \qquad 2\text{C}(gr) + \text{O}_2(g) \to 2\text{CO}(g) \;:\; 2\Delta G_1 \qquad \text{CO}(g) \to \text{C}(gr) + \tfrac12\text{O}_2(g) \;:\; -\Delta G_1$$

## Enthalpie libre de réaction $\Delta_rG$

Pour $aA + bB \to mM + nN$, avec l'avancement $\xi$ :

$$\Delta_rG_{T,P} = \left(\frac{\partial G}{\partial\xi}\right)_{T,P} = \sum_i\nu_iG_i \qquad (\text{J mol}^{-1},\ \text{intensive, pour une mole de réaction})$$

$$\Delta_rG_{T,P} = \Delta_rH_{T,P} - T\Delta_rS_{T,P}$$

**Conditions standard** : $\Delta_rG^\circ_T$ correspond à la transformation complète et stœchiométrique, à $T$ ($T_f = T_i$), des réactifs isolés dans leur état standard (1 atm ou 1 mol L⁻¹) en produits isolés dans leur état standard.

$$\Delta_rG^\circ_T = \sum_i\nu_iG^\circ_{i,T} = \Delta_rH^\circ_T - T\Delta_rS^\circ_T$$

## Méthode 1 : à partir de $\Delta_fH^\circ$ et $S^\circ$

1. Tables à 298 K : $\Delta_rH^\circ_{298} = \sum\nu_i\Delta_fH^\circ_{i,298}$ et $\Delta_rS^\circ_{298} = \sum\nu_iS^\circ_{i,298}$.
2. Si $T \ne 298$ K, corriger avec $\Delta_rC_P^\circ = \sum\nu_iC_{P,i}^\circ$ (Kirchhoff) :

$$\Delta_rH^\circ_T = \Delta_rH^\circ_{298} + \int_{298}^T\Delta_rC_P^\circ\,dT \qquad \Delta_rS^\circ_T = \Delta_rS^\circ_{298} + \int_{298}^T\frac{\Delta_rC_P^\circ}{T}\,dT$$

3. $\Delta_rG^\circ_T = \Delta_rH^\circ_T - T\Delta_rS^\circ_T$.

Rappel : $\Delta_rU^\circ = \Delta_rH^\circ - RT\Delta\nu_g$.

## Méthode 2 : à partir de $\Delta_fG^\circ$ (cycle de Hess)

$\Delta_fG^\circ_T$ d'un composé est le $\Delta_rG^\circ_T$ de la formation d'une mole de ce composé pur, dans son état standard, à partir de ses éléments pris dans leur **état standard de référence** (état d'agrégation le plus stable à $P^\circ$ et $T$).

- Par convention, $\Delta_fG^\circ = 0$ pour un corps simple dans son état de référence, à toute $T$ (O₂(g), C(graphite)...).
- Un corps simple qui n'est pas dans son état de référence (O₃, C diamant) a $\Delta_fG^\circ \ne 0$.
- Les tables donnent $\Delta_fG^\circ_{298} = \Delta_fH^\circ_{298} - 298\,\Delta_fS^\circ_{298}$.

$$\Delta_rG^\circ_{298} = \sum_i\nu_i\,\Delta_fG^\circ_{i,298}$$

## Stabilité d'un composé

- $\Delta_fG^\circ_T < 0$ : composé thermodynamiquement **stable** à $T$ (sa formation est spontanée).
- $\Delta_fG^\circ_T > 0$ : composé thermodynamiquement **instable** à $T$.

## Exemples

- **Vaporisation de l'eau** : $\Delta_{vap}H^\circ \approx 44$ kJ mol⁻¹ à 298 K. À 373 K, $\Delta_{vap}G^\circ_{373} = 0$ (équilibre), d'où $\Delta_{vap}S^\circ_{373} = \Delta_{vap}H^\circ_{373}/373$. Au-dessus de 373 K, $\Delta_{vap}G^\circ < 0$ ; en dessous, la vaporisation sous 1 atm est impossible.
- $\text{N}_2(g) + \text{O}_2(g) \to 2\text{NO}(g)$ à 298 K : $\Delta_rG^\circ_{298} = 2\Delta_fG^\circ(\text{NO}) - 0 - 0 = +41{,}4$ kcal mol⁻¹ $> 0$. La réaction est impossible dans les conditions standard (l'inverse est spontanée), mais elle pourrait l'être dans d'autres conditions : il faut alors calculer $\Delta_rG$ et non $\Delta_rG^\circ$.
- $\text{N}_2(g) + 3\text{H}_2(g) \to 2\text{NH}_3(g)$ à 298 K : $\Delta_rG^\circ_{298} < 0$, spontanée dans le sens indiqué.

## Pièges

- Unités : $\Delta H$ en kJ, $\Delta S$ en J K⁻¹. Convertir avant de calculer $\Delta H - T\Delta S$.
- Ne pas oublier les coefficients stœchiométriques et le signe des $\nu_i$ des réactifs.
