# Traction-compression et loi de Hooke

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Critères de résistance]] · suivant : [[Caractéristiques des sections]]

## Contrainte normale sous $N$

Un effort normal passant par le **centre de gravité** donne une contrainte uniforme (loin des singularités, d'après Saint-Venant) :

$$\sigma = \frac{N}{A} \qquad (N > 0 \text{ traction},\ N<0 \text{ compression})$$

![[hooke-1-contrainte-normale.svg|600]]

Si $N$ est **excentré**, il s'y ajoute de la flexion : voir [[Sollicitations composées]].

## Allongement et déformation

- Déformation : $\varepsilon = \Delta L / L$ (sans unité).
- Allongement : $\Delta L = \displaystyle\int_0^L \varepsilon(x)\,dx = \int_0^L \frac{N(x)}{EA(x)}dx$, soit $\Delta L = \dfrac{NL}{EA}$ si tout est constant.
- Poids propre : $\sigma(x) = \gamma x$, d'où $\Delta L = \int_0^L \frac{\gamma x}{E}dx = \frac{\gamma L^2}{2E}$.
- **Rigidité axiale** : $EA$.

![[hooke-2-allongement.svg|650]]

*Pour le poids propre, $x$ est compté depuis le **bout libre** : chaque section porte ce qui pend en dessous d'elle, donc $\sigma$ est maximale à l'encastrement.*

## Loi de Hooke

1D : $\sigma = E\varepsilon$, avec $E$ le **module de Young** ($E_{acier} \approx 210\,000$ MPa).

**Effet Poisson** : tirer selon $x$ raccourcit selon $y$ et $z$. Le coefficient $\nu$ est compris entre 0 et 0,5 ($\nu_{acier} = 0{,}3$).

![[hooke-3-poisson.svg|560]]

3D :
$$\varepsilon_x = \frac1E\big[\sigma_x - \nu(\sigma_y+\sigma_z)\big] \quad \varepsilon_y = \frac1E\big[\sigma_y - \nu(\sigma_x+\sigma_z)\big] \quad \varepsilon_z = \frac1E\big[\sigma_z - \nu(\sigma_x+\sigma_y)\big]$$

Module de cisaillement : $G = \dfrac{E}{2(1+\nu)}$ (sert en [[Torsion]]).

## Courbe $\sigma$-$\varepsilon$ de l'acier doux

1. Partie linéaire OA : pente $E$ (Hooke).
2. $R_e$ : **limite d'élasticité** (apparente). Au-delà, les déformations deviennent permanentes et l'on observe un **palier plastique**.
3. Écrouissage, jusqu'au maximum $R_r$ (**contrainte de rupture**, atteinte au point E). La rupture effective a lieu plus loin, au point F, après striction.

![[hooke-4-courbe-acier.svg|650]]

*Après une décharge depuis la zone plastique, on redescend parallèlement à OA : la partie élastique est récupérée, $OH$ reste.*

Le cours reste toujours dans le **domaine élastique** ($\sigma \le R_e$).

Comportements idéalisés à savoir dessiner : élastique linéaire ; élastique non linéaire ; élastique-parfaitement plastique ; élastique-plastique avec écrouissage.

![[hooke-5-comportements.svg|700]]

**Fluage** : déformation qui croît dans le temps sous charge constante. **Relaxation** : contrainte qui diminue dans le temps sous déformation constante.

![[hooke-6-fluage-relaxation.svg|620]]

## Formules des chaudières (paroi mince, $e \ll r$, pression $p$)

$$\sigma_r = \frac{pr}{e} \ \text{(circonférentielle)} \qquad \sigma_l = \frac{pr}{2e} \ \text{(longitudinale, seulement si le tube est fermé)}$$

On les obtient par l'équilibre d'une demi-coupe : $N = pr$ par unité de longueur ; et pour $\sigma_l$, la force $p\pi r^2$ est reprise par $2\pi r e$.

![[hooke-7-chaudieres.svg|650]]

## Exemples résolus

- [[TP06_Hooke.pdf]] (intitulé « TP05 » dans le document) : examen 2005-2006 S1 Q2 (deux blocs dans une encoche indéformable, Hooke 2D), ex. 13, 16, 20.

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=23|Cahier de TP p. 23-27]]
- [[2019 - Synthèse.pdf#page=13|Synthèse 2019 p. 13]] et p. 27 (courbes caractéristiques)
- [[Sections composées de deux matériaux]] pour la traction d'une barre mixte
