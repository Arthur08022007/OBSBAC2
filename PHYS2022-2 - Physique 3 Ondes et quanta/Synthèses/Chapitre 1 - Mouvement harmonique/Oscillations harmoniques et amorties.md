# Oscillations harmoniques et amorties

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · suivant : [[Superposition et oscillations forcées]]

Tout le chapitre tient dans une seule équation : dès qu'une force de rappel est **proportionnelle à l'écart**, le système oscille sinusoïdalement, quelle que soit sa nature (ressort, pendule, circuit).

## L'oscillateur harmonique simple

Pour une masse au bout d'un ressort, $F=-kx=m\ddot x$ :

$$\boxed{\ddot x+\omega^2x=0},\qquad \omega=\sqrt{\frac km},\qquad x(t)=A\cos(\omega t+\varphi)$$

$$T=\frac{2\pi}{\omega}=2\pi\sqrt{\frac mk},\qquad f=\frac1T$$

- $\omega$ (pulsation, rad/s) dépend **du système** ; $A$ et $\varphi$ dépendent **des conditions initiales**.
- $v=-\omega A\sin(\omega t+\varphi)$, $a=-\omega^2A\cos(\omega t+\varphi)=-\omega^2x$ ; donc $v_{max}=\omega A$ et $a_{max}=\omega^2A$.

| Lâché en $x=A$, $v=0$ | Lancé de $x=0$ avec $v=v_i$ |
| --- | --- |
| $\varphi=0$, $x=A\cos\omega t$ | $\varphi=-\pi/2$, $x=\dfrac{v_i}{\omega}\sin\omega t$ |

En général : $A=\sqrt{x_0^2+(v_0/\omega)^2}$ et $\tan\varphi=-v_0/(\omega x_0)$ (vérifier le quadrant).

## Énergie

$$K=\tfrac12m\omega^2A^2\sin^2(\omega t+\varphi),\qquad U=\tfrac12kA^2\cos^2(\omega t+\varphi)$$

$$\boxed{E=K+U=\tfrac12kA^2=\tfrac12m\omega^2A^2}\quad\text{constante}$$

$U$ est maximale aux extrémités, $K$ au passage à l'équilibre. L'énergie est proportionnelle au **carré de l'amplitude** : on le retrouvera pour toutes les ondes.

> [!info] Portrait de phase et cercle de référence
> Dans le plan $(x,v)$, l'oscillateur décrit une **ellipse** parcourue dans le sens horaire ; chaque ellipse correspond à une énergie. Par ailleurs, $x(t)$ est la projection sur un axe d'un mouvement circulaire uniforme de rayon $A$ et de vitesse angulaire $\omega$. C'est ce qui justifie les phaseurs du chapitre suivant.

## Les autres oscillateurs du cours

![[phys3-oscillateurs.svg|760]]

| Système | Équation | $\omega$ |
| --- | --- | --- |
| Masse-ressort | $m\ddot x+kx=0$ | $\sqrt{k/m}$ |
| Pendule simple (petits angles) | $\ddot\theta+\frac gL\theta=0$ | $\sqrt{g/L}$ |
| Pendule physique | $I\ddot\theta+mgd\,\theta=0$ | $\sqrt{mgd/I}$ |
| Circuit LC | $\ddot Q+\frac{1}{LC}Q=0$ | $1/\sqrt{LC}$ |

- $\sin\theta\approx\theta$ est bon à 0,5 % à 10°, mais à 4,7 % seulement à 30°.
- Tige homogène suspendue par un bout : $I=ML^2/3$, $d=L/2$, donc $\omega=\sqrt{3g/2L}$.

### Le circuit LC par l'énergie

L'énergie $U=\dfrac{Q^2}{2C}+\dfrac12LI^2$ se conserve. On dérive, avec $I=\dot Q$ :

$$\frac{dU}{dt}=\frac QC\dot Q+LI\dot I=0\;\Rightarrow\;\ddot Q+\frac{Q}{LC}=0$$

d'où $Q=Q_{max}\cos\omega t$ et $I=-\omega Q_{max}\sin\omega t$.

**Analogie** : $x\leftrightarrow Q$, $v\leftrightarrow I$, $m\leftrightarrow L$, $k\leftrightarrow1/C$, $b\leftrightarrow R$, $K\leftrightarrow U_L$, $U\leftrightarrow U_C$.

## L'oscillateur amorti

Avec un frottement visqueux $F_d=-bv$ :

$$\boxed{\ddot x+2\beta\dot x+\omega_0^2x=0},\qquad \beta=\frac{b}{2m},\qquad\omega_0=\sqrt{\frac km}$$

$$x(t)=Ae^{-\beta t}\cos(\omega t+\varphi),\qquad\omega=\sqrt{\omega_0^2-\beta^2}\qquad(\beta<\omega_0)$$

![[phys3-amortissement-resonance.svg|700]]

| Régime | Condition | Mouvement |
| --- | --- | --- |
| sous-critique | $\beta<\omega_0$ | pseudo-périodique, enveloppe $\pm Ae^{-\beta t}$ |
| critique | $\beta=\omega_0$ | retour le plus rapide, sans osciller |
| sur-critique | $\beta>\omega_0$ | apériodique, retour lent |

Pour le circuit **RLC**, la résistance dissipe : $dU/dt=-RI^2$, donc $L\ddot Q+R\dot Q+Q/C=0$ et $\beta=R/2L$.

> [!warning] Pièges
> - L'amortissement **diminue** la pulsation : $\omega<\omega_0$.
> - L'amplitude décroît comme $e^{-\beta t}$, l'énergie comme $e^{-2\beta t}$.
> - Le formulaire donne l'équation amortie et sa solution, mais **pas** la définition de $\beta$ ni les trois régimes.

## Méthode

1. Écrire Newton (ou $dU/dt=0$, ou $dU/dt=-$puissance dissipée).
2. Linéariser si nécessaire ($\sin\theta\approx\theta$).
3. Mettre sous la forme $\ddot x+2\beta\dot x+\omega_0^2x=0$ et **lire** $\omega_0$ et $\beta$.
4. Fixer $A$ et $\varphi$ par les conditions initiales.

## Où relire

- masse-ressort : [[PHYS2022-2_Nguyen_2627_01.pdf#page=4|slide 1-4]] à [[PHYS2022-2_Nguyen_2627_01.pdf#page=7|slide 1-7]] ; énergie : [[PHYS2022-2_Nguyen_2627_01.pdf#page=8|slide 1-8]] ; portrait de phase : [[PHYS2022-2_Nguyen_2627_01.pdf#page=10|slide 1-10]] ; cercle de référence : [[PHYS2022-2_Nguyen_2627_01.pdf#page=11|slide 1-11]]
- amortissement : [[PHYS2022-2_Nguyen_2627_01.pdf#page=12|slide 1-12]] ; pendules : [[PHYS2022-2_Nguyen_2627_01.pdf#page=13|slide 1-13]], [[PHYS2022-2_Nguyen_2627_01.pdf#page=14|slide 1-14]] ; LC et RLC : [[PHYS2022-2_Nguyen_2627_01.pdf#page=15|slide 1-15]] à [[PHYS2022-2_Nguyen_2627_01.pdf#page=19|slide 1-19]]
