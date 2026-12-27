# Ondes sur une corde

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Oscillations couplées et modes normaux]] · suivant : [[Ondes sonores et effet Doppler]]

> [!warning] Sujet récurrent
> Question complète de 25 points en **janvier 2025** et de nouveau en **septembre 2026** : équation d'onde, $K_\lambda$, $U_\lambda$. À savoir refaire sans support.

## Ce qu'est une onde

Une onde mécanique demande une **source**, un **milieu** et un **mécanisme d'interaction** entre éléments du milieu. Elle transporte de l'énergie, pas de matière.

- **Transverse** : l'élément bouge perpendiculairement à la propagation (corde, ondes S).
- **Longitudinale** : parallèlement (son, ondes P). Les vagues combinent les deux.

> Définition du cours : « une onde est tout phénomène physique représenté par une grandeur décrite par une fonction $y$ du temps et de l'espace, solution de l'équation d'onde ».

## Description

$y=f(x-vt)$ se propage vers les $x$ croissants, $y=f(x+vt)$ vers les $x$ décroissants. Pour une onde sinusoïdale :

$$y=A\sin(kx-\omega t),\qquad k=\frac{2\pi}\lambda,\quad\omega=\frac{2\pi}{T},\qquad\boxed{v=\frac\lambda T=\lambda f=\frac\omega k}$$

> [!warning] Deux vitesses à ne pas confondre
> $v=\omega/k$ est la vitesse de l'**onde**, fixée par le milieu. $v_y=\partial y/\partial t=-\omega A\cos(kx-\omega t)$ est celle de l'**élément de corde**, qui dépend de l'amplitude. Attention aussi à $T$ : tension ou période selon le contexte.

## Équation d'onde par Newton

![[phys3-corde-element.svg|640]]

**Hypothèses** : tension $T$ uniforme, poids négligé, petites déformations.

**1. Bilan transversal** sur l'élément $AB$ :

$$F_y=T(\sin\theta_B-\sin\theta_A)\approx T(\tan\theta_B-\tan\theta_A)=T\left[\left.\frac{\partial y}{\partial x}\right|_B-\left.\frac{\partial y}{\partial x}\right|_A\right]$$

car, aux petits angles, le sinus vaut la tangente, qui est la pente de $y(x)$.

**2. Newton** avec la masse $\mu\Delta x$ : $\;F_y=\mu\,\Delta x\,\dfrac{\partial^2y}{\partial t^2}$

**3. On divise par $T\Delta x$ et $\Delta x\to0$**. Le taux d'accroissement de la pente devient la dérivée seconde :

$$\boxed{\frac{\partial^2y}{\partial x^2}=\frac{\mu}{T}\frac{\partial^2y}{\partial t^2}=\frac1{v^2}\frac{\partial^2y}{\partial t^2},\qquad v=\sqrt{\frac T\mu}}$$

**Vérification** : $y=A\sin(kx-\omega t)$ donne $-k^2y=-\dfrac{\omega^2}{v^2}y$, donc $v=\omega/k$.

### Autre voie : suivre l'impulsion

Dans le référentiel de l'impulsion, le sommet est un arc de rayon $R$ et d'angle $2\theta$ parcouru à la vitesse $v$. La tension fournit la force centripète :

$$2T\sin\theta\approx2T\theta=\mu(2R\theta)\frac{v^2}{R}\;\Rightarrow\;v=\sqrt{T/\mu}$$

## Énergie transportée

**Cinétique.** Pour un élément $dm=\mu\,dx$ :

$$dK=\tfrac12\mu\,dx\,v_y^2=\tfrac12\mu\omega^2A^2\cos^2(kx-\omega t)\,dx$$

En $t=0$, on intègre sur une longueur d'onde, avec $\cos^2kx=\frac12(1+\cos2kx)$ :

$$K_\lambda=\tfrac12\mu\omega^2A^2\left[\frac x2+\frac{\sin2kx}{4k}\right]_0^\lambda=\boxed{\tfrac14\mu\omega^2A^2\lambda}$$

