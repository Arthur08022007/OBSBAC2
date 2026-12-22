# Tenseur d'inertie

> **Chapitre 4** · Livre § 4.5, p. 204 · Slides [[Slides_7_2020.pdf#page=3|7 (2020), p. 3]] · [[Syllabus_Mecanique_rationnelle-1.pdf#page=113|syllabus p. 113]] · [[Chapitre 4 - Dynamique du solide indéformable|retour au chapitre]]

## Définition

Le tenseur d'inertie au point $B$ mesure l'inertie du solide pour une rotation autour de n'importe quel axe passant par $B$ :

$$\mathbf J_B = \int_{\text{solide}}\left(\Vert\mathbf s\Vert^2\,\mathbf I - \mathbf s\mathbf s\right)dm$$

avec $\mathbf s$ la position par rapport à $B$, $\mathbf I = \mathbf e_1\mathbf e_1 + \mathbf e_2\mathbf e_2 + \mathbf e_3\mathbf e_3$ le tenseur identité et $\mathbf s\mathbf s$ le produit dyadique. Dans des axes $x, y, z$ :

$$\mathbf J_B = \int\begin{pmatrix}y^2+z^2 & -xy & -xz\\ -xy & x^2+z^2 & -yz\\ -xz & -yz & x^2+y^2\end{pmatrix}dm$$

Les **produits d'inertie** sont $J_{xy} = \int xy\,dm$, $J_{xz} = \int xz\,dm$, $J_{yz} = \int yz\,dm$ : ils apparaissent dans la matrice **avec un signe moins** (convention des slides).

$$\mathbf J_B = \begin{pmatrix}J_{xx} & -J_{xy} & -J_{xz}\\ -J_{xy} & J_{yy} & -J_{yz}\\ -J_{xz} & -J_{yz} & J_{zz}\end{pmatrix}$$

Il sert à écrire $\mathbf H_C = \mathbf J_C\cdot\boldsymbol\omega$ et $T_C = \frac12\boldsymbol\omega\cdot\mathbf J_C\cdot\boldsymbol\omega$ (voir [[Théorème C]]).

## Axes principaux d'inertie

La matrice est symétrique, donc diagonalisable : il existe au moins un repère où elle est diagonale. Ses axes sont les **axes principaux d'inertie** (API) et les valeurs diagonales les **moments principaux d'inertie** :

$$\mathbf J_C = J_1\mathbf e_1\mathbf e_1 + J_2\mathbf e_2\mathbf e_2 + J_3\mathbf e_3\mathbf e_3, \qquad J_1 = \int(x_2^2 + x_3^2)\,dm, \ \ldots$$

Les API coïncident avec les éléments de symétrie matérielle. Deux axes de symétrie perpendiculaires donnent les trois API.

On exprime $\mathbf J$ dans des axes **principaux** et **liés au solide** (pour qu'il soit constant), en $C$ ou en un point fixe $O$ du solide.

**Démonstration : un axe de symétrie de révolution $Oz$ est principal** (question de théorie). Il suffit que $J_{xz} = J_{yz} = 0$. À tout élément $dm$ en $(x, y, z)$ correspond un élément de même masse en $(-x, y, z)$ : leurs contributions $xz\,dm$ et $-xz\,dm$ à $J_{xz}$ s'annulent. De même avec $(x, -y, z)$ pour $J_{yz}$.

## Formules à connaître

- **Moment autour d'une droite** de direction unitaire $\mathbf e$ passant par $B$ : $J_B^d = \mathbf e\cdot\mathbf J_B\cdot\mathbf e = \int R^2\,dm$, où $R$ est la distance à la droite.
- **Théorème C** : $\mathbf J_O = m\left(\Vert\mathbf c\Vert^2\,\mathbf I - \mathbf c\mathbf c\right) + \mathbf J_C$, avec $\mathbf c = \overrightarrow{OC}$.
- **Théorème de transport** (Huygens), pour deux droites parallèles distantes de $\ell$ : $J_{d'} = m\ell^2 + J_d$, où $d$ passe par $C$ et $d'$ par $O$.
- **Solide plan** (dans $Oxy$) : $J_{xz} = J_{yz} = 0$ et $J_z = J_x + J_y$.
- **Révolution d'axe $\mathbf e$** : $\mathbf J = A\,\mathbf I + (\Gamma - A)\,\mathbf e\mathbf e$, avec $\Gamma$ le moment autour de l'axe et $A$ celui autour de tout axe perpendiculaire (voir [[Toupie]]).

**Démonstration du transport.** Avec $\mathbf s = \mathbf c + \boldsymbol\sigma$ et $\int\boldsymbol\sigma\,dm = \mathbf 0$, les termes croisés de $\Vert\mathbf s\Vert^2\mathbf I - \mathbf s\mathbf s$ s'annulent et il reste la formule de $\mathbf J_O$. On la multiplie des deux côtés par $\mathbf e$ : $J_{d'} = m\left[\Vert\mathbf c\Vert^2 - (\mathbf c\cdot\mathbf e)^2\right] + J_d = m\ell^2 + J_d$.

Le transport se fait toujours **depuis $C$**, jamais entre deux points quelconques.

## Ellipsoïde d'inertie

$J_1x_1^2 + J_2x_2^2 + J_3x_3^2 = 1$. C'est le lieu des points $\mathbf q = \mathbf e/\sqrt{J_e}$. Ses axes de symétrie sont les API, et son rayon dans une direction vaut $1/\sqrt{J}$ dans cette direction. Celui d'un cube est une sphère. Pour un solide plan, son intersection avec le plan est l'ellipse $J_xx^2 + J_yy^2 - 2J_{xy}xy = 1$.

## Tenseurs centraux usuels (homogènes, masse $m$)

| Solide | $\mathbf J_C$ |
| --- | --- |
| Cerceau (cercle) de rayon $R$, axe $\mathbf e_3$ | $\dfrac{mR^2}{2}(\mathbf I + \mathbf e_3\mathbf e_3)$, soit $mR^2$ autour de l'axe |
| Disque de rayon $R$ | $\dfrac{mR^2}{4}(\mathbf I + \mathbf e_3\mathbf e_3)$, soit $\frac12 mR^2$ autour de l'axe |
| Cylindre, rayon $R$, hauteur $h$ | $m\left[\left(\dfrac{R^2}4 + \dfrac{h^2}{12}\right)\mathbf I + \left(\dfrac{R^2}4 - \dfrac{h^2}{12}\right)\mathbf e_3\mathbf e_3\right]$ |
| Sphère pleine de rayon $R$ | $\dfrac25 mR^2\,\mathbf I$ (même chose pour une demi-sphère de masse $m$, en son centre géométrique) |
| Pavé $a\times b\times c$ | $\dfrac{m}{12}\left[(b^2+c^2)\mathbf e_1\mathbf e_1 + (a^2+c^2)\mathbf e_2\mathbf e_2 + (a^2+b^2)\mathbf e_3\mathbf e_3\right]$ |
| Plaque $a\times b$ ($c = 0$) | $\dfrac{m}{12}\left[b^2\mathbf e_1\mathbf e_1 + a^2\mathbf e_2\mathbf e_2 + (a^2+b^2)\mathbf e_3\mathbf e_3\right]$ |
| Tige de longueur $a$ selon $\mathbf e_1$ | $\dfrac{ma^2}{12}(\mathbf e_2\mathbf e_2 + \mathbf e_3\mathbf e_3)$ |

Exemple de calcul (sphère, en cylindriques) : $J_3 = \rho\int_0^{2\pi}d\theta\int_{-R}^{R}dz\int_0^{\sqrt{R^2-z^2}}r^2\cdot r\,dr = \rho\,\frac{8\pi}{15}R^5$, et avec $\rho = m/(\frac43\pi R^3)$ : $J_3 = \frac25 mR^2$.

À l'examen, « moment d'inertie + pendule » est un type de question récurrent : il faut savoir repartir de la définition (voir [[Méthode - solide]]).
