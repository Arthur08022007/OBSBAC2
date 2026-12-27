# Superposition et oscillations forcées

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Oscillations harmoniques et amorties]] · suivant : [[Oscillations couplées et modes normaux]]

## Additionner deux oscillations

### Même pulsation : les phaseurs

Chaque oscillation $A_i\cos(\omega t+\varphi_i)$ est un vecteur tournant. La somme reste une oscillation de même $\omega$, d'amplitude

$$A=\sqrt{A_1^2+A_2^2+2A_1A_2\cos\delta},\qquad\delta=\varphi_2-\varphi_1$$

$$\tan\theta=\frac{A_1\sin\varphi_1+A_2\sin\varphi_2}{A_1\cos\varphi_1+A_2\cos\varphi_2}$$

En phase : $A=A_1+A_2$. En opposition : $A=|A_1-A_2|$. C'est exactement l'interférence du chapitre 4.

### Pulsations voisines : les battements

$$A\sin\omega_1t+A\sin\omega_2t=2A\,\sin\!\left(\tfrac{\omega_1+\omega_2}{2}t\right)\cos\!\left(\tfrac{\omega_2-\omega_1}{2}t\right)$$

Une oscillation rapide à la pulsation moyenne, dans une enveloppe lente. Voir [[Ondes stationnaires et battements]].

### Directions perpendiculaires : ellipses et Lissajous

Avec $x=A_1\cos(\omega t+\varphi_1)$ et $y=A_2\cos(\omega t+\varphi_2)$ :

$$\frac{x^2}{A_1^2}+\frac{y^2}{A_2^2}-\frac{2xy}{A_1A_2}\cos\delta=\sin^2\delta$$

| $\delta$ | Trajectoire |
| --- | --- |
| $0$ | droite de pente $+A_2/A_1$ |
| $\pi/2$ | ellipse d'axes $x$, $y$ (cercle si $A_1=A_2$) |
| $\pi$ | droite de pente $-A_2/A_1$ |

Si $\omega_2/\omega_1$ est rationnel, la courbe est fermée : figure de **Lissajous**.

## Notation complexe

On écrit $x=Ae^{i(\omega t+\varphi)}$ et on prend la partie réelle à la fin. Dériver revient à multiplier par $i\omega$, et multiplier par $i=e^{i\pi/2}$ à **avancer de 90°**.

## L'oscillateur forcé

$$\ddot x+2\beta\dot x+\omega_0^2x=\frac{F_0}{m}\cos\omega t$$

![[phys3-oscillateur-force.svg|720]]

**Montage** : un moteur excentrique fait monter et descendre le haut du ressort, ce qui revient à appliquer $F_0\cos\omega t$ à la masse. Le disque plongé dans le fluide fournit l'amortissement. On règle la vitesse du moteur et on mesure l'amplitude.

La solution est la somme de deux termes :

- un **transitoire** (solution homogène) en $e^{-\beta t}$, qui disparaît ;
- un **régime stationnaire**, à la pulsation **de l'excitation** et non à $\omega_0$.

### Établir le régime stationnaire

On essaie $x=Xe^{i\omega t}$ avec un second membre $\frac{F_0}{m}e^{i\omega t}$ :

$$X\,(\omega_0^2-\omega^2+2i\beta\omega)=\frac{F_0}{m}$$

On sort un facteur $i$ : $\;\omega_0^2-\omega^2+2i\beta\omega=i\,[2\beta\omega+i(\omega^2-\omega_0^2)]=i\sqrt{4\beta^2\omega^2+(\omega^2-\omega_0^2)^2}\;e^{i\varphi}$, d'où la forme du formulaire :

$$\boxed{x(t)=\frac{-iF_0/m}{\sqrt{4\beta^2\omega^2+(\omega^2-\omega_0^2)^2}}\,e^{i(\omega t-\varphi)}}$$

Le facteur $-i$ est un retard de 90° toujours présent ; $\varphi$ s'y ajoute.

### Impédance mécanique

$$Z_m=\sqrt{b^2+\left(m\omega-\frac k\omega\right)^2}\;[\mathrm{kg/s}],\qquad\tan\varphi=\frac{m\omega-k/\omega}{b}$$

$$x=\frac{F_0}{\omega Z_m}\sin(\omega t-\varphi),\qquad v=\frac{F_0}{Z_m}\cos(\omega t-\varphi)$$

$\varphi$ est donc le retard de la **vitesse** sur la force.

## Résonance

À $\omega=\omega_0$ : $Z_m=b$ est minimale, $\varphi=0$, la vitesse est **en phase** avec la force, qui travaille alors en permanence dans le bon sens.

$$P_{av}=\frac{F_0^2}{2Z_m}\cos\varphi,\qquad P_{max}=\frac{F_0^2}{2b}$$

$$\boxed{Q=\frac{\omega_0}{\omega_2-\omega_1}=\frac{\omega_0}{2\beta}}$$

$\omega_1$ et $\omega_2$ sont les pulsations où la puissance vaut la moitié du maximum. Pour un RLC série : $Q=\omega_0L/R$. Grand $Q$ : pic étroit et haut, peu d'amortissement (figure de droite dans [[Oscillations harmoniques et amorties#L'oscillateur amorti]]).

> [!warning] Résonance en vitesse ou en amplitude
> Le cours définit la résonance sur la **vitesse** (et la puissance), exactement à $\omega_0$. L'amplitude de $x$, elle, est maximale un peu plus bas, à $\sqrt{\omega_0^2-2\beta^2}$. Les deux se confondent si l'amortissement est faible. *(Complément, pas dans les slides.)*

Exemples du cours : le verre brisé par le son, le pont de Tacoma.

## Où relire

- superposition : [[PHYS2022-2_Nguyen_2627_02.pdf#page=4|slide 2-4]], [[PHYS2022-2_Nguyen_2627_02.pdf#page=5|slide 2-5]] ; Lissajous : [[PHYS2022-2_Nguyen_2627_02.pdf#page=6|slide 2-6]] à [[PHYS2022-2_Nguyen_2627_02.pdf#page=9|slide 2-9]] ; complexes : [[PHYS2022-2_Nguyen_2627_02.pdf#page=10|slide 2-10]]
- forcé : [[PHYS2022-2_Nguyen_2627_02.pdf#page=11|slide 2-11]] à [[PHYS2022-2_Nguyen_2627_02.pdf#page=13|slide 2-13]] ; puissance et $Q$ : [[PHYS2022-2_Nguyen_2627_02.pdf#page=14|slide 2-14]] ; exemples : [[PHYS2022-2_Nguyen_2627_02.pdf#page=15|slide 2-15]], [[PHYS2022-2_Nguyen_2627_02.pdf#page=16|slide 2-16]]