**Potentielle.** Chaque élément est assimilé à un oscillateur : $U=\frac12k_sy^2$ et $\omega^2=k_s/m$ donnent $dU=\frac12dm\,\omega^2y^2$ :

$$dU=\tfrac12\mu\omega^2A^2\sin^2(kx-\omega t)\,dx\;\Rightarrow\;\boxed{U_\lambda=\tfrac14\mu\omega^2A^2\lambda}$$

**Totale et puissance** (une longueur d'onde passe par période) :

$$E_\lambda=\tfrac12\mu\omega^2A^2\lambda,\qquad\boxed{P=\frac{E_\lambda}{T}=\tfrac12\mu\omega^2A^2v}$$

L'énergie est **quadratique en amplitude** et en fréquence : c'est le commentaire attendu dans le corrigé.

> [!info] Complément, hors slides
> L'énergie élastique réelle d'un élément est $\frac12T(\partial y/\partial x)^2dx$, donc en $\cos^2$, en phase avec $dK$. La répartition locale diffère de celle du modèle de l'oscillateur, mais l'intégrale sur $\lambda$ est la même. À l'examen, suivre le corrigé.

## Réflexion et transmission

![[phys3-reflexion-corde.svg|760]]

| Situation | Onde réfléchie |
| --- | --- |
| extrémité **fixe** | **inversée** |
| extrémité **libre** | non inversée |
| vers une corde plus lourde ($v_A>v_B$) | inversée, avec une partie transmise |
| vers une corde plus légère ($v_A<v_B$) | non inversée, avec une partie transmise |

L'onde transmise n'est jamais inversée. La règle analogue en optique donne le déphasage de $\pi$ dans [[Interférences et diffraction#Films minces]].

## Variante - ondes longitudinales dans un ressort (sept. 2026)

Slinky de longueur $\ell$, raideur $k$, masse linéique $\mu$, déplacement $\eta(x,t)$. La déformation est $\varepsilon=\Delta\ell/\ell=\partial\eta/\partial x$, donc :

$$F=k\,\Delta\ell=k\ell\,\frac{\partial\eta}{\partial x},\qquad dF=\frac{\partial F}{\partial x}dx=\mu\,dx\,\frac{\partial^2\eta}{\partial t^2}$$

$$\Rightarrow\;\frac{\partial^2\eta}{\partial x^2}=\frac{\mu}{k\ell}\frac{\partial^2\eta}{\partial t^2},\qquad\boxed{v=\sqrt{\frac{k\ell}\mu}}$$

> [!tip] La structure commune
> $v=\sqrt{\dfrac{\text{raideur du milieu}}{\text{inertie du milieu}}}$ : corde $\sqrt{T/\mu}$, ressort $\sqrt{k\ell/\mu}$, son $\sqrt{B/\rho}$. Pour les vagues en eau peu profonde, $v=\sqrt{gh}$ : la pesanteur joue la force de rappel et la masse volumique se simplifie.

## Où relire

- types d'ondes : [[PHYS2022-2_Nguyen_2627_03.pdf#page=4|slide 3-4]] à [[PHYS2022-2_Nguyen_2627_03.pdf#page=7|slide 3-7]] ; description : [[PHYS2022-2_Nguyen_2627_03.pdf#page=8|slide 3-8]], [[PHYS2022-2_Nguyen_2627_03.pdf#page=9|slide 3-9]] ; vitesse : [[PHYS2022-2_Nguyen_2627_03.pdf#page=10|slide 3-10]] ; réflexion : [[PHYS2022-2_Nguyen_2627_03.pdf#page=11|slide 3-11]]
- énergie : [[PHYS2022-2_Nguyen_2627_03.pdf#page=12|slide 3-12]] ; équation d'onde : [[PHYS2022-2_Nguyen_2627_03.pdf#page=13|slide 3-13]]
- corrigé officiel : [[Janvier 2025 Solutions-types.pdf#page=1|p. 1]] à [[Janvier 2025 Solutions-types.pdf#page=3|p. 3]]
