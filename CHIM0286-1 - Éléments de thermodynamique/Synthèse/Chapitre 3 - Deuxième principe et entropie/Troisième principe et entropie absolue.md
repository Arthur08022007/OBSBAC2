# Troisième principe et entropie absolue

## Énoncé

Contrairement à $U$ et $H$, qui ne sont connues qu'à une constante près, l'entropie possède une **valeur absolue** :

> L'entropie d'un corps pur cristallin parfait est nulle à 0 K ($\Omega = 1$).

## Entropie absolue d'un corps pur à $T$

Par un chauffage réversible à pression constante, $\delta Q_{rév} = dH = nC_PdT$, donc

$$S_T = \int_0^T \frac{nC_P}{T}\,dT$$

Il faut connaître $C_P(T)$ : un polynôme $C_P = a + bT + cT^2 + dT^3$ (cas du glucose), ou, pour la plupart des solides près de 0 K, l'**approximation de Debye** $C_P = aT^3$. Graphiquement, $S_T$ est l'aire sous la courbe $C_P/T$ en fonction de $T$.

S'il y a des changements de phase entre 0 et $T$, on ajoute les entropies de transition :

$$S_T = \int_0^{T_{fus}}\frac{nC_P(s)}{T}dT + \frac{n\Delta_{fus}H}{T_{fus}} + \int_{T_{fus}}^{T_{éb}}\frac{nC_P(\ell)}{T}dT + \frac{n\Delta_{vap}H}{T_{éb}} + \int_{T_{éb}}^{T}\frac{nC_P(g)}{T}dT$$

L'entropie dépend de $T$ **et** de $P$. Les tables donnent l'**entropie molaire standard** $S^\circ_{298}$ (J mol⁻¹ K⁻¹), à 1 atm et 298 K. Contrairement à $\Delta_fH^\circ$, l'entropie standard d'un corps simple n'est **pas** nulle.

## Entropie standard de réaction

Pour une réaction $\sum_i \nu_iA_i = 0$ (réactifs $\nu_i < 0$, produits $\nu_i > 0$), réactifs et produits purs, séparés, chacun dans son état standard, à $T$ constante :

$$\Delta_rS^\circ_T = \sum_i \nu_i\,S^\circ_{T,i}$$

Règle qualitative : $\Delta_rS^\circ > 0$ si $\Delta\nu_g = \sum\nu_i(g) > 0$ (la réaction produit du gaz, le désordre augmente).

### Exemples à 298 K

| Réaction | $\Delta_rS^\circ_{298}$ (J mol⁻¹ K⁻¹) | $\Delta\nu_g$ |
| :-- | :-- | :-- |
| $\text{CaCO}_3(s) \to \text{CaO}(s) + \text{CO}_2(g)$ | $(40 + 214) - 93 = +161$ | $+1$ |
| $\text{C} + \text{O}_2(g) \to \text{CO}_2(g)$ | $214 - (6 + 205) = +3$ | $0$ |
| $\text{Ca}(s) + \tfrac12\text{O}_2(g) \to \text{CaO}(s)$ | $40 - (42 + \tfrac12\cdot205) = -104{,}5$ | $-\tfrac12$ |

## Variation avec la température

Si $\Delta_rC_P^\circ = \sum\nu_iC_{P,i}^\circ$ est connu,

$$\Delta_rS^\circ_T = \Delta_rS^\circ_{298} + \int_{298}^{T}\frac{\Delta_rC_P^\circ}{T}\,dT$$

C'est l'analogue de la loi de Kirchhoff pour $\Delta_rH^\circ$ ; on s'en sert pour $\Delta_rG^\circ_T$ au chapitre 4 (voir [[Calcul de l'enthalpie libre de réaction]]).
