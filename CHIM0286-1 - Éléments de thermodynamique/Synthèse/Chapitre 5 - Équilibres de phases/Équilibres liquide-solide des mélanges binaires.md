# Équilibres liquide-solide des mélanges binaires

La pression n'a presque pas d'influence sur les phases condensées : on ne trace que des diagrammes **isobares** (à $P_{atm}$), en $T$ en fonction du titre (molaire $x_i$ ou massique $m_2/(m_1 + m_2)$). On les obtient expérimentalement par des **courbes de refroidissement** (cassures et paliers de $T(t)$).

## Courbes

- **Liquidus** $T = f(x_2)$ : début de solidification d'un mélange liquide qu'on refroidit ; donne la composition $x_2$ du liquide.
- **Solidus** $T = g(x_2^s)$ : début de fusion d'un mélange solide qu'on chauffe ; donne la composition $x_2^s$ du solide.

Entre les deux, liquide et solide coexistent ; leurs masses se lisent avec le [[Théorème des moments chimiques]].

## Miscibilité totale à l'état solide, solutions idéales (ex. Au-Ag)

Le diagramme est un **fuseau** entre $T_{fus,1}$ et $T_{fus,2}$, comme un diagramme L-V isobare (le solide joue le rôle du liquide, le liquide celui de la vapeur).

Solution solide idéale : $\mu_i^s = \mu_i^{\circ s}(T) + RT\ln x_i^s$. À l'équilibre $\mu_i^s = \mu_i^\ell$, ce qui revient à un équilibre $A_i(s) \rightleftharpoons A_i(\ell)$ de constante $K = x_i/x_i^s$ et d'enthalpie $\Delta_{fus}H_i^\circ$. En intégrant [[Effet de la température - van't Hoff|van't Hoff]] entre le corps pur ($x_i = x_i^s = 1$ à $T_{fus,i}$) et $T$ :

$$\ln\frac{x_i}{x_i^s} = \frac{\Delta_{fus}H_i^\circ}{R}\left(\frac{1}{T_{fus,i}} - \frac{1}{T}\right)$$

Pour un binaire, ce sont deux **équations implicites** :

$$\ln\frac{x_2}{x_2^s} = \frac{\Delta_{fus}H_2^\circ}{R}\left(\frac{1}{T_{fus,2}} - \frac{1}{T}\right) \qquad \ln\frac{1 - x_2}{1 - x_2^s} = \frac{\Delta_{fus}H_1^\circ}{R}\left(\frac{1}{T_{fus,1}} - \frac{1}{T}\right)$$

On se donne $T$ et on résout pour $x_2$ (liquidus) et $x_2^s$ (solidus). La même démarche vaut pour l'équilibre L-V.

## Miscibilité totale, solutions non idéales (ex. Au-Cu)

On remplace $x_i^s$ par l'activité $a_i^s$. Le fuseau peut présenter un **extremum**, analogue d'un azéotrope dans les diagrammes L-V.

## Immiscibilité totale à l'état solide : eutectique (ex. Au-Tl)

Les phases solides sont **A pur et B pur** (solides hétéromorphes) : $x_i^s = 1$, et le liquidus de chaque côté vaut

$$\ln x_i = \frac{\Delta_{fus}H_i^\circ}{R}\left(\frac{1}{T_{fus,i}} - \frac{1}{T}\right)$$

Les deux branches du liquidus descendent depuis $T_{fus,1}$ et $T_{fus,2}$ et se coupent au **point eutectique** $E$ : la plus basse température où du liquide existe. Exemple : or ($T_{fus} = 1064\,°C$) et thallium ($T_{fus} = 303\,°C$).

Au point eutectique, trois phases coexistent (liquide, A solide, B solide) : variance $2 + 2 - 3 = 1$, soit $0$ à $P$ fixée. Le liquide eutectique se solidifie à **température constante** (palier) comme un corps pur, en un mélange intime des deux solides.

### Refroidissement d'un mélange hypo-eutectique

1. Liquide seul jusqu'au liquidus.
2. Cristallisation de A pur ; le liquide s'enrichit en B et suit le liquidus vers $E$.
3. Palier à $T_E$ : le liquide restant (composition eutectique) se solidifie.
4. Sous $T_E$ : A + B solides.
