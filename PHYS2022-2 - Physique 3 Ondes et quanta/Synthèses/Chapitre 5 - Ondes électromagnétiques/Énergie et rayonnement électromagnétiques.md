# Énergie et rayonnement électromagnétiques

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Équations de Maxwell et ondes électromagnétiques]] · suivant : [[Réflexion et réfraction]]

> [!warning] Sujet récurrent
> **Charge accélérée** : 25 points en **janvier 2025** et 25 en **septembre 2026**. Poynting : **septembre 2025** et **janvier 2026**.

## Énergie et vecteur de Poynting

Densités d'énergie : $u_E=\frac12\varepsilon_0E^2$ et $u_B=\dfrac{B^2}{2\mu_0}$. Avec $B=E/c$ et $c^2=1/\varepsilon_0\mu_0$ :

$$u_B=\frac{E^2}{2\mu_0c^2}=\tfrac12\varepsilon_0E^2=u_E\quad\Rightarrow\quad\boxed{u=\varepsilon_0E^2=\frac{B^2}{\mu_0}}$$

L'énergie est partagée **à parts égales** entre les deux champs.

Pendant $dt$, une surface $A$ perpendiculaire à la propagation reçoit l'énergie du volume $A\,c\,dt$. Le flux de puissance par unité de surface vaut

$$S=\frac{u\,A\,c\,dt}{A\,dt}=uc=\varepsilon_0cE^2=\frac{EB}{\mu_0}$$

Comme $\vec E\perp\vec B$ et que $\vec E\wedge\vec B$ est dirigé selon $\vec k$ :

$$\boxed{\vec S=\frac{\vec E\wedge\vec B}{\mu_0}}\ [\mathrm{W/m^2}],\qquad I=S_{av}=\frac{E_{max}B_{max}}{2\mu_0}=\frac{E_{max}^2}{2\mu_0c}=c\,u_{av}$$

## Quantité de mouvement et pression de radiation

Pour une énergie $U$ absorbée, l'onde cède $p=U/c$. La pression est donc

$$P=\frac1A\frac{dp}{dt}=\frac1c\frac{1}{A}\frac{dU}{dt}\;\Rightarrow\;\boxed{P=\alpha\frac Sc}$$

| Surface | $\alpha$ |
| --- | --- |
| transparente | 0 |
| absorbante | 1 |
| réfléchissante | 2 (le rebond double la variation de $p$) |

![[phys3-pression-radiation.svg|700]]

> [!tip] La lecture corpusculaire (sept. 2025)
> Un photon a une masse nulle, donc $E=pc$ et $p=E/c=h\nu/c$. Un faisceau de $N$ photons par seconde et par m² transporte $S=Nh\nu$ et une quantité de mouvement $Nh\nu/c=S/c$ : on retrouve la même pression. Le concept moderne de quantum de lumière est dû à **Einstein** (1905, effet photoélectrique) ; voir [[Quanta et dualité onde-particule]].

Application : la voile solaire **IKAROS**.

## Charge d'un condensateur (janv. 2026)

![[phys3-condensateur.svg|720]]

- $\vec E$ va de la plaque $+$ à la plaque $-$ et **croît**.
- Ce champ variable est un courant de déplacement : il crée un $\vec B$ **circulaire** autour de l'axe, dans le même sens qu'autour du fil.
- $\vec S=\vec E\wedge\vec B/\mu_0$ pointe alors **vers l'axe**, partout sur le pourtour. L'énergie n'arrive pas par les fils, elle **entre par les côtés** depuis l'espace environnant.

**Vérification quantitative** *(complément)*, plaques de rayon $a$ écartées de $h$. Au bord, $B=\frac{\mu_0\varepsilon_0a}2\frac{dE}{dt}$. Flux entrant :

$$S\cdot2\pi ah=\varepsilon_0E\frac{dE}{dt}\,\pi a^2h=\frac d{dt}\left(\tfrac12\varepsilon_0E^2\cdot\pi a^2h\right)$$

C'est exactement le taux d'accroissement de l'énergie stockée. À la décharge, $\vec B$ s'inverse et $\vec S$ sort.

## Pourquoi une charge accélérée rayonne

Une charge immobile a un champ statique ; en mouvement uniforme, son champ l'accompagne. Il faut une **accélération** pour émettre.

![[phys3-charge-acceleree.svg|740]]

**Construction, dans l'ordre :**

1. La charge est au repos en $O$. De $t=0$ à $t'$, elle accélère jusqu'en $O'$, puis continue à vitesse constante. On dessine le champ à l'instant $t''\gg t'$, quand elle est en $O''$.
2. **Sphère de centre $O$, rayon $ct''$.** Au-delà, l'information du départ n'est pas encore arrivée : les lignes sont radiales **depuis $O$**.
3. **Sphère de centre $O'$, rayon $c(t''-t')$.** En deçà, l'information est à jour : les lignes sont radiales **depuis $O''$**.
4. Entre les deux, une ligne de champ est **unique et continue** (Gauss, pas de charge dans la coquille) : on raccorde les morceaux de même direction. D'où une **brisure**.
5. Cette brisure a une composante de $\vec E$ **perpendiculaire** à la propagation et s'éloigne à la vitesse $c$ : c'est l'onde électromagnétique.

> [!warning] À énoncer explicitement
> Les deux ingrédients physiques sont la **vitesse finie** $c$ de la perturbation et la **continuité** des lignes de champ. Le corrigé demande trois directions de raccord : perpendiculaire à $\vec a$, oblique et dans l'axe. Il compte aussi 3 points de commentaire rédigé.

### Direction du champ émis

- $\vec a$, $\hat r$ et $\vec E$ sont **coplanaires**, et $\vec E\perp\hat r$.
- Avec $\theta$ l'angle entre $\vec a$ et $\hat r$ : $E\propto\sin\theta$, donc $I\propto\sin^2\theta$. **Maximum à 90°, nul dans l'axe de $\vec a$.**
- L'onde émise n'est pas plane ; elle le paraît localement, loin de la source.

### Antenne dipolaire

![[phys3-antenne-dipolaire.svg|700]]

Un courant alternatif fait osciller des charges, donc les accélère en permanence. L'antenne demi-onde émet surtout **perpendiculairement** à son axe et rien le long de celui-ci. Même loi pour les molécules de l'air : [[Polarisation et diffusion#Polarisation par diffusion]].

## Où relire

- énergie, Poynting : [[PHYS2022-2_Nguyen_2627_05.pdf#page=14|slide 5-14]], [[PHYS2022-2_Nguyen_2627_05.pdf#page=15|slide 5-15]] ; charge accélérée : [[PHYS2022-2_Nguyen_2627_05.pdf#page=16|slide 5-16]] ; antennes : [[PHYS2022-2_Nguyen_2627_05.pdf#page=17|slide 5-17]], [[PHYS2022-2_Nguyen_2627_05.pdf#page=18|slide 5-18]]
- pression : [[PHYS2022-2_Nguyen_2627_05.pdf#page=19|slide 5-19]] ; IKAROS : [[PHYS2022-2_Nguyen_2627_05.pdf#page=20|slide 5-20]] ; corrigé officiel : [[Janvier 2025 Solutions-types.pdf#page=7|p. 7]] à [[Janvier 2025 Solutions-types.pdf#page=9|p. 9]]
