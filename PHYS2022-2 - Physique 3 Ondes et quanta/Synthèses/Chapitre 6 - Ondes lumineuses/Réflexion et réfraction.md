# Réflexion et réfraction

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Énergie et rayonnement électromagnétiques]] · suivant : [[Interférences et diffraction]]

> [!warning] Sujet récurrent
> Huygens et Fermat : **janvier 2025** (25 pts), reposée telle quelle en **septembre 2025** (30 pts). Réflexion totale et fibre courbée : **septembre 2026** (30 pts).

## Rayons, fronts, indice

Un **front d'onde** relie les points de même phase ; les **rayons** lui sont perpendiculaires. L'optique géométrique vaut tant que les obstacles sont grands devant $\lambda$.

$$n=\frac cv\geq1,\qquad\lambda_n=\frac{\lambda_{vide}}{n}$$

> [!warning] Ce qui change et ce qui ne change pas
> En passant d'un milieu à l'autre, la **fréquence est conservée**. $v$ et $\lambda$ changent : $\lambda_1n_1=\lambda_2n_2$.

| Milieu | air | eau | verre crown | diamant |
| --- | --- | --- | --- | --- |
| $n$ | 1,000293 | 1,333 | 1,52 | 2,419 |

## Lois de Snell-Descartes

Rayons incident, réfléchi, réfracté et normale sont dans un **même plan**. Angles mesurés **depuis la normale** :

$$\theta_1'=\theta_1,\qquad\boxed{n_1\sin\theta_1=n_2\sin\theta_2}$$

Vers un milieu plus réfringent, le rayon se rapproche de la normale.

## Démonstration 1 : Huygens

> **Principe** (1678) : chaque point d'un front d'onde est une source d'ondelettes sphériques ; le nouveau front est la tangente commune à ces ondelettes.

![[phys3-huygens-refraction.svg|720]]

Le front $AB$ atteint la surface en $A$. Pendant que $B$ rejoint $C$ dans le milieu 1, l'ondelette émise en $A$ progresse dans le milieu 2 jusqu'en $D$. Le nouveau front $DC$ est tangent à l'ondelette.

$$\sin\theta_1=\frac{BC}{AC}=\frac{v_1\Delta t}{AC},\qquad\sin\theta_2=\frac{AD}{AC}=\frac{v_2\Delta t}{AC}$$

$$\frac{\sin\theta_1}{\sin\theta_2}=\frac{v_1}{v_2}=\frac{c/n_1}{c/n_2}\;\Rightarrow\;n_1\sin\theta_1=n_2\sin\theta_2$$

**Réflexion** : même construction dans un seul milieu, $BC=AD=c\Delta t$. Les triangles rectangles $ABC$ et $ADC$ ont la même hypoténuse et un côté égal, donc $\theta_1'=\theta_1$.

## Démonstration 2 : Fermat

> **Principe** : entre deux points, la lumière suit le trajet dont le temps de parcours est **stationnaire** (ici minimal).

![[phys3-fermat.svg|560]]

$$t(x)=\frac{r_1}{v_1}+\frac{r_2}{v_2}=\frac1c\left[n_1\sqrt{a^2+x^2}+n_2\sqrt{b^2+(d-x)^2}\right]$$

$$\frac{dt}{dx}=0\;\Rightarrow\;\frac{n_1x}{\sqrt{a^2+x^2}}=\frac{n_2(d-x)}{\sqrt{b^2+(d-x)^2}}$$

Les deux fractions sont les sinus des angles : $n_1\sin\theta_1=n_2\sin\theta_2$.

## Et avec Maxwell ?

Les équations de Maxwell sont des équations aux dérivées partielles couplées pour $\vec E$ et $\vec B$. Les résoudre demande des **conditions aux limites**. Le dioptre en est une : les champs doivent s'y raccorder (composantes tangentielles) à tout instant et en tout point. Les phases doivent donc coïncider le long de la surface : même $\omega$ et même composante tangentielle de $\vec k$, soit $k_1\sin\theta_1=k_2\sin\theta_2$. Comme $k=n\omega/c$, c'est la loi de Snell.

