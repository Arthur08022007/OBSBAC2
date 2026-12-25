# Flexion

Retour à [[MECA0001-2 - Mécanique des matériaux]] · précédent : [[Caractéristiques des sections]] · suivant : [[Sections composées de deux matériaux]]

Les moments de flexion $M_y$ et $M_z$ ont leur vecteur **dans le plan de la section**. Ils créent des contraintes **normales** $\sigma$ (traction d'un côté, compression de l'autre).

## Formule de Navier

D'après Bernoulli, les sections restent planes, donc $\varepsilon(y) = y/\rho$ ($\rho$ : rayon de courbure) et, par Hooke, $\sigma = Ey/\rho$.

![[flexion-1-courbure.svg|680]]

- $N = \int \sigma\,dA = 0$ impose $\int y\,dA = 0$ : l'**axe neutre passe par le CG**.
- $M = \int \sigma y\,dA = \dfrac{E}{\rho}\int y^2 dA = \dfrac{EI}{\rho}$.

$$\boxed{\sigma = \frac{M\,y}{I}} \qquad \chi = \frac1\rho = \frac{M}{EI} \qquad \sigma_{max} = \frac{M}{W}$$

![[flexion-2-navier.svg|700]]

*Ici $y$ est compté vers les fibres **tendues**, d'où $\sigma = +My/I$. Avec $y$ vers les fibres comprimées, il faut un signe −, comme dans la bi-flexion ci-dessous.*

> [!warning] Navier n'est valable que dans les **axes principaux d'inertie**. Si le moment n'est pas aligné sur un API, il faut le **décomposer**.

## Bi-flexion (flexion déviée)

On décompose $M$ selon les API (y, z) : $M_y = M\sin\alpha$, $M_z = M\cos\alpha$.

$$\sigma = -\frac{M_z\,y}{I_z} + \frac{M_y\,z}{I_y}$$

Les signes dépendent des axes. Le plus sûr est de raisonner physiquement : avec la règle de la main droite (pouce = vecteur moment), repérer la fibre **comprimée** et la fibre **tendue**, puis mettre les signes.

![[flexion-3-biflexion.svg|700]]

*Exemple du TP08, ex. 190 : la charge est verticale, mais la poutre est inclinée de 15°.*

**Axe neutre** : $\sigma = 0$, soit $\tan\beta = \dfrac{y}{z} = \dfrac{I_z}{I_y}\tan\alpha$. Il n'est **plus** perpendiculaire au plan de sollicitation si $I_y \ne I_z$. Les contraintes extrêmes se trouvent aux points les plus éloignés de cet axe.

![[flexion-4-axe-neutre.svg|700]]

## Bien orienter une poutre

Pour une section $b \times h$ ($b<h$) sur deux appuis sous $q$ : $\sigma_{max} = \dfrac{3qL^2}{4bh^2}$ si elle fléchit autour de son axe **fort**, contre $\dfrac{3qL^2}{4hb^2}$ sur le plat. On fait donc toujours fléchir autour de l'axe de **plus forte inertie**.

![[flexion-5-orientation.svg|650]]

## Méthode (TP08)

1. Réactions d'appui et [[Diagrammes MNT]]. Pour un cas simple, reprendre les cas de base.
2. Trouver la **section la plus sollicitée** ($M_{max}$). En sollicitations combinées ou à section variable, il peut y en avoir plusieurs.
3. Décomposer $M$ selon les **API** et repérer les zones tendues et comprimées.
4. Navier en chaque point critique (fibres extrêmes).
5. Vérifier la résistance : $\sigma_{max} \le R_e$ (ou $R_e/s$), voir [[Critères de résistance]].

Pour un **dimensionnement** (trouver $h$, ou un profilé) : $W_{nec} = M_{max}/R$, puis choisir dans le catalogue.

![[flexion-6-tp08-ex241.svg|700]]

## Exemples résolus

- [[TP08_Flexion_(ex_241_190_204).pdf]] : ex. 241 (poutre en bois à dimensionner), ex. 190 (bi-flexion), ex. 204 (section acier-béton, voir [[Sections composées de deux matériaux]]).

## Où relire

- [[Cahier de TP - 15 seances.pdf#page=35|Cahier de TP p. 35-39]]
- [[2019 - Synthèse.pdf#page=14|Synthèse 2019 p. 14]]
- [[MECA0001-2 - Mécanique des matériaux/support de cours/synthèses/2021 - Synthèse.pdf|Synthèse 2021]], « Flexion »
