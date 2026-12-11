# Potentiel chimique et équilibre entre phases

## Potentiel chimique

Pour un mélange de $k$ constituants, $G = f(T, P, n_1, \dots, n_k)$ et

$$dG = \left(\frac{\partial G}{\partial T}\right)_{P,n}dT + \left(\frac{\partial G}{\partial P}\right)_{T,n}dP + \sum_i\mu_i\,dn_i, \qquad \mu_i = \left(\frac{\partial G}{\partial n_i}\right)_{T,P,n_{j\ne i}}$$

Pour un corps pur, $\mu$ est simplement l'enthalpie libre **molaire** $G_m$.

## Équilibre entre deux phases d'un corps pur

Deux phases $\alpha$ et $\beta$, à $T$ et $P$ fixées. Si $dn$ moles passent de $\beta$ vers $\alpha$ ($dn_\alpha = -dn_\beta$) :

$$dG = \mu_\alpha\,dn_\alpha + \mu_\beta\,dn_\beta = (\mu_\alpha - \mu_\beta)\,dn_\alpha$$

Le critère $dG_{T,P} \le 0$ donne :

- $\mu_\alpha < \mu_\beta$ : la matière passe de $\beta$ vers $\alpha$ ;
- $\mu_\alpha > \mu_\beta$ : la matière passe de $\alpha$ vers $\beta$ ;
- $\mu_\alpha = \mu_\beta$ : **équilibre**.

**La matière va spontanément vers la phase de plus bas potentiel chimique.** Exemple L-V : si $\mu_\ell > \mu_V$, le liquide se vaporise.

## Équilibre dans un mélange

Pour une solution binaire en équilibre avec sa vapeur, à $T$, $P$ fixées, il faut l'égalité pour **chaque** constituant :

$$\mu_{1\ell} = \mu_{1V} \qquad \mu_{2\ell} = \mu_{2V}$$

avec $x_{i\ell} = n_{i\ell}/\sum n_\ell$ et $x_{iV} = n_{iV}/\sum n_V$.

## Stabilité des phases en fonction de $T$

$$\left(\frac{\partial\mu}{\partial T}\right)_P = -S_m < 0, \qquad S_m(s) < S_m(\ell) < S_m(g)$$

Dans un graphe $\mu(T)$ à $P$ fixée, les trois droites descendent, celle du gaz le plus vite. À basse $T$, c'est le solide qui a le plus bas $\mu$ (phase stable), puis le liquide, puis le gaz. Les intersections donnent $T_{fus}$ et $T_{éb}$. En réalité, ce sont des courbes et non des droites.

## Stabilité des phases en fonction de $P$

$$\left(\frac{\partial\mu}{\partial P}\right)_T = V_m > 0, \qquad V_m(s),\ V_m(\ell) \ll V_m(g)$$

Une hausse de pression favorise la phase la plus **dense**. Le $\mu$ du gaz monte beaucoup plus vite que celui des phases condensées : $T_{éb}$ augmente nettement avec $P$. En général $V_m(\ell) > V_m(s)$, donc $T_{fus}$ augmente avec $P$ ; pour l'eau, $V_m(\ell) < V_m(s)$ et $T_{fus}$ diminue quand $P$ augmente.

## Solution idéale

Interactions A1-A2 de même nature que A1-A1 et A2-A2. Par analogie avec les gaz parfaits ($\mu_i = \mu_i^\circ + RT\ln(p_i/P^\circ)$) :

$$\mu_{i\ell}(T,P,x_i) = \mu^\circ_{i\ell}(T) + RT\ln x_{i\ell}$$

Une solution **parfaite** est idéale quelles que soient les $x_{i\ell}$ ($0 \le x_{i\ell} \le 1$). Pour une solution réelle, on remplace $x_i$ par l'**activité** $a_i$ : $\mu_i = \mu_i^\circ + RT\ln a_i$.

Suite : [[Équation de Clapeyron]], [[Équilibres liquide-vapeur des mélanges binaires]].
