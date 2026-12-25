# Ondes sonores et effet Doppler

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Ondes sur une corde]] · suivant : [[Ondes stationnaires et battements]]

> [!warning] Tombé à l'examen
> Vitesse et équation d'onde du son : **janvier 2025** (25 pts). Doppler : **septembre 2025** (20 pts, démonstration) et **janvier 2026** (15 pts, sifflet de train).

## Déplacement et pression

Le son est une onde **longitudinale** de compression-dépression. Le module de compressibilité $B$ relie pression et volume :

$$\Delta P=-B\frac{\Delta V}{V}=-B\frac{\partial s}{\partial x}$$

Avec $s=s_{max}\cos(kx-\omega t)$ :

$$\Delta P=\Delta P_{max}\sin(kx-\omega t),\qquad\Delta P_{max}=Bks_{max}=\rho v\omega s_{max}$$

Pression et déplacement sont **en quadrature** : là où le déplacement est nul, la pression est extrême.

## Vitesse du son par l'impulsion

![[phys3-tube-acoustique.svg|680]]

Un piston avance à $v_x$ pendant $\Delta t$. La perturbation a parcouru $v\Delta t$ : seul ce volume est mis en mouvement.

1. **Impulsion** : $\vec I=\vec F_{res}\Delta t=A\,\Delta P\,\Delta t\,\hat\imath$
2. **Pression** : $V_i=Av\Delta t$ et $\Delta V=-Av_x\Delta t$, donc $\Delta P=-B\dfrac{\Delta V}{V_i}=B\dfrac{v_x}{v}$
3. **Quantité de mouvement** : $\Delta p=\rho V_i\,v_x=\rho Av\,v_x\Delta t$
4. **Égalité** : $\rho Avv_x\Delta t=AB\dfrac{v_x}{v}\Delta t$

$$\boxed{v=\sqrt{\frac B\rho}}$$

## Équation d'onde du son

Newton sur une tranche $\Delta x$, poussée à gauche par $P_t(x)A$ et à droite par $P_t(x+\Delta x)A$ ; la pression au repos se simplifie :

$$[\Delta P(x)-\Delta P(x+\Delta x)]A=-\frac{\partial(\Delta P)}{\partial x}A\,\Delta x=\rho A\,\Delta x\,\frac{\partial^2s}{\partial t^2}$$

On remplace $\Delta P=-B\,\partial s/\partial x$ :

$$\boxed{\frac{\partial^2s}{\partial x^2}=\frac\rho B\frac{\partial^2s}{\partial t^2}}\qquad v=\sqrt{B/\rho}$$

**Test** : $s=s_{max}\cos(kx-\omega t)$ donne $\frac B\rho k^2=\omega^2$, donc $v=\omega/k$.

| Milieu | $v$ (m/s) |
| --- | --- |
| air 0 °C / 20 °C | 331 / 343 |
| eau | 1493 |
| fer | 5950 |

## Intensité et niveau

$$I=\frac{P_{av}}{A}=\tfrac12\rho v\omega^2s_{max}^2=\frac{\Delta P_{max}^2}{2\rho v},\qquad\beta=10\log\frac I{I_0},\quad I_0=10^{-12}\ \mathrm{W/m^2}$$

Source ponctuelle : $I=P_{av}/4\pi r^2$. Doubler $I$ ajoute 3 dB ; doubler la distance en retire 6.

## Effet Doppler

![[phys3-doppler.svg|720]]

**Observateur mobile** (vers la source, vitesse $v_O$) : la longueur d'onde est inchangée, c'est la vitesse relative qui augmente.

$$f'=\frac{v+v_O}{\lambda}=\frac{v+v_O}{v}f$$

**Source mobile** (vers l'observateur, vitesse $v_S$) : entre deux crêtes, la source avance de $v_ST$. La longueur d'onde est **raccourcie**, la vitesse du son inchangée.

$$\lambda'=\lambda-\frac{v_S}f=\frac{v-v_S}{f}\;\Rightarrow\;f'=\frac v{\lambda'}=\frac v{v-v_S}f$$

**Formule unique** :

$$\boxed{f'=\frac{v+v_O}{v-v_S}\,f}$$

avec $v_O,v_S>0$ si **rapprochement**, $<0$ si **éloignement**.

> [!tip] Contrôle
> Se rapprocher augmente toujours la fréquence. Si le résultat va dans l'autre sens, un signe est faux. Les vitesses sont prises par rapport au **milieu**.

> [!warning] Les deux cas ne sont pas symétriques
> À vitesse égale, source mobile et observateur mobile ne donnent pas la même fréquence, car le milieu est un référentiel privilégié. Pour $v_S\to v$, la formule diverge : les fronts s'accumulent (mur du son).

## Exemple résolu - le sifflet du train (janv. 2026)

Un train siffle à $f=400$ Hz et passe devant un observateur fixe à $u=90$ km/h $=25$ m/s ; $v=340$ m/s. Écart entre les fréquences perçues avant et après le passage :

$$\Delta f=f\left(\frac v{v-u}-\frac v{v+u}\right)=f\,\frac{2uv}{v^2-u^2}=\boxed{\frac{2u/v}{1-u^2/v^2}\,f}$$

$$\Delta f=\frac{2\times0{,}0735}{1-0{,}0054}\times400\approx59\ \mathrm{Hz}$$

Contrôle : 431,7 Hz avant, 372,6 Hz après.

## Où relire

- pression et déplacement : [[PHYS2022-2_Nguyen_2627_03.pdf#page=14|slide 3-14]], [[PHYS2022-2_Nguyen_2627_03.pdf#page=15|slide 3-15]] ; vitesse : [[PHYS2022-2_Nguyen_2627_03.pdf#page=16|slide 3-16]] ; intensité : [[PHYS2022-2_Nguyen_2627_03.pdf#page=17|slide 3-17]] ; Doppler : [[PHYS2022-2_Nguyen_2627_03.pdf#page=18|slide 3-18]]
- corrigé officiel : [[Janvier 2025 Solutions-types.pdf#page=4|p. 4]] à [[Janvier 2025 Solutions-types.pdf#page=6|p. 6]]