## Réflexion totale interne

![[phys3-reflexion-totale.svg|760]]

Deux conditions :

1. passer d'un milieu **plus** réfringent vers un **moins** réfringent, $n_1>n_2$ ;
2. un angle d'incidence au moins égal à l'angle critique.

À l'angle critique, le rayon réfracté rase la surface ($\theta_2=90°$) :

$$\boxed{\sin\theta_c=\frac{n_2}{n_1}}$$

Au-delà, Snell exigerait $\sin\theta_2>1$ : pas de rayon réfracté, toute l'énergie est réfléchie. Exemples vers l'air : verre crown 41,1°, eau 48,6°, diamant 24,4° (d'où son éclat). C'est aussi le principe des fibres optiques.

### Exemple résolu - la fibre courbée (sept. 2026)

Fibre d'indice $n$ et de diamètre $d$, dans le vide, courbée avec un rayon **extérieur** $R$. Un faisceau parallèle à l'axe entre dans la courbure. Quel $R_{min}$ pour ne rien perdre ?

![[phys3-fibre.svg|700]]

Un rayon entrant à la distance $\rho$ du centre ($R-d\leq\rho\leq R$) frappe la paroi extérieure avec $\sin\theta=\rho/R$. Le cas le plus défavorable (plus petit $\theta$) est le rayon **qui longe le bord intérieur** :

$$\sin\theta=\frac{R-d}R\geq\frac1n\;\Rightarrow\;\boxed{R_{min}=\frac{nd}{n-1}}$$

| Limite | $R_{min}$ | Interprétation |
| --- | --- | --- |
| $d\to0$ | $\to0$ | la courbure est négligeable à l'échelle d'une fibre très fine ; les rayons restent rasants |
| $n$ croissant | $\to d$ | $\theta_c\to0$ : tout est réfléchi, seule la géométrie limite ($R\geq d$) |
| $n\to1$ | $\to\infty$ | $\theta_c\to90°$ : plus de guidage, la fibre doit rester droite |

Ordre de grandeur : $n=1{,}5$ donne $R_{min}=3d$. Pour $d\to0$, une réserve : si $d$ approche $\lambda$, l'optique géométrique ne s'applique plus.

## Dispersion

![[phys3-prisme.svg|700]]

$n$ dépend de $\lambda$ : dans le verre, il est plus grand pour le bleu, qui est donc **plus dévié** par un prisme. Le spectre du Soleil présente des raies sombres (**Fraunhofer**), dues à l'absorption ; leur explication est quantique.

## Où relire

- fronts, Huygens : [[PHYS2022-2_Nguyen_2627_06.pdf#page=4|slide 6-4]], [[PHYS2022-2_Nguyen_2627_06.pdf#page=5|slide 6-5]] ; indice : [[PHYS2022-2_Nguyen_2627_06.pdf#page=7|slide 6-7]] ; Snell : [[PHYS2022-2_Nguyen_2627_06.pdf#page=8|slide 6-8]] ; démonstrations : [[PHYS2022-2_Nguyen_2627_06.pdf#page=9|slide 6-9]]
- réflexion totale : [[PHYS2022-2_Nguyen_2627_06.pdf#page=10|slide 6-10]] ; indices : [[PHYS2022-2_Nguyen_2627_06.pdf#page=13|slide 6-13]] ; dispersion : [[PHYS2022-2_Nguyen_2627_06.pdf#page=14|slide 6-14]], [[PHYS2022-2_Nguyen_2627_06.pdf#page=15|slide 6-15]]
- corrigé officiel : [[Janvier 2025 Solutions-types.pdf#page=10|p. 10]] à [[Janvier 2025 Solutions-types.pdf#page=12|p. 12]] ; fibre : [[PHYS2022_Examen_25-26_S2.pdf#page=5|p. 5]]
