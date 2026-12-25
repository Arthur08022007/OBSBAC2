# Torsion

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Sections composées de deux matériaux]] · suivant : [[Cisaillement et centre de torsion]]

Le moment de torsion $M_t$ a son vecteur **selon l'axe** de la poutre. Il crée des contraintes **tangentielles** $\tau$, dans le plan de la section.

Il se calcule par rapport au **centre de torsion** (CT), pas au CG : voir [[Cisaillement et centre de torsion]].

## Grandeurs

- $\theta$ : angle de torsion **par unité de longueur** [rad/m] ; $\psi = \theta L$ : rotation totale.
- $C = GI_t$ : **rigidité torsionnelle**, avec $G = \dfrac{E}{2(1+\nu)}$.
- $I_t$ : **inertie torsionnelle**. En général $I_t \neq I_p$ ; ils ne sont égaux que pour les sections **circulaires**.

$$\theta = \frac{M_t}{GI_t} \qquad \psi = \frac{M_tL}{GI_t}$$

Hypothèses (section circulaire) : chaque section tourne autour de son centre et reste plane ; les rayons restent droits ; l'angle entre deux rayons ne change pas.

![[torsion-1-definition.svg|680]]

## Tableau récapitulatif

| Section | $\tau_{max}$ | $I_t$ |
| --- | --- | --- |
| Circulaire pleine, rayon $R$ | $\dfrac{M_tR}{I_p}$ (au bord ; $\tau = M_t\rho/I_p$, nul au centre) | $I_p = \dfrac{\pi R^4}{2} = \dfrac{\pi D^4}{32}$ |
| Circulaire creuse | $\dfrac{M_tR_{ext}}{I_p}$ | $\dfrac{\pi(D_{ext}^4 - D_{int}^4)}{32}$ ; si $e \ll d_m$ : $\dfrac{\pi d_m^3 e}{4}$ |
| Rectangle $h \times b$ ($h \ge b$) | $\dfrac{M_t}{\alpha\,hb^2}$, au milieu des grands côtés | $c_1\,hb^3$ |
| Rectangle très allongé ($h/b \to \infty$) | $\dfrac{3M_t}{hb^2}$ | $\dfrac{hb^3}{3}$ |
| **Ouverte à parois minces** | $\tau_{max} = G\theta\,b_{max}$ | $k\sum\dfrac{h_ib_i^3}{3}$ |
| **Fermée à paroi mince (Bredt)** | $\tau = \dfrac{M_t}{2Se}$ (max là où $e$ est min) | $\dfrac{4S^2}{\oint ds/e}$ ; si $e$ est constant : $\dfrac{4S^2e}{L}$ |

![[torsion-2-circulaires.svg|700]]

Coefficients du rectangle :

| $h/b$ | 1 | 1,5 | 2 | 3 | 4 | $\infty$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\alpha$ | 0,208 | 0,231 | 0,246 | 0,267 | 0,282 | 0,333 |
| $c_1$ | 0,141 | 0,196 | 0,229 | 0,263 | 0,281 | 0,333 |

![[torsion-3-rectangle.svg|680]]

*La zone rouge donne l'intensité de $\tau$ le long de chaque bord : maximale au milieu des grands côtés, nulle dans les coins.*

Coefficient $k$ des congés : $k = 1$ pour une cornière ou un tube ; $1{,}1$ pour un U ou un T ; $1{,}25$ pour un double-té (I, H).

Formule de Bredt : $S$ est l'aire **intérieure à la ligne moyenne** (à mi-épaisseur), $L$ la longueur de cette ligne. Le **flux** $q = \tau e = M_t/(2S)$ est constant le long du tube.

![[torsion-4-bredt.svg|680]]

## Ouvert ou fermé ?

Une section **fermée** est beaucoup plus raide et résistante en torsion qu'une section ouverte de même aire : le tube fendu ne vaut presque rien (TP09, ex. 32, cas 5). Dans une section circulaire pleine, la matière du centre est mal utilisée ($\tau = 0$). Rectangle : $\tau = 0$ au centre et dans les coins (« zones mortes », analogie hydrodynamique).

![[torsion-5-ouvert-ferme.svg|700]]

## Méthode

1. Trouver $M_t$ dans la section ([[Diagrammes MNT]]), **par rapport au CT**.
2. Identifier le type de section et prendre la ligne correspondante du tableau.
3. $\tau_{max}$ comparé à $R'' = R_e/\sqrt3$ (von Mises) ou $R_e/2$ (Tresca), voir [[Critères de résistance]].
4. Rotation : $\psi = M_tL/(GI_t)$. Un déplacement dû à la torsion vaut $\psi$ multiplié par le bras de levier (voir [[Calcul de flèches]]).

## Exemples résolus

- [[TP09_Torsion.pdf]] : ex. 32 (comparaison à aire égale : plein, creux, rectangle, carré, tube fendu), ex. 100 et 245.

![[torsion-6-tp09-ex32.svg|700]]

![[torsion-7-tp09-ex245.svg|700]]

*Ex. 245 : la partie fendue ne fait que 40 % de la longueur, mais donne plus de 99 % de la rotation.*

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=41|Cahier de TP p. 41-44]] (tableau p. 42)
- [[2019 - Synthèse.pdf#page=15|Synthèse 2019 p. 15-16]]
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], « Torsion »
