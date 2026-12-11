# Équilibre chimique et constante d'équilibre

## Avancement et minimisation de $G$

Une réaction $aA + bB \rightleftharpoons mM + nN$ part d'un état initial quelconque et évolue **irréversiblement** vers un état d'équilibre thermique ($T$ constante), mécanique ($P$ constante) et chimique (composition constante). Une réaction n'est réversible qu'au **voisinage** de l'équilibre.

L'avancement $\xi$ relie les quantités : $dn_i = \nu_i\,d\xi$. Le **potentiel chimique** de $i$ est

$$\mu_i = \left(\frac{\partial G}{\partial n_i}\right)_{T,P,n_{j\ne i}}$$

(grandeur molaire partielle). Pour une réaction chimique « pure » ($W_{utile} = 0$) :

$$dG = -SdT + VdP + \sum_i\mu_i\,dn_i = -SdT + VdP + \Delta_rG\,d\xi, \qquad \Delta_rG = \left(\frac{\partial G}{\partial\xi}\right)_{T,P} = \sum_i\nu_i\mu_i$$

À $T$ et $P$ constantes, $dG_{T,P} = \Delta_rG\,d\xi = -T\delta_iS \le 0$. $\Delta_rG$ est la **pente** de la courbe $G(\xi)$ :

- $\Delta_rG < 0$ : la réaction directe est spontanée ($d\xi > 0$) ;
- $\Delta_rG > 0$ : la réaction inverse est spontanée ($d\xi < 0$) ;
- $\Delta_rG = 0$ : **équilibre**, minimum de $G(\xi)$, $\xi = \xi_{éq}$.

**Ne pas confondre** $\Delta_rG$ (intensive, pente en un point, dépend de $\xi$) et $\Delta G = \int\Delta_rG\,d\xi$ (extensive, entre deux états).

$G(\xi)$ passe par un minimum strictement entre 0 et 1 à cause du terme de **mélange** : réactifs et produits mélangés ont une enthalpie libre plus basse que séparés. Plus $\Delta_rG^\circ$ est négatif, plus $\xi_{éq}$ est proche de 1 ; vers $\Delta_rG^\circ \approx -10$ kJ mol⁻¹, la réaction est déjà quasi totale. Le signe de $\Delta_rG^\circ$ interdit de passer de A pur à B pur, mais n'interdit pas une évolution partielle.

## $\Delta_rG$ dans un mélange de gaz parfaits

Avec $\mu_i = G_i = G^\circ_{i,T} + RT\ln p_i$ (voir [[Équations de Gibbs]]) :

$$\boxed{\Delta_rG = \Delta_rG^\circ + RT\ln Q} \qquad Q = \frac{p_M^{\,m}\,p_N^{\,n}}{p_A^{\,a}\,p_B^{\,b}}\ (p_i\ \text{en atm})$$

$Q$ est le **quotient de réaction**. Il se généralise aux concentrations ($[i]$ en mol L⁻¹) et aux activités.

## Constante d'équilibre

À l'équilibre, $\Delta_rG = 0$ et $Q = K$ :

$$\boxed{\Delta_rG^\circ = -RT\ln K \qquad K = \exp\left(-\frac{\Delta_rG^\circ}{RT}\right)}$$

- $K$ ne dépend **que de $T$** ;
- $K$ est **adimensionnelle** (les $p_i$ sont en fait $p_i/P^\circ$) ;
- $K_C = K_P\,(RT)^{-\Delta\nu_g}$ ;
- les mêmes relations valent pour $K_C$, $K_a$, $K_b$, $K_{PS}$... ;
- $\Delta_rG^\circ < 0 \Leftrightarrow K > 1$.

On détermine $K$ à partir des $\Delta_fG^\circ$ (ou de $\Delta H^\circ - T\Delta S^\circ$), par l'expérience (pressions ou concentrations à l'équilibre), ou, pour une réaction rédox, par la mesure de $\varepsilon^\circ$ d'une pile (voir [[Cellules électrochimiques et équation de Nernst]]).

## Prévoir le sens d'évolution

En combinant les deux relations :

$$\Delta_rG = RT\ln\frac{Q}{K}$$

| Comparaison | $\Delta_rG$ | Évolution |
| :-- | :-- | :-- |
| $Q < K$ | $< 0$ | sens direct (→) |
| $Q > K$ | $> 0$ | sens inverse (←) |
| $Q = K$ | $0$ | équilibre, $\xi = \xi_{éq}$ |

## Méthode type

1. Écrire la réaction équilibrée et $K$ (ou $Q$) avec les bons exposants.
2. Calculer $\Delta_rG^\circ_T$ ([[Calcul de l'enthalpie libre de réaction]]), puis $K = e^{-\Delta_rG^\circ/RT}$.
3. Si $T$ change, corriger $K$ avec [[Effet de la température - van't Hoff|van't Hoff]].
4. Tableau d'avancement, injecter les $p_i$ ou $[i]$ à l'équilibre dans $K$, résoudre en $\xi$.
5. Pour le sens, comparer $Q$ initial et $K$.

## Pièges

- $\Delta_rG^\circ$ prédit le sens **seulement** si tous les constituants sont dans leur état standard ; sinon c'est $\Delta_rG$.
- Les solides et liquides purs n'apparaissent pas dans $Q$ et $K$ (activité 1).
- $R = 8{,}314$ J mol⁻¹ K⁻¹ et $\Delta_rG^\circ$ en J mol⁻¹, pas en kJ.
