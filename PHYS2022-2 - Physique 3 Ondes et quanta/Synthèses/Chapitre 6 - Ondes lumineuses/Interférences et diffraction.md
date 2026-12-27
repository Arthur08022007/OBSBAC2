# Interférences et diffraction

Retour à [[PHYS2022-2 - Physique 3 Ondes et quanta]] · précédent : [[Réflexion et réfraction]] · suivant : [[Polarisation et diffusion]]

> [!warning] Tombé à l'examen
> **Janvier 2026** : Young complet (20 pts) et anneaux de Newton (15 pts).

## Conditions pour interférer

Des sources **cohérentes** (déphasage constant) et **monochromatiques**. Deux lampes ordinaires ne conviennent pas : leurs phases varient au hasard. Young (1801) divise une seule onde en deux.

## Fentes de Young

![[phys3-young-montage.svg|760]]

**Montage** : la fente $S_0$ fournit une onde unique, que $S_1$ et $S_2$ divisent en deux sources cohérentes. Géométrie du calcul :

![[phys3-young.svg|760]]

Pour $L\gg d$, les deux rayons sont quasi parallèles. La **différence de marche** vaut $\delta=r_2-r_1=d\sin\theta$. Un chemin plus long d'un nombre entier de $\lambda$ remet les ondes en phase.

| | en $\theta$ | en $y$ (petits angles, $\sin\theta\approx\tan\theta=y/L$) |
| --- | --- | --- |
| constructive | $d\sin\theta=m\lambda$ | $y=m\dfrac{\lambda L}d$ |
| destructive | $d\sin\theta=(m+\frac12)\lambda$ | $y=\left(m+\frac12\right)\dfrac{\lambda L}d$ |

avec $m=0,\pm1,\pm2\dots$ ; interfrange $\lambda L/d$.

### Distribution d'intensité

Au point $P$, le chemin supplémentaire se traduit par un déphasage $\varphi=\dfrac{2\pi}\lambda\delta=\dfrac{2\pi}\lambda d\sin\theta$ :

$$E_P=E_0\sin\omega t+E_0\sin(\omega t+\varphi)=2E_0\cos\frac\varphi2\,\sin\!\left(\omega t+\frac\varphi2\right)$$

L'intensité est proportionnelle au carré de l'amplitude :

$$\boxed{I=I_{max}\cos^2\!\left(\frac{\pi d\sin\theta}\lambda\right)\approx I_{max}\cos^2\!\left(\frac{\pi d\,y}{\lambda L}\right)}$$

**Confrontation** : $\cos^2=1$ quand l'argument vaut $m\pi$, soit $y=m\lambda L/d$ ; $\cos^2=0$ pour $(m+\frac12)\pi$. On retrouve les conditions ci-dessus. $I_{max}=4I_0$ (et non $2I_0$) : l'énergie est redistribuée, et la moyenne reste $2I_0$.

### Et avec des électrons ?

Une particule de quantité de mouvement $p$ a une longueur d'onde de de Broglie $\lambda=h/p$. L'onde associée passe par les deux fentes et interfère ; chaque électron est pourtant détecté en **un seul point**. La figure se construit impact par impact : elle décrit une **probabilité** de présence. Elle apparaît même si les électrons passent un à un. Voir [[Quanta et dualité onde-particule]].

## Réseau de $N$ fentes

![[phys3-reseau.svg|760]]

Maxima principaux aux mêmes angles, $d\sin\theta=m\lambda$, mais **plus intenses et plus fins** quand $N$ croît, séparés par $N-2$ maxima secondaires. C'est l'outil des spectroscopes.

## Films minces

> [!tip] Règle de phase
> Une onde réfléchie sur un milieu **plus réfringent** subit un déphasage de $\pi$ (équivalent à $\lambda/2$). Sur un milieu moins réfringent, aucun. Même règle que pour la corde.

Le rayon réfléchi au fond parcourt $2t$ de plus dans l'indice $n$, soit un chemin optique $2nt$. S'il y a **une seule** inversion :

$$\text{constructive : }2nt=\left(m+\tfrac12\right)\lambda,\qquad\text{destructive : }2nt=m\lambda$$

Avec zéro ou **deux** inversions, les conditions s'échangent. Il faut donc toujours compter les inversions avant d'écrire la formule. $\lambda$ est prise dans le vide.

### Exemple résolu - anneaux de Newton (janv. 2026)

Lentille plan-convexe (indice $n$, rayon $R$) posée sur une vitre de même indice ; l'espace entre elles a l'indice $n_{film}$.

![[phys3-newton.svg|700]]

1. **Géométrie** : $R^2=r^2+(R-t)^2$, donc $r^2=2Rt-t^2\approx2Rt$ car $t\ll R$.
2. **Phases** : les deux réflexions se font entre les mêmes indices mais en sens inverse ($n\to n_{film}$ puis $n_{film}\to n$). Il y a donc toujours **exactement une** inversion, que $n_{film}$ soit plus petit ou plus grand que $n$.
3. **Anneaux sombres** : $2n_{film}t=m\lambda$.
4. **On élimine $t$** :

$$\boxed{r\approx\sqrt{\frac{m\lambda R}{n_{film}}}}\qquad m=0,1,2\dots$$

Le centre ($t=0$) est **sombre** ; les anneaux se resserrent vers l'extérieur, car $r\propto\sqrt m$.

## Diffraction par une fente

![[phys3-diffraction-fente.svg|740]]

Une ouverture de largeur $a$ étale la lumière d'autant plus que $a$ est petit devant $\lambda$. En coupant la fente en paires de zones qui s'annulent, on trouve les **minima** :

$$\boxed{\sin\theta=m\frac\lambda a,\qquad m=\pm1,\pm2\dots\ (m\neq0)}$$

$$I=I_{max}\left[\frac{\sin(\pi a\sin\theta/\lambda)}{\pi a\sin\theta/\lambda}\right]^2$$

La tache centrale est deux fois plus large que les autres : $2\lambda L/a$ sur l'écran.

**Deux fentes réelles** : les franges de Young ($\cos^2$, fixées par $d$) sont modulées par l'enveloppe de diffraction (fixée par $a<d$).

> [!warning] Ne pas mélanger
> $d\sin\theta=m\lambda$ donne des **maxima** (deux fentes, écart $d$). $a\sin\theta=m\lambda$ donne des **minima** (une fente, largeur $a$).

La **tache de Poisson**, point lumineux au centre de l'ombre d'un disque, est une signature classique du caractère ondulatoire.

## Où relire

- Young : [[PHYS2022-2_Nguyen_2627_06.pdf#page=16|slide 6-16]] à [[PHYS2022-2_Nguyen_2627_06.pdf#page=19|slide 6-19]] ; réseau : [[PHYS2022-2_Nguyen_2627_06.pdf#page=20|slide 6-20]] ; déphasage, films, Newton : [[PHYS2022-2_Nguyen_2627_06.pdf#page=21|slide 6-21]], [[PHYS2022-2_Nguyen_2627_06.pdf#page=22|slide 6-22]]
- diffraction : [[PHYS2022-2_Nguyen_2627_06.pdf#page=23|slide 6-23]] à [[PHYS2022-2_Nguyen_2627_06.pdf#page=25|slide 6-25]] ; énoncés : [[PHYS2022_Examen_25-26_S1.pdf#page=4|p. 4]], [[PHYS2022_Examen_25-26_S1.pdf#page=5|p. 5]]
