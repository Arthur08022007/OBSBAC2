# Ondes stationnaires et battements

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Ondes sonores et effet Doppler]] · suivant : [[Équations de Maxwell et ondes électromagnétiques]]

> [!warning] Tombé à l'examen
> **Janvier 2026** (20 pts) : superposition, corde fixée, influence de $T$ et $\mu$. **Septembre 2025** (20 pts) : mesure de $c$ au four à micro-ondes.

## Principe de superposition

Dans un milieu **linéaire**, la fonction d'onde résultante est la somme algébrique des fonctions individuelles. Deux ondes se traversent sans s'altérer ; leur combinaison s'appelle **interférence**.

### Même sens, déphasage $\varphi$

$$y=2A\cos\frac\varphi2\;\sin\!\left(kx-\omega t+\frac\varphi2\right)$$

Constructive si $\varphi=2n\pi$, destructive si $\varphi=(2n+1)\pi$.

### Sens contraires : onde stationnaire

$$A\sin(kx-\omega t)+A\sin(kx+\omega t)=\boxed{(2A\sin kx)\cos\omega t}$$

$x$ et $t$ sont **séparés** : ce n'est plus une onde qui voyage, chaque point oscille sur place avec sa propre amplitude $2A|\sin kx|$.

- **Nœuds** ($\sin kx=0$) : $x=n\lambda/2$
- **Ventres** ($|\sin kx|=1$) : $x=(2n+1)\lambda/4$
- Deux nœuds (ou deux ventres) voisins sont distants de $\lambda/2$ ; un nœud et un ventre voisins, de $\lambda/4$.

## Modes et quantification

Les conditions aux limites ne laissent subsister que certaines longueurs d'onde. **C'est le confinement qui quantifie**, idée qui revient avec l'atome de Bohr.

![[phys3-modes-stationnaires.svg|740]]

**Corde fixée aux deux bouts.** $y(0)=0$ est automatique ; $y(L)=0$ impose $\sin kL=0$, donc $k_nL=n\pi$ :

$$\boxed{\lambda_n=\frac{2L}n,\qquad f_n=\frac{n}{2L}\sqrt{\frac T\mu}=nf_1}\qquad n=1,2,3\dots$$

![[phys3-corde-melde.svg|740]]

**Montage de la corde vibrante** *(complément, pas dans les slides)* : le vibreur impose $f$, la masse suspendue impose la tension $T=Mg$. Des fuseaux stables n'apparaissent que si $L$ est un multiple entier de $\lambda/2$. L'extrémité côté vibreur bouge très peu : on l'assimile à un nœud.

**Tuyaux**

| Tuyau | $f_n$ | $n$ |
| --- | --- | --- |
| ouvert-ouvert | $nv/2L$ | 1, 2, 3… |
| ouvert-fermé | $nv/4L$ | 1, 3, 5… **impairs** |

Au bout ouvert : ventre de déplacement, donc **nœud de pression**. Au bout fermé, l'inverse.

**Tige bridée** : le point de fixation est un nœud, les bouts libres des ventres. Bridée au centre : $\lambda_1=2L$ ; bridée à $L/4$ : $\lambda_2=L$.

> [!tip] Accorder un instrument (question de janv. 2026)
> $f_1=\frac1{2L}\sqrt{T/\mu}$. Tendre la corde monte le son, mais en racine : quadrupler $T$ double $f$. Une corde plus lourde ($\mu$ grand) sonne plus grave, d'où les grosses cordes de basse. Raccourcir $L$ avec le doigt monte le son : c'est le jeu du musicien, alors que $T$ sert à accorder et $\mu$ à concevoir.

## Exemple résolu - mesurer c avec du chocolat (sept. 2025)

![[phys3-micro-ondes.svg|720]]

Sans rotation du plateau, l'onde stationnaire du four fait fondre le chocolat aux **ventres**. Deux points chauds voisins sont distants de $d=\lambda/2$ :

$$\boxed{c=\lambda f=2df}$$

Sur la photo de l'énoncé, je lis $d$ entre 5,5 et 6 cm. Avec $f=2{,}45$ GHz :

$$c\approx2\times0{,}055\times2{,}45\cdot10^9=2{,}7\cdot10^8\quad\text{à}\quad2\times0{,}06\times2{,}45\cdot10^9=2{,}9\cdot10^8\ \mathrm{m/s}$$

La valeur exacte correspondrait à $d=6{,}1$ cm. **Discussion attendue** : le bon ordre de grandeur, à moins de 10 % près, avec une règle. Limites : taches fondues étendues dont le centre est mal défini, diffusion de la chaleur, onde stationnaire tridimensionnelle dans la cavité, règle pas forcément alignée sur les deux centres.

## Battements

Deux sons de fréquences voisines, en un point fixe :

$$y=\left[2A\cos2\pi\!\left(\tfrac{f_1-f_2}2\right)t\right]\cos2\pi\!\left(\tfrac{f_1+f_2}2\right)t,\qquad\boxed{f_{batt}=|f_1-f_2|}$$

> [!warning] Pourquoi pas la moitié ?
> L'enveloppe a pour fréquence $|f_1-f_2|/2$, mais l'oreille perçoit l'intensité, maximale **deux fois** par période d'enveloppe.

## Timbre, Fourier et paquets d'ondes

Un son musical est périodique mais pas sinusoïdal. Son **timbre** tient au dosage des harmoniques :

$$y(t)=\sum_n\left(A_n\sin2\pi f_nt+B_n\cos2\pi f_nt\right),\qquad f_n=nf_1$$

En superposant des ondes de $k$ voisins, on fabrique un **paquet d'ondes** localisé :

$$v_p=\frac\omega k\ (\text{phase}),\qquad v_g=\frac{\Delta\omega}{\Delta k}\ (\text{groupe, vitesse de l'enveloppe})$$

Les deux sont égales si le milieu n'est pas dispersif.

## Où relire

- superposition : [[PHYS2022-2_Nguyen_2627_04.pdf#page=4|slide 4-4]], [[PHYS2022-2_Nguyen_2627_04.pdf#page=5|slide 4-5]] ; stationnaire : [[PHYS2022-2_Nguyen_2627_04.pdf#page=6|slide 4-6]], [[PHYS2022-2_Nguyen_2627_04.pdf#page=7|slide 4-7]] ; corde : [[PHYS2022-2_Nguyen_2627_04.pdf#page=8|slide 4-8]] ; tuyaux : [[PHYS2022-2_Nguyen_2627_04.pdf#page=9|slide 4-9]] ; tiges : [[PHYS2022-2_Nguyen_2627_04.pdf#page=10|slide 4-10]]
- battements : [[PHYS2022-2_Nguyen_2627_04.pdf#page=11|slide 4-11]] ; timbre et Fourier : [[PHYS2022-2_Nguyen_2627_04.pdf#page=12|slide 4-12]], [[PHYS2022-2_Nguyen_2627_04.pdf#page=13|slide 4-13]] ; groupe : [[PHYS2022-2_Nguyen_2627_04.pdf#page=14|slide 4-14]]
