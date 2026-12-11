# Équations de Gibbs

## Équation fondamentale

On combine les deux principes pour une transformation élémentaire réelle (irréversible) :

- 1er principe : $dU = \delta Q + \delta W_{utile} - P_{ext}dV$ ;
- 2e principe : $dS = \delta_eS + \delta_iS$ avec $\delta_eS = \delta Q/T$, donc $\delta Q = TdS - T\delta_iS$.

$$\boxed{dU = TdS - T\delta_iS + \delta W_{utile} - P_{ext}dV}$$

## Les quatre fonctions d'état

$$H = U + PV \qquad G = H - TS \quad(\text{enthalpie libre}) \qquad A = U - TS \quad(\text{énergie libre})$$

Pour une transformation mécaniquement réversible ($P_{syst} = P_{ext}$) :

$$\begin{aligned}
dU &= TdS - PdV + (\delta W_{utile} - T\delta_iS) \\
dH &= TdS + VdP + (\delta W_{utile} - T\delta_iS) \\
dG &= -SdT + VdP + (\delta W_{utile} - T\delta_iS) \\
dA &= -SdT - PdV + (\delta W_{utile} - T\delta_iS)
\end{aligned}$$

Le terme entre parenthèses porte l'irréversibilité chimique et le travail utile.

- **Réaction chimique « pure »** ($W_{utile} = 0$) : il reste $-T\delta_iS$, par exemple $dG = -SdT + VdP - T\delta_iS$.
- **Transformation totalement réversible ou système à l'équilibre** (déplacement réversible d'un équilibre) :

$$dU = TdS - PdV \qquad dH = TdS + VdP \qquad dG = -SdT + VdP \qquad dA = -SdT - PdV$$

## Sens physique des dérivées partielles

Comme $dG = -SdT + VdP$ et $G = f(T,P)$ :

$$\left(\frac{\partial G}{\partial T}\right)_P = -S < 0 \qquad \left(\frac{\partial G}{\partial P}\right)_T = V > 0$$

$G$ diminue toujours quand $T$ augmente (à $P$ constante) et augmente toujours avec $P$ (à $T$ constante). De même, $dU = TdS - PdV$ donne

$$\left(\frac{\partial U}{\partial S}\right)_V = T \qquad \left(\frac{\partial U}{\partial V}\right)_S = -P$$

Ces relations expriment les dérivées des fonctions d'état en grandeurs facilement mesurables. Elles servent au [[Chapitre 5 - Équilibres de phases|chapitre 5]] pour la stabilité des phases et l'[[Équation de Clapeyron]].

## Enthalpie libre et pression

À $T$ constante, $dG = VdP$.

- **Solides et liquides** : $V$ est petit et quasi constant, la pression n'a pratiquement pas d'effet sur $G$.
- **Gaz parfait** : $V = nRT/P$, donc

$$\Delta G = nRT\ln\frac{P_2}{P_1}$$

En prenant $P_1 = P^\circ = 1$ atm (état standard) :

$$G_{T,P} = G^\circ_T + nRT\ln\frac{P}{P^\circ} \qquad\text{soit, par mole,}\qquad G_{T,P} = G^\circ_T + RT\ln P \quad (P \text{ en atm})$$

Pour un **mélange de gaz parfaits**, chaque constituant contribue avec sa pression partielle $p_i$ :

$$G = \sum_i n_iG_i, \qquad G_i = G^\circ_{i,T} + RT\ln p_i$$

où $G^\circ_{i,T}$ est l'enthalpie libre molaire standard du gaz $i$ pur à $T$. C'est la base de [[Équilibre chimique et constante d'équilibre]].
