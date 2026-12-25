# Caractéristiques des sections

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Traction-compression et loi de Hooke]] · suivant : [[Flexion]]

Ce qui caractérise une section droite : son **aire**, son **centre de gravité** (CG), ses **axes principaux d'inertie** (API) et ses **inerties flexionnelles principales** (pour la [[Flexion]]) ; son **centre de torsion** et son **inertie torsionnelle** (pour la [[Torsion]] et le [[Cisaillement et centre de torsion|cisaillement]]).

## Moment statique et centre de gravité

$$S_x = \int_A y\,dA \qquad S_y = \int_A x\,dA \qquad x_G = \frac{S_y}{A} = \frac{\sum A_i x_i}{\sum A_i} \qquad y_G = \frac{\sum A_i y_i}{\sum A_i}$$

![[section-1-moment-statique.svg|620]]

- Avec deux axes de symétrie, le CG est à leur intersection ; avec un seul, il est sur cet axe.
- Le moment statique par rapport à un axe passant par le CG est **nul**.
- Pour une portion d'aire : $S = A_{portion} \times d$, où $d$ est la distance de son CG à l'axe. Sert pour $\tau = TS_n/(eI)$.
- Quart de disque de rayon $r$ : CG à $\dfrac{4r}{3\pi}$ de chaque bord droit. Secteur de tube (rayons $r_i$, $r_e$) sur un quart : $S = \dfrac{r_e^3 - r_i^3}{3}$.

![[section-2-centre-de-gravite.svg|700]]

## Inerties flexionnelles

$$I_x = \int_A y^2\,dA \qquad I_y = \int_A x^2\,dA \qquad I_{xy} = \int_A xy\,dA \qquad I_p = \int_A \rho^2 dA = I_x + I_y$$

| Section | $I$ par rapport aux axes centraux |
| --- | --- |
| Rectangle $b \times h$ ($h$ selon $y$) | $I_x = \dfrac{bh^3}{12}$, $I_y = \dfrac{hb^3}{12}$, $I_{xy} = 0$ |
| Carré $a$ | $a^4/12$ |
| Disque de diamètre $d$ | $\pi d^4/64$ (polaire : $\pi d^4/32$) |
| Tube $d_e$, $d_i$ | $\pi(d_e^4 - d_i^4)/64$ |

![[section-3-inerties-usuelles.svg|700]]

*Dans $I_x$, la distance $y$ à l'axe est au carré : c'est donc la dimension **perpendiculaire à l'axe** qui est au cube.*

**Théorème de transport (Steiner / Huygens)** :

$$I_x = \sum_i \big(I_{x,i}^{propre} + A_i\,\Delta y_i^2\big) \qquad I_{xy} = \sum_i \big(I_{xy,i}^{propre} + A_i\,\Delta x_i\,\Delta y_i\big)$$

Les $\Delta$ sont mesurés du CG de chaque morceau au **CG de la section entière**. Les signes de $\Delta x_i\,\Delta y_i$ comptent.

![[section-4-steiner.svg|700]]

*Ici les deux morceaux donnent un produit $\Delta x\,\Delta y$ négatif : la matière est en haut à gauche et en bas à droite de G, donc $I_{xy} < 0$.*

Section évidée : $I = I_{plein} - I_{trou}$ (tube, profil avec trou).

## Axes principaux d'inertie

Ce sont les axes passant par le CG pour lesquels $I_{xy} = 0$. Un axe de symétrie est toujours un API, et la perpendiculaire passant par le CG aussi.

$$\tan 2\alpha = \frac{2I_{xy}}{I_y - I_x} \qquad I_{1,2} = \frac{I_x + I_y}{2} \pm \sqrt{\left(\frac{I_x - I_y}{2}\right)^2 + I_{xy}^2}$$

Rotation des axes : $I_{x'} = \frac12(I_x+I_y) + \frac12(I_x-I_y)\cos 2\alpha - I_{xy}\sin 2\alpha$.

> [!tip] Quel $\alpha$ donne l'inertie **maximale** ? Celui de **signe opposé** à $I_{xy}$, pour $\alpha \in [-\pi/2, \pi/2]$. Physiquement, l'axe d'inertie maximale est celui dont la matière est la plus **éloignée**. Pour un double-té, c'est l'axe parallèle aux semelles.

![[section-5-axes-principaux.svg|700]]

*À droite, la même cornière que pour Steiner. Contrôle : $I_1 + I_2 = I_x + I_y$.*

## Grandeurs dérivées

- **Module de flexion** $W = I / v_{max}$, d'où $\sigma_{max} = M/W$. Rectangle : $W = bh^2/6$.
- **Rayon de giration** $i = \sqrt{I/A}$ (sert en [[Second ordre et flambement|flambement]]).

![[section-6-module-rayon.svg|680]]

## Méthode (TP « Inertie »)

1. Repère $(X, Y)$ quelconque, découpage en rectangles, cercles ou profilés du catalogue.
2. Position du CG : $X_G = \sum A_i X_i / \sum A_i$. Contrôle physique : le CG est du côté où il y a le plus de matière.
3. Repère $(x, y)$ au CG, puis $I_x$, $I_y$, $I_{xy}$ par Steiner.
4. $\alpha$ par $\tan 2\alpha$, puis $I_1$ et $I_2$, en identifiant lequel est le maximum.

## Exemples résolus

- [[TP07_Inertie.pdf]] (intitulé « TP06 » dans le document) : ex. 10c (HEB 300 renforcé, section reconstituée), ex. 11 (section percée d'un trou circulaire).

![[section-7-tp07-ex10c.svg|700]]

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=28|Cahier de TP p. 28-31]]
- [[2019 - Synthèse.pdf#page=22|Synthèse 2019 p. 22-24]] (inerties, moment statique)
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], « Flexion »
- [[2016 - Formulaire.pdf|Formulaire 2016]]
