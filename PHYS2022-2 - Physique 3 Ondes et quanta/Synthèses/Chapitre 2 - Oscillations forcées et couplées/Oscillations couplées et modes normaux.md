# Oscillations couplées et modes normaux

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Superposition et oscillations forcées]] · suivant : [[Ondes sur une corde]]

C'est la charnière du cours : on passe d'un oscillateur à deux, puis à $N$, puis à une infinité. À la limite, l'équation du mouvement **devient** l'équation d'onde.

## Deux pendules couplés

![[phys3-pendules-couples.svg|760]]

Deux pendules identiques (masse $m$, longueur $l$) reliés par un ressort $k$ :

$$m\ddot x=-\frac{mg}{l}x-k(x-y),\qquad m\ddot y=-\frac{mg}{l}y+k(x-y)$$

On additionne et on soustrait. Avec $X=x+y$ et $Y=x-y$, les équations se **découplent** :

$$\ddot X+\underbrace{\frac gl}_{\omega_1^2}X=0,\qquad\ddot Y+\underbrace{\left(\frac gl+\frac{2k}{m}\right)}_{\omega_2^2}Y=0$$

| Mode | Condition | Mouvement | Pulsation |
| --- | --- | --- | --- |
| en phase | $Y=0$ | le ressort ne travaille pas | $\omega_1=\sqrt{g/l}$ |
| en opposition | $X=0$ | le ressort est sollicité deux fois | $\omega_2=\sqrt{g/l+2k/m}$ |

> [!tip] Mode normal
> Mouvement où toutes les parties oscillent à la **même pulsation**. Les modes sont indépendants : ils n'échangent pas d'énergie. Il y a autant de modes que de **degrés de liberté**, et tout mouvement est une combinaison de modes.

### Échange d'énergie

On écarte un seul pendule : $x=2A$, $y=0$, vitesses nulles. Les deux modes sont excités également :

$$x=2A\cos\!\left(\tfrac{\omega_2-\omega_1}{2}t\right)\cos\!\left(\tfrac{\omega_1+\omega_2}{2}t\right),\qquad y=2A\sin\!\left(\tfrac{\omega_2-\omega_1}{2}t\right)\sin\!\left(\tfrac{\omega_1+\omega_2}{2}t\right)$$

Quand l'enveloppe de $x$ s'annule, celle de $y$ est maximale : l'énergie passe d'un **pendule** à l'autre, mais jamais d'un **mode** à l'autre.

Pour les molécules, les fréquences propres ($\mathrm{CO_2}$ : 4,16 ; 7,05 ; 2,00 · $\mathrm{H_2O}$ : 11,0 ; 11,3 ; 4,78, en $10^{13}\ \mathrm{s^{-1}}$) tombent dans l'infrarouge.

## Chaîne de masses sur une corde

Des masses $m$ espacées de $a$ sur une corde de tension $T$. Pour de petits déplacements, la masse $r$ est rappelée par ses deux voisines :

$$\ddot y_r=\frac{T}{ma}\,(y_{r-1}-2y_r+y_{r+1})$$

En cherchant $y_r=A_re^{i\omega t}$ : $\;-A_{r-1}+\left(2-\dfrac{ma\omega^2}{T}\right)A_r-A_{r+1}=0$, avec $A_0=A_{N+1}=0$. Ce système linéaire a $N$ solutions : $N$ masses, $N$ modes.

## Limite continue : naissance de l'équation d'onde

On pose $a\to\delta x$ et $m=\mu\,\delta x$, avec $\mu$ la masse linéique. Par Taylor, $y_{r\pm1}=y\pm\delta x\,\dfrac{\partial y}{\partial x}+\dfrac{\delta x^2}{2}\dfrac{\partial^2y}{\partial x^2}$. Les termes d'ordre 1 s'annulent :

$$y_{r-1}-2y_r+y_{r+1}\to\delta x^2\,\frac{\partial^2y}{\partial x^2}\quad\Rightarrow\quad\boxed{\frac{\partial^2y}{\partial t^2}=\frac T\mu\,\frac{\partial^2y}{\partial x^2}}$$

La même équation s'obtient directement par Newton sur un élément de corde : [[Ondes sur une corde]].

## Où relire

- pendules couplés : [[PHYS2022-2_Nguyen_2627_02.pdf#page=17|slide 2-17]] à [[PHYS2022-2_Nguyen_2627_02.pdf#page=19|slide 2-19]] ; molécules : [[PHYS2022-2_Nguyen_2627_02.pdf#page=20|slide 2-20]] ; chaîne : [[PHYS2022-2_Nguyen_2627_02.pdf#page=21|slide 2-21]] ; limite continue : [[PHYS2022-2_Nguyen_2627_02.pdf#page=22|slide 2-22]]
