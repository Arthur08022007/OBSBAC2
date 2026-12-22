# Pendule simple et pendule tournant

> **Chapitre 3** · Livre § 3.5.1 et 3.7.1 · [[Syllabus_Mecanique_rationnelle-1.pdf#page=63|syllabus p. 63]] · [[Chapitre 3 - Analyse du mouvement du point matériel|retour au chapitre]]

## Pendule simple

Point de masse $m$ au bout d'une tige de longueur $a$, sans frottement. 1 ddl : $\theta$, mesuré depuis la verticale descendante. La tension ne travaille pas, le poids est conservatif : **l'énergie est conservée**.

$$\frac12 ma^2\dot\theta^2 - mga\cos\theta = E \quad\Rightarrow\quad \dot\theta^2 - 2\omega^2\cos\theta = 2\omega^2 e, \qquad \omega^2 = \frac ga,\ e = \frac{E}{mga}$$

Discussion avec le [[Diagramme de potentiel]] ($\mathcal V = -mga\cos\theta$, donc $e\ge -1$) :

| $e$ | Mouvement |
| --- | --- |
| $e = -1$ | équilibre stable au repos, $\theta = 0$ |
| $-1 < e < 1$ | oscillation périodique |
| $e = 1$ | équilibre instable en $\theta = \pi$, ou mouvement asymptotique vers $\theta = \pi$ |
| $e > 1$ | révolutions complètes |

Petites oscillations ($e\to -1^+$) : $\ddot\theta + \omega^2\theta = 0$, période $2\pi\sqrt{a/g}$.

## Pendule tournant (« pendule rotatif » dans le livre)

Même pendule, mais son plan tourne autour de la verticale à vitesse constante $\Omega$. La réaction travaille (elle entraîne le pendule) : **pas de conservation de l'énergie absolue**. On écrit Newton dans le repère tournant (voir [[Mouvement guidé]], courbe mobile). Avec $\tau = \omega t$ et $n = \Omega^2/\omega^2$ :

$$\frac{d^2\theta}{d\tau^2} = \sin\theta\,(n\cos\theta - 1)$$

Intégrale première (multiplier par $d\theta/d\tau$) : $\frac12\left(\frac{d\theta}{d\tau}\right)^2 - \cos\theta - \frac n2\sin^2\theta = \text{cte}$.

**Positions d'équilibre** : $\theta = 0$, $\theta = \pi$, et $\theta = \pm\arccos(1/n)$ qui n'existe que si $n\ge 1$.

**Stabilité** (voir [[Équilibre et stabilité]]) :

| Équilibre | Linéarisation | Conclusion |
| --- | --- | --- |
| $\theta = 0$, $n < 1$ | $\ddot\eta + (1-n)\eta = 0$ | marginalement stable |
| $\theta = 0$, $n > 1$ | solution en ch, sh | instable |
| $\theta = 0$, $n = 1$ | $\ddot\eta = 0$ : faiblement instable en linéaire | petites perturbations : $\ddot\eta + \frac12\eta^3 = 0$, donc **stable** |
| $\theta = \pi$ | $\ddot\eta - (n+1)\eta = 0$ | instable |
| $\pm\arccos(1/n)$, $n > 1$ | $\ddot\eta + \left(n - \frac1n\right)\eta = 0$ | marginalement stable |

Conclusion : pour $n < 1$, le pendule reste en bas ; pour $n > 1$, il s'écarte vers $\pm\arccos(1/n)$. C'est la [[Bifurcation]] surcritique du cours.

## Pendule composé

Pour un solide qui oscille autour d'un axe fixe, voir [[Pendule plan et centre de percussion]].

À l'examen, le pendule revient souvent en deuxième question avec un calcul de moment d'inertie (voir [[MECA0003-2 - Mécanique rationnelle#Types d'exercices d'examen]]).
